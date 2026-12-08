"""Exercise the advisory binding without a nested CanonRec checkout."""

import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))

import workspace_verify as verify


class SupersededNameWorkspaceTests(unittest.TestCase):
    def setUp(self):
        scratch = TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.root = Path(scratch.name)
        self.canon = self.root / "GUMAS_SIM_2.5" / "CanonRec" / "canon" / "L2"

    def add_ruling(self):
        self.canon.mkdir(parents=True, exist_ok=True)
        (self.canon / "rename.md").write_text(
            'early name "Sample Archive" ->\n canonical **Example Archive**\n',
            encoding="utf-8",
        )

    def add_record(self, path, **fields):
        (self.canon / path).write_text(
            json.dumps({"entity_id": path, "entity_kind": "organization", **fields}),
            encoding="utf-8",
        )

    def test_identity_assertion_warns_and_alias_does_not(self):
        self.add_ruling()
        self.add_record("asserted.json", role="Director of Sample Archive")
        self.add_record("alias.json", name="Example Archive", aliases=["Sample Archive"])
        finding, = verify.verify_canon_superseded_names(self.root)
        self.assertEqual((finding.check, finding.severity, finding.blocking),
                         ("canon_superseded_names", "warning", False))
        self.assertIn("1 L2 identity-field assertion(s)", finding.details)
        self.assertIn("asserted.json (role; ruling: rename.md)", finding.details)
        self.assertNotIn("alias.json", finding.details)
        self.assertEqual(verify.summarize_status([finding]), "warn")

    def test_alias_and_history_only_are_not_findings(self):
        self.add_ruling()
        self.add_record("alias.json", name="Example Archive",
                        aliases=["Sample Archive"], history_note="Sample Archive")
        self.assertEqual(verify.verify_canon_superseded_names(self.root), [])

    def test_missing_checkout_leaves_coverage_to_registry_check(self):
        self.assertEqual(verify.verify_canon_superseded_names(self.root), [])

    def test_present_checkout_without_supported_rulings_is_not_clean(self):
        self.canon.mkdir(parents=True)
        finding, = verify.verify_canon_superseded_names(self.root)
        self.assertIn("not evaluated", finding.details)
        self.assertFalse(finding.blocking)

    def test_sample_is_bounded(self):
        self.add_ruling()
        for index in range(5):
            self.add_record(f"record-{index}.json", name="Sample Archive")
        finding, = verify.verify_canon_superseded_names(self.root)
        self.assertIn("5 L2 identity-field assertion(s)", finding.details)
        self.assertIn("record-2.json", finding.details)
        self.assertNotIn("record-3.json", finding.details)
