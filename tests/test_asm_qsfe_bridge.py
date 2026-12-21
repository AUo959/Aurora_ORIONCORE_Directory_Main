"""Tests for the ASM-002 QSFE bridge: real QSFE traces feeding the GUMAS world adapter."""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path
from typing import Optional

import pytest

jsonschema = pytest.importorskip("jsonschema")

REPO_ROOT = Path(__file__).resolve().parents[1]
SIM_DIR = REPO_ROOT / "GUMAS_SIM_2.5" / "SIM_ENGINE_OUTPUTS"
FORGE_DIR = REPO_ROOT / "GUMAS_SIM_2.5" / "FORGE__GUMAS_v3.0__2026-02-19"
for _path in (str(SIM_DIR), str(FORGE_DIR)):
    if _path not in sys.path:
        sys.path.insert(0, _path)

import asm_qsfe_bridge as bridge  # noqa: E402
import asm_world_adapter as adapter  # noqa: E402

EPISODE_SCHEMA = json.loads(
    (REPO_ROOT / "catalog/schemas/aurora_state_episode_v2.schema.json").read_text(encoding="utf-8")
)
TRACE_SCHEMA = json.loads(
    (REPO_ROOT / "catalog/schemas/aurora_epistemic_trace_v2.schema.json").read_text(encoding="utf-8")
)
CREATED_AT = "2026-12-09T00:00:00Z"
RECEIPT = REPO_ROOT / "reports/analysis/aurora_llm/ASM_002_QSFE_BRIDGE_RECEIPT__2026-12-09.json"


def _expect(condition: object, message: object) -> None:
    """Fail the test with message when condition is falsy."""
    if not condition:
        pytest.fail(str(message))


def _validator(schema: dict):
    """Return a Draft 2020-12 validator with format checks."""
    return jsonschema.Draft202012Validator(schema, format_checker=jsonschema.FormatChecker())


def _errors(schema: dict, record: dict) -> list:
    """Return the schema error messages for record."""
    return [error.message for error in _validator(schema).iter_errors(record)]


def _group(group_id: str, count: int, mean: float, variance: float) -> dict:
    """Return one aggregate belief group."""
    return {"group_id": group_id, "member_count": count, "belief_mean": mean, "belief_variance": variance}


# --------------------------------------------------------------------------- pure (no CloudBank)


def test_belief_delta_summary_follows_d3_pooled_rule() -> None:
    trace = {
        "snapshots": [
            {"round": 1, "aggregate_beliefs": [_group("A:x", 3, 0.6, 0.02), _group("B:y", 1, 0.2, 0.0)]},
            {"round": 0, "aggregate_beliefs": [_group("A:x", 3, 0.5, 0.04), _group("B:y", 1, 0.5, 0.01)]},
        ]
    }
    summary = bridge.belief_delta_summary(trace)
    # Round 0: mean 0.5, pooled var (3*0.04 + 1*0.01)/4 = 0.0325. Round 1: mean 0.5,
    # pooled var (3*(0.02+0.01) + 1*(0.0+0.09))/4 = 0.045.
    expected = {
        "A:x.belief_mean_delta": 0.1,
        "A:x.belief_variance_delta": -0.02,
        "B:y.belief_mean_delta": -0.3,
        "B:y.belief_variance_delta": -0.01,
        "all.belief_mean_delta": 0.0,
        "all.belief_variance_delta": 0.0125,
    }
    _expect(summary == expected, summary)
    _expect(list(summary) == sorted(summary), "keys must be sorted")


def test_belief_delta_summary_rejects_group_drift() -> None:
    trace = {
        "snapshots": [
            {"round": 0, "aggregate_beliefs": [_group("A:x", 1, 0.5, 0.0)]},
            {"round": 1, "aggregate_beliefs": [_group("B:y", 1, 0.5, 0.0)]},
        ]
    }
    with pytest.raises(ValueError):
        bridge.belief_delta_summary(trace)


def test_probability_targets_use_tier_and_scenario_ids() -> None:
    trace = {
        "forecast": {
            "outcomes": [
                {"label": "tier2:Alternative", "probability": 0.25},
                {"label": "tier1:Primary", "probability": 0.6500000001},
            ]
        }
    }
    targets = bridge.probability_targets(trace, "gumas_canonical_v1")
    _expect(
        targets
        == (
            {"target_id": "qsfe.tier1.gumas_canonical_v1", "probability": 0.65},
            {"target_id": "qsfe.tier2.gumas_canonical_v1", "probability": 0.25},
        ),
        targets,
    )


