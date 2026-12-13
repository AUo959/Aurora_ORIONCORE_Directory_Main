"""Tests for the ASM-002A scenario-family compiler and the multi-family split and gate logic."""

from __future__ import annotations

import json
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import List

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
SIM_DIR = REPO_ROOT / "GUMAS_SIM_2.5" / "SIM_ENGINE_OUTPUTS"
FORGE_DIR = REPO_ROOT / "GUMAS_SIM_2.5" / "FORGE__GUMAS_v3.0__2026-02-19"
for _path in (str(SIM_DIR), str(FORGE_DIR), str(REPO_ROOT / "tools")):
    if _path not in sys.path:
        sys.path.insert(0, _path)

import asm_001_generator as generator  # noqa: E402
import asm_scenario_families as families  # noqa: E402
import asm_world_adapter as adapter  # noqa: E402

ASM_001_RECEIPT = REPO_ROOT / "reports/analysis/aurora_llm/asm_001/generation_receipt.json"


def _expect(condition: object, message: object) -> None:
    """Fail the test with message when condition is falsy."""
    if not condition:
        pytest.fail(str(message))


@dataclass(frozen=True)
class _Config:
    """Minimal stand-in for WorldRunConfig: only scenario_family is read by the split code."""

    scenario_family: str


def _result(family: str, marker: float) -> generator.StreamResult:
    """Return a one-turn fake stream whose world signature depends only on marker."""
    episode = {
        "input": {"world_state_before": {"x": marker}},
        "teacher": {"state_delta": {"x": 0.0}},
        "targets": {"event_labels": []},
    }
    return generator.StreamResult(_Config(family), "byte_stable", [(episode, {})])  # type: ignore[arg-type]


def _spec(split: tuple) -> generator.GridSpec:
    """Return a grid spec carrying only a split table."""
    return generator.GridSpec("fake", "0.0.0", (None,), split)


def test_every_family_cites_a_catalog_card_and_its_knob_text() -> None:
    cards = families.load_cards()
    for compiled in families.compile_families():
        card = cards[compiled.source_card_id]
        _expect(compiled.source_handle == card["handle"], compiled.family_id)
        for setting in compiled.settings:
            _expect(setting.card_text == card["knobs"][setting.knob], (compiled.family_id, setting.knob))
            _expect(0.0 <= setting.position <= 1.0, (compiled.family_id, setting))
        record = compiled.record()
        _expect(record["label"] == "generator_choice_not_canon", record["label"])
        _expect(record["unsupported_knobs"] == ["Dominant solver"], record["unsupported_knobs"])


def test_family_ids_are_unique_and_distinct_from_canonical() -> None:
    ids = [compiled.family_id for compiled in families.compile_families()]
    _expect(len(set(ids)) == len(ids) == 3, ids)
    _expect(adapter.SCENARIO_FAMILY not in ids, "compiled family reuses the canonical id")


def test_unmapped_knob_is_rejected() -> None:
    state = families.compile_families()[0].build_state(42)
    with pytest.raises(ValueError):
        families.apply_positions(state, {"Dominant solver": 0.5})


def test_family_states_differ_and_stay_in_bounds() -> None:
    vectors = []
    for compiled in families.compile_families():
        state = compiled.build_state(42)
        values = [
            getattr(faction, name) for faction in state.factions.values() for name in generator.MACRO_FIELDS
        ]
        _expect(all(0.0 <= value <= 1.0 for value in values), compiled.family_id)
        vectors.append(tuple(round(value, 9) for value in values))
    _expect(len(set(vectors)) == len(vectors), "two families compile to the same initial state")


def test_build_state_is_deterministic() -> None:
    compiled = families.compile_families()[1]
    first = adapter.sha256_ref(json.loads(json.dumps(compiled.record())))
    second = adapter.sha256_ref(json.loads(json.dumps(families.compile_families()[1].record())))
    _expect(first == second, "family record is not stable")
    a = [f.military_strength for f in compiled.build_state(1042).factions.values()]
    b = [f.military_strength for f in compiled.build_state(1042).factions.values()]
    _expect(a == b, "build_state is not deterministic")


def test_asm_001_grid_hash_is_unchanged_by_the_family_refactor() -> None:
    receipt = json.loads(ASM_001_RECEIPT.read_text(encoding="utf-8"))
    _expect(generator.grid_hash() == receipt["grid_hash"], "ASM-001 grid hash moved")


def test_asm_002a_grid_shape_and_split_table() -> None:
    spec = generator.asm_002a_spec()
    configs = generator.grid_configs(spec)
    _expect(len(configs) == 48, len(configs))
    _expect(len({c.config_hash() for c in configs}) == 48, "config hashes collide")
    split = dict(spec.split_by_family)
    _expect(sorted(split.values()) == ["test", "train", "train", "validation"], split)
    _expect(set(split) == set(spec.family_ids()), "split table does not cover the grid")
    _expect(generator.grid_hash(spec) != generator.grid_hash(), "multi-family grid hash equals ASM-001")


def test_asm_002b_holds_out_two_fresh_core_families() -> None:
    spec = generator.asm_002b_spec()
    configs = generator.grid_configs(spec)
    hashes = {c.config_hash() for c in configs}
    _expect(len(configs) == 72 and len(hashes) == 72, len(configs))
    split = dict(spec.split_by_family)
    _expect(split["l2.scn-0005.summit-that-must-hold"] == "validation", split)
    _expect(split["l2.scn-0009.disaster-with-a-human-cause"] == "test", split)
    _expect(sorted(split.values()).count("train") == 4, split)
    old = {c.config_hash() for c in generator.grid_configs(generator.asm_002a_spec())}
    _expect(old <= hashes, "asm-002a streams changed inside asm-002b")


