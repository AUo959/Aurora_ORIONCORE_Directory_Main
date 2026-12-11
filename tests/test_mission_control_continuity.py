import copy
import json
import sys
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

import jsonschema

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import aurora_mission_control as mission
from mission_control_continuity import integrate, SOURCE

NOW = datetime(2026, 12, 11, 4, 0, tzinfo=timezone.utc)
MANIFEST = {"max_inbox_items": 12}


def state():
    return {"schema_version": 3, "last_updated": NOW.isoformat(), "active_task": None,
            "task_queue": [{"id": "a", "status": "ready"}, {"id": "b", "status": "ready"}]}


def queue():
    return {"schema_version": 1, "evaluated_at": NOW.isoformat(),
            "queue_last_updated": NOW.isoformat(),
            "authority": "advisory_only_no_queue_transition", "local_claim_coverage": "not_checked",
            "scope": "explicit_github_refs_only_no_task_completion_inference",
            "summary": {"review_landed_scope_against_acceptance": 1, "protected_in_flight": 1},
            "items": [{"task_id": "a", "queue_status": "ready",
                       "recommendation": "review_landed_scope_against_acceptance",
                       "evidence": [{"observed_at": NOW.isoformat(), "state": "pr_merged"}]},
                      {"task_id": "b", "queue_status": "ready",
                       "recommendation": "protected_in_flight", "evidence": []}]}


def base():
    return {"schema_version": 1, "generated_at": NOW.isoformat(), "root": ".",
            "tool": "aurora_mission_control", "run_mode": "read_only",
            "mutation_posture": "advisory_only", "nested_repo_mutation": False,
            "manifest_path": "catalog/mission_control_manifest.json", "status": "ready",
            "summary": {"source_count": 0, "source_error_count": 0,
                        **mission.summarize_inbox([]), "build_lanes": {"ready": 0, "attention": 0, "blocked": 0}},
            "source_reports": {}, "build_lanes": [], "operator_inbox": [], "validation_commands": []}


class ContinuityTests(unittest.TestCase):
    def run_overlay(self, b=None, q=None, s=None, now=NOW, manifest=MANIFEST):
        return integrate(b if b is not None else base(), q if q is not None else queue(),
                         manifest, s if s is not None else state(), now, mission)

    def test_native_schema_and_read_only(self):
        b, q = base(), queue()
        originals = copy.deepcopy((b, q))
        result = self.run_overlay(b, q)
        schema = json.loads((ROOT / "catalog/schemas/aurora_mission_control_report.schema.json").read_text())
        jsonschema.validate(result, schema)
        self.assertEqual((b, q), originals)
        self.assertEqual(result["summary"]["source_count"], 1)
        self.assertEqual(result["source_reports"][SOURCE]["protected_count"], 1)
        self.assertEqual(len(result["operator_inbox"]), 1)
        self.assertFalse(result["operator_inbox"][0]["blocking"])
        self.assertEqual(result["status"], "attention")

    def test_stale_or_changed_queue_refresh_only(self):
        for q, s, now in [(queue(), state(), NOW + timedelta(minutes=31)),
                          (queue(), {**state(), "last_updated": "different"}, NOW),
                          (queue(), {**state(), "task_queue": []}, NOW)]:
            result = self.run_overlay(q=q, s=s, now=now)
            self.assertEqual(result["operator_inbox"][0]["item_id"], "mission-p2-continuity-refresh")

    def test_changed_gate_with_same_timestamp_requires_refresh(self):
        s = state()
        s["task_queue"][0]["approval_required"] = True
        result = self.run_overlay(s=s)
        self.assertEqual(result["operator_inbox"][0]["item_id"], "mission-p2-continuity-refresh")

    def test_old_evidence_not_refreshed_by_new_report(self):
        q = queue()
        q["items"][0]["evidence"][0]["observed_at"] = (NOW - timedelta(minutes=31)).isoformat()
        result = self.run_overlay(q=q)
        self.assertEqual(result["operator_inbox"][0]["item_id"], "mission-p2-continuity-refresh")

    def test_native_priority_and_cap(self):
        b = base()
        b["status"] = "blocked"
        b["operator_inbox"] = [{"item_id": "existing", "title": "Existing", "category": "validation",
                                "priority": "P0", "source": "existing", "target_repo": "root",
                                "owner_surface": "root", "evidence_refs": [], "recommended_next_action": "",
                                "suggested_commands": [], "approval_required": True, "mutation_posture": "advisory_only",
                                "blocking": True, "status": "blocked"}]
        result = self.run_overlay(b=b, manifest={"max_inbox_items": 1})
        self.assertEqual(result["operator_inbox"], b["operator_inbox"])
        self.assertEqual(result["status"], "blocked")
        self.assertEqual(result["source_reports"][SOURCE]["surfaced_count"], 0)

    def test_claim_context_is_not_copied(self):
        q = queue()
        q["coordination_context"] = {"raw_path": "/private/person", "authority": "unknown"}
        result = self.run_overlay(q=q)
        self.assertNotIn("/private/person", json.dumps(result))
        self.assertEqual(result["source_reports"][SOURCE]["local_claim_coverage"], "not_checked")

    def test_fresh_fragile_receipt_changes_inbox_without_authority(self):
        from mission_control_continuity import receipt_projection
        receipt = {"payload": {"repositories": [{"temporary_dirty": 1, "dirty_zero_unique": 1}]}}
        verifier = lambda *_: {"worktree_freshness": "fresh_at_evaluation"}
        rows, status = receipt_projection(receipt, NOW, verifier)
        self.assertEqual(status, "fresh_observation_only")
        self.assertEqual(rows[0]["item_id"], "mission-p2-continuity-fragile-work")
        self.assertFalse(rows[0]["blocking"])
        self.assertEqual(rows[0]["mutation_posture"], "advisory_only")

    def test_stale_receipt_suppresses_fragile_advice(self):
        from mission_control_continuity import receipt_projection
        rows, status = receipt_projection({}, NOW, lambda *_: {"worktree_freshness": "stale"})
        self.assertEqual(status, "stale_or_unverified")
        self.assertEqual(rows[0]["item_id"], "mission-p2-continuity-receipt-refresh")

    def test_malformed_and_duplicate_overlay_fail(self):
        q = queue()
        q["summary"]["protected_in_flight"] = 8
        with self.assertRaises(ValueError):
            self.run_overlay(q=q)
        with self.assertRaises(ValueError):
            self.run_overlay(b=self.run_overlay())


if __name__ == "__main__":
    unittest.main()
