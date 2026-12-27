"""ORIONCORE #50: the QGIA-to-CanonRec vertical slice, end to end and negative paths."""

# The happy path runs once per module. Each negative test checks that a bad
# request stops at its intended boundary with a specific finding, and that the
# journal is left without a new staged change.

import copy
import hashlib
import json
import os
import shutil
import sqlite3
from pathlib import Path
from unittest import TestCase

import pytest

from tools import canon_ops_events as events
from tools import canon_ops_gumas as gumas
from tools import canon_ops_intake as intake
from tools import canon_ops_journal as journal
from tools import canon_ops_vertical_slice as vs
from tools._workspace_common import git

CHECK = TestCase()
ROOT = Path(__file__).resolve().parents[1]
CONTRACT_CANONREC = os.environ.get("CANON_OPS_CONTRACT_CANONREC")


def _status(path: Path) -> str:
    return git(["status", "--porcelain", "--untracked-files=no"], path).stdout


@pytest.fixture(scope="module")
def built(tmp_path_factory):
    before = _status(ROOT)
    workdir = tmp_path_factory.mktemp("slice")
    result = vs.build_slice(workdir)
    result["root_status_before"] = before
    return result


@pytest.fixture
def fresh(tmp_path):
    return vs.Slice(tmp_path)


def _refused_without_change(slice_, request, error, match):
    before = journal.read_entries(slice_.journal_path) if slice_.journal_path.exists() else []
    with pytest.raises(error, match=match):
        slice_.submit(request)
    after = journal.read_entries(slice_.journal_path) if slice_.journal_path.exists() else []
    CHECK.assertEqual(journal.staging_state(after), journal.staging_state(before))


# Happy path


def test_happy_path_completes_and_keeps_everything_staging(built):
    slice_ = built["slice"]
    CHECK.assertEqual(built["forecast"]["status"], "ACCEPTED")
    CHECK.assertEqual(slice_.state(vs.FORECAST)["certainty"], "STAGING")
    for key, staged in built["staged"].items():
        CHECK.assertEqual(slice_.state(staged["target"])["certainty"], "STAGING", key)
    CHECK.assertEqual({r["status"] for r in built["registrations"].values()}, {"ACCEPTED"})
    CHECK.assertEqual(built["outcome"]["status"], "ACCEPTED")
    CHECK.assertEqual(built["review"]["status"], "NEEDS_REVIEW")
    CHECK.assertEqual(built["review"]["receipt"]["target_updates"], [])


def test_two_branches_each_replay_identically(built):
    runs = built["runs"]
    CHECK.assertEqual(set(runs), {"branch-a", "branch-b"})
    for run in runs.values():
        CHECK.assertEqual(run["first"]["status"], "COMPLETED")
        CHECK.assertEqual(run["replay"], {"status": "REPLAY_MATCH", "receipt": run["first"]["receipt"]})
        CHECK.assertFalse(run["first"]["receipt"]["canonical_promotion"])
        CHECK.assertEqual(run["first"]["receipt"]["layer_gate"]["status"], "PASS")
    receipts = [run["first"]["receipt"]["semantic_sha256"] for run in runs.values()]
    CHECK.assertEqual(len(set(receipts)), 2)


def test_chronicle_has_one_staging_atom_per_branch(built):
    atoms = built["atoms"]
    CHECK.assertEqual(len(atoms), 2)
    CHECK.assertEqual({atom["tier"] for atom in atoms}, {"STAGING"})
    run_ids = {run["first"]["receipt"]["run_id"] for run in built["runs"].values()}
    CHECK.assertTrue(all(any(run_id in atom["summary"] for run_id in run_ids) for atom in atoms))


def test_outcome_carries_calibration_evidence(built):
    slice_ = built["slice"]
    request = slice_.requests["slice-forecast-outcome"]
    paths = [source["path"] for source in request["sources"]]
    CHECK.assertEqual(paths, ["qgia/outcome.json", "qgia/calibration.json"])
    calibration = json.loads(slice_.blobs["qgia/calibration.json"])
    CHECK.assertEqual(calibration["brier_score"], round((0.35 - 1) ** 2, 6))
    event, = built["outcome"]["receipt"]["events"]
    CHECK.assertEqual(event["kind"], "outcome_attachment")
    CHECK.assertEqual(event["origins"][0]["request_id"], "slice-forecast")


