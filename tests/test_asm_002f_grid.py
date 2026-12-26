"""Tests for the ASM-002F evaluation-only grid (fresh SCN-0708 family for run 5)."""

from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
SIM_DIR = REPO_ROOT / "GUMAS_SIM_2.5" / "SIM_ENGINE_OUTPUTS"
FORGE_DIR = REPO_ROOT / "GUMAS_SIM_2.5" / "FORGE__GUMAS_v3.0__2026-02-19"
for _path in (str(SIM_DIR), str(FORGE_DIR), str(REPO_ROOT / "tools")):
    if _path not in sys.path:
        sys.path.insert(0, _path)

import asm_001_generator as generator  # noqa: E402
import asm_002d_grid as grid_002d  # noqa: E402
import asm_002e_grid as grid_002e  # noqa: E402
import asm_002f_grid as grid  # noqa: E402
import asm_evaluation_split as evaluation  # noqa: E402
import asm_scenario_families as families  # noqa: E402
import asm_world_adapter as adapter  # noqa: E402


def _expect(condition: object, message: object) -> None:
    """Fail the test with message when condition is falsy."""
    if not condition:
        pytest.fail(str(message))


def test_asm_002f_is_one_unseen_test_family_on_the_asm_002d_seeds() -> None:
    """The grid is SCN-0708 only, all test, on the asm-002d seeds, and reuses no earlier family."""
    spec = grid.spec()
    _expect(spec.family_ids() == ["l2.scn-0708.one-vs-many-selves"], spec.family_ids())
    _expect(all(role == "test" for _, role in spec.split_by_family), spec.split_by_family)
    _expect(spec.world_seeds == grid_002d.WORLD_SEEDS and spec.masks == grid_002d.MASKS, "asm-002d seeds and mask")
    _expect(len(generator.grid_configs(spec)) == 50, "50 streams")
    seen = set(grid_002d.spec().family_ids()) | set(grid_002e.spec().family_ids())
    _expect(not seen & set(spec.family_ids()), "no earlier family is reused")


def test_earlier_grid_hashes_are_unchanged_by_the_additive_family() -> None:
    """Adding SCN-0708 leaves the asm-002d and asm-002e grid hashes as sealed."""
    for name, spec in (("asm_002d", grid_002d.spec()), ("asm_002e", grid_002e.spec())):
        receipt = json.loads((REPO_ROOT / f"reports/analysis/aurora_llm/{name}/generation_receipt.json").read_text())
        _expect(generator.grid_hash(spec) == receipt["grid_hash"], f"{name} grid hash moved")


def test_scn_0708_does_not_compile_to_the_canonical_world() -> None:
    """The family's worlds differ from gumas_canonical_v1 (not the identity transform)."""
    family = families.compile_families(families.ASM_002F_EVALUATION)[0]
    canonical = families.build_default_scenario(scenario_id="probe", seed=10000)
    _expect(adapter.world_slice(family.build_state(10000)) != adapter.world_slice(canonical), "identity transform")


def _reference() -> dict:
    """Return the asm-002d reference record used by the evaluation-only split (two seeds, for speed)."""
    seeds, mask = grid_002d.WORLD_SEEDS[:2], grid_002d.MASKS[0]
    signatures = evaluation.grid_signatures(grid_002d.spec().families, seeds, mask)
    return {"name": "asm-002d", "grid_hash": "sha256:test", "signatures": signatures}


def test_asm_002f_split_passes_the_evaluation_only_leakage_check() -> None:
    """SCN-0708 is all test, a new id, and shares no start world with any asm-002d family."""
    spec = grid.spec()
    split = generator.evaluation_split_assignment(spec)
    _expect(split["leakage_check"] == "passed", split)
    _expect(split["rule"] == evaluation.RULE and split["reference_grid"] == "asm-002d", split)
    _expect(split["reference_grid_hash"] == generator.grid_hash(grid_002d.spec()), "reference hash")
    unreferenced = generator.replace(spec, evaluation_reference=None)
    _expect(generator.grid_hash(spec) != generator.grid_hash(unreferenced), "the reference enters the grid hash")


def test_evaluation_only_split_fails_on_a_reused_start_world() -> None:
    """A family that starts from the canonical training world (the SCN-0001 case) fails the check."""
    reference = _reference()
    evaluated = {"l2.probe.identity": reference["signatures"][adapter.SCENARIO_FAMILY]}
    split = evaluation.evaluation_split([("l2.probe.identity", "test")], evaluated, reference)
    _expect(split["leakage_check"] == "failed", split)
    _expect(split["start_world_overlaps"] == {"l2.probe.identity": [adapter.SCENARIO_FAMILY]}, split)


def test_evaluation_only_split_fails_on_a_non_test_family_or_a_reused_id() -> None:
    """A train or validation role, or a family id already in the reference grid, fails the check."""
    reference = _reference()
    family = families.compile_families(families.ASM_002F_EVALUATION)[0]
    ours = evaluation.start_signatures(family, grid_002d.WORLD_SEEDS[:2], grid_002d.MASKS[0])
    split = evaluation.evaluation_split([(family.family_id, "validation")], {family.family_id: ours}, reference)
    _expect(split["leakage_check"] == "failed" and split["non_test_families"] == [family.family_id], split)
    reused = "l2.scn-0010.oath-vs-outcome"
    split = evaluation.evaluation_split([(reused, "test")], {reused: ours}, reference)
    _expect(split["leakage_check"] == "failed" and split["family_ids_in_reference"] == [reused], split)


def test_evaluation_only_grid_reports_diversity_as_not_evaluated() -> None:
    """Scenario diversity is a training-data requirement, so an evaluation-only grid reports not_evaluated."""
    section = generator._diversity([], grid.spec())
    _expect(section["status"] == "not_evaluated" and section["evaluation_only_reference"] == "asm-002d", section)
    _expect(generator._diversity([], grid_002e.spec())["status"] == "failed", "in-grid rule unchanged")


def _report_schema_errors(report: dict) -> list:
    """Return the schema errors of a teacher report against the v2 schema."""
    import jsonschema

    path = REPO_ROOT / "catalog/schemas/aurora_teacher_sufficiency_report_v2.schema.json"
    validator = jsonschema.Draft202012Validator(json.loads(path.read_text(encoding="utf-8")))
    return [error.message for error in validator.iter_errors(report)]


def test_sealed_asm_002f_report_is_schema_valid() -> None:
    """The sealed evaluation-only report passes the v2 schema with its reference recorded."""
    path = REPO_ROOT / "reports/analysis/aurora_llm/asm_002f/teacher_sufficiency_report.json"
    report = json.loads(path.read_text(encoding="utf-8"))
    _expect(report["scenario_diversity"].get("evaluation_only_reference") == "asm-002d", report["scenario_diversity"])
    _expect(not _report_schema_errors(report), _report_schema_errors(report))


def test_schema_still_requires_diversity_for_a_passed_training_report() -> None:
    """A passed report with diversity not_evaluated and no evaluation-only reference is schema-invalid."""
    path = REPO_ROOT / "reports/analysis/aurora_llm/asm_002f/teacher_sufficiency_report.json"
    report = json.loads(path.read_text(encoding="utf-8"))
    del report["scenario_diversity"]["evaluation_only_reference"]
    _expect(_report_schema_errors(report), "a passed report without diversity was accepted")
    report["scenario_diversity"]["status"] = "passed"
    _expect(_report_schema_errors(report), "a passed one-family report was accepted")
