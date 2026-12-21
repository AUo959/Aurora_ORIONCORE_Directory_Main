"""Tests for tools/asm_run5_design_checks.py (run-5 design evidence; no model)."""

from __future__ import annotations

import sys
from pathlib import Path
from unittest import TestCase

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))

import asm_run5_design_checks as checks  # noqa: E402

CHECK = TestCase()


def _episode(turn, tech_before, tech_after, labels, intervention_type="gumas.none"):
    return {
        "episode_id": f"s.t{turn:02d}",
        "scenario": {"turn_index": turn},
        "input": {"world_state_before": {"factions": {"a": {"technology_level": tech_before}}},
                  "intervention": {"intervention_type": intervention_type}},
        "teacher": {"world_state_after": {"factions": {"a": {"technology_level": tech_after}}}},
        "targets": {"state_delta": [{"op": "increment", "path": "/factions/a/technology_level",
                                     "value": round(tech_after - tech_before, 6)}],
                    "event_labels": labels},
    }


def _stream():
    techs = [0.6, 0.8, 1.0] + [1.0] * 18
    eps = [_episode(t + 1, techs[t], techs[t + 1], ["a"] if t % 2 else ["b"],
                    "gumas.mediation_offer" if t == 4 else "gumas.none") for t in range(20)]
    return {"s": eps}


def test_intervention_flag_separates_the_no_op():
    report = checks.intervention_check(_stream()["s"])
    CHECK.assertEqual((report["run1_flag_on"], report["proposed_flag_on"]), (20, 1))


def test_clamp_keeps_the_proxy_in_bounds():
    report = checks.bounds_check(_stream())
    CHECK.assertEqual(report["unclamped"]["h20"]["streams_out_of_bounds"], 1)
    CHECK.assertEqual(report["clamped"]["h20"]["streams_out_of_bounds"], 0)
    CHECK.assertEqual(report["clamped"]["h20"]["field_mae"], 0.0)


def test_alternating_labels_are_predictable_from_the_previous_turn():
    report = checks.event_check(_stream())
    CHECK.assertLess(report["brier_given_true_previous_labels"], report["brier_unconditional"])
    CHECK.assertEqual(report["labels"], 2)
