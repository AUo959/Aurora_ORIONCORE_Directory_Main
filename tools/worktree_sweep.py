#!/usr/bin/env python3
"""Read-only sweep for fragile work in git worktrees.

Uncommitted work in a linked worktree (often under /private/tmp or /tmp) is
invisible to every status check that looks at a repository's main tree, and
temporary directories are subject to OS cleanup. This sweep walks
``git worktree list`` for the root repository and every locally present
repository in catalog/repo_registry.yaml and reports:

- dirty worktrees (uncommitted or untracked changes);
- worktrees whose branch has no commits beyond the repository's base branch;
- worktrees that live under a temporary directory.

It never changes anything. ``--strict`` exits 1 when anything is reported.
Queue item: worktree-uncommitted-sweep.
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "catalog" / "repo_registry.yaml"
# Prefixes that identify temporary locations; matched, never written to.
VOLATILE_PREFIXES = ("/private/tmp/", "/tmp/", "/private/var/folders/", "/var/folders/")  # noqa: S108
GIT_ENV_OVERRIDES = ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_PREFIX")


def _git(repo: Path, *args: str) -> subprocess.CompletedProcess[str]:
    env = {k: v for k, v in os.environ.items() if k not in GIT_ENV_OVERRIDES}
    return subprocess.run(  # noqa: S603 - git with sweep-controlled args
        ["git", "-C", str(repo), *args],  # noqa: S607
        capture_output=True,
        text=True,
        env=env,
        check=False,
    )


def registered_repos(root: Path = ROOT, registry: Path = REGISTRY) -> list[tuple[str, Path]]:
    """Return (name, path) for the root and every registry repo present on disk."""
    repos: list[tuple[str, Path]] = [("root", root)]
    if registry.is_file():
        import yaml

        data = yaml.safe_load(registry.read_text(encoding="utf-8")) or {}
        for entry in data.get("repos", []) or []:
            rel = str(entry.get("path") or "")
            if not rel or rel.startswith("~"):
                continue
            path = (root / rel).resolve()
            if (path / ".git").exists():
                repos.append((str(entry.get("name") or rel), path))
    return repos


def parse_worktree_list(porcelain: str) -> list[dict[str, Any]]:
    """Parse ``git worktree list --porcelain`` output."""
    worktrees: list[dict[str, Any]] = []
    current: dict[str, Any] = {}
    for line in porcelain.splitlines():
        if not line.strip():
            if current:
                worktrees.append(current)
                current = {}
            continue
        key, _, value = line.partition(" ")
        if key == "worktree":
            current["path"] = value
        elif key == "branch":
            current["branch"] = value.removeprefix("refs/heads/")
        elif key == "HEAD":
            current["head"] = value
        elif key in ("detached", "bare", "locked", "prunable"):
            current[key] = True
    if current:
        worktrees.append(current)
    return worktrees


def _base_ref(repo: Path) -> str | None:
    for ref in ("origin/main", "main", "origin/master", "master"):
        if _git(repo, "rev-parse", "--verify", "--quiet", ref).returncode == 0:
            return ref
    return None


def sweep_repo(name: str, repo: Path) -> list[dict[str, Any]]:
    listed = _git(repo, "worktree", "list", "--porcelain")
    if listed.returncode != 0:
        return [{"repo": name, "path": str(repo), "issues": ["worktree list failed"]}]
    worktrees = parse_worktree_list(listed.stdout)
    base = _base_ref(repo)
    findings = []
    # The first entry is the main worktree; only linked worktrees are swept.
    for wt in worktrees[1:]:
        if wt.get("bare") or wt.get("prunable"):
            continue
        path = Path(wt["path"])
        issues = []
        status = _git(path, "status", "--porcelain")
        changed = [ln for ln in status.stdout.splitlines() if ln.strip()]
        if status.returncode != 0:
            issues.append("status failed")
        elif changed:
            issues.append(f"dirty: {len(changed)} changed or untracked path(s)")
        branch = wt.get("branch")
        if branch and base:
            ahead = _git(path, "rev-list", "--count", f"{base}..HEAD")
            if ahead.returncode == 0 and ahead.stdout.strip() == "0":
                issues.append(f"branch {branch} has no commits beyond {base}")
        if str(path).startswith(VOLATILE_PREFIXES) or str(path.resolve()).startswith(VOLATILE_PREFIXES):
            issues.append("lives under a temporary directory")
        if issues:
            findings.append(
                {"repo": name, "path": str(path), "branch": branch or "(detached)", "issues": issues}
            )
    return findings


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--json", action="store_true", help="print findings as JSON")
    parser.add_argument("--strict", action="store_true", help="exit 1 when anything is reported")
    args = parser.parse_args(argv)

    repos = registered_repos()
    findings: list[dict[str, Any]] = []
    for name, path in repos:
        findings.extend(sweep_repo(name, path))

    if args.json:
        print(json.dumps({"repos_checked": len(repos), "findings": findings}, indent=2))
    elif not findings:
        print(f"Worktree sweep: clean ({len(repos)} repositories checked)")
    else:
        print(f"Worktree sweep: {len(findings)} worktree(s) need attention")
        for f in findings:
            print(f"- [{f['repo']}] {f['path']} ({f['branch']}): " + "; ".join(f["issues"]))
    return 1 if (args.strict and findings) else 0


if __name__ == "__main__":
    sys.exit(main())
