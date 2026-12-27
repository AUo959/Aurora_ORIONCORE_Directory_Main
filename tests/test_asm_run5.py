"""Tests for the run-5 changes, trainer and rollout runner on synthetic data only (no real training)."""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any, Dict

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
for extra in (REPO_ROOT / "tools", REPO_ROOT / "tests"):
    if str(extra) not in sys.path:
        sys.path.insert(0, str(extra))

np = pytest.importorskip("numpy")

import asm_eval_harness as harness  # noqa: E402
import asm_run1_features as feats  # noqa: E402
import asm_run1_train as run1  # noqa: E402
import asm_run2_model as model  # noqa: E402
import asm_run4_events as events  # noqa: E402
import asm_run5_model as changes  # noqa: E402
import asm_run5_rollout as runner  # noqa: E402
import asm_run5_train as trainer  # noqa: E402
import test_asm_run2 as base  # noqa: E402
import test_asm_run4 as run4_tests  # noqa: E402

TECH = "/factions/f1/technology_level"
TRUST = "/factions/f1/trust_scores/f2"
NONE = {"intervention_id": "none.t01", "intervention_type": "gumas.none", "payload": {}}
MEDIATION = {"intervention_id": "m", "intervention_type": "gumas.mediation", "payload": {}}


def _expect(condition: object, message: object) -> None:
    """Fail the test with message when condition is falsy."""
    if not condition:
        pytest.fail(str(message))


def _vocab() -> feats.Vocabulary:
    """Return a two-path vocabulary with one label and no beliefs."""
    return feats.Vocabulary((TECH, TRUST), (TECH, TRUST), ("clash",), ())


def _state(tech: float) -> Dict[str, Any]:
    """Return a minimal world slice."""
    return {"factions": {"f1": {"technology_level": tech, "trust_scores": {"f2": 0.5}}}}


def test_intervention_flag_is_off_for_the_no_op_record() -> None:
    """The corrected flag is 1 only for a real intervention."""
    flags = [changes.intervention_flag({"input": {"intervention": item}}) for item in (NONE, MEDIATION, {}, None)]
    _expect(flags == [0.0, 1.0, 0.0, 0.0], flags)


def test_corrected_x_replaces_only_the_intervention_column() -> None:
    """Only the flag column changes, and the input matrix is not mutated."""
    vocab = _vocab()
    episodes = {"a": {"input": {"intervention": NONE}}, "b": {"input": {"intervention": MEDIATION}}}
    x = np.ones((2, vocab.feature_width()))
    fixed = changes.corrected_x(x, ("a", "b"), episodes, vocab)
    column = changes.intervention_column(vocab)
    _expect(fixed[:, column].tolist() == [0.0, 1.0], fixed[:, column])
    _expect(np.delete(fixed, column, axis=1).min() == 1.0 and x.min() == 1.0, "other columns or input changed")


def test_head_columns_are_state_flag_and_turn() -> None:
    """The event head reads no previous increments or labels."""
    vocab = _vocab()
    columns = changes.head_columns(vocab)
    flag = changes.intervention_column(vocab)
    _expect(columns == [0, 1, flag, flag + 1], columns)


def test_bounded_paths() -> None:
    """Bounded fields and trust scores are clamped; other paths are not."""
    _expect(changes.is_bounded(TECH) and changes.is_bounded(TRUST), "bounded")
    _expect(not changes.is_bounded("/factions/f1/resources/ore") and not changes.is_bounded("/f/a/count"), "free")


def test_clamp_keeps_the_next_state_in_bounds() -> None:
    """An increment past the cap becomes the remaining headroom; absent paths pass through."""
    vocab = _vocab()
    episodes = {"a": {"input": {"world_state_before": _state(0.97)}},
                "b": {"input": {"world_state_before": {"factions": {"f1": {}}}}}}
    inc = np.array([[0.08, -0.7], [0.08, 0.2]])
    out = changes.clamp_increments(inc, ("a", "b"), episodes, vocab)
    _expect(out[0].tolist() == pytest.approx([0.03, -0.5]), out[0])
    _expect(out[1].tolist() == pytest.approx([0.08, 0.2]), out[1])


