#!/usr/bin/env python3
"""Read-only sweep for fragile work in git worktrees."""

# Uncommitted work in a linked worktree (often under /private/tmp or /tmp) is
# invisible to every status check that looks at a repository's main tree, and
# temporary directories are subject to OS cleanup. This sweep walks
# ``git worktree list`` for the root repository and every locally present
# repository in catalog/repo_registry.yaml and reports:
#
# - dirty worktrees (uncommitted or untracked changes);
# - worktrees whose branch has no commits beyond the repository's base branch;
# - worktrees that live under a temporary directory;
# - prunable worktrees, whose directory git still records but is gone.
# Registered repos whose clone is absent are listed as unchecked, not as findings.
#
# It never changes anything. ``--strict`` exits 1 when anything is reported.
# ``--inventory`` instead prints every worktree, clean ones included, in the
# schema-1 local-observation contract that coordination_observation_receipt.py
# reads (originally from the closed #191). It is local evidence, not a lease.
# Queue item: worktree-uncommitted-sweep.

from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from _workspace_common import git

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "catalog" / "repo_registry.yaml"
# Prefixes that identify temporary locations. They are only compared against
# worktree paths; nothing is ever written to them.
VOLATILE_PREFIXES = (  # nosec B108 # nosemgrep
    "/private/tmp/",  # noqa: S108
    "/tmp/",  # noqa: S108
    "/private/var/folders/",
    "/var/folders/",
)
BASE_REFS = ("origin/main", "main", "origin/master", "master")


def _git(repo: Path, *args: str):
    """Run git in ``repo`` without raising; the caller reads returncode."""
    return git(list(args), cwd=repo, check=False)


def _entry_repo(root: Path, entry: dict[str, Any]) -> tuple[str, Path] | None:
    """Return (name, path) for a registry entry whose clone is present locally."""
    rel = str(entry.get("path") or "")
    # "." is the root's own self-registration, which registered_repos already
    # lists first; "~...~" paths are placeholders for repos not cloned here.
    if not rel or rel == "." or rel.startswith("~"):
        return None
    path = (root / rel).resolve()
    if not (path / ".git").exists():
        return None
    return str(entry.get("name") or rel), path


def _registry_entries(registry: Path) -> list[dict[str, Any]]:
    """Return the registry's repo entries, or none when it is absent."""
    if not registry.is_file():
        return []
    import yaml

    data = yaml.safe_load(registry.read_text(encoding="utf-8")) or {}
    return list(data.get("repos") or [])


def _missing_checkout(root: Path, entry: dict[str, Any]) -> dict[str, str] | None:
    """Describe a registry entry with a real path but no local clone, if so."""
    rel = str(entry.get("path") or "")
    if not rel or rel == "." or rel.startswith("~"):
        return None
    if ((root / rel).resolve() / ".git").exists():
        return None
    return {"repo": str(entry.get("name") or rel), "reason": "checkout not present locally"}


def unchecked_repos(root: Path = ROOT, registry: Path = REGISTRY) -> list[dict[str, str]]:
    """Return registry repos with a real path whose clone is not present locally."""
    # Reported as unchecked, not as findings: the sweep cannot see their
    # worktrees, so a clean report says nothing about them. Placeholder
    # ("~...~") paths are repos deliberately not cloned here and are left out.
    found = (_missing_checkout(root, entry) for entry in _registry_entries(registry))
    return [item for item in found if item]


def registered_repos(root: Path = ROOT, registry: Path = REGISTRY) -> list[tuple[str, Path]]:
    """Return (name, path) for the root and every registry repo present on disk."""
    repos: list[tuple[str, Path]] = [("root", root)]
    if not registry.is_file():
        return repos
    import yaml

    data = yaml.safe_load(registry.read_text(encoding="utf-8")) or {}
    found = (_entry_repo(root, entry) for entry in data.get("repos") or [])
    repos.extend(repo for repo in found if repo)
    return repos


