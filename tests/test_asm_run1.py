"""Tests for the run-1 package: serializer, authorization guard, ridge model and prediction decoding."""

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
import asm_run1_train as trainer  # noqa: E402

CONFIG = json.loads((REPO_ROOT / "catalog/asm_run1_config.json").read_text(encoding="utf-8"))


def _expect(condition: object, message: object) -> None:
    """Fail the test with message when condition is falsy."""
    if not condition:
        pytest.fail(str(message))


def _episode(family: str, turn: int, labels: List[str]) -> Dict[str, Any]:
    """Return a minimal two-leaf episode."""
    return {
        "episode_id": f"asm.episode.{family}.w1.e1.mask-full.c0.t{turn:02d}",
        "scenario": {"scenario_family": family, "turn_index": turn, "total_turns": 3},
        "input": {"world_state_before": {"x": 0.1 * turn, "y": 1.0, "phase": "calm"}, "intervention": {}},
        "targets": {
            "state_delta": [{"op": "increment", "path": f"/{family_leaf(family)}", "value": 0.1}],
            "event_labels": labels,
            "belief_delta_summary": {f"k.{family}": 0.01},
        },
    }


def family_leaf(family: str) -> str:
    """Return the leaf a family moves: train moves x, held-out families move y."""
    return "x" if family == "a" else "y"


def _stream(family: str, labels: List[str]) -> List[Dict[str, Any]]:
    """Return a three-turn stream."""
    return [_episode(family, turn, labels) for turn in (1, 2, 3)]


def _sealed(tmp_path: Path, status: str = "frozen") -> Dict[str, Path]:
    """Write a sealed three-family dataset and return its paths."""
    shard = tmp_path / "episodes.jsonl"
    episodes = _stream("a", ["e"]) + _stream("b", ["e", "f"]) + _stream("c", [])
    shard.write_text("".join(json.dumps(e) + "\n" for e in episodes), encoding="utf-8")
    splits = tmp_path / "splits.json"
    splits.write_text(json.dumps({"leakage_check": "passed", "families": {"a": "train", "b": "validation",
                                                                          "c": "test"}}), encoding="utf-8")
    manifest = tmp_path / "manifest.json"
    manifest.write_text(json.dumps({"dataset_id": "asm.dataset.fake", "status": status, "artifacts": [
        {"path": "fake/episodes.jsonl", "sha256": harness.sha256_file(shard)},
        {"path": "fake/splits.json", "sha256": harness.sha256_file(splits)},
    ]}), encoding="utf-8")
    return {"manifest": manifest, "episodes": shard, "splits": splits}


def test_vocabulary_is_fitted_on_train_only(tmp_path: Path) -> None:
    paths = _sealed(tmp_path)
    data = feats.serialize(paths["manifest"], paths["episodes"], paths["splits"])
    _expect(data.vocab.increment_paths == ("/x",), data.vocab)
    _expect(data.vocab.labels == ("e",) and data.vocab.belief_keys == ("k.a",), data.vocab)
    _expect(data.vocab.state_paths == ("/x", "/y"), data.vocab.state_paths)


def test_serialization_is_deterministic_and_widths_match(tmp_path: Path) -> None:
    paths = _sealed(tmp_path)
    first = feats.serialize(paths["manifest"], paths["episodes"], paths["splits"])
    second = feats.serialize(paths["manifest"], paths["episodes"], paths["splits"])
    _expect(first.serialization_sha256 == second.serialization_sha256, "serialization hash moved")
    row = first.rows["train"][1]
    _expect(len(row["x"]) == first.vocab.feature_width(), len(row["x"]))
    _expect(row["x"][2] == 0.1, "turn 2 must see turn 1's increment of /x")


def test_unsealed_or_tampered_dataset_is_refused(tmp_path: Path) -> None:
    paths = _sealed(tmp_path, status="draft")
    with pytest.raises(ValueError):
        feats.serialize(paths["manifest"], paths["episodes"], paths["splits"])
    (tmp_path / "t").mkdir()
    paths = _sealed(tmp_path / "t")
    paths["splits"].write_text(json.dumps({"leakage_check": "passed", "families": {}}), encoding="utf-8")
    with pytest.raises(ValueError):
        feats.serialize(paths["manifest"], paths["episodes"], paths["splits"])


