"""Tests for the run-7 trainer, runner and metric 0.5.0 gate, on a small synthetic sealed dataset."""

from __future__ import annotations

import copy
import json
import sys
from pathlib import Path
from typing import Any, Dict, List, Tuple

import pytest

pytest.importorskip("numpy")

REPO_ROOT = Path(__file__).resolve().parents[1]
for _path in (str(REPO_ROOT / "tools"), str(REPO_ROOT / "tests")):
    if _path not in sys.path:
        sys.path.insert(0, _path)

import asm_eval_harness as harness  # noqa: E402
import asm_origin_rollout as origins  # noqa: E402
import asm_run1_train as run1  # noqa: E402
import asm_run7_gate as gate  # noqa: E402
import asm_run7_model as learner  # noqa: E402
import asm_run7_rollout as runner  # noqa: E402
import asm_run7_tables as tables  # noqa: E402
import asm_run7_train as trainer  # noqa: E402
import test_asm_run7_tables as fixtures  # noqa: E402

FLAT = {"by_turn": {str(t): {"increments": {}, "label_rates": {"clash": 0.5}} for t in range(1, 21)}}


def _expect(condition: object, message: object) -> None:
    """Fail the test with message when condition is falsy."""
    if not condition:
        pytest.fail(str(message))


def _odds(state: Dict[str, Any]) -> Dict[str, float]:
    """Return odds that depend only on the conflict phase."""
    phase = state["conflicts"][fixtures.NAME]["phase"]
    return {"clash": 0.9 if phase == tables.RESOLVED else 0.1}


def _rows(worlds: range) -> List[learner.Row]:
    """Return learner rows of fixture streams, half resolving after turn 3."""
    rows = []
    for world in worlds:
        stream = fixtures._stream(world, 3 if world % 2 else 99)  # noqa: SLF001
        for played, state in enumerate([stream.initial, *stream.states[:-1]]):
            row = learner.origin_row(state, played, ("clash",) if played else None, f"s{world}")
            rows.append(row._replace(odds=_odds(state), labels=("clash",)))
    return rows


def _config() -> Dict[str, Any]:
    """Return the committed settings the fit reads."""
    return json.loads(trainer.CONFIG.read_text(encoding="utf-8"))


def _model() -> learner.EventModel:
    """Return a model fitted on the phase-driven fixture."""
    return trainer.fit({"train": _rows(range(12)), "validation": _rows(range(12, 16))}, FLAT, _config())[0]


def test_features_read_only_the_origin_and_center_on_the_turn() -> None:
    """Set A comes first, absent fields read zero, and a first-turn origin has no previous residual."""
    encoder = learner.fit_encoder(_rows(range(12)), FLAT)
    state = fixtures._state(5, 99)  # noqa: SLF001
    row = encoder.features(learner.origin_row(state, 5, ("clash",)))
    counter = encoder.paths.index(fixtures.COUNTER)
    _expect(row[counter] == pytest.approx(5.0 - 4.0), "deviation from the mean of 5 and 3")
    _expect(row[encoder.width_a() - 2:encoder.width_a()] == [0.5, 0.25], row)
    empty = encoder.features(learner.origin_row({"conflicts": {}, "factions": {}}, 0, None))
    _expect(empty == [0.0] * len(empty), empty)


def test_hinges_measure_only_the_distance_below_a_train_quantile() -> None:
    """A faction above the threshold adds nothing; one below adds its shortfall."""
    encoder = learner.fit_encoder(_rows(range(12)), FLAT)
    _expect(len(encoder.hinges) == 2, encoder.hinges)
    for value, expected in ((0.9, 0.0), (0.2, 0.3)):
        state = {"conflicts": {}, "factions": {"f1": {"economic_strength": value}}}
        found = encoder.features(learner.origin_row(state, 1, ()))[encoder.width_a():]
        _expect(found == pytest.approx([expected] * 2), found)


def test_the_targets_of_a_step_are_the_odds_of_the_turn_it_reaches() -> None:
    """Step k of an origin after s turns is the turn s + k, and origins without one are dropped."""
    rows = [learner.origin_row({}, played, None, "s")._replace(odds={"clash": played / 100}) for played in range(20)]
    encoder = learner.fit_encoder(rows, FLAT)
    data = learner.step_data(rows, encoder, learner.matrix(rows, encoder))
    _expect(data[0].odds[:3, 0].tolist() == [0.0, 0.01, 0.02], data[0].odds[:3])
    _expect(data[4].odds.shape == (16, 1) and data[4].odds[0, 0] == pytest.approx(0.04), data[4].odds)


def test_the_head_learns_phase_and_survives_a_round_trip(tmp_path: Path) -> None:
    """Resolved and running conflicts get different odds, and a saved model predicts the same."""
    model = _model()
    rows = [learner.origin_row(fixtures._state(5, end), 5, ("clash",)) for end in (3, 99)]  # noqa: SLF001
    high, low = (model.odds(row, 5)["clash"] for row in rows)
    _expect(high > 0.8 and low < 0.4, (high, low))
    learner.save(model, tmp_path)
    again = learner.load(tmp_path)
    _expect([again.odds(row, 5) for row in rows] == [model.odds(row, 5) for row in rows], "round trip changed odds")