def parse_worktree_list(porcelain: str) -> list[dict[str, Any]]:
    """Parse ``git worktree list --porcelain`` output into one dict per worktree."""
    worktrees: list[dict[str, Any]] = []
    current: dict[str, Any] = {}
    fields = {"worktree": "path", "HEAD": "head"}
    for line in porcelain.splitlines():
        if not line.strip():
            if current:
                worktrees.append(current)
            current = {}
            continue
        key, _, value = line.partition(" ")
        if key in fields:
            current[fields[key]] = value
        elif key == "branch":
            current["branch"] = value.removeprefix("refs/heads/")
        else:
            current[key] = True
    if current:
        worktrees.append(current)
    return worktrees


def _base_ref(repo: Path) -> str | None:
    """Return the first base branch ref that exists in ``repo``."""
    for ref in BASE_REFS:
        if _git(repo, "rev-parse", "--verify", "--quiet", ref).returncode == 0:
            return ref
    return None


def _dirty_issue(path: Path) -> str | None:
    """Describe uncommitted or untracked changes in the worktree, if any."""
    status = _git(path, "status", "--porcelain")
    if status.returncode != 0:
        return "status failed"
    changed = [ln for ln in status.stdout.splitlines() if ln.strip()]
    return f"dirty: {len(changed)} changed or untracked path(s)" if changed else None


def _zero_commit_issue(path: Path, branch: str | None, base: str | None) -> str | None:
    """Describe a branch that has no commits beyond the base branch, if so."""
    if not branch or not base:
        return None
    ahead = _git(path, "rev-list", "--count", f"{base}..HEAD")
    if ahead.returncode == 0 and ahead.stdout.strip() == "0":
        return f"branch {branch} has no commits beyond {base}"
    return None


def _volatile_issue(path: Path) -> str | None:
    """Describe a worktree that lives under a temporary directory, if so."""
    candidates = (str(path), str(path.resolve()))
    if any(c.startswith(VOLATILE_PREFIXES) for c in candidates):
        return "lives under a temporary directory"
    return None


def _worktree_finding(name: str, wt: dict[str, Any], base: str | None) -> dict[str, Any] | None:
    """Return a finding for one linked worktree, or None when nothing is fragile."""
    if wt.get("bare"):
        return None
    path = Path(wt["path"])
    branch = wt.get("branch")
    if wt.get("prunable"):
        # git still records this worktree, but its directory is gone. Anything
        # uncommitted there is already lost; the branch may still hold commits.
        issue = "worktree directory missing (prunable); uncommitted work there is gone"
        return {"repo": name, "path": str(path), "branch": branch or "(detached)", "issues": [issue]}
    checks = (_dirty_issue(path), _zero_commit_issue(path, branch, base), _volatile_issue(path))
    issues = [issue for issue in checks if issue]
    if not issues:
        return None
    return {"repo": name, "path": str(path), "branch": branch or "(detached)", "issues": issues}


def sweep_repo(name: str, repo: Path) -> list[dict[str, Any]]:
    """Report the linked worktrees of ``repo`` that hold fragile work."""
    listed = _git(repo, "worktree", "list", "--porcelain")
    if listed.returncode != 0:
        return [{"repo": name, "path": str(repo), "branch": "", "issues": ["worktree list failed"]}]
    base = _base_ref(repo)
    # The first entry is the main worktree; only linked worktrees are swept.
    linked = parse_worktree_list(listed.stdout)[1:]
    findings = (_worktree_finding(name, wt, base) for wt in linked)
    return [finding for finding in findings if finding]


def _ahead_count(path: Path, base: str | None) -> int | None:
    """Commits on HEAD beyond ``base``, or None when there is nothing to compare."""
    if not base:
        return None
    ahead = _git(path, "rev-list", "--count", f"{base}..HEAD")
    if ahead.returncode != 0 or not ahead.stdout.strip().isdigit():
        return None
    return int(ahead.stdout.strip())


