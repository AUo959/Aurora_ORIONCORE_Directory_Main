"""Tests for the ASM-001 generator: grid, G1.5 measurements and the committed receipts."""

from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

jsonschema = pytest.importorskip("jsonschema")

REPO_ROOT = Path(__file__).resolve().parents[1]
SIM_DIR = REPO_ROOT / "GUMAS_SIM_2.5" / "SIM_ENGINE_OUTPUTS"
FORGE_DIR = REPO_ROOT / "GUMAS_SIM_2.5" / "FORGE__GUMAS_v3.0__2026-02-19"
for _path in (str(SIM_DIR), str(FORGE_DIR), str(REPO_ROOT / "tools")):
    if _path not in sys.path:
        sys.path.insert(0, _path)

import asm_001_generator as generator  # noqa: E402
import asm_episode_validator as semantic  # noqa: E402

COMMITTED = REPO_ROOT / "reports/analysis/aurora_llm/asm_001"


def _expect(condition: object, message: object) -> None:
    """Fail the test with message when condition is falsy."""
    if not condition:
        pytest.fail(str(message))


def _load(name: str) -> dict:
    """Return a committed ASM-001 JSON artifact."""
    return json.loads((COMMITTED / name).read_text(encoding="utf-8"))


def _schema_errors(schema_name: str, record: dict) -> list:
    """Return schema error messages for record."""
    schema = json.loads((REPO_ROOT / "catalog/schemas" / schema_name).read_text(encoding="utf-8"))
    checker = jsonschema.Draft202012Validator(schema, format_checker=jsonschema.FormatChecker())
    return [error.message for error in checker.iter_errors(record)]


def test_grid_is_the_spec_section_16_shape() -> None:
    configs = generator.grid_configs()
    _expect(len(configs) == 12, len(configs))
    keys = {(c.world_seed, c.epistemic_seed, c.mask.mask_id) for c in configs}
    _expect(len(keys) == 12, "grid streams are not distinct")
    intervention_ids = {tuple(i.intervention_id for i in c.interventions) for c in configs}
    _expect(intervention_ids == {("asm-001.mediation.t05",)}, intervention_ids)


def test_constant_presence_has_zero_entropy() -> None:
    info = generator.event_information([[["a"], ["a"], ["a"]], [["a"], ["a"], ["a"]]])
    _expect(info["joint"] == 0.0 and info["conditional"] == 0.0, info)


def test_alternating_presence_is_predictable_from_previous_turn() -> None:
    info = generator.event_information([[["a"], [], ["a"], []]])
    _expect(info["joint"] == 1.0 and info["conditional"] == 0.0, info)


def test_trajectory_spread_is_mean_range_of_macro_fields() -> None:
    def state(value: float) -> dict:
        fields = {name: value for name in generator.MACRO_FIELDS}
        return {"factions": {"a": fields, "b": fields}}

    observations = generator.trajectory_spread([[state(0.2)], [state(0.5)]])
    _expect(observations == [{"turn": 1, "spread": 0.3}], observations)


def test_schema_invalid_records_fail_the_stream() -> None:
    summary = {
        "turns": 20,
        "episodes_schema_valid": 20,
        "traces_schema_valid": 19,
        "seed_consistency_matched": 20,
        "semantic_rejections": [],
    }
    _expect(not generator.records_valid(summary), "one invalid trace must fail G1")
    _expect(generator.records_valid(dict(summary, traces_schema_valid=20)), "clean stream rejected")


def test_committed_manifest_and_report_are_schema_and_semantically_valid() -> None:
    manifest = _load("dataset_manifest.json")
    report = _load("teacher_sufficiency_report.json")
    _expect(not _schema_errors("aurora_dataset_manifest_v2.schema.json", manifest), "manifest schema")
    _expect(not _schema_errors("aurora_teacher_sufficiency_report_v2.schema.json", report), "report schema")
    _expect(semantic.validate_teacher_report(report) == [], "report semantic")


def test_committed_receipt_records_g1_and_the_expected_g15_failure() -> None:
    receipt = _load("generation_receipt.json")
    gates = {gate["id"]: gate["status"] for gate in receipt["quality_gates"]}
    _expect(gates == {"G0": "passed", "G1": "passed", "G1.5": "failed", "G2": "not_run"}, gates)
    _expect(receipt["training_authorized"] is False, "training flag")
    _expect(receipt["generator_paths_clean"] is True, "receipt generated from uncommitted code")
    _expect(len(receipt["streams"]) == 12, "stream count")
    for stream in receipt["streams"]:
        _expect(stream["replay_classification"] == "byte_stable", stream["episode_key_prefix"])
        _expect(stream["episodes_schema_valid"] == stream["turns"] == stream["traces_schema_valid"] == 20, stream)
        _expect(stream["semantic_rejections"] == [], stream["semantic_rejections"])
    report = _load("teacher_sufficiency_report.json")
    _expect(report["scenario_diversity"]["status"] == "failed", "diversity should fail with one family")


def test_manifest_shards_stay_out_of_git() -> None:
    manifest = _load("dataset_manifest.json")
    for artifact in manifest["artifacts"]:
        _expect(not (REPO_ROOT / artifact["path"]).exists(), f"{artifact['path']} is in the repo")
        _expect(artifact["record_count"] == 240, artifact)
    _expect(manifest["governance"]["public_release_eligible"] is False, "release flag")
