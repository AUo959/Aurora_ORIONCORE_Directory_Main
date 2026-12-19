"""Tests for the frozen run-4 rollout runner (plan step C): self-fed rollouts and one-step plumbing."""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Any, Dict

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT / "tools") not in sys.path:
    sys.path.insert(0, str(REPO_ROOT / "tools"))

np = pytest.importorskip("numpy")

import asm_run1_features as feats  # noqa: E402
import asm_run1_train as run1  # noqa: E402
import asm_run2_model as model  # noqa: E402
import asm_run4_events as events  # noqa: E402
import asm_run4_rollout as runner  # noqa: E402

PATH = "/factions/f1/military_strength"
STEP = 0.01


def _expect(condition: object, message: object) -> None:
    """Fail the test with message when condition is falsy."""
    if not condition:
        pytest.fail(str(message))


def _frozen() -> runner.Frozen:
    """Return a stand-in frozen model: the residual adds STEP to the persistence increment; clash odds 0.7."""
    vocab = feats.Vocabulary((PATH, "/factions/f1/trust_scores/f2"), (PATH,), ("clash",), ())
    width = vocab.feature_width()
    ridge = run1.RidgeModel(np.zeros(width), np.ones(width), np.zeros((width, 2)), np.array([STEP, 0.0]), 1.0)
    gates = {group: "residual" for group in model.path_groups(vocab)}
    odds = run1.RidgeModel(np.zeros(width), np.ones(width), np.zeros((width, 1)), np.array([0.7]), 1.0)
    return runner.Frozen(ridge, gates, events.OddsHead(odds, ("clash",), 1.0, 0.5), vocab)


def _state(value: float) -> Dict[str, Any]:
    """Return a minimal world slice."""
    return {"factions": {"f1": {"military_strength": value, "trust_scores": {"f2": 0.5}}}}


def _inputs() -> Dict[str, Any]:
    """Return rollout inputs for a five-turn stream with a mediation at turn 3."""
    interventions = {str(t): {"intervention_id": f"none.t{t:02d}", "intervention_type": "gumas.none", "payload": {}}
                     for t in range(1, 6)}
    interventions["3"] = {"intervention_id": "mediation", "intervention_type": "gumas.mediation", "payload": {}}
    return {"stream_id": "asm.episode.fx.w1", "initial_world_state": _state(0.2), "turns": [1, 2, 3, 4, 5],
            "interventions": interventions}


def test_rollout_feeds_the_model_its_own_previous_increments() -> None:
    records = runner.rollout_stream(_frozen(), _inputs())
    values = [op["value"] for r in records for op in r["state_delta"]]
    _expect(values == pytest.approx([STEP * k for k in range(1, 6)]), values)
    _expect(all(r["event_labels"] == ["clash"] and r["event_probabilities"] == {"clash": 0.7} for r in records),
            records[0])
    _expect([r["step"] for r in records] == [1, 2, 3, 4, 5] and records[0]["variant"] == "factual", records)


def test_counterfactual_swaps_only_the_scheduled_intervention() -> None:
    _expect(runner._no_op({"intervention_type": "gumas.mediation"}, 3)["intervention_type"] == "gumas.none", "swap")
    keep = {"intervention_id": "none.t02", "intervention_type": "gumas.none", "payload": {}}
    _expect(runner._no_op(keep, 2) is keep, "no-op records are kept")
    records = runner.rollout_stream(_frozen(), _inputs(), counterfactual=True)
    _expect(all(r["variant"] == "counterfactual" for r in records), records[0])
    # Run-1 features flag an intervention by truthiness, and the no-op record is truthy, so run 4 cannot tell the
    # two worlds apart: its counterfactual rollout equals the factual one (a reported G4 finding, not a runner bug).
    factual = runner.rollout_stream(_frozen(), _inputs())
    _expect([r["state_delta"] for r in records] == [r["state_delta"] for r in factual], "identical features")


def test_one_step_uses_teacher_persistence_features() -> None:
    episodes = []
    for turn in (1, 2):
        episodes.append({
            "episode_id": f"asm.episode.fx.w1.t{turn:02d}",
            "scenario": {"scenario_family": "fx", "turn_index": turn, "total_turns": 2},
            "input": {"world_state_before": _state(0.2 + 0.05 * (turn - 1)), "intervention": {"intervention_id": "x"}},
            "targets": {"state_delta": [{"op": "increment", "path": PATH, "value": 0.05}], "event_labels": [],
                        "belief_delta_summary": {"k": 1.0}, "probability_targets": []},
        })
    preds = runner.one_step_predictions(_frozen(), episodes)
    second = preds["asm.episode.fx.w1.t02"]
    _expect(second["state_delta"][0]["value"] == pytest.approx(0.05 + STEP), second)
    _expect(second["belief_delta_summary"] == {} and second["event_probabilities"] == {"clash": 0.7}, second)


def test_frozen_hash_check_refuses_a_different_checkpoint(tmp_path: Path) -> None:
    path = tmp_path / "checkpoint.npz"
    path.write_bytes(b"not the run-4 checkpoint")
    with pytest.raises(ValueError):
        runner._check(path, "775c644d")


def test_frozen_loader_refuses_state_gates_that_differ_from_provenance(tmp_path: Path, monkeypatch) -> None:
    monkeypatch.setattr(runner, "_check", lambda path, expected: None)
    np.savez(tmp_path / "checkpoint.npz", mean=np.zeros(1), scale=np.ones(1), weights=np.zeros((1, 1)),
             intercept=np.zeros(1))
    (tmp_path / "gates.json").write_text('{"state": {"technology": "zero"}}', encoding="utf-8")
    provenance = {"checkpoint_sha256": "x", "selected_alpha": 1.0, "gates": {"state": {"technology": "residual"}}}
    with pytest.raises(ValueError):
        runner.load_frozen(tmp_path, _frozen().vocab, provenance)
