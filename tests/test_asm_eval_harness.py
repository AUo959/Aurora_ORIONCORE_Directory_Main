"""Tests for the ASM evaluation harness: metrics, trivial baselines, G3 and shard verification."""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any, Dict, List

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT / "tools") not in sys.path:
    sys.path.insert(0, str(REPO_ROOT / "tools"))

import asm_eval_harness as harness  # noqa: E402


def _expect(condition: object, message: object) -> None:
    """Fail the test with message when condition is falsy."""
    if not condition:
        pytest.fail(str(message))


def _episode(family: str, turn: int, value: float, step: float, labels: List[str]) -> Dict[str, Any]:
    """Return a minimal episode: one numeric leaf that moves by step, one label set."""
    return {
        "episode_id": f"asm.episode.{family}.w1.e1.mask-full.c0.t{turn:02d}",
        "scenario": {"scenario_family": family, "turn_index": turn},
        "input": {"world_state_before": {"x": value, "phase": "calm"}},
        "targets": {
            "state_delta": [{"op": "increment", "path": "/x", "value": step}],
            "event_labels": labels,
            "belief_delta_summary": {"k": step},
            "probability_targets": [{"target_id": f"qsfe.tier1.{family}", "probability": 0.6}],
        },
    }


def _stream(family: str, labels: List[str]) -> List[Dict[str, Any]]:
    """Return a three-turn stream with a constant step of 0.1."""
    return [_episode(family, turn, 0.1 * turn, 0.1, labels) for turn in (1, 2, 3)]


def _oracle(episode: Dict[str, Any]) -> Dict[str, Any]:
    """Return the true targets as a prediction."""
    return dict(episode["targets"])


def test_no_change_scores_the_full_step_as_state_error() -> None:
    metrics = harness.evaluate(_stream("a", ["e"]), harness.baseline_predictors([], [])["no_change"])
    _expect(abs(metrics["state_mae"] - 0.1) < 1e-9, metrics)
    _expect(metrics["event_micro_f1"] == 0.0 and metrics["invalid_transition_rate"] == 0.0, metrics)
    _expect(metrics["state_categorical_accuracy"] == 1.0, metrics)


def test_oracle_scores_perfectly() -> None:
    metrics = harness.evaluate(_stream("a", ["e"]), _oracle)
    _expect(metrics["state_mae"] == 0.0 and metrics["event_micro_f1"] == 1.0, metrics)
    _expect(metrics["belief_mae"] == 0.0 and metrics["probability_mae"] == 0.0, metrics)


def test_missing_or_unappliable_prediction_is_invalid() -> None:
    bad = {"state_delta": [{"op": "increment", "path": "/missing", "value": 1.0}]}
    episodes = _stream("a", [])
    metrics = harness.evaluate(episodes, lambda e: None if e["scenario"]["turn_index"] == 1 else bad)
    _expect(metrics["invalid_transition_rate"] == 1.0 and metrics["state_mae"] is None, metrics)


def test_empirical_baseline_fits_train_only_and_keys_probabilities_by_tier() -> None:
    train = _stream("a", ["e", "f"])
    held_out = _stream("b", ["e"])
    freq = harness.fit_frequencies(train)
    _expect(freq.labels == ("e", "f"), freq.labels)
    _expect(freq.probabilities == {"qsfe.tier1": pytest.approx(0.6)}, freq.probabilities)
    prediction = harness.empirical_predictor(freq)(held_out[0])
    _expect(prediction["probability_targets"][0]["target_id"] == "qsfe.tier1.b", prediction)
    _expect(prediction["state_delta"] == [{"op": "increment", "path": "/x", "value": pytest.approx(0.1)}], prediction)


def test_persistence_repeats_the_previous_turn_of_the_same_stream() -> None:
    episodes = _stream("a", ["e"])
    predict = harness.persistence_predictor(episodes)
    _expect(predict(episodes[0])["state_delta"] == [], "turn 1 has no previous turn")
    _expect(predict(episodes[2])["event_labels"] == ["e"], predict(episodes[2]))


def _metrics(state: float, f1: float, brier: float, invalid: float = 0.0) -> Dict[str, Any]:
    """Return a metric row for the gate tests."""
    return {"state_mae": state, "event_micro_f1": f1, "event_brier": brier, "invalid_transition_rate": invalid}


def _gate(candidate: Dict[str, Any]) -> Dict[str, Any]:
    """Return the G3 result of candidate against one fixed baseline."""
    return harness.g3_gate({"test": {"baselines": {"b": _metrics(0.1, 0.5, 0.2)}, "candidate": candidate}})


def test_g3_not_run_without_candidate_and_passes_for_oracle() -> None:
    _expect(harness.g3_gate({})["status"] == "not_run", "no candidate")
    gate = _gate(_metrics(0.0, 1.0, 0.0))
    _expect(gate["status"] == "passed" and gate["candidate_event_brier_skill"] == 1.0, gate)


def test_g3_fails_on_small_margin_or_invalid_rate() -> None:
    _expect(_gate(_metrics(0.097, 0.6, 0.1))["status"] == "failed", "5% state margin")
    _expect(_gate(_metrics(0.0, 1.0, 0.0, invalid=0.02))["status"] == "failed", "1% invalid")


def test_g3_event_gate_is_brier_skill_with_f1_non_inferiority() -> None:
    passed = _gate(_metrics(0.05, 0.5, 0.193))
    _expect(passed["status"] == "passed", passed)
    _expect(passed["candidate_event_brier_skill"] == pytest.approx(0.035), passed)
    _expect(_gate(_metrics(0.05, 0.6, 0.195))["status"] == "failed", "skill 0.025 is below 0.03")
    _expect(_gate(_metrics(0.05, 0.49, 0.1))["status"] == "failed", "F1 below the best baseline")
    _expect(_gate(_metrics(0.05, 0.6, None))["status"] == "failed", "no Brier means no pass")