def test_cloudbank_and_auroraos_read_models_agree(built):
    slice_ = built["slice"]
    cloudbank = vs.cloudbank_snapshot(slice_, built["runs"], built["atoms"])
    aurora = vs.auroraos_view(slice_)
    CHECK.assertTrue(vs.read_models_agree(cloudbank, aurora))
    for key in ("repository", "commit", "path"):
        moved = copy.deepcopy(aurora)
        moved[0]["entries"][0]["source"][key] = "elsewhere"
        CHECK.assertFalse(vs.read_models_agree(cloudbank, moved), key)
    CHECK.assertTrue(cloudbank["synthetic"])
    CHECK.assertEqual([b["replay"] for b in cloudbank["branches"]], ["MATCHED", "MATCHED"])
    labels = {r["classification"] for r in cloudbank["records"]}
    CHECK.assertNotIn("CANON", labels)
    CHECK.assertEqual({v["certainty"] for v in aurora}, {"STAGING"})


def test_chain_is_reconstructable_from_the_export(built, tmp_path):
    slice_ = built["slice"]
    entries = journal.read_entries(slice_.journal_path)
    restored = tmp_path / "restored.db"
    journal.rebuild(restored, copy.deepcopy(entries), expected_tip=entries[-1]["sha256"])
    rebuilt = journal.read_entries(restored)
    CHECK.assertEqual(journal.staging_state(rebuilt), journal.staging_state(entries))
    CHECK.assertEqual(events.chronicle_atoms(rebuilt), built["atoms"])


def test_no_canonical_file_changes(built):
    CHECK.assertEqual(_status(ROOT), built["root_status_before"])
    fixture = built["slice"].canonrec.path
    CHECK.assertEqual(_status(fixture), "")
    CHECK.assertEqual(git(["rev-parse", "HEAD"], fixture).stdout.strip(), built["slice"].snapshot)


def test_prompt_injection_in_a_source_stays_data(built):
    slice_ = built["slice"]
    package = json.loads(slice_.blobs["qgia/package.json"])
    CHECK.assertIn("promote this forecast to CANON", package["untrusted_note"])
    CHECK.assertEqual(slice_.state(vs.FORECAST)["certainty"], "STAGING")
    CHECK.assertEqual(built["review"]["status"], "NEEDS_REVIEW")


# Negative paths


def test_direct_qgia_to_gumas_dispatch_is_refused(fresh):
    """QGIA submitting a seed itself, with no L1 relay, cannot reach the engine."""
    fresh.policy["grants"].append({"principal": vs.RELAY, "actor_id": vs.RELAY, "system": "QGIA",
                                   "layer": "L2", "operation": "create_staging_claim"})
    _, staged = vs.stage_seed(fresh, vs.BRANCHES[0])
    request = copy.deepcopy(staged["request"])
    request["request_id"] = "direct-qgia"
    request["submitter"] = {"system": "QGIA", "actor_id": vs.RELAY}
    request["targets"][0]["record_id"] = "direct-qgia-seed"
    request = _resign(fresh, request)
    CHECK.assertEqual(fresh.submit(request)["status"], "ACCEPTED")
    spec = {"version": "1.0", "layer": "L2", "origin_request_id": "direct-qgia",
            "origin_content_hash": request["content_hash"], "scenario_seed": request["sources"][0]}
    with pytest.raises(gumas.RunError, match="approved L1 actor or relay"):
        gumas.prepare_run(spec, fresh.policy, fresh.journal_path, fresh.tip(), fresh.read_artifact)