def _files(root: Path) -> Dict[str, Path]:
    """Write the sealed fixture with phase-driven odds and matching branches."""
    paths = fixtures._dataset(root)  # noqa: SLF001
    episodes = harness.read_jsonl(paths["episodes"])
    fixtures._write_scoring_files(paths, episodes)  # noqa: SLF001
    fixtures._write_jsonl(paths["odds"], [  # noqa: SLF001
        {"episode_id": e["episode_id"], "event_probabilities": _odds(e["input"]["world_state_before"])}
        for e in episodes])
    return paths


def _arguments(paths: Dict[str, Path], root: Path) -> Tuple[List[str], Path]:
    """Write a config and authorization for the fixture and return the trainer arguments and output folder."""
    config = _config()
    config["dataset"]["dataset_id"] = "asm.dataset.fixture"
    config["event_odds"]["sha256"] = harness.sha256_file(paths["odds"])
    config["clock_sha256"] = harness.sha256_file(paths["clock"])
    config["stop_rule"]["branches_sha256"] = harness.sha256_file(paths["branches"])
    record = {"status": "authorized", "run_id": config["run_id"], "dataset_id": "asm.dataset.fixture",
              "manifest_sha256": harness.sha256_file(paths["manifest"]), "ruling_id": "R", "authorized_by": "o",
              "source": "test"}
    (root / "config.json").write_text(json.dumps(config), encoding="utf-8")
    (root / "auth.json").write_text(json.dumps(record), encoding="utf-8")
    names = ("manifest", "episodes", "splits", "odds", "clock", "branches")
    return [f"--{name}={paths[name]}" for name in names] + [
        f"--out={root / 'run'}", "--source-commit=abc", f"--config={root / 'config.json'}",
        f"--authorization={root / 'auth.json'}"], root / "run"


def test_training_is_refused_while_the_contract_is_locked(tmp_path: Path) -> None:
    """With the committed contract the trainer exits 2 and writes nothing."""
    args, out = _arguments(_files(tmp_path), tmp_path)
    if run1.contract_flag():
        pytest.skip("contract is unlocked on this commit")
    _expect(trainer.main(args) == 2 and not out.exists(), "a locked contract must stop the run")


