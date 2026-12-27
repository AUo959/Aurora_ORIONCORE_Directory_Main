#!/usr/bin/env python3
"""Materialise the nested-repo workspace from catalog/repo_registry.yaml."""

# The control plane keeps its nested repos as ordinary working clones that the
# root .gitignore excludes (/* and /GUMAS_SIM_2.5/*). Nothing in the tree
# records how to recreate them, so a fresh clone of this repository produced a
# workspace whose registry referenced paths that did not exist and whose
# repo_head_match / repo_branch_match gates could not run.
#
# For every registry entry with a real local `path` and a GitHub `remote_url`,
# this tool clones the repo if absent and checks out the recorded `head_sha`.
# It reads the same pins tools/registry_sync_heads.py writes, so it stays
# compatible with a later move to submodules.
#
# Placeholder paths (~remote~, ~sibling~/..., .) and placeholder pins
# (~pending~, ~untracked~, ~self~) are skipped and reported.
#
#   python3 tools/registry_bootstrap.py --check   # report; exit 1 if work is needed
#   python3 tools/registry_bootstrap.py           # clone and check out
#   python3 tools/registry_bootstrap.py --json    # machine-readable report
#
# Exit codes: 0 = workspace matches the registry, 1 = drift found in --check
# mode, 2 = execution error.

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

import yaml

from _workspace_common import git

ROOT = Path(__file__).resolve().parent.parent
REGISTRY = ROOT / "catalog" / "repo_registry.yaml"
PLACEHOLDER = re.compile(r"^~.*~")
# Only clone from the owner's GitHub account; a registry edit must not be able
# to point a clone at an arbitrary URL or transport.
ALLOWED_REMOTE = re.compile(r"^https://github\.com/AUo959/[A-Za-z0-9._-]+$")
NEEDS_WORK = ("missing", "wrong_commit")
FAILURES = ("failed", "unreadable")
LABELS = {"skipped": "skipped ", "in_sync": "ok      ", "failed": "FAILED  ", "unreadable": "FAILED  "}


def _git(cwd: Path, *args: str):
    """Run git in ``cwd`` without raising; the caller reads returncode."""
    return git(list(args), cwd=cwd, check=False)


def actionable(entry: dict[str, Any]) -> tuple[str, str, str, str] | None:
    """Return (path, url, sha, branch) when the entry describes a real local clone."""
    path = str(entry.get("path", ""))
    url = str(entry.get("remote_url") or "")
    sha = str(entry.get("head_sha", ""))
    if not path or path == "." or PLACEHOLDER.match(path) or PLACEHOLDER.match(sha):
        return None
    if not ALLOWED_REMOTE.match(url):
        return None
    return path, url, sha, str(entry.get("branch", "main"))


def inspect(entry: dict[str, Any]) -> dict[str, Any]:
    """Describe how one registry entry's checkout compares with its pin."""
    name = entry.get("name")
    got = actionable(entry)
    if got is None:
        return {"name": name, "state": "skipped", "reason": "placeholder path/pin or no remote_url"}
    path, url, sha, branch = got
    record = {"name": name, "path": path, "remote_url": url, "head_sha": sha, "branch": branch}
    target = ROOT / path
    if not (target / ".git").exists():
        return {**record, "state": "missing"}
    head = _git(target, "rev-parse", "HEAD")
    if head.returncode != 0:
        return {**record, "state": "unreadable", "detail": head.stderr.strip()}
    actual = head.stdout.strip()
    return {**record, "state": "in_sync" if actual == sha else "wrong_commit", "actual_sha": actual}


def materialise(record: dict[str, Any]) -> str | None:
    """Clone if needed and check out the pinned commit; return an error or None."""
    target = ROOT / record["path"]
    if record["state"] == "missing":
        target.parent.mkdir(parents=True, exist_ok=True)
        clone = _git(target.parent, "clone", "--", record["remote_url"], str(target))
        if clone.returncode != 0:
            return f"clone failed: {clone.stderr.strip()}"
    steps = (("fetch", "--all", "--tags"), ("checkout", "--detach", record["head_sha"]))
    for step in steps:
        out = _git(target, *step)
        if out.returncode != 0:
            return f"{step[0]} failed: {out.stderr.strip()}"
    return None


def _materialise_all(records: list[dict[str, Any]]) -> None:
    """Materialise each record in place, recording the result on it."""
    for record in records:
        err = materialise(record)
        record["result"] = err or "materialised"
        if err:
            record["state"] = "failed"


def _line(record: dict[str, Any], check: bool) -> str:
    """Format one record for the plain-text report."""
    state = record["state"]
    name = record["name"]
    if state == "skipped":
        return f"  [{LABELS[state]}] {name}: {record['reason']}"
    if state == "in_sync":
        return f"  [{LABELS[state]}] {name} @ {record['head_sha'][:12]}"
    if state in FAILURES:
        return f"  [{LABELS[state]}] {name}: {record.get('result') or record.get('detail') or state}"
    verb = "would materialise" if check else record.get("result", "materialised")
    label = "drift   " if check else "fixed   "
    return f"  [{label}] {name} ({record.get('path')}): {state} -> {verb}"


def _print_report(records: list[dict[str, Any]], check: bool) -> None:
    """Print a summary line and one line per record."""
    counts: dict[str, int] = {}
    for record in records:
        counts[record["state"]] = counts.get(record["state"], 0) + 1
    print("registry-bootstrap: " + ", ".join(f"{v} {k}" for k, v in sorted(counts.items())))
    for record in records:
        print(_line(record, check))


def _load_entries() -> list[dict[str, Any]] | None:
    """Return the registry's repo entries, or None when it cannot be read."""
    try:
        registry = yaml.safe_load(REGISTRY.read_text(encoding="utf-8"))
    except (OSError, yaml.YAMLError) as exc:
        print(f"registry-bootstrap: cannot read {REGISTRY}: {exc}", file=sys.stderr)
        return None
    if not isinstance(registry, dict):
        return []
    return [entry for entry in registry.get("repos", []) if isinstance(entry, dict)]


def _exit_code(records: list[dict[str, Any]], needs_work: list[dict[str, Any]], check: bool) -> int:
    """Return 2 for a failed or unreadable checkout, 1 for drift in --check mode, else 0."""
    if any(r["state"] in FAILURES for r in records):
        return 2
    if check and needs_work:
        print("\nWorkspace does not match the registry. Run `make registry-bootstrap`.", file=sys.stderr)
        return 1
    return 0


def main(argv: list[str] | None = None) -> int:
    """Check or materialise every registered nested repo."""
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--check", action="store_true",
                    help="report only; exit 1 when the workspace does not match the registry")
    ap.add_argument("--json", action="store_true", help="machine-readable report")
    args = ap.parse_args(argv)

    entries = _load_entries()
    if entries is None:
        return 2
    records = [inspect(entry) for entry in entries]
    needs_work = [r for r in records if r["state"] in NEEDS_WORK]
    if not args.check:
        _materialise_all(needs_work)
    if args.json:
        print(json.dumps({"records": records}, indent=2))
    else:
        _print_report(records, args.check)
    return _exit_code(records, needs_work, args.check)


if __name__ == "__main__":
    raise SystemExit(main())
