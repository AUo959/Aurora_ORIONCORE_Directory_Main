"""ORIONCORE #95: the delegated-execution envelope and its authority gate."""

# The fixture envelope is synthetic. Each test edits one thing and checks that
# the gate's decision changes exactly where it should.

import copy
import json
from pathlib import Path
from unittest import TestCase

import pytest

from tools import delegated_execution as de

CHECK = TestCase()
FIXTURE = Path(__file__).parent / "fixtures" / "delegated_execution" / "envelope_multi_agent.json"
CURRENT = {"canon_ops.staging.L2": "staging-rev-7", "cloudbank.runtime.session_state": "session-rev-3"}


@pytest.fixture(scope="module")
def contract():
    return de.load_contract()


@pytest.fixture
def envelope():
    return json.loads(FIXTURE.read_text(encoding="utf-8"))


def _decision(envelope, contract, current=None):
    result = de.decide(envelope, contract, CURRENT if current is None else current)
    return {r["delta_id"]: r for r in result["validation"]["results"]}, result


def test_fixture_passes_and_routes_each_delta_to_its_owner(envelope, contract):
    results, result = _decision(envelope, contract)
    CHECK.assertEqual(result["validation"]["status"], "PASS")
    CHECK.assertEqual(results["d-staging"]["commit_path"], "canon_ops_intake.submit")
    CHECK.assertIn("CloudBank", results["d-runtime"]["commit_path"])
    CHECK.assertEqual(result["commit"]["final_revisions"], {})


def test_gate_never_records_a_revision_it_did_not_receive(envelope, contract):
    _, result = _decision(envelope, contract)
    recorded = de.record_commit(envelope, result, {"canon_ops.staging.L2": "staging-rev-8"})
    CHECK.assertEqual(recorded["commit"]["final_revisions"], {"canon_ops.staging.L2": "staging-rev-8"})
    with pytest.raises(de.EnvelopeError, match="had no accepted delta"):
        de.record_commit(envelope, result, {"canonrec.canon.L1": "x"})


@pytest.mark.parametrize("edit, finding", [
    ({"operation": "promote_to_canon"}, "reserved to CanonRec"),
    ({"surface": "canonrec.canon.L1"}, "canon or deterministic L1"),
    ({"surface": "l1.deterministic.crew"}, "canon or deterministic L1"),
    ({"authority_basis": "subagent_consensus"}, "not an authority"),
    ({"authority_basis": "model_confidence", "confidence": 0.99}, "not an authority"),
    ({"operation": "delete_staging_claim"}, "not a staging operation"),
    ({"surface": "canon_ops.staging.L3"}, "not a Canon Operations staging surface"),
    ({"base_revision": "staging-rev-6"}, "stale"),
    ({"tool_call_ids": ["call-9"]}, "not in the envelope"),
    ({"authority_class": "root_override"}, "unknown authority class"),
])
def test_staging_delta_is_rejected_at_its_boundary(envelope, contract, edit, finding):
    envelope["candidate_deltas"][0].update(edit)
    results, result = _decision(envelope, contract)
    CHECK.assertEqual(results["d-staging"]["decision"], "rejected")
    CHECK.assertIn(finding, results["d-staging"]["finding"])
    CHECK.assertEqual(results["d-runtime"]["decision"], "accepted")
    CHECK.assertEqual(result["validation"]["status"], "PARTIAL")


def test_runtime_delta_needs_a_registered_transition_contract(envelope, contract):
    envelope["candidate_deltas"][1]["surface"] = "cloudbank.runtime.free_form"
    envelope["input_state"].append({"surface": "cloudbank.runtime.free_form", "revision": "r1"})
    results, _ = _decision(envelope, contract, {**CURRENT, "cloudbank.runtime.free_form": "r1"})
    CHECK.assertIn("no registered transition contract", results["d-runtime"]["finding"])


def test_delta_above_the_requested_authority_is_rejected(envelope, contract):
    envelope["authority_requested"] = "staging_request"
    results, _ = _decision(envelope, contract)
    CHECK.assertEqual(results["d-staging"]["decision"], "accepted")
    CHECK.assertIn("exceeds the requested", results["d-runtime"]["finding"])


def test_findings_only_envelope_accepts_no_delta(envelope, contract):
    envelope["authority_requested"] = "findings_only"
    _, result = _decision(envelope, contract)
    CHECK.assertEqual(result["validation"]["status"], "REJECTED")
    envelope["candidate_deltas"] = []
    _, result = _decision(envelope, contract)
    CHECK.assertEqual(result["validation"]["status"], "PASS")