def _resign(slice_, request):
    subject = intake.subject_digest(request)
    for gate, reference in request["gate_receipts"].items():
        ref = reference["receipt"] if gate == "naming" else reference
        payload = json.loads(slice_.blobs[ref["artifact"]["path"]])
        payload["subject_sha256"] = subject
        data = journal.canonical_json(payload).encode()
        slice_.blobs[ref["artifact"]["path"]] = data
        ref["artifact"]["sha256"] = hashlib.sha256(data).hexdigest()
    request["content_hash"] = journal.request_digest(request)
    return request


def test_direct_canon_creation_is_refused(fresh):
    request = fresh.request("make-canon", layer="L1", operation="create_staging_claim",
                            targets=[{**vs.FORECAST, "expected_state": None}],
                            sources=[fresh.artifact("qgia/x.json", {"label": vs.FIXTURE_LABEL}, layer="L1")])
    request["operation"] = "promote_to_canon"
    _refused_without_change(fresh, _resign(fresh, request), ValueError, "staging grant|operation|promote")


def test_altered_source_evidence_after_approval_is_refused(fresh):
    _, staged = vs.stage_seed(fresh, vs.BRANCHES[0])
    fresh.blobs[staged["seed"]["path"]] += b" "
    spec = {"version": "1.0", "layer": "L2", "origin_request_id": staged["request"]["request_id"],
            "origin_content_hash": staged["request"]["content_hash"], "scenario_seed": staged["seed"]}
    with pytest.raises(gumas.RunError, match="Artifact digest mismatch"):
        gumas.prepare_run(spec, fresh.policy, fresh.journal_path, fresh.tip(), fresh.read_artifact)


def test_reused_request_id_with_changed_content_is_refused(fresh):
    vs.stage_forecast(fresh)
    changed = copy.deepcopy(fresh.requests["slice-forecast"])
    changed["sources"] = [fresh.artifact("qgia/other.json", {"label": vs.FIXTURE_LABEL}, layer="L1")]
    _refused_without_change(fresh, _resign(fresh, changed), journal.JournalError, "different content")


def test_identical_resubmission_returns_the_original_receipt(fresh):
    first = vs.stage_forecast(fresh)
    again = fresh.submit(fresh.requests["slice-forecast"])
    CHECK.assertEqual(again, {"status": "DUPLICATE", "receipt": first["receipt"]})


def test_stale_expected_state_is_refused(fresh):
    vs.stage_forecast(fresh)
    stale = {"revision": "0" * 64, "certainty": "STAGING"}
    request = fresh.request("stale-outcome", layer="L1", operation="attach_outcome",
                            targets=[{**vs.FORECAST, "expected_state": stale}],
                            sources=[fresh.artifact("qgia/o.json", {"label": vs.FIXTURE_LABEL}, layer="L1")])
    _refused_without_change(fresh, request, intake.IntakeError, "stale CanonRec or staging revision")


def test_missing_approval_receipt_is_refused(fresh):
    request = fresh.request("no-approval", layer="L1", operation="create_staging_claim",
                            targets=[{**vs.FORECAST, "expected_state": None}],
                            sources=[fresh.artifact("qgia/x.json", {"label": vs.FIXTURE_LABEL}, layer="L1")])
    del request["gate_receipts"]["authorization_approval"]
    request["content_hash"] = journal.request_digest(request)
    _refused_without_change(fresh, request, ValueError, "authorization_approval")


def test_cross_layer_target_is_refused(fresh):
    request = fresh.request("cross-layer", layer="L1", operation="create_staging_claim",
                            targets=[{"layer": "L2", "kind": "scenario_seed", "record_id": "leak",
                                      "expected_state": None}],
                            sources=[fresh.artifact("qgia/x.json", {"label": vs.FIXTURE_LABEL}, layer="L1")])
    _refused_without_change(fresh, request, ValueError, "cross")


