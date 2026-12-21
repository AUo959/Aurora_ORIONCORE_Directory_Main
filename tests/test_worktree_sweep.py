"""Tests for the read-only worktree sweep (queue item worktree-uncommitted-sweep)."""

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))

import worktree_sweep  # noqa: E402
from _workspace_common import git  # noqa: E402

TEMP_FLAG = "lives under a temporary directory"


def _git(repo, *args):
    git(["-c", "user.name=t", "-c", "user.email=t@example.invalid", *args], cwd=repo)


def _repo(base: Path, name: str) -> Path:
    repo = base / name
    repo.mkdir()
    _git(repo, "init", "-q", "-b", "main")
    (repo / "a.txt").write_text("a\n")
    _git(repo, "add", "a.txt")
    _git(repo, "commit", "-q", "-m", "init")
    return repo


class WorktreeSweepTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.base = Path(self._tmp.name)

    def tearDown(self):
        self._tmp.cleanup()

    def _with_worktree(self):
        repo = _repo(self.base, "repo")
        wt = self.base / "wt"
        _git(repo, "worktree", "add", "-q", "-b", "feature", str(wt))
        return repo, wt

    def test_parse_worktree_list_reads_paths_and_branches(self):
        text = "worktree /r\nHEAD abc\nbranch refs/heads/main\n\nworktree /w\nHEAD def\ndetached\n"
        parsed = worktree_sweep.parse_worktree_list(text)
        self.assertEqual(parsed[0], {"path": "/r", "head": "abc", "branch": "main"})
        self.assertEqual(parsed[1]["path"], "/w")
        self.assertTrue(parsed[1]["detached"])

    def test_reports_zero_commit_branch_and_dirty_worktree(self):
        repo, wt = self._with_worktree()
        findings = worktree_sweep.sweep_repo("repo", repo)
        self.assertEqual(len(findings), 1)
        self.assertIn("branch feature has no commits beyond main", findings[0]["issues"])

        (wt / "new.txt").write_text("unsaved\n")
        issues = worktree_sweep.sweep_repo("repo", repo)[0]["issues"]
        self.assertIn("dirty: 1 changed or untracked path(s)", issues)

    def test_committed_clean_worktree_is_not_reported(self):
        repo, wt = self._with_worktree()
        (wt / "b.txt").write_text("b\n")
        _git(wt, "add", "b.txt")
        _git(wt, "commit", "-q", "-m", "work")
        # The test directory may itself be temporary; only that flag may remain.
        for finding in worktree_sweep.sweep_repo("repo", repo):
            self.assertEqual(finding["issues"], [TEMP_FLAG])

    def test_main_tree_alone_reports_nothing(self):
        repo = _repo(self.base, "solo")
        self.assertEqual(worktree_sweep.sweep_repo("solo", repo), [])


if __name__ == "__main__":
    unittest.main()