def test_surface_outside_the_bounded_snapshot_is_rejected(envelope, contract):
    envelope["input_state"] = envelope["input_state"][:1]
    results, _ = _decision(envelope, contract)
    CHECK.assertIn("not in the bounded input state", results["d-runtime"]["finding"])


def test_duplicate_delta_id_is_rejected(envelope, contract):
    envelope["candidate_deltas"].append(copy.deepcopy(envelope["candidate_deltas"][0]))
    _, result = _decision(envelope, contract)
    CHECK.assertEqual(result["commit"]["rejected_delta_ids"], ["d-staging", "d-staging"])
    CHECK.assertEqual(result["commit"]["accepted_delta_ids"], ["d-runtime"])


def test_base_revision_must_match_the_recorded_snapshot(envelope, contract):
    snapshot = next(s for s in envelope["input_state"] if s["surface"] == "canon_ops.staging.L2")
    snapshot["revision"] = "staging-rev-6"
    results, _ = _decision(envelope, contract)
    CHECK.assertEqual(results["d-staging"]["decision"], "rejected")
    CHECK.assertIn("input snapshot recorded", results["d-staging"]["finding"])


@pytest.mark.parametrize("edit, finding", [
    (lambda e: e["agents"].append({"agent_id": "orphan", "parent_id": "nobody", "role": "subagent"}), "parent is not"),
    (lambda e: e["agents"].append({"agent_id": "own", "parent_id": "own", "role": "subagent"}), "never reaches"),
    (lambda e: e["agents"].extend([{"agent_id": "a", "parent_id": "b", "role": "subagent"},
                                   {"agent_id": "b", "parent_id": "a", "role": "subagent"}]), "never reaches"),
    (lambda e: e["agents"][1].update(parent_id=None), "exactly one root"),
    (lambda e: e["agents"][0].update(role="subagent"), "exactly one root"),
    (lambda e: e["findings"][0].update(agent_id="ghost"), "not in the agent tree"),
    (lambda e: e["tool_calls"][0].update(owner="model"), "owner"),
    (lambda e: e["findings"][0].update(reasoning="hidden"), "Additional properties"),
    (lambda e: e.update(validation={"reasoning_summary": "x"}), "private model reasoning"),
    (lambda e: e["execution"].update(model="gpt-6-astra"), "not a documented Multi-agent coordinator"),
    (lambda e: e["execution"]["features"].append("reasoning_summary"), "not supported in Multi-agent"),
    (lambda e: e["execution"]["features"].append("max_tool_calls"), "not supported in Multi-agent"),
    (lambda e: e["execution"]["features"].append("async_tools"), "async_tools cannot be combined"),
    (lambda e: e["execution"].update(reasoning_effort="none"), "not offered by gpt-6.1-sol"),
    (lambda e: e.update(authority_requested="owner"), "unknown authority class"),
])
def test_malformed_envelope_is_refused_whole(envelope, contract, edit, finding):
    edit(envelope)
    with pytest.raises(de.EnvelopeError, match=finding):
        de.decide(envelope, contract, CURRENT)


def test_single_agent_lifecycle_is_checked_separately(envelope, contract):
    envelope["execution"] = {"mode": "single_agent", "model": "gpt-6.1-sol", "reasoning_effort": "medium",
                             "features": ["reasoning_summary", "max_tool_calls", "configuration_update"]}
    _, result = _decision(envelope, contract)
    CHECK.assertEqual(result["validation"]["status"], "PASS")
    envelope["execution"]["features"].append("automatic_compaction")
    with pytest.raises(de.EnvelopeError, match="configuration_update cannot be combined"):
        de.decide(envelope, contract, CURRENT)
    envelope["execution"]["features"].remove("automatic_compaction")
    envelope["execution"]["max_concurrent_subagents"] = 2
    with pytest.raises(de.EnvelopeError, match="only meaningful in Multi-agent"):
        de.decide(envelope, contract, CURRENT)


def test_contract_keeps_canonrec_and_model_defaults_unchanged(contract):
    CHECK.assertFalse(contract["model_roles"]["default_model_switch_authorized"])
    CHECK.assertNotIn("gpt-6-astra", contract["lifecycles"]["multi_agent"]["coordinator_models"])
    CHECK.assertTrue(contract["canonrec_ticket"].startswith("none"))
    CHECK.assertEqual(len(contract["children"]), 2)


def test_cli_reports_the_decision(tmp_path, capsys):
    revisions = tmp_path / "revisions.json"
    revisions.write_text(json.dumps(CURRENT), encoding="utf-8")
    CHECK.assertEqual(de.main([str(FIXTURE), "--revisions", str(revisions)]), 0)
    CHECK.assertEqual(json.loads(capsys.readouterr().out)["validation"]["status"], "PASS")
