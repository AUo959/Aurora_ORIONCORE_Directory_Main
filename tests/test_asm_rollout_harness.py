"""Tests for the ASM G4 rollout harness: streams, baselines, rollout scoring, the G4 gate and the CLI."""

from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT / "tools") not in sys.path:
    sys.path.insert(0, str(REPO_ROOT / "tools"))

import asm_eval_harness as harness  # noqa: E402
import asm_rollout_harness as rollout  # noqa: E402

STEP = 0.01
TURNS = 20


def _expect(condition: object, message: object) -> None:
    """Fail the test with message when condition is falsy."""
    if not condition:
        pytest.fail(str(message))


def _state(value: float) -> Dict[str, Any]:
    """Return a minimal world slice with one bounded faction field and one trust score."""
    return {"factions": {"f1": {"military_strength": value, "trust_scores": {"f2": 0.5}}}, "phase": "calm"}


def _labels(turn: int) -> List[str]:
    """Return the teacher labels of a turn: an event on even turns only."""
    return ["clash"] if turn % 2 == 0 else []


def _episode(family: str, world: int, turn: int) -> Dict[str, Any]:
    """Return one episode of a stream whose single numeric leaf rises by STEP each turn."""
    return {
        "episode_id": f"asm.episode.{family}.w{world}.e1.mask-full.c0.t{turn:02d}",
        "scenario": {"scenario_family": family, "turn_index": turn},
        "input": {
            "world_state_before": _state(0.2 + STEP * (turn - 1)),
            "intervention": {"intervention_id": f"i{turn}"},
        },
        "targets": {
            "state_delta": [{"op": "increment", "path": "/factions/f1/military_strength", "value": STEP}],
            "event_labels": _labels(turn),
            "belief_delta_summary": {},
            "probability_targets": [],
        },
    }


def _episodes(family: str, worlds: int = 2) -> List[Dict[str, Any]]:
    """Return full 20-turn streams for a family."""
    return [_episode(family, world, turn) for world in range(worlds) for turn in range(1, TURNS + 1)]


