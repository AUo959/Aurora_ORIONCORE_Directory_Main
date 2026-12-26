"""Focused negative and positive coverage for Workbench receipt shape validation."""
import copy
import importlib.util
import json
import unittest
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "tools" / "aurora_workbench_receipt.py"
spec = importlib.util.spec_from_file_location("aurora_workbench_receipt", path)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


def sample():
    """Return a valid synthetic receipt."""
    return {
        "schema_version": 1, "stage": "preflight", "scope": "L1",
        "actor": "test-agent", "target_repo": "AUo959/Aurora_ORIONCORE_Directory_Main",
        "task_ref": "synthetic-task", "observed_at": "2026-12-19T15:00:00Z",
        "access": "retrieved", "conflict_check": "clear",
        "records": [{"id": "L1-WO-EXAMPLE", "revision": 2, "status": "active"}],
        "evidence_refs": ["synthetic-test-evidence"], "next_step": "Review evidence",
    }


class ReceiptTests(unittest.TestCase):
    """Test receipt shape, safety and contract parity."""

    def check(self, record, expect):
        """Check the stated receipt contract."""
        self.assertEqual(module.validate(record)[0], expect)

    def test_preflight(self):
        """Check the stated receipt contract."""
        self.check(sample(), "receipt_shape_pass")

    def test_cross_layer_rejected(self):
        """Check the stated receipt contract."""
        r = sample()
        r["records"][0]["id"] = "L2-WO-EXAMPLE"
        self.check(r, "invalid")

    def test_bad_revision_rejected(self):
        """Check the stated receipt contract."""
        r = sample()
        r["records"][0]["revision"] = True
        self.check(r, "invalid")

    def test_unavailable_pending_sync(self):
        """Check the stated receipt contract."""
        r = sample()
        r.update(access="unavailable", records=[], conflict_check="not_checked")
        self.check(r, "pending_sync")

    def test_conflict_blocked(self):
        """Check the stated receipt contract."""
        r = sample()
        r["conflict_check"] = "unresolved"
        self.check(r, "blocked")

    def test_control_plane_exemption(self):
        """Check the stated receipt contract."""
        r = sample()
        r.update(scope="control_plane", access="not_applicable", records=[],
                 scope_reason="Only root documentation")
        self.check(r, "not_applicable")
        r["scope"] = "L1"
        self.check(r, "invalid")

    def test_handoff_revision_and_state(self):
        """Check the stated receipt contract."""
        r = sample()
        r.update(stage="handoff", handoff_record_id="L1-WO-EXAMPLE", handoff_revision=2)
        self.check(r, "receipt_shape_pass")
        r["handoff_revision"] = 1
        self.check(r, "invalid")
        r["handoff_revision"] = 2
        r["records"][0]["status"] = "approved"
        self.check(r, "invalid")

    def test_handoff_needs_evidence(self):
        """Check the stated receipt contract."""
        r = sample()
        r.update(stage="handoff", handoff_record_id="L1-WO-EXAMPLE", handoff_revision=2,
                 evidence_refs=[])
        self.check(r, "invalid")

    def test_empty_and_duplicate_refs(self):
        """Check the stated receipt contract."""
        r = sample()
        r["records"] = []
        self.check(r, "invalid")
        r = sample()
        r["records"].append(copy.deepcopy(r["records"][0]))
        self.check(r, "invalid")

    def test_malformed_fields(self):
        """Check the stated receipt contract."""
        r = sample()
        r["scope"] = []
        self.check(r, "invalid")
        r = sample()
        r["observed_at"] = "2026-12-19T15:00:00"
        self.check(r, "invalid")


    def test_unavailable_with_conflict_blocks(self):
        """Unavailability must not hide an already known conflict."""
        r = sample()
        r.update(access="unavailable", records=[], conflict_check="unresolved")
        self.check(r, "blocked")

    def test_pending_handoff_requires_evidence(self):
        """Pending synchronization retains evidence, not a fictitious revision."""
        r = sample()
        r.update(stage="handoff", access="unavailable", records=[],
                 conflict_check="not_checked", evidence_refs=[])
        self.check(r, "invalid")
        r["evidence_refs"] = ["synthetic-evidence"]
        self.check(r, "pending_sync")

    def test_all_layers_are_distinct(self):
        """L3 and L2 have the same independent receipt expectations as L1."""
        for layer in ("L1", "L2", "L3"):
            r = sample()
            r["scope"] = layer
            r["records"][0]["id"] = f"{layer}-WO-EXAMPLE"
            self.check(r, "receipt_shape_pass")
            r["records"][0]["id"] = "L4-WO-EXAMPLE"
            self.check(r, "invalid")

    def test_contract_parity(self):
        """Keep the machine-readable contract aligned to the validator."""
        contract_path = (path.parents[1] / "catalog/contracts" /
                         "AURORA__CONTRACT__CONTINUITY_WORKBENCH__v1.0__2026-12-19.json")
        contract = json.loads(contract_path.read_text(encoding="utf-8"))
        for key, expected in (("stages", module.STAGES), ("scopes", module.SCOPES),
                              ("access", module.ACCESSES), ("conflict_check", module.CONFLICTS),
                              ("required", module.REQUIRED)):
            self.assertEqual(set(contract["receipt"][key]), expected)
        self.assertEqual(set(contract["authority"]["agent_write_statuses"]), module.WRITABLE)
        self.assertEqual(set(contract["authority"]["protected_statuses"]) | module.WRITABLE, module.STATUSES)

if __name__ == "__main__":
    unittest.main()
