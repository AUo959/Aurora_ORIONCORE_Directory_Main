"""Tests for the run-2 gated-residual package on synthetic data only."""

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
import asm_run1_features as feats  # noqa: E402
import asm_run1_train as run1  # noqa: E402
import asm_run2_model as model  # noqa: E402
import asm_run2_train as trainer  # noqa: E402

np = pytest.importorskip("numpy")
CONFIG = {"run_id": "asm-run2-test", "dataset": {"dataset_id": "asm.dataset.fake"}, "alpha_grid": [1.0, 100.0],
          "selection_split": "validation"}


def _expect(condition: object, message: object) -> None:
    """Fail the test with message when condition is falsy."""
    if not condition:
        pytest.fail(str(message))


def _episode(family: str, stream: int, turn: int) -> Dict[str, Any]:
    """Return an episode where /f/a/count rises by 1 each turn and /f/a/noise never moves."""
    ops = [{"op": "increment", "path": "/f/a/count", "value": 1.0}]
    if turn == 2:
        ops.append({"op": "set", "path": "/phase", "value": "hot"})
    return {
        "episode_id": f"asm.episode.{family}.w{stream}.e1.mask-full.c0.t{turn:02d}",
        "scenario": {"scenario_family": family, "turn_index": turn, "total_turns": 4},
        "input": {"world_state_before": {"f": {"a": {"count": float(turn), "noise": 0.5}}, "phase": "calm"},
                  "intervention": {}},
        "targets": {"state_delta": ops, "event_labels": ["tick"] if turn % 2 else [],
                    "belief_delta_summary": {"k": 0.01}},
    }


def _sealed(tmp_path: Path) -> Dict[str, Path]:
    """Write a frozen three-family dataset and return its paths."""
    episodes: List[Dict[str, Any]] = [
        _episode(family, stream, turn) for family in ("a", "b", "c") for stream in (1, 2) for turn in (1, 2, 3, 4)]
    shard = tmp_path / "episodes.jsonl"
    shard.write_text("".join(json.dumps(e) + "\n" for e in episodes), encoding="utf-8")
    splits = tmp_path / "splits.json"
    splits.write_text(json.dumps({"leakage_check": "passed", "families": {"a": "train", "b": "validation",
                                                                          "c": "test"}}), encoding="utf-8")
    manifest = tmp_path / "manifest.json"
    manifest.write_text(json.dumps({"dataset_id": "asm.dataset.fake", "status": "frozen", "artifacts": [
        {"path": "fake/episodes.jsonl", "sha256": harness.sha256_file(shard)},
        {"path": "fake/splits.json", "sha256": harness.sha256_file(splits)},
    ]}), encoding="utf-8")
    return {"manifest": manifest, "episodes": shard, "splits": splits}


def test_state_gates_pick_the_lowest_weighted_error() -> None:
    truth = np.array([[1.0, 0.0], [1.0, 0.0]])
    increments = {"persistence": np.array([[1.0, 0.2], [0.0, 0.2]]),
                  "residual": np.array([[1.0, 0.1], [1.0, 0.1]]), "zero": np.zeros((2, 2))}
    gates = model.choose_state_gates(increments, truth, np.ones(2), {"/f/*/count": [0], "/f/*/noise": [1]})
    _expect(gates == {"/f/*/count": "residual", "/f/*/noise": "zero"}, gates)


def test_absent_paths_do_not_count_against_a_correction() -> None:
    vocab = feats.Vocabulary((), ("/f/a/count", "/f/z/count"), (), ())
    split = model.Blocks(("asm.episode.a.w1.e1.mask-full.c0.t03",), None, None, None, None, None)
    mask = model.presence_mask(split, {split.ids[0]: _episode("a", 1, 3)}, vocab)
    _expect(mask.tolist() == [[1.0, 0.0]], mask)
    increments = model.masked({"persistence": np.array([[0.0, 0.0]]), "residual": np.array([[1.0, 2.0]]),
                               "zero": np.zeros((1, 2))}, mask)
    gates = model.choose_state_gates(increments, np.array([[1.0, 0.0]]), np.ones(1), {"/f/*/count": [0, 1]})
    _expect(gates == {"/f/*/count": "residual"}, gates)


