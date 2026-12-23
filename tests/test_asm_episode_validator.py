"""Tests for the ASM semantic validator (root review finding f4)."""

from __future__ import annotations

import copy
import json
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "tools"))

import asm_episode_validator as validator  # noqa: E402

FIXTURES = REPO_ROOT / "tests/fixtures/aurora_state_model"


def _expect(condition: object, message: object) -> None:
    """Fail the test with message when condition is falsy."""
    if not condition:
        pytest.fail(str(message))


def _episode() -> dict:
    """Return a minimal internally consistent episode."""
    before = {"factions": {"a": {"military_strength": 0.5, "trust_scores": {"b": 0.4}}}, "treaties": {}}
    delta = [
        {"op": "increment", "path": "/factions/a/military_strength", "value": 0.1},
        {"op": "set", "path": "/factions/a/trust_scores/b", "value": 0.2},
        {"op": "add", "path": "/treaties/t1", "value": {"active": True}},
    ]
    after = {
        "factions": {"a": {"military_strength": 0.6, "trust_scores": {"b": 0.2}}},
        "treaties": {"t1": {"active": True}},
    }
    events = [
        {"event_id": "e0", "event_type": "gumas.trade_agreement"},
        {"event_id": "e1", "event_type": "gumas.economic_shock"},
    ]
    return {
        "episode_id": "asm.episode.x.t01",
        "authority": "simulation",
        "promotion": {"eligible": False},
        "scenario": {"turn_index": 1, "total_turns": 20},
        "input": {"world_state_before": before},
        "teacher": {
            "world_state_after": after,
            "state_delta": delta,
            "events": events,
            "epistemic_trace_ref": "asm.trace.x.t01",
        },
        "targets": {
            "state_delta": copy.deepcopy(delta),
            "event_labels": ["gumas.economic_shock", "gumas.trade_agreement"],
        },
    }


def _trace() -> dict:
    """Return a trace linked to the minimal episode."""
    return {
        "trace_id": "asm.trace.x.t01",
        "episode_id": "asm.episode.x.t01",
        "authority": "simulation",
        "promotion": {"eligible": False},
    }


def _codes(found: list) -> list:
    """Return the sorted rejection codes."""
    return sorted(r.code for r in found)


def test_consistent_episode_and_trace_pass() -> None:
    _expect(validator.validate_episode(_episode(), _trace()) == [], "consistent record rejected")


def test_after_state_must_equal_before_plus_delta() -> None:
    episode = _episode()
    episode["teacher"]["world_state_after"]["factions"]["a"]["military_strength"] = 0.7
    _expect(_codes(validator.validate_episode(episode)) == ["ASM-V001"], "V001 not raised")


def test_rounding_noise_within_tolerance_passes() -> None:
    episode = _episode()
    episode["teacher"]["world_state_after"]["factions"]["a"]["military_strength"] = 0.600001
    _expect(validator.validate_episode(episode) == [], "6 dp rounding noise rejected")


def test_targets_must_match_teacher() -> None:
    episode = _episode()
    episode["targets"]["state_delta"] = episode["targets"]["state_delta"][:1]
    episode["targets"]["event_labels"] = ["gumas.trade_agreement"]
    _expect(_codes(validator.validate_episode(episode)) == ["ASM-V002", "ASM-V003"], "V002/V003 not raised")


def test_turn_index_beyond_total_turns_is_rejected() -> None:
    episode = _episode()
    episode["scenario"]["turn_index"] = 21
    _expect(_codes(validator.validate_episode(episode)) == ["ASM-V004"], "V004 not raised")


def test_trace_link_and_promotion_are_checked() -> None:
    trace = _trace()
    trace["episode_id"] = "asm.episode.other"
    trace["promotion"]["eligible"] = True
    _expect(_codes(validator.validate_episode(_episode(), trace)) == ["ASM-V005", "ASM-V006"], "V005/V006 not raised")


def test_unapplicable_delta_is_rejected() -> None:
    episode = _episode()
    episode["teacher"]["state_delta"].append({"op": "increment", "path": "/factions/zz/x", "value": 1.0})
    episode["targets"]["state_delta"] = copy.deepcopy(episode["teacher"]["state_delta"])
    _expect(_codes(validator.validate_episode(episode)) == ["ASM-V007"], "V007 not raised")


def _report() -> dict:
    """Return the committed teacher-sufficiency fixture."""
    return json.loads((FIXTURES / "teacher_sufficiency_report_v2.json").read_text(encoding="utf-8"))


def test_fixture_teacher_report_passes() -> None:
    _expect(validator.validate_teacher_report(_report()) == [], "fixture report rejected")


def test_effective_families_cannot_exceed_declared() -> None:
    report = _report()
    report["scenario_diversity"]["effective_family_count"] = 3
    _expect(_codes(validator.validate_teacher_report(report)) == ["ASM-V101"], "V101 not raised")


def test_g15_pass_below_thresholds_is_rejected() -> None:
    report = _report()
    report["gate"]["status"] = "passed"
    report["event_information"].update(conditional_entropy_bits_per_atom=0.01, minimum_conditional_entropy_bits=0.05)
    report["trajectory_spread"].update(observations=[{"turn": 1, "spread": 0.5}], minimum_meaningful_spread=0.02)
    report["scenario_diversity"].update(declared_family_count=2, effective_family_count=2)
    found = validator.validate_teacher_report(report)
    _expect(_codes(found) == ["ASM-V102"] and "conditional_entropy" in found[0].detail, found)


def test_sealed_evaluation_only_report_passes() -> None:
    """The sealed asm-002f report (diversity not_evaluated, one family) passes semantic validation."""
    path = REPO_ROOT / "reports/analysis/aurora_llm/asm_002f/teacher_sufficiency_report.json"
    report = json.loads(path.read_text(encoding="utf-8"))
    _expect(report["scenario_diversity"]["status"] == "not_evaluated", report["scenario_diversity"])
    _expect(validator.validate_teacher_report(report) == [], "evaluation-only report rejected")


def test_training_report_below_diversity_is_still_rejected() -> None:
    """A passed G1.5 with one family and no evaluation-only reference is still ASM-V102."""
    path = REPO_ROOT / "reports/analysis/aurora_llm/asm_002f/teacher_sufficiency_report.json"
    report = json.loads(path.read_text(encoding="utf-8"))
    del report["scenario_diversity"]["evaluation_only_reference"]
    found = validator.validate_teacher_report(report)
    _expect(_codes(found) == ["ASM-V102"] and "effective_family_count" in found[0].detail, found)


def test_every_code_is_documented() -> None:
    source = (REPO_ROOT / "tools/asm_episode_validator.py").read_text(encoding="utf-8")
    for code in validator.CODES:
        _expect(source.count(f'"{code}"') >= 2, f"{code} declared but never raised")