def test_trainer_refuses_while_the_contract_flag_is_false(tmp_path: Path) -> None:
    _expect(trainer.contract_flag() is False, "contract flag flipped without a recorded go")
    paths = _sealed(tmp_path)
    with pytest.raises(PermissionError):
        trainer.check_authorization(None, CONFIG, paths["manifest"])


def _contract(tmp_path: Path, flag: bool) -> Path:
    """Write a contract stub with the given training flag."""
    path = tmp_path / "contract.json"
    path.write_text(json.dumps({"first_slice": {"model_training_authorized": flag}}), encoding="utf-8")
    return path


def _authorization(tmp_path: Path, manifest: Path, **override: Any) -> Path:
    """Write an authorization record for the configured run."""
    record = {
        "status": "authorized",
        "run_id": CONFIG["run_id"],
        "dataset_id": CONFIG["dataset"]["dataset_id"],
        "manifest_sha256": harness.sha256_file(manifest),
        "ruling_id": "RULING-TEST",
        "authorized_by": "owner",
        "source": "test",
    }
    record.update(override)
    path = tmp_path / "authorization.json"
    path.write_text(json.dumps(record), encoding="utf-8")
    return path


def test_authorization_must_match_run_dataset_and_manifest(tmp_path: Path) -> None:
    paths = _sealed(tmp_path)
    contract = _contract(tmp_path, True)
    good = _authorization(tmp_path, paths["manifest"])
    _expect(trainer.check_authorization(good, CONFIG, paths["manifest"], contract)["ruling_id"] == "RULING-TEST", "ok")
    for override in ({"manifest_sha256": "0" * 64}, {"run_id": "other"}, {"ruling_id": ""}, {"status": "draft"}):
        bad = _authorization(tmp_path, paths["manifest"], **override)
        with pytest.raises(PermissionError):
            trainer.check_authorization(bad, CONFIG, paths["manifest"], contract)
    with pytest.raises(PermissionError):
        trainer.check_authorization(good, CONFIG, paths["manifest"], _contract(tmp_path, False))


def test_outputs_inside_the_repository_are_refused(tmp_path: Path) -> None:
    with pytest.raises(ValueError):
        trainer.check_output_dir(REPO_ROOT / "reports" / "run1")
    trainer.check_output_dir(tmp_path / "run1")


def test_config_points_at_the_sealed_manifest() -> None:
    manifest = REPO_ROOT / CONFIG["dataset"]["manifest_path"]
    _expect(harness.sha256_file(manifest) == CONFIG["dataset"]["manifest_sha256"], "config manifest hash is stale")
    _expect(json.loads(manifest.read_text(encoding="utf-8"))["status"] == "frozen", "manifest not frozen")
    _expect(CONFIG["selection_split"] == "validation" and CONFIG["gate_split"] == harness.GATE_SPLIT, CONFIG)


def test_ridge_recovers_a_linear_map_and_decodes_predictions() -> None:
    np = pytest.importorskip("numpy")
    x = np.array([[float(i), float(i % 3), 1.0] for i in range(30)])
    y = np.column_stack([2.0 * x[:, 0] - x[:, 1], 0.5 * x[:, 1] + 3.0])
    model = trainer.fit_ridge(x, y, 1e-6)
    _expect(np.allclose(model.predict(x), y, atol=1e-3), "ridge did not fit an exact linear map")
    vocab = feats.Vocabulary(("/x",), ("/x", "/gone"), ("e",), ("k",))
    decoded = trainer._decode([0.25, 9.0, 0.7, -0.01], {"x": 1.0}, vocab, 0.5)
    _expect(decoded["state_delta"] == [{"op": "increment", "path": "/x", "value": 0.25}], decoded)
    _expect(decoded["event_labels"] == ["e"] and decoded["belief_delta_summary"] == {"k": -0.01}, decoded)
