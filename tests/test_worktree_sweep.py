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
    """Run git in ``repo`` with a throwaway identity."""
    git(["-c", "user.name=t", "-c", "user.email=t@example.invalid", *args], cwd=repo)


def _repo(base: Path, name: str) -> Path:
    """Create a one-commit repository named ``name`` under ``base``."""
    repo = base / name
    repo.mkdir()
    _git(repo, "init", "-q", "-b", "main")
    (repo / "a.txt").write_text("a\n")
    _git(repo, "add", "a.txt")
    _git(repo, "commit", "-q", "-m", "init")
    return repo


class WorktreeSweepTests(unittest.TestCase):
    """Behaviour of the worktree sweep against real throwaway repositories."""

    def setUp(self):
        """Create a temporary directory for each test."""
        self._tmp = tempfile.TemporaryDirectory()
        self.base = Path(self._tmp.name)

    def tearDown(self):
        """Remove the temporary directory."""
        self._tmp.cleanup()

    def _with_worktree(self):
        """Create a repository with one linked worktree on a new branch."""
        repo = _repo(self.base, "repo")
        wt = self.base / "wt"
        _git(repo, "worktree", "add", "-q", "-b", "feature", str(wt))
        return repo, wt

    def test_parse_worktree_list_reads_paths_and_branches(self):
        """Porcelain output becomes one dict per worktree."""
        text = "worktree /r\nHEAD abc\nbranch refs/heads/main\n\nworktree /w\nHEAD def\ndetached\n"
        parsed = worktree_sweep.parse_worktree_list(text)
        self.assertEqual(parsed[0], {"path": "/r", "head": "abc", "branch": "main"})
        self.assertEqual(parsed[1]["path"], "/w")
        self.assertTrue(parsed[1]["detached"])

    def test_reports_zero_commit_branch_and_dirty_worktree(self):
        """A dirty worktree on a branch with no new commits is reported."""
        repo, wt = self._with_worktree()
        findings = worktree_sweep.sweep_repo("repo", repo)
        self.assertEqual(len(findings), 1)
        self.assertIn("branch feature has no commits beyond main", findings[0]["issues"])

        (wt / "new.txt").write_text("unsaved\n")
        issues = worktree_sweep.sweep_repo("repo", repo)[0]["issues"]
        self.assertIn("dirty: 1 changed or untracked path(s)", issues)

    def test_committed_clean_worktree_is_not_reported(self):
        """A clean worktree with its own commit is not reported."""
        repo, wt = self._with_worktree()
        (wt / "b.txt").write_text("b\n")
        _git(wt, "add", "b.txt")
        _git(wt, "commit", "-q", "-m", "work")
        # The test directory may itself be temporary; only that flag may remain.
        for finding in worktree_sweep.sweep_repo("repo", repo):
            self.assertEqual(finding["issues"], [TEMP_FLAG])

    def test_main_tree_alone_reports_nothing(self):
        """A repository with no linked worktrees reports nothing."""
        repo = _repo(self.base, "solo")
        self.assertEqual(worktree_sweep.sweep_repo("solo", repo), [])

    def test_prunable_worktree_is_reported(self):
        """A worktree whose directory was deleted is reported, not skipped."""
        repo, wt = self._with_worktree()
        _git(repo, "commit", "-q", "--allow-empty", "-m", "keep")
        import shutil

        shutil.rmtree(wt)
        findings = worktree_sweep.sweep_repo("repo", repo)
        self.assertEqual(len(findings), 1)
        self.assertIn("prunable", findings[0]["issues"][0])

    def test_missing_registered_checkout_is_unchecked(self):
        """A registry path with no clone is listed as unchecked; placeholders are not."""
        root = _repo(self.base, "root")
        registry = self.base / "registry.yaml"
        registry.write_text(
            "repos:\n"
            "- name: root\n  path: .\n"
            "- name: gone\n  path: nested/gone\n"
            "- name: elsewhere\n  path: ~not-cloned-here~\n",
            encoding="utf-8",
        )
        self.assertEqual(
            worktree_sweep.unchecked_repos(root, registry),
            [{"repo": "gone", "reason": "checkout not present locally"}],
        )
        self.assertEqual(worktree_sweep.registered_repos(root, registry), [("root", root)])
    def test_inventory_lists_clean_and_dirty_worktrees(self):
        """The inventory observes every worktree, the main one and clean ones included."""
        repo, wt = self._with_worktree()
        (wt / "b.txt").write_text("b\n")
        report = worktree_sweep.inventory_repo("repo", repo)
        self.assertEqual(report["status"], "observed")
        dirty = {Path(t["path"]).resolve(): t["dirty"] for t in report["worktrees"]}
        self.assertEqual(dirty, {repo.resolve(): False, wt.resolve(): True})
        self.assertTrue(all(t["status"] == "observed" for t in report["worktrees"]))

    def test_inventory_marks_prunable_worktree_unknown(self):
        """A worktree whose directory is gone is unknown, so the repo is partial."""
        import shutil

        repo, wt = self._with_worktree()
        shutil.rmtree(wt)
        report = worktree_sweep.inventory_repo("repo", repo)
        self.assertEqual(report["status"], "partial")
        gone = [t for t in report["worktrees"] if t["prunable"]]
        self.assertEqual(len(gone), 1)
        self.assertIsNone(gone[0]["dirty"])

    def test_inventory_contract_header_and_unchecked_repos(self):
        """Unchecked registry repos appear as unknown with no worktrees."""
        repo = _repo(self.base, "solo")
        report = worktree_sweep.inventory(
            [("root", repo)], [{"repo": "gone", "reason": "checkout not present locally"}])
        self.assertEqual(report["schema_version"], 1)
        self.assertEqual(report["evidence_scope"],
                         "local_checkout_only_not_a_claim_or_global_clearance")
        self.assertEqual([r["status"] for r in report["repositories"]], ["observed", "unknown"])
        self.assertEqual(report["repositories"][1]["worktrees"], [])

if __name__ == "__main__":
    unittest.main()
