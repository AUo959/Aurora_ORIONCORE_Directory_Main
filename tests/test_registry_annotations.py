"""Registry annotations survive a rescan, and bootstrap clones only real pins."""

import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))

import registry_bootstrap  # noqa: E402
import workspace_scan  # noqa: E402

REGISTRY = """generated_at: '2026-12-21T00:00:00Z'
root: .
repos:
- name: nested
  path: nested
  branch: main
  head_sha: abc
  remote_status: configured
  remote_url: https://github.com/AUo959/nested
  constellation:
    node_designation: QGIA-CORPUS
- name: self
  path: .
  branch: main
  head_sha: ~self~
  remote_status: configured
- name: spoke
  path: ~remote~
  remote_status: remote_only
"""


class PreservedRegistryStateTests(unittest.TestCase):
    """What workspace_scan keeps from the registry it is about to regenerate."""

    def setUp(self):
        """Write a small registry into a temporary root."""
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        (self.root / "catalog").mkdir()
        (self.root / "catalog" / "repo_registry.yaml").write_text(REGISTRY, encoding="utf-8")

    def tearDown(self):
        """Remove the temporary root."""
        self._tmp.cleanup()

    def test_owner_keys_on_regenerated_entries_survive(self):
        """Hand-added keys on a discovered repo are carried onto its new entry."""
        _, annotations = workspace_scan.preserved_registry_state(self.root, ["nested"])
        self.assertEqual(annotations["nested"]["constellation"], {"node_designation": "QGIA-CORPUS"})
        self.assertEqual(annotations["nested"]["remote_url"], "https://github.com/AUo959/nested")
        self.assertNotIn("head_sha", annotations["nested"])

    def test_self_and_remote_entries_survive_whole(self):
        """The root's self-entry and remote-only spokes are kept as they are."""
        entries, _ = workspace_scan.preserved_registry_state(self.root, ["nested"])
        self.assertEqual([e["name"] for e in entries], ["self", "spoke"])

    def test_missing_registry_preserves_nothing(self):
        """With no registry file there is nothing to carry over."""
        (self.root / "catalog" / "repo_registry.yaml").unlink()
        self.assertEqual(workspace_scan.preserved_registry_state(self.root, []), ([], {}))


class BootstrapActionableTests(unittest.TestCase):
    """Which registry entries registry_bootstrap will clone."""

    def test_real_pin_with_owner_remote_is_actionable(self):
        """A local path, a real sha and an owner GitHub URL is a clone target."""
        entry = {"path": "nested", "head_sha": "abc", "remote_url": "https://github.com/AUo959/nested"}
        self.assertEqual(
            registry_bootstrap.actionable(entry),
            ("nested", "https://github.com/AUo959/nested", "abc", "main"),
        )

    def test_placeholders_and_self_are_skipped(self):
        """Placeholder paths or pins and the root's own entry are never cloned."""
        url = "https://github.com/AUo959/x"
        for entry in (
            {"path": ".", "head_sha": "abc", "remote_url": url},
            {"path": "~remote~", "head_sha": "abc", "remote_url": url},
            {"path": "nested", "head_sha": "~pending~", "remote_url": url},
        ):
            self.assertIsNone(registry_bootstrap.actionable(entry))

    def test_foreign_or_local_remotes_are_refused(self):
        """Only the owner's GitHub repos can be cloned from a registry entry."""
        for url in ("https://example.com/AUo959/x", "file:///etc", "ext::sh -c id", ""):
            entry = {"path": "nested", "head_sha": "abc", "remote_url": url}
            self.assertIsNone(registry_bootstrap.actionable(entry))


class BootstrapReportTests(unittest.TestCase):
    """What registry_bootstrap reports when a checkout is off-pin or unreadable."""

    def _run(self, state: str, *argv: str) -> tuple[int, str, str]:
        """Run the tool against one entry in the given state."""
        record = {"name": "nested", "path": "nested", "state": state, "detail": "fatal: bad object", "head_sha": "a"}
        out, err = io.StringIO(), io.StringIO()
        with mock.patch.object(registry_bootstrap, "_load_entries", return_value=[{}]), \
                mock.patch.object(registry_bootstrap, "inspect", return_value=record), \
                contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = registry_bootstrap.main(list(argv))
        return code, out.getvalue(), err.getvalue()

    def test_an_unreadable_checkout_is_a_failure(self):
        """It exits 2 and is never called fixed."""
        for argv in ((), ("--check",)):
            code, out, _err = self._run("unreadable", *argv)
            self.assertEqual(code, 2)
            self.assertIn("FAILED", out)
            self.assertNotIn("fixed", out)

    def test_json_output_stays_parseable_on_drift(self):
        """The advice line goes to stderr."""
        code, out, err = self._run("missing", "--check", "--json")
        self.assertEqual(code, 1)
        self.assertEqual(json.loads(out)["records"][0]["state"], "missing")
        self.assertIn("registry-bootstrap", err)


if __name__ == "__main__":
    unittest.main()