def test_hidden_path_leaks_catch_equal_parent_and_child_paths() -> None:
    fragments = [
        {"fragment_id": "f1", "paths": ["/factions/a/reputation"]},
        {"fragment_id": "f2", "paths": ["/treaties"]},
        {"fragment_id": "f3", "paths": ["/conflicts/c1/phase"]},
    ]
    leaks = bridge.hidden_path_leaks(fragments, ["/factions/a", "/treaties/t1/phase"])
    _expect(leaks == ["f1:/factions/a/reputation", "f2:/treaties"], leaks)
    _expect(bridge.hidden_path_leaks(fragments, ["/factions/ab"]) == [], "prefix match must respect tokens")


def test_asm_001_declares_three_distinct_masks() -> None:
    _expect(len(bridge.ASM_001_MASKS) == 3, "contract first_slice.evidence_mask_count is 3")
    _expect(len({mask.mask_id for mask in bridge.ASM_001_MASKS}) == 3, "mask ids must be unique")


def test_committed_receipt_records_three_byte_stable_valid_masks() -> None:
    text = RECEIPT.read_text(encoding="utf-8")
    receipt = json.loads(text)
    _expect("/Users/" not in text and "/home/" not in text, "receipt must not carry home-folder paths")
    _expect(receipt["training_authorized"] is False, "training is not authorized")
    revisions = receipt["source_revisions"]
    _expect(revisions[bridge.CLOUDBANK_REPOSITORY] == receipt["cloudbank_revision"], "CloudBank revision")
    _expect(len(revisions[bridge.ROOT_REPOSITORY]) == 40, "root revision is a full SHA (ASM-INV-005)")
    _expect(receipt["generator_paths_clean"] is True, "receipt must come from committed generator code")
    _expect([item["mask_id"] for item in receipt["masks"]] == [m.mask_id for m in bridge.ASM_001_MASKS], "masks")
    for item in receipt["masks"]:
        _expect(item["replay_classification"] == "byte_stable", item["mask_id"])
        _expect(item["episodes_schema_valid"] == item["traces_schema_valid"] == item["turns"] == 20, item["mask_id"])
        _expect(len(set(item["turn_digests"])) == 20, "one distinct digest per turn")


# --------------------------------------------------------------------------- real QSFE (CloudBank checkout)


def _cloudbank() -> Optional[Path]:
    """Return a CloudBank checkout with the ASM-003 export, or None."""
    candidates = [os.environ.get("AURORA_CLOUDBANK_PATH", ""), REPO_ROOT / bridge.REGISTRY_CLOUDBANK_PATH]
    candidates.append(REPO_ROOT.parent / "aurora-cloudbank-symbolic")
    for candidate in candidates:
        if candidate and (Path(candidate) / "modules/qgia/asm_trace.py").is_file():
            return Path(candidate)
    return None


@pytest.fixture(scope="module")
def api():
    """Load the QSFE export from the CloudBank checkout, or skip."""
    root = _cloudbank()
    if root is None:
        pytest.skip("no CloudBank checkout with modules/qgia/asm_trace.py (set AURORA_CLOUDBANK_PATH)")
    pytest.importorskip("numpy")
    pytest.importorskip("pydantic")
    return bridge.load_qsfe(root)


def _config(mask: adapter.EvidenceMask, epistemic_seed: int = 2201) -> adapter.WorldRunConfig:
    return bridge.asm_001_config(mask, epistemic_seed)


def _options(api) -> bridge.StreamOptions:
    return bridge.StreamOptions(
        source_revisions=bridge.source_revisions(api),
        created_at=CREATED_AT,
        episode_validator=lambda record: not _errors(EPISODE_SCHEMA, record),
        trace_validator=lambda record: not _errors(TRACE_SCHEMA, record),
    )


@pytest.fixture(scope="module")
def streams(api) -> dict:
    """Generate the classified 20-turn stream once per ASM-001 mask."""
    return {
        mask.mask_id: bridge.generate_classified_stream(_config(mask), api, _options(api))
        for mask in bridge.ASM_001_MASKS
    }