def test_asm_002c_tests_on_a_fresh_family_and_trains_on_seen_ones() -> None:
    spec = generator.asm_002c_spec()
    configs = generator.grid_configs(spec)
    hashes = {c.config_hash() for c in configs}
    _expect(len(configs) == 84 and len(hashes) == 84, len(configs))
    split = dict(spec.split_by_family)
    _expect(split["l2.scn-0006.infiltration-test"] == "test", split)
    _expect(split["l2.scn-0005.summit-that-must-hold"] == "validation", split)
    _expect(split["l2.scn-0009.disaster-with-a-human-cause"] == "train", split)
    _expect(sorted(split.values()).count("train") == 5, split)
    old = {c.config_hash() for c in generator.grid_configs(generator.asm_002b_spec())}
    _expect(old <= hashes, "asm-002b streams changed inside asm-002c")


def test_split_passes_when_families_hold_distinct_signatures() -> None:
    results: List[generator.StreamResult] = [_result("a", 0.1), _result("b", 0.2), _result("c", 0.3)]
    split = generator.split_assignment(results, _spec((("a", "train"), ("b", "validation"), ("c", "test"))))
    _expect(split["leakage_check"] == "passed", split)
    _expect(split["families"] == {"a": "train", "b": "validation", "c": "test"}, split)


def test_shared_signature_across_splits_is_leakage() -> None:
    results = [_result("a", 0.1), _result("b", 0.2), _result("c", 0.1)]
    split = generator.split_assignment(results, _spec((("a", "train"), ("b", "validation"), ("c", "test"))))
    _expect(split["leakage_check"] == "failed" and split["shared_signatures"] == 1, split)


def test_unassigned_family_fails_the_split() -> None:
    results = [_result("a", 0.1), _result("b", 0.2)]
    split = generator.split_assignment(results, _spec((("a", "train"),)))
    _expect(split["leakage_check"] == "failed" and split["unassigned_families"] == ["b"], split)


def test_single_effective_family_does_not_run_the_split() -> None:
    results = [_result("a", 0.1), _result("b", 0.1)]
    _expect(generator.effective_family_count(results) == 1, "identical families must merge")
    split = generator.split_assignment(results, _spec((("a", "train"), ("b", "test"))))
    _expect(split["leakage_check"] == "not_run", split)


def test_g2_needs_leakage_pass_records_and_license_ref() -> None:
    passed = {"leakage_check": "passed"}
    _expect(generator._g2_status(generator.GateInputs(True, {}, passed, None)) == "not_run", "no license")
    _expect(generator._g2_status(generator.GateInputs(False, {}, passed, "ref")) == "not_run", "invalid records")
    _expect(generator._g2_status(generator.GateInputs(True, {}, passed, "ref")) == "passed", "all inputs")
    failed = {"leakage_check": "failed"}
    _expect(generator._g2_status(generator.GateInputs(True, {}, failed, "ref")) == "failed", "leakage")


COMMITTED_002A = REPO_ROOT / "reports/analysis/aurora_llm/asm_002a"


def _committed(name: str) -> dict:
    """Return a committed ASM-002A JSON artifact."""
    return json.loads((COMMITTED_002A / name).read_text(encoding="utf-8"))


def test_committed_asm_002a_receipt_passes_g1_and_g15_with_a_clean_split() -> None:
    receipt = _committed("generation_receipt.json")
    gates = {gate["id"]: gate["status"] for gate in receipt["quality_gates"]}
    _expect(gates["G1"] == "passed" and gates["G1.5"] == "passed", gates)
    _expect(gates["G2"] == "passed", gates)
    manifest = _committed("dataset_manifest.json")
    _expect(manifest["status"] == "frozen" and manifest["governance"]["licenses_resolved"] is True, "seal")
    _expect(manifest["governance"]["public_release_eligible"] is False, "release flag")
    _expect(receipt["generator_paths_clean"] is True and receipt["training_authorized"] is False, "flags")
    _expect(len(receipt["streams"]) == 48, len(receipt["streams"]))
    _expect({s["replay_classification"] for s in receipt["streams"]} == {"byte_stable"}, "replay")
    _expect(receipt["split"]["leakage_check"] == "passed", receipt["split"])
    _expect(receipt["grid_hash"] == generator.grid_hash(generator.asm_002a_spec()), "grid hash drifted from code")


def test_committed_counterfactuals_diverge_at_the_intervention_turn() -> None:
    pairs = _committed("generation_receipt.json")["counterfactual_pairs"]
    _expect(len(pairs) == 8, pairs)
    _expect({pair["first_divergent_turn"] for pair in pairs} == {5}, pairs)


def test_committed_report_and_baselines_match_the_manifest() -> None:
    manifest = _committed("dataset_manifest.json")
    report = _committed("teacher_sufficiency_report.json")
    baselines = _committed("baseline_report.json")
    _expect(report["scenario_diversity"]["effective_family_count"] == 4, report["scenario_diversity"])
    shard = next(a for a in manifest["artifacts"] if a["path"].endswith("episodes.jsonl"))
    _expect(baselines["episode_shard_sha256"] == shard["sha256"], "baseline report scored another shard")
    _expect(baselines["quality_gate"]["status"] == "not_run", baselines["quality_gate"])
    _expect(baselines["split_sizes"] == {"test": 240, "train": 480, "validation": 240}, baselines["split_sizes"])
    for artifact in manifest["artifacts"]:
        _expect(not (REPO_ROOT / artifact["path"]).exists(), f"{artifact['path']} is in the repo")