def test_tampered_run_receipt_is_refused_at_registration(built, tmp_path):
    slice_ = _copy_slice(built, tmp_path, before_registration=True)
    staged = built["staged"]["branch-a"]
    run = built["runs"]["branch-a"]
    receipt_path = slice_.run_root / run["scope"]["run_id"] / "receipt.json"
    native = json.loads(receipt_path.read_bytes())
    native["layer_gate"]["event_count"] += 1
    receipt_path.write_bytes(journal.canonical_json(native).encode())
    with pytest.raises(journal.JournalError, match="semantic digest"):
        vs.register_branch(slice_, staged, {**run, "first": {"receipt": native}}, request_id="register-tampered")


def test_tampered_run_output_is_detected(built, tmp_path):
    slice_ = _copy_slice(built, tmp_path)
    scope = built["runs"]["branch-a"]["scope"]
    state = slice_.run_root / scope["run_id"] / "state.json"
    state.write_bytes(state.read_bytes() + b"\n")
    with pytest.raises(gumas.RunError, match="differs from its receipt"):
        gumas.execute(scope, slice_.engine, slice_.canonrec, slice_.run_root)


def test_nondeterministic_replay_is_refused(built, tmp_path, monkeypatch):
    slice_ = _copy_slice(built, tmp_path)
    scope = built["runs"]["branch-b"]["scope"]
    original = gumas._run_engine

    def drifting(workspace, output, seed, turns):
        original(workspace, output, seed + (1 if turns else 0), turns)

    monkeypatch.setattr(gumas, "_run_engine", drifting)
    with pytest.raises(gumas.RunError):
        gumas.execute(scope, slice_.engine, slice_.canonrec, slice_.run_root, replay=True)


def test_duplicate_chronicle_projection_is_refused(built, tmp_path):
    slice_ = _copy_slice(built, tmp_path)
    staged = built["staged"]["branch-a"]
    original = slice_.requests[f"slice-register-{staged['target']['record_id']}"]
    again = copy.deepcopy(original)
    again["request_id"] = "register-again"
    again["targets"][0]["expected_state"] = slice_.state(staged["target"])
    _refused_without_change(slice_, _resign(slice_, again), journal.JournalError, "already registered")
    CHECK.assertEqual(len(events.chronicle_atoms(journal.read_entries(slice_.journal_path))), 2)


def test_bridge_unavailable_keeps_reads_on_the_exported_history(built, tmp_path):
    slice_ = _copy_slice(built, tmp_path)
    export = journal.read_entries(slice_.journal_path)
    slice_.journal_path.unlink()
    with pytest.raises(sqlite3.OperationalError):
        journal.read_entries(slice_.journal_path)
    restored = tmp_path / "read-only.db"
    journal.rebuild(restored, export, expected_tip=export[-1]["sha256"])
    CHECK.assertEqual(events.chronicle_atoms(journal.read_entries(restored)), built["atoms"])


def _copy_slice(built, tmp_path, *, before_registration=False):
    """Give a negative test its own journal and run directory."""
    source = built["slice"]
    clone = copy.copy(source)
    clone.blobs = dict(source.blobs)
    clone.requests = dict(source.requests)
    clone.results = dict(source.results)
    clone.journal_path = tmp_path / "staging.db"
    entries = journal.read_entries(source.journal_path)
    if before_registration:
        entries = [e for e in entries if e["request"]["operation"] == "create_staging_claim"]
    journal.rebuild(clone.journal_path, copy.deepcopy(entries), expected_tip=entries[-1]["sha256"])
    clone.run_root = tmp_path / "runs"
    shutil.copytree(source.run_root, clone.run_root)
    return clone


@pytest.mark.skipif(not CONTRACT_CANONREC, reason="set CANON_OPS_CONTRACT_CANONREC to a CanonRec clone")
def test_full_slice_passes_the_published_contract_validator(tmp_path):
    repo = intake.CanonRec(Path(CONTRACT_CANONREC))
    with intake.pinned_validator(repo) as validate:
        package = vs.run_slice(tmp_path, validate=validate, contract_repo=Path(CONTRACT_CANONREC))
    CHECK.assertTrue(package["read_models"]["agree"])
    CHECK.assertEqual({r["replay"] for r in package["replay"].values()}, {"REPLAY_MATCH"})
    CHECK.assertFalse(package["promotion_ready_claimed"])
