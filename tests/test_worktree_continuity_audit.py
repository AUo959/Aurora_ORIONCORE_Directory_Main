"""Disposable repositories; no canonical checkout required."""
import os
import subprocess
import tempfile
import unittest
from unittest.mock import patch
from pathlib import Path

from tools.worktree_continuity_audit import audit, parse_worktrees


def git(path, *args):
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    subprocess.run(["git", "-C", str(path), *args], env=env,
                   check=True, capture_output=True)


def init(path):
    path.mkdir()
    git(path, "init", "-b", "main")
    git(path, "config", "user.name", "Fixture")
    git(path, "config", "user.email", "fixture@example.invalid")
    (path / "tracked").write_text("baseline")
    git(path, "add", "tracked")
    git(path, "commit", "-m", "baseline")


class WorktreeAuditTests(unittest.TestCase):
    def test_nul_porcelain(self):
        rows = parse_worktrees(b"worktree /tmp/a b\nnext\0HEAD abc\0branch refs/heads/feature\0\0"
                               b"worktree /tmp/gone\0prunable missing\0\0")
        self.assertEqual(rows[0]["worktree"], "/tmp/a b\nnext")
        self.assertIn("prunable", rows[1])

    def test_real_worktrees_and_registry(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp) / "root"
            init(root)
            nested = root / "nested"
            init(nested)
            linked = Path(temp) / "linked space"
            git(nested, "worktree", "add", "-b", "feature", str(linked))
            (linked / "tracked").write_text("changed")
            (linked / "untracked").write_text("not exported")
            registry = {"repos": [
                {"name": "nested", "path": "nested", "branch": "main"},
                {"name": "missing", "path": "missing"},
                {"name": "remote", "path": "~remote~", "remote_status": "remote_only"},
            ]}
            index = nested / ".git" / "index"
            before = index.read_bytes(), index.stat().st_mtime_ns
            report = audit(root, registry)
            after = index.read_bytes(), index.stat().st_mtime_ns
            self.assertEqual(before, after)
            rows = {r["repo"]: r for r in report["repositories"]}
            self.assertEqual(rows["nested"]["status"], "observed")
            tree = next(t for t in rows["nested"]["worktrees"] if t["branch"] == "refs/heads/feature")
            self.assertTrue(tree["dirty"])
            self.assertEqual(tree["unique_commits"], 0)
            self.assertIn("dirty_without_unique_commits", tree["flags"])
            self.assertIn("branch_without_unique_commits", tree["flags"])
            self.assertEqual(len(tree["comparison_sha"]), 40)
            self.assertIn("temporary_uncommitted_work", tree["flags"])
            self.assertNotIn("untracked", str(tree))
            self.assertEqual(rows["missing"]["status"], "unknown")
            self.assertEqual(rows["remote"]["status"], "unknown")
            git(linked, "add", "tracked")
            git(linked, "commit", "-m", "unique")
            tree = next(t for t in audit(root, registry)["repositories"][1]["worktrees"]
                        if t["branch"] == "refs/heads/feature")
            self.assertEqual(tree["unique_commits"], 1)
            self.assertNotIn("dirty_without_unique_commits", tree["flags"])
            self.assertTrue(tree["dirty"])

    def test_staged_only_and_foreign_git_environment(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp) / "root"
            init(root)
            linked = Path(temp) / "linked"
            git(root, "worktree", "add", "-b", "feature", str(linked))
            clean = next(t for t in audit(root, {"repos": []})["repositories"][0]["worktrees"]
                         if t["branch"] == "refs/heads/feature")
            self.assertFalse(clean["dirty"])
            self.assertIn("branch_without_unique_commits", clean["flags"])
            (linked / "tracked").write_text("staged change")
            git(linked, "add", "tracked")
            with patch.dict(os.environ, {"GIT_DIR": "/nonexistent", "GIT_COMMON_DIR": "/bad",
                                         "GIT_INDEX_FILE": "/bad-index", "GIT_WORK_TREE": "/bad"}):
                tree = next(t for t in audit(root, {"repos": []})["repositories"][0]["worktrees"]
                            if t["branch"] == "refs/heads/feature")
            self.assertTrue(tree["dirty"])
            self.assertIn("dirty_without_unique_commits", tree["flags"])

    def test_registered_path_escape_is_unknown(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp) / "root"
            other = Path(temp) / "other"
            init(root)
            init(other)
            (root / "outside").symlink_to(other, target_is_directory=True)
            result = audit(root, {"repos": [{"name": "outside", "path": "outside"}]})
            self.assertEqual(result["repositories"][1]["status"], "unknown")

    def test_missing_base_and_prunable(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp) / "root"
            init(root)
            git(root, "branch", "-m", "other")
            linked = Path(temp) / "gone"
            git(root, "worktree", "add", "--detach", str(linked))
            import shutil
            shutil.rmtree(linked)
            report = audit(root, {"repos": []})
            repo = report["repositories"][0]
            self.assertEqual(repo["status"], "partial")
            main = next(t for t in repo["worktrees"] if t["path"] == str(root))
            self.assertFalse(main["dirty"])
            self.assertIn("comparison_unknown", main["flags"])
            missing = next(t for t in repo["worktrees"] if t["path"] == str(linked))
            self.assertIsNone(missing["dirty"])


if __name__ == "__main__":
    unittest.main()
