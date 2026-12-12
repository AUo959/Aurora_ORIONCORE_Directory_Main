"""Tests for the ASM run diagnostics breakdown."""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Any, Dict, List

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import asm_run_diagnostics as diag  # noqa: E402


def _expect(condition: object, message: object) -> None:
    """Fail the test with message when condition is falsy."""
    if not condition:
        raise AssertionError(message)


def _episode(ops: List[Dict[str, Any]]) -> Dict[str, Any]:
    before = {"factions": {"a": {"power": 1.0, "wealth": 2.0}}, "turn": 3.0}
    return {"episode_id": "s.t01", "input": {"world_state_before": before}, "targets": {"state_delta": ops}}


def _inc(path: str, value: float) -> Dict[str, Any]:
    return {"op": "increment", "path": path, "value": value}


def test_field_group_folds_named_entities() -> None:
    """Fold the entity key so one field across factions is one group."""
    _expect(diag.field_group("/factions/union/economic_strength") == "/factions/*/economic_strength", "group")
    _expect(diag.field_group("/turn") == "/turn", "top-level leaf kept")
    _expect(diag.field_group("/log/3") == "/log/*", "list index folded")


def test_tally_splits_changed_and_unchanged_error() -> None:
    """Attribute error on changed leaves and spurious error on unchanged ones, weighted by leaf count."""
    episode = _episode([_inc("/factions/a/power", 0.3)])
    prediction = {"state_delta": [_inc("/factions/a/power", 0.1), _inc("/factions/a/wealth", 0.3)]}
    tally = diag.GroupTally()
    diag.tally_episode(tally, episode, prediction)
    summary = diag.summarize(tally)
    _expect(abs(summary["mae_from_changed_leaves"] - 0.2 / 3) < 1e-6, summary)
    _expect(abs(summary["mae_from_unchanged_leaves"] - 0.3 / 3) < 1e-6, summary)
    _expect(summary["mean_predicted_ops"] == 2 and summary["mean_true_ops"] == 1, summary)


def test_unappliable_prediction_is_skipped() -> None:
    """Count a prediction that cannot be applied as skipped, not as error."""
    tally = diag.GroupTally()
    diag.tally_episode(tally, _episode([]), {"state_delta": [_inc("/missing/leaf", 1.0)]})
    _expect(tally.skipped == 1 and tally.episodes == 0, tally)


def test_added_subtree_leaves_count_as_changed() -> None:
    """Treat every leaf of a subtree the teacher adds as changed, not unchanged."""
    episode = _episode([{"op": "add", "path": "/factions/b", "value": {"power": 0.4}}])
    tally = diag.GroupTally()
    diag.tally_episode(tally, episode, {"state_delta": []})
    summary = diag.summarize(tally)
    _expect(summary["mae_from_unchanged_leaves"] == 0.0, summary)
    _expect(abs(summary["mae_from_changed_leaves"] - 0.4 / 4) < 1e-6, summary)
