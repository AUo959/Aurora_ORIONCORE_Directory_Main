"""Tests for the commit that session state records as its place on main."""
from __future__ import annotations

import json
import subprocess  # nosec B404 - fixed git calls in a temp repo
import sys
from pathlib import Path
from unittest import TestCase

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import _workspace_common as common  # noqa: E402
import ci_workspace_verify  # noqa: E402
import session_state_io  # noqa: E402
import session_stop_hook as hook  # noqa: E402
import workspace_verify  # noqa: E402

CHECK = TestCase()
PR_ENV = {"GITHUB_EVENT_NAME": "pull_request", "GITHUB_BASE_REF": "main"}


def git(root: Path, *args: str) -> str:
    """Run git in a fixture repository."""
    return subprocess.run(  # noqa: S603 # nosec B603, B607 - fixed git calls in a temp repo
        ["git", "-c", "user.name=Test", "-c", "user.email=test@example.invalid", *args],  # noqa: S607
        cwd=root, capture_output=True, text=True, check=True,
    ).stdout.strip()


def commit(root: Path, message: str) -> str:
    """Add an empty commit and return its sha."""
    git(root, "commit", "--allow-empty", "-m", message)
    return git(root, "rev-parse", "HEAD")


def record(root: Path, sha: str) -> None:
    """Write a session state that names sha as main."""
    path = root / "catalog" / "session_state.json"
    path.parent.mkdir(exist_ok=True)
    path.write_text(json.dumps({"known_state": {"main_sha": sha}}), encoding="utf-8")


@pytest.fixture
def repo(tmp_path):
    """Build a repo with main published and a feature branch checked out."""
    root = tmp_path / "repo"
    root.mkdir()
    git(root, "init", "-b", "main")
    base = commit(root, "base")
    git(root, "update-ref", common.MAINLINE_REF, base)
    git(root, "checkout", "-b", "feature")
    return root, base


def test_unknown_anchor_blocks(repo):
    """Block when the recorded commit does not exist, which used to pass."""
    root, _ = repo
    record(root, "f" * 40)
    findings = workspace_verify.verify_session_state(root)
    CHECK.assertEqual([f.blocking for f in findings], [True])


def test_diverged_anchor_blocks(repo):
    """Block when the recorded commit exists but was squashed away."""
    root, base = repo
    lost = commit(root, "squashed away")
    git(root, "checkout", "-b", "next", base)
    record(root, lost)
    CHECK.assertTrue(workspace_verify.verify_session_state(root)[0].blocking)


def test_shallow_clone_only_warns(repo, tmp_path):
    """Warn in a shallow clone, where a good commit can be absent."""
    root, base = repo
    commit(root, "newer")
    clone = tmp_path / "clone"
    git(tmp_path, "clone", "--depth", "1", root.as_uri(), str(clone))
    record(clone, base)
    CHECK.assertEqual([f.blocking for f in workspace_verify.verify_session_state(clone)], [False])


def test_feature_commits_do_not_count_as_lag(repo):
    """Measure lag on main, so a long branch is not stale by itself."""
    root, base = repo
    for index in range(12):
        commit(root, f"feature {index}")
    record(root, base)
    CHECK.assertEqual(workspace_verify.verify_session_state(root), [])


def test_stale_main_blocks(repo):
    """Block once main has moved ten commits past the record."""
    root, base = repo
    for index in range(10):
        commit(root, f"landed {index}")
    git(root, "update-ref", common.MAINLINE_REF, "HEAD")
    record(root, base)
    CHECK.assertTrue(workspace_verify.verify_session_state(root)[0].blocking)


def test_pr_recording_its_own_commit_blocks(repo):
    """Block a PR whose anchor a squash merge would strand."""
    root, _ = repo
    record(root, commit(root, "feature work"))
    findings = ci_workspace_verify.adjust_pr_session_state_freshness(root, [], PR_ENV)
    CHECK.assertEqual([f.blocking for f in findings], [True])


def _run_hook(root: Path, monkeypatch) -> str:
    """Refresh state in root with the stop hook and return the recorded sha."""
    state_path = root / "catalog" / "session_state.json"
    monkeypatch.setattr(hook, "REPO_ROOT", root)
    monkeypatch.setattr(hook, "STATE_PATH", state_path)
    monkeypatch.setattr(hook, "surface_queue_health", lambda **_: None)
    monkeypatch.setattr(hook, "_stale_registry_pins", lambda: [])
    monkeypatch.setattr(session_state_io, "blocking_claims", lambda *_: [])
    monkeypatch.setattr(session_state_io, "save", lambda state: state_path.write_text(json.dumps(state)) and [])
    monkeypatch.setattr(sys, "argv", ["session_stop_hook.py", "--refresh-only"])
    CHECK.assertEqual(hook.main(), 0)
    return json.loads(state_path.read_text(encoding="utf-8"))["known_state"]["main_sha"]


def test_hook_repairs_unknown_anchor_from_a_feature_branch(repo, monkeypatch):
    """Record main's commit, not the branch's, and leave the check passing."""
    root, base = repo
    commit(root, "feature work")
    record(root, "f" * 40)
    CHECK.assertTrue(base.startswith(_run_hook(root, monkeypatch)))
    CHECK.assertEqual(workspace_verify.verify_session_state(root), [])