def _reference(train: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Return reference statistics fitted on train, as load_reference would return them."""
    return dict(rollout.fit_reference(train, "asm.dataset.fixture", "0" * 64), sha256="f" * 64)


def _oracle(stream: rollout.Stream) -> Dict[int, Dict[str, Any]]:
    """Return a rollout that reproduces the teacher exactly."""
    return {
        step: {"world_state": state, "event_probabilities": {"clash": float(bool(labels))}}
        for step, (state, labels) in enumerate(zip(stream.states, stream.labels), start=1)
    }


def _score(streams: List[rollout.Stream], reference: Dict[str, Any], candidate) -> Dict[str, Any]:
    """Return a split score with the given candidate rollouts."""
    rollouts = {("factual", s.stream_id): candidate(s) for s in streams}
    return rollout.score_split(streams, reference, rollouts, True)


def test_build_streams_orders_turns_and_rejects_gaps() -> None:
    episodes = list(reversed(_episodes("a", 1)))
    stream = rollout.build_streams(episodes)[0]
    _expect(stream.turns == tuple(range(1, TURNS + 1)), stream.turns)
    _expect(stream.states[0]["factions"]["f1"]["military_strength"] == pytest.approx(0.21), stream.states[0])
    _expect(stream.labels[1] == ("clash",) and stream.labels[0] == (), stream.labels[:2])
    with pytest.raises(ValueError):
        rollout.build_streams([e for e in episodes if e["scenario"]["turn_index"] != 5])


def test_rollout_inputs_carry_only_allowed_teacher_inputs() -> None:
    record = rollout.rollout_inputs(rollout.build_streams(_episodes("a", 1))[0])
    _expect(set(record) == {"stream_id", "scenario_family", "initial_world_state", "turns", "interventions"}, record)
    _expect(record["interventions"]["5"] == {"intervention_id": "i5"}, record["interventions"]["5"])


def test_persistence_error_grows_with_the_horizon_and_drift_tracks_constant_steps() -> None:
    streams = rollout.build_streams(_episodes("b"))
    reference = _reference(_episodes("a"))
    scores = rollout.score_split(streams, reference, {}, False)
    persistence = scores["baselines"]["persistence"]["curve"]
    _expect(persistence[0]["state_mae"] == pytest.approx(STEP / 2), persistence[0])
    _expect(persistence[9]["state_mae"] == pytest.approx(10 * STEP / 2), persistence[9])
    drift = scores["baselines"]["empirical_drift"]["curve"]
    _expect(all(row["state_mae"] == pytest.approx(0.0, abs=1e-9) for row in drift), drift[:3])
    _expect(drift[1]["event_brier"] == pytest.approx(0.0), "per-turn rates predict the even-turn event")
    _expect(scores["best_baseline"][4]["state_mae_from"] == "empirical_drift", scores["best_baseline"][4])
    _expect("candidate" not in scores and set(scores["per_family"]) == {"b"}, scores.keys())


def test_g4_not_run_without_candidate_and_oracle_beats_persistence_only_baselines() -> None:
    _expect(rollout.g4_gate({})["status"] == "not_run", "no candidate")
    streams = rollout.build_streams(_episodes("b"))
    reference = dict(_reference(_episodes("a")), increments={}, label_rates_by_turn={})
    gate = rollout.g4_gate({"test": _score(streams, reference, _oracle)})
    _expect(gate["status"] == "passed", gate)
    _expect(gate["candidate_event_brier_skill_mean_steps_1_10"] == 0.5, "skill 1 on event turns, 0 on ties at 0")


def test_missing_step_invalidates_the_rest_of_the_rollout() -> None:
    streams = rollout.build_streams(_episodes("b"))
    reference = _reference(_episodes("a"))

    def broken(stream: rollout.Stream) -> Dict[int, Dict[str, Any]]:
        records = _oracle(stream)
        del records[3]
        return records

    scores = _score(streams, reference, broken)
    curve = scores["candidate"]["curve"]
    _expect(curve[1]["invalid_transition_rate"] == 0.0 and curve[2]["invalid_transition_rate"] == 1.0, curve[:3])
    _expect(curve[19]["invalid_transition_rate"] == 1.0 and curve[19]["state_mae"] is None, curve[19])
    _expect(rollout.g4_gate({"test": scores})["status"] == "failed", "invalid steps fail G4")


def test_state_delta_records_chain_from_the_previous_predicted_state() -> None:
    stream = rollout.build_streams(_episodes("a", 1))[0]
    op = {"op": "increment", "path": "/factions/f1/military_strength", "value": STEP}
    records = {step: {"state_delta": [op]} for step in range(1, TURNS + 1)}
    states = rollout.predicted_states(stream.initial, records, TURNS)
    _expect(states[-1]["factions"]["f1"]["military_strength"] == pytest.approx(0.4), states[-1])
    records[4] = {"state_delta": [{"op": "increment", "path": "/missing", "value": 1.0}]}
    _expect(rollout.predicted_states(stream.initial, records, TURNS)[5] is None, "unappliable step breaks the chain")


def test_out_of_bounds_prediction_counts_as_an_invariant_violation() -> None:
    streams = rollout.build_streams(_episodes("b"))
    reference = _reference(_episodes("a"))

    def overshoot(stream: rollout.Stream) -> Dict[int, Dict[str, Any]]:
        records = _oracle(stream)
        records[7] = dict(records[7], world_state=_state(1.2))
        return records

    scores = _score(streams, reference, overshoot)
    _expect(scores["candidate"]["curve"][6]["invariant_violation_rate"] == 1.0, scores["candidate"]["curve"][6])
    _expect(scores["candidate"]["violated_paths"] == {"/factions/*/military_strength": 2}, scores["candidate"])
    _expect(rollout.g4_gate({"test": scores})["checks"]["invariant_violation_rate_within_max_every_step"] is False,
            "violation fails the invariant check")


def test_bound_check_matches_the_world_adapter() -> None:
    sim_dir = str(REPO_ROOT / "GUMAS_SIM_2.5" / "SIM_ENGINE_OUTPUTS")
    if sim_dir not in sys.path:
        sys.path.insert(0, sim_dir)
    adapter = pytest.importorskip("asm_world_adapter")
    fields = {name: 0.5 for name in rollout.BOUNDED_FIELDS}
    snapshot = {"factions": {"a": dict(fields, reputation=1.5, trust_scores={"b": -0.1})}}
    ours = rollout.bound_violations(snapshot)
    theirs = [problem.split(" = ")[0] for problem in adapter.bound_violations(snapshot)]
    _expect(ours == theirs, (ours, theirs))


def _curve(states: List[float], briers: List[float]) -> List[Dict[str, Any]]:
    """Return a synthetic per-step curve."""
    return [
        {"step": i + 1, "state_mae": s, "event_brier": b, "invalid_transition_rate": 0.0,
         "invariant_violation_rate": 0.0}
        for i, (s, b) in enumerate(zip(states, briers))
    ]


def _best(states: List[float], briers: List[float]) -> List[Dict[str, Any]]:
    """Return a best-baseline curve from one synthetic baseline."""
    return rollout.best_baseline_curve({"b": {"curve": _curve(states, briers)}})


def test_g4_state_bars_are_095_at_short_horizons_and_non_inferior_at_20() -> None:
    best = _best([1.0] * TURNS, [0.2] * TURNS)
    passing = rollout.g4_checks(_curve([0.95] * 19 + [1.0], [0.19] * TURNS), best)
    _expect(all(passing.values()), passing)
    short = rollout.g4_checks(_curve([0.96] * TURNS, [0.19] * TURNS), best)
    _expect(not short["state_mae_h1_within_0.95x_best"] and short["state_mae_h20_not_above_best"], short)
    long = rollout.g4_checks(_curve([0.9] * 19 + [1.01], [0.19] * TURNS), best)
    _expect(not long["state_mae_h20_not_above_best"], long)


def test_g4_event_bars_need_mean_skill_and_no_negative_horizon() -> None:
    best = _best([1.0] * TURNS, [0.2] * TURNS)
    weak = rollout.g4_checks(_curve([0.5] * TURNS, [0.196] * TURNS), best)
    _expect(not weak["event_brier_skill_mean_steps_1_10_at_least_min"], "skill 0.02 is below 0.03")
    briers = [0.1] * TURNS
    briers[19] = 0.21
    negative = rollout.g4_checks(_curve([0.5] * TURNS, briers), best)
    _expect(negative["event_brier_skill_mean_steps_1_10_at_least_min"], negative)
    _expect(not negative["event_brier_skill_non_negative_at_every_horizon"], "negative skill at h=20")


def test_reference_needs_train_and_a_matching_hash(tmp_path: Path) -> None:
    with pytest.raises(ValueError):
        rollout.fit_reference([], "d", "0" * 64)
    path = tmp_path / "reference.json"
    path.write_text(json.dumps(rollout.fit_reference(_episodes("a"), "d", "0" * 64)), encoding="utf-8")
    with pytest.raises(ValueError):
        rollout.load_reference(path, "0" * 64)
    loaded = rollout.load_reference(path, harness.sha256_file(path))
    _expect(loaded["label_rates_by_turn"]["2"] == {"clash": 1.0}, loaded["label_rates_by_turn"]["2"])
    freq = rollout.reference_frequencies(loaded)
    _expect(freq.label_rates == {"clash": pytest.approx(0.5)}, freq)


def test_counterfactual_sign_agreement_is_reported_not_gated() -> None:
    streams = rollout.build_streams(_episodes("b", 1))
    stream = streams[0]
    teacher = {stream.stream_id: {step: _state(0.2) for step in range(1, TURNS + 1)}}
    factual = _oracle(stream)
    flat = {step: {"world_state": _state(0.2)} for step in range(1, TURNS + 1)}
    report = rollout.counterfactual_report(streams, rollout.CounterfactualInputs(teacher, {
        ("factual", stream.stream_id): factual, ("counterfactual", stream.stream_id): flat}))
    _expect(report["status"] == "reported" and report["gating"] is False, report)
    _expect(report["sign_agreement"] == 1.0 and report["scored_leaves"] == TURNS, report)
    empty = rollout.counterfactual_report(streams, rollout.CounterfactualInputs({}, {}))
    _expect(empty["status"] == "not_run", empty)


def _sha(path: Path) -> str:
    """Return the sha256 of a file."""
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _write_dataset(root: Path, families: Dict[str, str]) -> Dict[str, Path]:
    """Write a fixture manifest, episode shard and splits file; return their paths."""
    episodes = root / "episodes.jsonl"
    rows = [e for family in families for e in _episodes(family)]
    episodes.write_text("".join(json.dumps(e) + "\n" for e in rows), encoding="utf-8")
    splits = root / "splits.json"
    splits.write_text(json.dumps({"families": families, "leakage_check": "passed"}), encoding="utf-8")
    manifest = root / "manifest.json"
    artifacts = [{"path": f"fx/{p.name}", "sha256": _sha(p)} for p in (episodes, splits)]
    manifest.write_text(json.dumps({"dataset_id": "asm.dataset.fx", "artifacts": artifacts}), encoding="utf-8")
    return {"manifest": manifest, "episodes": episodes, "splits": splits}


def _dataset_args(paths: Dict[str, Path]) -> List[str]:
    """Return the dataset flags of a CLI call."""
    return [arg for key in ("manifest", "episodes", "splits") for arg in (f"--{key}", str(paths[key]))]


def test_cli_fits_reference_on_one_dataset_and_scores_an_evaluation_only_dataset(tmp_path: Path, capsys) -> None:
    (tmp_path / "src").mkdir()
    source = _write_dataset(tmp_path / "src", {"a": "train"})
    reference = tmp_path / "reference.json"
    _expect(rollout.main(["fit-reference", *_dataset_args(source), "--out", str(reference)]) == 0, "fit")
    pinned = capsys.readouterr().out.strip()
    _expect(pinned == harness.sha256_file(reference), pinned)
    (tmp_path / "eval").mkdir()
    evaluation = _write_dataset(tmp_path / "eval", {"b": "test"})
    inputs = tmp_path / "inputs.jsonl"
    _expect(rollout.main(["inputs", *_dataset_args(evaluation), "--out", str(inputs)]) == 0, "inputs")
    _expect(len(harness.read_jsonl(inputs)) == 2, "one input line per stream")
    streams = rollout.build_streams(harness.read_jsonl(evaluation["episodes"]))
    rollouts = tmp_path / "rollouts.jsonl"
    lines = [dict(rec, stream_id=s.stream_id, step=step) for s in streams for step, rec in _oracle(s).items()]
    rollouts.write_text("".join(json.dumps(line) + "\n" for line in lines), encoding="utf-8")
    out = tmp_path / "report.json"
    args = ["score", *_dataset_args(evaluation), "--reference", str(reference), "--reference-sha256", pinned,
            "--rollouts", str(rollouts), "--out", str(out)]
    rollout.main(args)
    report = json.loads(out.read_text(encoding="utf-8"))
    _expect(report["metric_version"] == harness.METRIC_VERSION, "G3 keeps metric 0.2.0")
    _expect(report["g4"]["metric_version"] == "asm-eval-metrics/0.3.0", report["g4"]["metric_version"])
    gate = report["g4"]["quality_gate"]
    _expect(gate["checks"]["state_mae_h1_within_0.95x_best"], "oracle beats persistence at h=1")
    _expect(gate["candidate_event_brier_skill_mean_steps_1_10"] == 0.0, "per-turn reference rates are already exact")
    empirical = report["scores"]["test"]["baselines"]["empirical_frequency"]
    _expect(empirical["state_mae"] == pytest.approx(0.0, abs=1e-9), "frozen reference, not an empty fit")
    plain = harness.build_report(harness.HarnessInputs(evaluation["manifest"], evaluation["episodes"],
                                                       evaluation["splits"]))
    _expect("empirical_frequency_source" not in plain and "g4" not in plain, "G3-only report is unchanged")