def _unobserved(row: dict[str, Any]) -> bool:
    """True when git lists the worktree but its state cannot be read here."""
    return bool(row["bare"] or row["prunable"] or not Path(row["path"]).is_dir())


def inventory_tree(wt: dict[str, Any], base: str | None) -> dict[str, Any]:
    """Observe one worktree without reading file names or contents."""
    path = Path(wt["path"])
    row: dict[str, Any] = {
        "path": str(path), "head": wt.get("head"), "branch": wt.get("branch"),
        "temporary": _volatile_issue(path) is not None, "prunable": bool(wt.get("prunable")),
        "bare": bool(wt.get("bare")), "status": "unknown", "dirty": None, "unique_commits": None,
    }
    if _unobserved(row):
        return row
    status = _git(path, "status", "--porcelain", "--untracked-files=all")
    if status.returncode != 0:
        return row
    row.update(status="observed", dirty=bool(status.stdout.strip()),
               unique_commits=_ahead_count(path, base))
    return row


def inventory_repo(name: str, repo: Path) -> dict[str, Any]:
    """Observe every worktree of ``repo``, the main one included."""
    listed = _git(repo, "worktree", "list", "--porcelain")
    if listed.returncode != 0:
        return {"repo": name, "status": "unknown", "reason": "worktree list failed", "worktrees": []}
    base = _base_ref(repo)
    trees = [inventory_tree(wt, base) for wt in parse_worktree_list(listed.stdout)]
    observed = trees and all(tree["status"] == "observed" for tree in trees)
    return {"repo": name, "status": "observed" if observed else ("partial" if trees else "unknown"),
            "comparison_ref": base, "worktrees": trees}


def inventory(repos: list[tuple[str, Path]], unchecked: list[dict[str, str]]) -> dict[str, Any]:
    """Return the schema-1 local-observation contract for every worktree."""
    reports = [inventory_repo(name, path) for name, path in repos]
    reports.extend({"repo": u["repo"], "status": "unknown", "reason": u["reason"], "worktrees": []}
                   for u in unchecked)
    return {
        "schema_version": 1,
        "observed_at": datetime.now(timezone.utc).isoformat(),
        "mutation_posture": "read_only",
        "evidence_scope": "local_checkout_only_not_a_claim_or_global_clearance",
        "comparison_scope": "local_origin_tracking_ref_or_local_base_not_live_remote",
        "repositories": reports,
    }


def _print_report(findings: list[dict[str, Any]], repo_count: int,
                  unchecked: list[dict[str, str]] | None = None) -> None:
    """Print findings, then any registered repos the sweep could not see."""
    if not findings:
        print(f"Worktree sweep: clean ({repo_count} repositories checked)")
    else:
        print(f"Worktree sweep: {len(findings)} worktree(s) need attention")
        for f in findings:
            print(f"- [{f['repo']}] {f['path']} ({f['branch']}): " + "; ".join(f["issues"]))
    if unchecked:
        names = ", ".join(u["repo"] for u in unchecked)
        print(f"Not checked ({len(unchecked)} registered, checkout not present locally): {names}")


def main(argv: list[str] | None = None) -> int:
    """Sweep every registered repository and print what needs attention."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="print findings as JSON")
    parser.add_argument("--strict", action="store_true", help="exit 1 when anything is reported")
    parser.add_argument("--inventory", action="store_true",
                        help="print every worktree in the schema-1 observation contract")
    args = parser.parse_args(argv)

    repos = registered_repos()
    unchecked = unchecked_repos()
    if args.inventory:
        print(json.dumps(inventory(repos, unchecked), indent=2))
        return 0
    findings: list[dict[str, Any]] = []
    for name, path in repos:
        findings.extend(sweep_repo(name, path))

    if args.json:
        print(json.dumps({"repos_checked": len(repos), "repos_unchecked": unchecked,
                          "findings": findings}, indent=2))
    else:
        _print_report(findings, len(repos), unchecked)
    return 1 if (args.strict and findings) else 0


if __name__ == "__main__":
    sys.exit(main())