def test_column_head_round_trips(tmp_path: Path) -> None:
    """The saved head keeps its input columns and predicts the same."""
    x = np.array([[0.0, 1.0, 5.0], [1.0, 0.0, 5.0], [1.0, 1.0, 5.0], [0.0, 0.0, 5.0]])
    y = np.array([[0.1], [0.8], [0.6], [0.2]])
    head = changes.ColumnHead(events.OddsHead(run1.fit_ridge(x[:, [0, 1]], y, 1.0), ("a",), 1.0, 0.4), [0, 1])
    changes.save_column_head(head, tmp_path / "event_head.npz")
    loaded = changes.load_column_head(tmp_path / "event_head.npz")
    _expect(loaded.columns == [0, 1] and loaded.record() == head.record(), loaded.record())
    _expect(np.array_equal(loaded.probabilities(x), head.probabilities(x)), "reloaded head predicts differently")


def test_trainer_refuses_without_the_contract_flag(tmp_path: Path) -> None:
    """The run-1 guard still holds for run 5."""
    paths = base._sealed(tmp_path)  # noqa: SLF001
    odds = run4_tests._odds_file(tmp_path, paths["episodes"])  # noqa: SLF001
    inputs = trainer.run2.RunInputs(paths["manifest"], paths["episodes"], paths["splits"], tmp_path / "out", None,
                                    run4_tests._config(odds["sha256"]))  # noqa: SLF001
    with pytest.raises(PermissionError):
        trainer.train_and_evaluate(trainer.run4.Run4Inputs(inputs, Path(odds["path"])))
    _expect(not (tmp_path / "out").exists(), "refused run wrote outputs")


