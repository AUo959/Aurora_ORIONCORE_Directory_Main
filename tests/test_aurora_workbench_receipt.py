"""Focused negative and positive coverage for Workbench receipt shape validation."""
import copy
import importlib.util
import unittest
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "tools" / "aurora_workbench_receipt.py"
spec = importlib.util.spec_from_file_location("aurora_workbench_receipt", path)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


def sample():
    return {
        "schema_version": 1, "stage": "preflight", "scope": "L1",
        "actor": "test-agent", "target_repo": "AUo959/Aurora_ORIONCORE_Directory_Main",
        "task_ref": "synthetic-task", "observed_at": "2026-12-19T15:00:00Z",
        "access": "retrieved", "conflict_check": "clear",
        "records": [{"id": "L1-WO-EXAMPLE", "revision": 2, "status": "active"}],
        "evidence_refs": ["synthetic-test-evidence"], "next_step": "Review evidence",
    }


class ReceiptTests(unittest.TestCase):
    def check(self, record, expect):
        self.assertEqual(module.validate(record)[0], expect)

    def test_preflight(self):
        self.check(sample(), "receipt_shape_pass")

    def test_cross_layer_rejected(self):
        r = sample()
        r["records"][0]["id"] = "L2-WO-EXAMPLE"
        self.check(r, "invalid")

    def test_bad_revision_rejected(self):
        r = sample()
        r["records"][0]["revision"] = True
        self.check(r, "invalid")

    def test_unavailable_blocked(self):
        r = sample()
        r.update(access="unavailable", records=[], conflict_check="not_checked")
        self.check(r, "blocked")

    def test_conflict_blocked(self):
        r = sample()
        r["conflict_check"] = "unresolved"
        self.check(r, "blocked")

    def test_control_plane_exemption(self):
        r = sample()
        r.update(scope="control_plane", access="not_applicable", records=[],
                 scope_reason="Only root documentation")
        self.check(r, "not_applicable")
        r["scope"] = "L1"
        self.check(r, "invalid")

    def test_handoff_revision_and_state(self):
        r = sample()
        r.update(stage="handoff", handoff_record_id="L1-WO-EXAMPLE", handoff_revision=2)
        self.check(r, "receipt_shape_pass")
        r["handoff_revision"] = 1
        self.check(r, "invalid")
        r["handoff_revision"] = 2
        r["records"][0]["status"] = "approved"
        self.check(r, "invalid")

    def test_handoff_needs_evidence(self):
        r = sample()
        r.update(stage="handoff", handoff_record_id="L1-WO-EXAMPLE", handoff_revision=2,
                 evidence_refs=[])
        self.check(r, "invalid")

    def test_empty_and_duplicate_refs(self):
        r = sample()
        r["records"] = []
        self.check(r, "invalid")
        r = sample()
        r["records"].append(copy.deepcopy(r["records"][0]))
        self.check(r, "invalid")

    def test_malformed_fields(self):
        r = sample()
        r["scope"] = []
        self.check(r, "invalid")
        r = sample()
        r["observed_at"] = "2026-12-19T15:00:00"
        self.check(r, "invalid")

if __name__ == "__main__":
    unittest.main()