def test_brier_uses_probabilities_and_falls_back_to_hard_labels() -> None:
    episodes = _stream("a", ["e"])
    vocabulary = ("e", "f")
    soft = harness.evaluate(episodes, lambda e: dict(_oracle(e), event_probabilities={"e": 0.75}), vocabulary)
    _expect(soft["event_brier"] == pytest.approx(0.03125), soft)
    hard = harness.evaluate(episodes, lambda e: dict(_oracle(e), event_labels=["f"]), vocabulary)
    _expect(hard["event_brier"] == pytest.approx(1.0), hard)
    unseen = harness.evaluate(_stream("a", ["g"]), _oracle, vocabulary)
    _expect(unseen["event_brier"] == 0.0, "a label outside the train vocabulary still counts when it occurs")


def test_empirical_baseline_predicts_train_label_rates() -> None:
    train = _stream("a", ["e"]) + _stream("b", [])
    freq = harness.fit_frequencies(train)
    _expect(freq.label_rates == {"e": pytest.approx(0.5)}, freq.label_rates)
    prediction = harness.empirical_predictor(freq)(train[0])
    _expect(prediction["event_probabilities"] == {"e": pytest.approx(0.5)}, prediction)
    _expect(harness.event_vocabulary(train) == ("e",), "vocabulary")


def test_held_out_label_is_scored_on_negative_episodes() -> None:
    held_out = [_episode("c", 1, 0.0, 0.1, ["g"]), _episode("c", 2, 0.1, 0.1, [])]
    vocabulary = harness.event_vocabulary(_stream("a", ["e"]), held_out)
    _expect(vocabulary == ("e", "g"), vocabulary)
    sure = harness.evaluate(held_out, lambda e: dict(_oracle(e), event_probabilities={"g": 1.0}), vocabulary)
    _expect(sure["event_brier"] == pytest.approx(0.25), sure)
    calibrated = harness.evaluate(held_out, lambda e: dict(_oracle(e), event_probabilities={"g": 0.5}), vocabulary)
    _expect(calibrated["event_brier"] < sure["event_brier"], (calibrated, sure))


def test_unassigned_family_is_refused() -> None:
    with pytest.raises(ValueError):
        harness.split_episodes(_stream("z", []), {"a": "train"})


def _write_dataset(tmp_path: Path) -> harness.HarnessInputs:
    """Write a three-family dataset (manifest, shard, splits) and return the inputs."""
    episodes = _stream("a", ["e"]) + _stream("b", ["e"]) + _stream("c", ["e"])
    shard = tmp_path / "episodes.jsonl"
    shard.write_text("".join(json.dumps(e) + "\n" for e in episodes), encoding="utf-8")
    splits = {"leakage_check": "passed", "families": {"a": "train", "b": "validation", "c": "test"}}
    (tmp_path / "splits.json").write_text(json.dumps(splits), encoding="utf-8")
    manifest = {"dataset_id": "asm.dataset.fake", "artifacts": [
        {"path": "fake/episodes.jsonl", "sha256": harness.sha256_file(shard)},
        {"path": "fake/splits.json", "sha256": harness.sha256_file(tmp_path / "splits.json")},
    ]}
    (tmp_path / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
    return harness.HarnessInputs(tmp_path / "manifest.json", shard, tmp_path / "splits.json")


def test_report_is_reproducible_and_checks_the_shard_hash(tmp_path: Path) -> None:
    inputs = _write_dataset(tmp_path)
    first = harness.build_report(inputs)
    _expect(first == harness.build_report(inputs), "report is not deterministic")
    _expect(first["split_sizes"] == {"test": 3, "train": 3, "validation": 3}, first["split_sizes"])
    _expect(set(first["scores"]["test"]["baselines"]) == set(harness.BASELINES), first["scores"])
    _expect(first["training_authorized"] is False, "training flag")
    inputs.episodes.write_text(inputs.episodes.read_text(encoding="utf-8") + "\n{}\n", encoding="utf-8")
    with pytest.raises(ValueError):
        harness.build_report(inputs)


def test_split_without_passed_leakage_is_refused(tmp_path: Path) -> None:
    inputs = _write_dataset(tmp_path)
    inputs.splits.write_text(json.dumps({"leakage_check": "not_run", "families": {}}), encoding="utf-8")
    with pytest.raises(ValueError):
        harness.build_report(inputs)


def test_edited_split_assignment_is_refused(tmp_path: Path) -> None:
    inputs = _write_dataset(tmp_path)
    swapped = {"leakage_check": "passed", "families": {"a": "test", "b": "validation", "c": "train"}}
    inputs.splits.write_text(json.dumps(swapped), encoding="utf-8")
    with pytest.raises(ValueError):
        harness.build_report(inputs)


def test_non_numeric_or_removed_numeric_leaf_is_invalid() -> None:
    episodes = _stream("a", ["e"])
    garbled = {"state_delta": [{"op": "set", "path": "/x", "value": "not-a-number"}], "event_labels": ["e"]}
    removed = {"state_delta": [{"op": "remove", "path": "/x"}], "event_labels": ["e"]}
    for prediction in (garbled, removed):
        metrics = harness.evaluate(episodes, lambda e, p=prediction: dict(p, belief_delta_summary={}))
        _expect(metrics["invalid_transition_rate"] == 1.0, metrics)
