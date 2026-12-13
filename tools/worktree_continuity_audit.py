#!/usr/bin/env python3
"""Read-only inventory of registered Git worktrees; local evidence, not a lease."""

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


def git_read(path: Path, *args: str) -> subprocess.CompletedProcess[bytes]:
    executable = shutil.which("git")
    if not executable:
        raise OSError("git unavailable")
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    env.update(GIT_OPTIONAL_LOCKS="0", GIT_NO_LAZY_FETCH="1",
               GIT_NO_REPLACE_OBJECTS="1", GIT_TERMINAL_PROMPT="0")
    return subprocess.run(
        [executable, "-c", "core.fsmonitor=false", "-C", str(path), *args],
        env=env, capture_output=True, timeout=30, check=False,
    )


def read(path: Path, *args: str) -> bytes:
    result = git_read(path, *args)
    if result.returncode:
        raise OSError(f"git {args[0]} failed ({result.returncode})")
    return result.stdout


def parse_worktrees(raw: bytes) -> list[dict[str, str]]:
    """NUL-delimited porcelain preserves spaces, newlines and non-UTF8 paths."""
    rows: list[dict[str, str]] = []
    row: dict[str, str] = {}
    for field in raw.split(b"\0"):
        if not field:
            if row:
                rows.append(row)
                row = {}
            continue
        key, _, value = os.fsdecode(field).partition(" ")
        row[key] = value
    if row:
        rows.append(row)
    return rows


def temporary_path(path: Path) -> bool:
    # macOS per-user temp directories and /tmp aliases count too.
    roots = ("/tmp", "/private/tmp", "/var/tmp", "/private/var/tmp",
             "/var/folders", "/private/var/folders", tempfile.gettempdir())
    return any(path.resolve().is_relative_to(Path(root).resolve()) for root in roots)


def common_dir(path: Path) -> Path:
    return Path(os.fsdecode(read(path, "rev-parse", "--path-format=absolute",
                                "--git-common-dir").removesuffix(b"\n"))).resolve()


def baseline(path: Path, branch: str) -> tuple[str, str] | None:
    for ref in (f"refs/remotes/origin/{branch}", f"refs/heads/{branch}"):
        result = git_read(path, "rev-parse", "--verify", ref)
        if result.returncode == 0:
            return ref, os.fsdecode(result.stdout.strip())
    return None


def observe_tree(row: dict[str, str], owner: Path, base: tuple[str, str] | None,
                 base_branch: str) -> dict[str, Any]:
    path = Path(row["worktree"])
    branch = row.get("branch")
    result: dict[str, Any] = {
        "path": str(path), "head": row.get("HEAD"), "branch": branch,
        "temporary": temporary_path(path), "locked": "locked" in row,
        "prunable": "prunable" in row, "detached": "detached" in row,
        "status": "unknown", "dirty": None, "unique_commits": None,
        "comparison_ref": base[0] if base else None,
        "comparison_sha": base[1] if base else None, "flags": [],
    }
    try:
        if "bare" in row or "prunable" in row or common_dir(path) != owner:
            raise OSError("worktree unavailable or repository identity mismatch")
        # Explicitly include staged, unstaged and untracked files without reading
        # their contents or refreshing the index. No filenames enter the receipt.
        raw = read(path, "status", "--porcelain=v1", "-z",
                   "--untracked-files=all", "--ignore-submodules=none")
        # Work may change during the observation; detect head movement.
        head = os.fsdecode(read(path, "rev-parse", "HEAD").strip())
        if head != row.get("HEAD"):
            raise OSError("HEAD changed during observation")
        result.update(status="observed", dirty=bool(raw))
        if base:
            try:
                count = int(read(path, "rev-list", "--count", f"{base[1]}..{head}"))
                result["unique_commits"] = count
            except (OSError, ValueError, subprocess.TimeoutExpired):
                result["flags"].append("comparison_unknown")
        else:
            result["flags"].append("comparison_unknown")
    except (OSError, ValueError, subprocess.TimeoutExpired):
        result["flags"].append("observation_unknown")
    if branch and branch != f"refs/heads/{base_branch}" and result["unique_commits"] == 0:
        result["flags"].append("branch_without_unique_commits")
    if result["dirty"]:
        result["flags"].append("uncommitted_work")
        if result["temporary"]:
            result["flags"].append("temporary_uncommitted_work")
        if result["unique_commits"] == 0 and branch != f"refs/heads/{base_branch}":
            result["flags"].append("dirty_without_unique_commits")
    return result


def audit_repo(root: Path, name: str, relative: str, branch: str,
               remote_only: bool = False) -> dict[str, Any]:
    report: dict[str, Any] = {"repo": name, "registered_path": relative,
                              "status": "unknown", "worktrees": []}
    if remote_only:
        report["reason"] = "remote_only_local_state_unobservable"
        return report
    try:
        path = (root / relative).resolve()
        if not path.is_relative_to(root) or not (path / ".git").exists():
            raise OSError("registered checkout missing or outside root")
        owner = common_dir(path)
        base = baseline(path, branch)
        rows = parse_worktrees(read(path, "worktree", "list", "--porcelain", "-z"))
        if not rows:
            raise OSError("empty worktree inventory")
        report["worktrees"] = [observe_tree(row, owner, base, branch) for row in rows]
        report["status"] = ("observed" if all(
            tree["status"] == "observed" for tree in report["worktrees"])
            else "partial")
    except (OSError, ValueError, KeyError, subprocess.TimeoutExpired):
        report["reason"] = "local_checkout_or_inventory_unavailable"
    return report


def audit(root: Path, registry: dict[str, Any]) -> dict[str, Any]:
    root = root.resolve()
    repos = registry["repos"]
    if not isinstance(repos, list):
        raise ValueError("registry repos must be a list")
    reports = [audit_repo(root, "root", ".", "main")]
    for row in repos:
        reports.append(audit_repo(root, row["name"], row["path"],
                                  row.get("branch", "main"),
                                  row.get("remote_status") == "remote_only"))
    trees = [tree for repo in reports for tree in repo["worktrees"]]
    return {
        "schema_version": 1,
        "observed_at": datetime.now(timezone.utc).isoformat(),
        "mutation_posture": "read_only",
        "evidence_scope": "local_checkout_only_not_a_claim_or_global_clearance",
        "comparison_scope": "local_origin_tracking_ref_or_local_base_not_live_remote",
        "repositories": reports,
        "summary": {
            "repositories": len(reports),
            "unobserved_or_partial_repositories": sum(r["status"] != "observed" for r in reports),
            "dirty_worktrees": sum(t["dirty"] is True for t in trees),
            "unknown_worktrees": sum(t["dirty"] is None for t in trees),
            "fragile_worktrees": sum("temporary_uncommitted_work" in t["flags"] or
                                     "dirty_without_unique_commits" in t["flags"] for t in trees),
        },
    }


def main() -> int:
    from _workspace_common import load_yaml_like

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    try:
        report = audit(args.root, load_yaml_like(args.root / "catalog/repo_registry.yaml"))
    except (OSError, ValueError, KeyError, TypeError) as exc:
        parser.exit(2, f"Registry unavailable or invalid: {type(exc).__name__}\n")
    print(json.dumps(report, indent=2, ensure_ascii=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