def test_every_mask_yields_schema_valid_linked_records(api, streams: dict) -> None:
    for mask_id, (_, pairs) in streams.items():
        _expect(len(pairs) == 20, f"{mask_id}: 20 turns")
        for episode, trace in pairs:
            _expect(_errors(EPISODE_SCHEMA, episode) == [], (mask_id, episode["episode_id"]))
            _expect(_errors(TRACE_SCHEMA, trace) == [], (mask_id, trace["trace_id"]))
            _expect(episode["validation"]["schema_valid"] and trace["validation"]["schema_valid"], mask_id)
            _expect(episode["teacher"]["epistemic_trace_ref"] == trace["trace_id"], "episode -> trace link")
            _expect(trace["episode_id"] == episode["episode_id"], "trace -> episode link")
            _expect(trace["producer"]["repository_revision"] == api.revision, "CloudBank revision recorded")
            revisions = episode["provenance"]["source_revisions"]
            _expect(set(revisions) == {bridge.ROOT_REPOSITORY, bridge.CLOUDBANK_REPOSITORY}, revisions)
            _expect(episode["provenance"]["generator_versions"]["qsfe"] == api.version, "QSFE version recorded")


def test_replay_is_byte_stable_for_every_mask(streams: dict) -> None:
    for mask_id, (classification, pairs) in streams.items():
        _expect(classification == "byte_stable", (mask_id, classification))
        for episode, trace in pairs:
            _expect(episode["validation"]["replay_classification"] == "byte_stable", episode["episode_id"])
            _expect(trace["validation"]["replay_classification"] == "byte_stable", trace["trace_id"])


def test_trace_mask_matches_episode_and_hides_paths_from_evidence(streams: dict) -> None:
    for mask_id, (_, pairs) in streams.items():
        for episode, trace in pairs:
            view, mask = episode["input"]["observation_view"], trace["observation_mask"]
            _expect(mask["mask_id"] == view["mask_id"] == mask_id, "mask ids agree")
            _expect(mask["evidence_refs"] == view["evidence_refs"], "trace refs are the episode refs")
            hidden = mask["hidden_state_paths"]
            leaked = [ref for ref in view["evidence_refs"] if ref.split(":", 1)[1] in hidden]
            _expect(leaked == [], (mask_id, leaked[:3]))


def test_targets_come_from_the_trace(streams: dict) -> None:
    _, pairs = streams["mask-full"]
    for episode, trace in pairs:
        targets = episode["targets"]
        _expect(targets["belief_delta_summary"] == bridge.belief_delta_summary(trace), episode["episode_id"])
        ids = [item["target_id"] for item in targets["probability_targets"]]
        _expect(ids == [f"qsfe.tier{k}.gumas_canonical_v1" for k in (1, 2, 3)], ids)
        _expect("all.belief_mean_delta" in targets["belief_delta_summary"], "pooled keys present")


def test_masks_change_the_teacher_beliefs(streams: dict) -> None:
    summaries = {
        mask_id: [episode["targets"]["belief_delta_summary"] for episode, _ in pairs]
        for mask_id, (_, pairs) in streams.items()
    }
    _expect(len({json.dumps(value, sort_keys=True) for value in summaries.values()}) == 3, "masks must differ")


def test_epistemic_seed_is_recorded_and_moves_the_fingerprint(api, streams: dict) -> None:
    episode, trace = streams["mask-full"][1][0]
    _expect(episode["provenance"]["realized_seed_bundle"]["epistemic"] == 2201, "realized epistemic seed")
    _expect(trace["producer"]["seed"] == 2201, "QSFE network seed")
    _expect(episode["validation"]["seed_consistency"] == "matched", episode["validation"]["seed_validation_detail"])
    other = bridge.generate_stream(_config(bridge.ASM_001_MASKS[0], epistemic_seed=2202), api, _options(api))
    fingerprint = episode["provenance"]["post_initialization_rng_state_fingerprint"]
    _expect(other[0][0]["provenance"]["post_initialization_rng_state_fingerprint"] != fingerprint, "seed moves RNG")


def test_load_qsfe_rejects_a_checkout_without_the_export(tmp_path: Path) -> None:
    with pytest.raises(FileNotFoundError):
        bridge.load_qsfe(tmp_path)


def test_stream_reproduces_the_committed_receipt(api, streams: dict) -> None:
    receipt = json.loads(RECEIPT.read_text(encoding="utf-8"))
    if api.revision != receipt["cloudbank_revision"]:
        pytest.skip(f"receipt is for CloudBank {receipt['cloudbank_revision'][:8]}, checkout is {api.revision[:8]}")
    for expected in receipt["masks"]:
        mask = next(m for m in bridge.ASM_001_MASKS if m.mask_id == expected["mask_id"])
        classification, pairs = streams[mask.mask_id]
        actual = bridge.mask_receipt(_config(mask), classification, pairs)
        _expect(actual == expected, f"{mask.mask_id} drifted from the committed receipt")