def _train(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Tuple[Dict[str, Path], Path, int]:
    """Train on the fixture with an unlocked test contract."""
    paths = _files(tmp_path)
    args, out = _arguments(paths, tmp_path)
    real = run1.check_authorization
    contract = tmp_path / "contract.json"
    contract.write_text(json.dumps({"first_slice": {"model_training_authorized": True}}), encoding="utf-8")
    monkeypatch.setattr(run1, "check_authorization", lambda a, c, m: real(a, c, m, contract))
    return paths, out, trainer.main(args)


def test_a_failed_stop_rule_blocks_every_later_forecast(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """The fixture's branch odds disagree with its one-step odds, so training stops and the runner refuses."""
    _, out, code = _train(tmp_path, monkeypatch)
    record = json.loads((out / "provenance.json").read_text(encoding="utf-8"))
    _expect(code == 1 and record["stop_rule"]["status"] == "failed", record["stop_rule"])
    _expect(record["rows"] == {"train": 120, "validation": 40}, record["rows"])
    with pytest.raises(PermissionError):
        runner.load_model(out)


def _passed_run(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Tuple[Dict[str, Path], Path]:
    """Return a trained fixture run whose stop rule is recorded as passed."""
    paths, out, _ = _train(tmp_path, monkeypatch)
    record = json.loads((out / "provenance.json").read_text(encoding="utf-8"))
    record["stop_rule"]["status"] = "passed"
    (out / "provenance.json").write_text(json.dumps(record), encoding="utf-8")
    return paths, out


def test_a_changed_checkpoint_is_refused(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """The runner loads only the files whose hashes the training provenance recorded."""
    _, out = _passed_run(tmp_path, monkeypatch)
    _expect(isinstance(runner.load_model(out), learner.EventModel), "an untouched run loads")
    (out / "event_encoder.json").write_text("{}", encoding="utf-8")
    with pytest.raises(ValueError):
        runner.load_model(out)


def test_the_runner_writes_scorable_forecasts(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """The runner covers every origin and step, and its one-step state error is the phase table's."""
    paths, out = _passed_run(tmp_path, monkeypatch)
    inputs, folder = tmp_path / "inputs.jsonl", tmp_path / "eval"
    origins.main(["inputs", f"--episodes={paths['episodes']}", "--family=fam-b", f"--out={inputs}"])
    args = [f"--{name}={paths[name]}" for name in ("manifest", "episodes", "splits")]
    args += [f"--run-dir={out}", f"--inputs={inputs}", f"--eval-episodes={paths['episodes']}", "--family=fam-b",
             f"--out={folder}"]
    _expect(runner.main(args) == 0, "runner must succeed")
    counts = [len(harness.read_jsonl(folder / f"{name}.jsonl")) for name in ("candidate", "median")]
    _expect(counts == [2 * 40, 2 * 40], counts)
    _expect_phase_table_error(paths["episodes"], folder / "one_step.jsonl")


def _with_delta(episode: Dict[str, Any]) -> Dict[str, Any]:
    """Fill in the teacher's state delta, which the shared fixture leaves empty."""
    ops = runner.state_ops(episode["input"]["world_state_before"], episode["teacher"]["world_state_after"])
    return dict(episode, targets=dict(episode["targets"], state_delta=ops))


def _expect_phase_table_error(episodes_path: Path, predictions: Path) -> None:
    """Compare one-step predictions in the G3 harness with the table's own one-step error."""
    steps = {p["episode_id"]: p for p in harness.read_jsonl(predictions)}
    episodes = [_with_delta(e) for e in harness.read_jsonl(episodes_path) if e["episode_id"] in steps]
    scores = harness.evaluate(episodes, lambda e: steps[e["episode_id"]], ("clash",))
    streams = [fixtures._stream(world, 3 if world % 2 else 99) for world in range(8)]  # noqa: SLF001
    fitted = tables.fit_tables([tables.snapshots(stream) for stream in streams[:6]])
    _expect(len(episodes) == 40 and scores["invalid_transition_rate"] == 0, scores)
    _expect(scores["state_mae"] == pytest.approx(tables.one_step_mae(streams[6:], fitted, "phase"), abs=1e-6), scores)


def _rollouts(streams: List[Any], variant: str, clash: float) -> gate.Rollouts:
    """Return table rollouts with one constant event probability."""
    return tables.table_rollouts(streams, fixtures._fitted(), variant, lambda *_: {"clash": clash})  # noqa: SLF001


def _report(candidate: gate.Rollouts, streams: List[Any]) -> Dict[str, Any]:
    """Score a candidate against the median table and a weak run 6."""
    evaluation = fixtures._evaluation(streams)  # noqa: SLF001
    scoring = origins.Scoring(evaluation.clock, evaluation.branches)
    return gate.build_report(streams, scoring, {"candidate": candidate, "median": _rollouts(streams, "median", 0.5),
                                                "run6": _rollouts(streams, "phase", 0.6)})


def _failed(report: Dict[str, Any]) -> List[str]:
    """Return the names of failed added checks."""
    return sorted(name for name, ok in report["quality_gate"]["added_checks"].items() if not ok)


def test_the_gate_passes_a_better_candidate_and_fails_the_median_table() -> None:
    """The added state checks need more than the median table, the added event check more than run 6."""
    streams = [fixtures._stream(0, 99), fixtures._stream(1, 99)]  # noqa: SLF001
    good = _report(_rollouts(streams, "phase", 0.9), streams)
    _expect(not _failed(good), good["quality_gate"])
    _expect(good["warm_event_captured_share"]["margin_over_run6"] > 0.05, good["warm_event_captured_share"])
    plain = _report(_rollouts(streams, "median", 0.6), streams)
    _expect(_failed(plain) == ["origin_11_state_beats_median_table_h1_h5", "origin_6_state_beats_median_table_h1_h5",
                               "warm_captured_share_beats_run6"], _failed(plain))
    _expect(plain["quality_gate"]["status"] == "failed", plain["quality_gate"])


def test_the_gate_counts_invented_leaves_and_needs_complete_references() -> None:
    """A treaty nobody signed fails the gate; a reference rollout with a gap is an error."""
    streams = [fixtures._stream(0, 99)]  # noqa: SLF001
    claimed = tables.add_every_treaty(_rollouts(streams, "phase", 0.9), {"t1": fixtures.TREATY})
    report = _report(claimed, streams)
    _expect(_failed(report) == ["no_invented_leaves"], _failed(report))
    _expect(report["invented_leaves"] == 3 * 40, report["invented_leaves"])
    short = copy.deepcopy(_rollouts(streams, "median", 0.5))
    del short[(6, "s0")][10]
    with pytest.raises(ValueError):
        gate._require_complete("median", streams, short)  # noqa: SLF001


def test_every_frozen_bar_is_kept_and_only_tightened() -> None:
    """Metric 0.5.0 reuses the 0.4.0 bars as they are and adds its own under new names."""
    _expect(not set(origins.THRESHOLDS) & set(gate.THRESHOLDS), "a bar was redefined")
    _expect(origins.THRESHOLDS["warm_event_captured_share_min_mean_h1_h5"] == 0.10, origins.THRESHOLDS)
    _expect(gate.THRESHOLDS["warm_captured_share_margin_over_run6_min"] == 0.05, gate.THRESHOLDS)
