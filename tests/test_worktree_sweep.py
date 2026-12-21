"""Tests for the read-only worktree sweep (queue item worktree-uncommitted-sweep)."""

import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))

import worktree_sweep  # noqa: E402


def _git(repo, *args):
    subprocess.run(  # noqa: S603 - git on a temporary test repo
        ["git", "-C", str(repo), "-c", "user.name=t", "-c", "user.email=t@example.invalid", *args],  # noqa: S607
        check=True,
        capture_output=True,
    )


def _repo_with_worktree(tmp_path):
    repo = tmp_path / "repo"
    repo.mkdir()
    _git(repo, "init", "-q", "-b", "main")
    (repo / "a.txt").write_text("a\n")
    _git(repo, "add", "a.txt")
    _git(repo, "commit", "-q", "-m", "init")
    wt = tmp_path / "wt"
    _git(repo, "worktree", "add", "-q", "-b", "feature", str(wt))
    return repo, wt


def test_parse_worktree_list_reads_paths_and_branches():
    text = "worktree /r\nHEAD abc\nbranch refs/heads/main\n\nworktree /w\nHEAD def\ndetached\n"
    parsed = worktree_sweep.parse_worktree_list(text)
    assert parsed[0] == {"path": "/r", "head": "abc", "branch": "main"}
    assert parsed[1]["path"] == "/w" and parsed[1]["detached"] is True


def test_reports_zero_commit_branch_and_dirty_worktree(tmp_path):
    repo, wt = _repo_with_worktree(tmp_path)
    findings = worktree_sweep.sweep_repo("repo", repo)
    assert len(findings) == 1
    assert any("no commits beyond main" in issue for issue in findings[0]["issues"])

    (wt / "new.txt").write_text("unsaved\n")
    issues = worktree_sweep.sweep_repo("repo", repo)[0]["issues"]
    assert any(issue.startswith("dirty: 1") for issue in issues)


def test_committed_clean_worktree_is_not_reported(tmp_path):
    repo, wt = _repo_with_worktree(tmp_path)
    (wt / "b.txt").write_text("b\n")
    _git(wt, "add", "b.txt")
    _git(wt, "commit", "-q", "-m", "work")
    findings = worktree_sweep.sweep_repo("repo", repo)
    # tmp_path may itself sit under a temporary directory; only that flag may remain.
    for f in findings:
        assert f["issues"] == ["lives under a temporary directory"]


def test_main_tree_alone_reports_nothing(tmp_path):
    repo = tmp_path / "solo"
    repo.mkdir()
    _git(repo, "init", "-q", "-b", "main")
    (repo / "a.txt").write_text("a\n")
    _git(repo, "add", "a.txt")
    _git(repo, "commit", "-q", "-m", "init")
    assert worktree_sweep.sweep_repo("solo", repo) == []