def test_event_gates_prefer_persistence_on_ties() -> None:
    vocab = feats.Vocabulary((), (), ("e", "g"), ())
    truth = np.array([[1.0, 1.0], [0.0, 1.0]])
    labels = {"persistence": np.array([[1.0, 0.0], [0.0, 0.0]]), "always": np.ones((2, 2)),
              "never": np.zeros((2, 2)), "ridge": np.array([[1.0, 0.0], [1.0, 0.0]])}
    _expect(model.choose_event_gates(labels, truth, vocab) == {"e": "persistence", "g": "always"}, "event gates")


def test_assemble_keeps_non_vocabulary_ops_and_drops_zero_increments() -> None:
    vocab = feats.Vocabulary(("/f/a/count",), ("/f/a/count", "/f/a/noise"), ("tick",), ())
    episode = _episode("a", 1, 3)
    base = {"state_delta": [{"op": "set", "path": "/phase", "value": "hot"},
                            {"op": "increment", "path": "/f/a/count", "value": 9.0}],
            "event_labels": ["other"], "belief_delta_summary": {"k": 0.01}, "probability_targets": []}
    out = model.assemble(episode, base, [1.0, 0.0], [1.0], vocab)
    _expect(out["state_delta"] == [{"op": "set", "path": "/phase", "value": "hot"},
                                   {"op": "increment", "path": "/f/a/count", "value": 1.0}], out)
    _expect(out["event_labels"] == ["other", "tick"] and out["belief_delta_summary"] == {"k": 0.01}, out)


def test_trainer_refuses_without_the_contract_flag(tmp_path: Path) -> None:
    paths = _sealed(tmp_path)
    inputs = trainer.RunInputs(paths["manifest"], paths["episodes"], paths["splits"], tmp_path / "out", None, CONFIG)
    with pytest.raises(PermissionError):
        trainer.train_and_evaluate(inputs)
    _expect(not (tmp_path / "out").exists(), "refused run wrote outputs")


def test_end_to_end_on_synthetic_data_beats_persistence(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    paths = _sealed(tmp_path)
    auth = tmp_path / "authorization.json"
    auth.write_text(json.dumps({"status": "authorized", "run_id": CONFIG["run_id"], "dataset_id": "asm.dataset.fake",
                                "manifest_sha256": harness.sha256_file(paths["manifest"]), "ruling_id": "R",
                                "authorized_by": "owner", "source": "test"}), encoding="utf-8")
    monkeypatch.setattr(run1, "contract_flag", lambda *_: True)
    record = trainer.train_and_evaluate(
        trainer.RunInputs(paths["manifest"], paths["episodes"], paths["splits"], tmp_path / "out", auth, CONFIG))
    test = json.loads((tmp_path / "out/evaluation_report.json").read_text())["scores"]["test"]
    _expect(test["candidate"]["state_mae"] < test["baselines"]["persistence"]["state_mae"], test)
    _expect(record["gates"]["state"]["/f/*/count"] in {"residual", "persistence"}, record["gates"])
    _expect(record["model_version"] == model.MODEL_VERSION and record["selected_alpha"] in (1.0, 100.0), record)


def test_config_points_at_the_sealed_asm_002b_manifest() -> None:
    config = json.loads(trainer.CONFIG.read_text(encoding="utf-8"))
    manifest = REPO_ROOT / config["dataset"]["manifest_path"]
    _expect(harness.sha256_file(manifest) == config["dataset"]["manifest_sha256"], "config manifest hash is stale")
    _expect(json.loads(manifest.read_text(encoding="utf-8"))["status"] == "frozen", "manifest not frozen")
    _expect(config["selection_split"] == "validation" and config["gate_split"] == harness.GATE_SPLIT, config)


def test_leaf_weights_follow_the_true_next_state() -> None:
    episode = _episode("a", 1, 1)
    episode["targets"]["state_delta"].append({"op": "add", "path": "/f/b", "value": {"count": 0.0, "noise": 0.1}})
    split = model.Blocks((episode["episode_id"],), None, None, None, None, None)
    weights = model.leaf_weights(split, {episode["episode_id"]: episode})
    _expect(abs(float(weights[0]) - 0.25) < 1e-9, weights)
