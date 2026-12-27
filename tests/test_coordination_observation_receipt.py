import copy
import json
import unittest
from datetime import datetime, timedelta, timezone

from tools.coordination_observation_receipt import build, digest, inspect

NOW = datetime(2026, 12, 10, 22, 0, tzinfo=timezone.utc)


def fixture():
    return {
        "schema_version": 1,
        "evidence_scope": "local_checkout_only_not_a_claim_or_global_clearance",
        "observed_at": NOW.isoformat(),
        "repositories": [
            {"repo": "root", "status": "partial", "registered_path": "/private/person",
             "worktrees": [
                 {"status": "observed", "dirty": True, "temporary": True,
                  "unique_commits": 0, "path": "/private/person", "branch": "secret-branch",
                  "head": "secret-sha"},
                 {"status": "unknown", "dirty": None, "temporary": False,
                  "unique_commits": None},
             ]},
            {"repo": "remote", "status": "unknown", "worktrees": []},
        ],
    }


def claims():
    return {"schema_version": 2, "listed_at": NOW.isoformat(), "claims": [
        {"valid": True, "repo": "root", "status": "active", "platform": "claude-code",
         "mutation_posture": "editing", "expires_at": (NOW + timedelta(minutes=5)).isoformat(),
         "paths": ["secret-file"], "task_id": "private-task", "claim_id": "private-id"},
        {"valid": True, "repo": "root", "status": "active", "platform": "codex",
         "mutation_posture": "editing", "expires_at": (NOW - timedelta(minutes=1)).isoformat()},
        {"valid": False, "error": "private-error"},
    ]}


class ReceiptTests(unittest.TestCase):
    def test_projection_and_redaction(self):
        result = build(fixture(), claims(), "station-a", NOW)
        encoded = json.dumps(result)
        for secret in ("private/person", "secret-branch", "secret-sha", "secret-file",
                       "private-task", "private-id", "private-error"):
            self.assertNotIn(secret, encoded)
        payload = result["payload"]
        root = next(r for r in payload["repositories"] if r["repo"] == "root")
        self.assertEqual((root["dirty"], root["unknown"], root["temporary_dirty"],
                          root["dirty_zero_unique"]), (1, 1, 1, 1))
        self.assertEqual(payload["claims"]["unmapped_or_invalid"], 1)
        self.assertEqual({c["reported_status"] for c in payload["claims"]["repositories"]},
                         {"reported_active", "expired_at_listing"})
        self.assertEqual(inspect(result, NOW)["authorization"], "not_granted")

    def test_missing_claims_distinct_from_empty(self):
        absent = build(fixture(), None, "station-a", NOW)
        empty = build(fixture(), {"schema_version": 2, "listed_at": NOW.isoformat(),
                                  "claims": []}, "station-a", NOW)
        self.assertEqual(inspect(absent, NOW)["claim_freshness"], "not_supplied")
        self.assertEqual(inspect(empty, NOW)["claim_freshness"], "fresh_at_evaluation")
        self.assertEqual(inspect(empty, NOW)["ownership"], "not_established")

    def test_freshness_is_evaluated_not_frozen(self):
        result = build(fixture(), claims(), "station-a", NOW)
        self.assertEqual(inspect(result, NOW + timedelta(minutes=31))["worktree_freshness"], "stale")
        self.assertEqual(inspect(result, NOW - timedelta(seconds=1))["receipt_freshness"], "future_timestamp")
        self.assertEqual(inspect(result, NOW + timedelta(minutes=31))["claim_freshness"], "stale")

    def test_tampering_and_unsupported_authority(self):
        result = build(fixture(), None, "station-a", NOW)
        result["payload"]["authority"] = "mutation_authorized"
        with self.assertRaises(ValueError):
            inspect(result, NOW)
        result["sha256"] = digest(result["payload"])
        with self.assertRaises(ValueError):
            inspect(result, NOW)

    def test_rehashed_contradiction_rejected(self):
        result = build(fixture(), None, "station-a", NOW)
        result["payload"]["repositories"][0]["dirty"] = 5
        result["sha256"] = digest(result["payload"])
        with self.assertRaises(ValueError):
            inspect(result, NOW)

    def test_unknown_cannot_assert_clean(self):
        bad = copy.deepcopy(fixture())
        bad["repositories"][0]["worktrees"][1]["dirty"] = False
        with self.assertRaises(ValueError):
            build(bad, None, "station-a", NOW)

    def test_unsafe_identifier_rejected(self):
        with self.assertRaises(ValueError):
            build(fixture(), None, "/private/person", NOW)


if __name__ == "__main__":
    unittest.main()