def _trained(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Dict[str, Any]:
    """Train run 5 end to end on the synthetic dataset (guard satisfied by a test authorization)."""
    paths = base._sealed(tmp_path)  # noqa: SLF001
    odds = run4_tests._odds_file(tmp_path, paths["episodes"])  # noqa: SLF001
    config = dict(run4_tests._config(odds["sha256"]), run_id="asm-run5-test")  # noqa: SLF001
    auth = tmp_path / "authorization.json"
    auth.write_text(json.dumps({"status": "authorized", "run_id": config["run_id"], "dataset_id": "asm.dataset.fake",
                                "manifest_sha256": harness.sha256_file(paths["manifest"]), "ruling_id": "R",
                                "authorized_by": "owner", "source": "test"}), encoding="utf-8")
    monkeypatch.setattr(run1, "contract_flag", lambda *_: True)
    inputs = trainer.run2.RunInputs(paths["manifest"], paths["episodes"], paths["splits"], tmp_path / "out", auth,
                                    config)
    record = trainer.train_and_evaluate(trainer.run4.Run4Inputs(inputs, Path(odds["path"])))
    return {"record": record, "paths": paths}


def test_end_to_end_on_synthetic_data(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Training writes the head with its columns, the validation stop rule and the seen-family label."""
    record = _trained(tmp_path, monkeypatch)["record"]
    _expect(record["validation_g3"]["split"] == "validation", record["validation_g3"])
    _expect(record["seen_family_test_g3"]["role"].startswith("reported_not_gating"), record["seen_family_test_g3"])
    _expect(record["run5_changes"]["event_head_columns"] == len(feats.Vocabulary(
        ("/f/a/count", "/f/a/noise"), ("/f/a/count",), ("tick",), ()).state_paths) + 2, record["run5_changes"])
    head = changes.load_column_head(tmp_path / "out/event_head.npz")
    _expect(head.record() == record["gates"]["events"], (head.record(), record["gates"]["events"]))


def test_runner_reloads_the_trained_model_and_rolls_out(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """The runner's hash checks accept the trained outputs, and a rollout runs on the rebuilt vocabulary."""
    trained = _trained(tmp_path, monkeypatch)
    record, paths = trained["record"], trained["paths"]
    vocab = runner.run5_vocabulary(paths["manifest"], paths["episodes"], paths["splits"], record)
    frozen = runner.load_frozen(tmp_path / "out", vocab, record)
    start = {"f": {"a": {"count": 1.0, "noise": 0.5}}, "phase": "calm"}
    inputs = {"stream_id": "asm.episode.c.w1", "initial_world_state": start,
              "turns": [1, 2, 3], "interventions": {str(t): NONE for t in (1, 2, 3)}}
    rollout = runner.rollout_stream(frozen, inputs)
    _expect([r["step"] for r in rollout] == [1, 2, 3], rollout)
    _expect(all("tick" in r["event_probabilities"] for r in rollout), rollout[0])
    with pytest.raises(ValueError):
        runner.load_frozen(tmp_path / "out", vocab, dict(record, event_head_sha256="0" * 64))


def test_rollout_never_leaves_bounds_on_a_capped_field() -> None:
    """A residual that keeps adding to technology_level stops at 1.0 (run 4's G4 failure)."""
    vocab = _vocab()
    width = vocab.feature_width()
    ridge = run1.RidgeModel(np.zeros(width), np.ones(width), np.zeros((width, 3)), np.array([0.05, 0.0, 0.0]), 1.0)
    gates = {group: "residual" for group in model.path_groups(vocab)}
    columns = changes.head_columns(vocab)
    odds = run1.RidgeModel(np.zeros(len(columns)), np.ones(len(columns)), np.zeros((len(columns), 1)),
                           np.array([0.7]), 1.0)
    frozen = runner.Frozen(ridge, gates, changes.ColumnHead(events.OddsHead(odds, ("clash",), 1.0, 0.5), columns),
                           vocab)
    inputs = {"stream_id": "asm.episode.fx.w1", "initial_world_state": _state(0.9), "turns": list(range(1, 11)),
              "interventions": {str(t): NONE for t in range(1, 11)}}
    state = inputs["initial_world_state"]
    for record in runner.rollout_stream(frozen, inputs):
        state = runner.validator.apply_delta(state, record["state_delta"])
        _expect(0.0 <= state["factions"]["f1"]["technology_level"] <= 1.0, state)
    _expect(state["factions"]["f1"]["technology_level"] == pytest.approx(1.0), state)


def test_config_names_the_run_and_both_datasets() -> None:
    """The config trains on sealed asm-002d and names asm-002f for evaluation."""
    config = json.loads(trainer.CONFIG.read_text(encoding="utf-8"))
    _expect(config["run_id"] == "asm-run5" and config["status"] == "prepared_not_authorized", config["status"])
    manifest = REPO_ROOT / config["dataset"]["manifest_path"]
    _expect(harness.sha256_file(manifest) == config["dataset"]["manifest_sha256"], "asm-002d manifest hash is stale")
    _expect(config["evaluation_dataset"]["dataset_id"] == "asm.dataset.asm-002f", config["evaluation_dataset"])


def test_repeated_lower_bound_crossings_stay_inside_the_bounds() -> None:
    """A self-fed trust score at 0.3 with three -0.1 increments ends at exactly 0.0, never below (Codex P2)."""
    path = "/factions/a/trust_scores/b"
    state = {"factions": {"a": {"trust_scores": {"b": 0.3}, "technology_level": 0.95}}}
    for _ in range(3):
        present = harness.leaves(state)
        ops = changes.bound_ops([{"op": "increment", "path": path, "value": -0.1},
                                 {"op": "increment", "path": "/factions/a/technology_level", "value": 0.03}], present)
        state = runner.validator.apply_delta(state, ops)
    value = state["factions"]["a"]["trust_scores"]["b"]
    _expect(0.0 <= value <= 1.0 and value < 1e-12, value)
    _expect(0.0 <= state["factions"]["a"]["technology_level"] <= 1.0, state)


def test_landing_increment_is_exact_at_both_bounds() -> None:
    """Landed increments reach the bound exactly in float arithmetic and leave in-range moves unchanged."""
    for before in (0.1, 0.3, 0.7, 0.123457, 1e-7):
        _expect(before + changes.landing_increment(before, -1.0) == 0.0, before)
        _expect(0.0 <= before + changes.landing_increment(before, 2.0) <= 1.0, before)
    _expect(changes.landing_increment(0.5, 0.1) == 0.1, "in-range increment changed")
