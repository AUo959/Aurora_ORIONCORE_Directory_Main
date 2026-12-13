"""Tests for the run-4 odds head and trainer on synthetic data only."""

from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path
from typing import Dict

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
for extra in (REPO_ROOT / "tools", REPO_ROOT / "tests"):
    if str(extra) not in sys.path:
        sys.path.insert(0, str(extra))

import asm_eval_harness as harness  # noqa: E402
import asm_run1_train as run1  # noqa: E402
import asm_run4_events as events  # noqa: E402
import asm_run4_train as trainer  # noqa: E402
import test_asm_run2 as base  # noqa: E402

np = pytest.importorskip("numpy")


def _expect(condition: object, message: object) -> None:
    """Fail the test with message when condition is falsy."""
    if not condition:
        pytest.fail(str(message))


def _odds_file(tmp_path: Path, episodes_path: Path) -> Dict[str, str]:
    """Write a sidecar whose odds equal the realized label of each synthetic turn; return its path and hash."""
    lines = []
    for line in episodes_path.read_text(encoding="utf-8").splitlines():
        episode = json.loads(line)
        odds = {"tick": 1.0 if "tick" in episode["targets"]["event_labels"] else 0.0}
        lines.append(json.dumps({"episode_id": episode["episode_id"], "event_probabilities": odds}, sort_keys=True))
    path = tmp_path / "event_odds.jsonl"
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return {"path": str(path), "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}


def _config(sha: str) -> Dict[str, object]:
    """Return a minimal run-4 config for the synthetic dataset."""
    return {"run_id": "asm-run4-test", "dataset": {"dataset_id": "asm.dataset.fake"}, "alpha_grid": [1.0, 100.0],
            "selection_split": "validation", "event_odds": {"sha256": sha},
            "event_head": {"alpha_grid": [0.1, 10.0], "threshold_grid": [0.3, 0.5]}}


def test_l2_only_strips_beliefs_and_keeps_world_targets() -> None:
    episode = base._episode("a", 1, 1)  # noqa: SLF001
    stripped = trainer.l2_only(episode)
    _expect(stripped["targets"]["belief_delta_summary"] == {} and stripped["targets"]["probability_targets"] == [],
            stripped["targets"])
    _expect(stripped["targets"]["state_delta"] == episode["targets"]["state_delta"], "state targets changed")
    _expect(episode["targets"]["belief_delta_summary"] == {"k": 0.01}, "input episode was mutated")


def test_odds_sidecar_hash_is_checked(tmp_path: Path) -> None:
    paths = base._sealed(tmp_path)  # noqa: SLF001
    odds = _odds_file(tmp_path, paths["episodes"])
    with pytest.raises(ValueError):
        events.load_odds(Path(odds["path"]), "0" * 64)
    loaded = events.load_odds(Path(odds["path"]), odds["sha256"])
    with pytest.raises(ValueError):
        events.odds_matrix(["missing"], loaded, ("tick",))


def test_threshold_and_brier_helpers() -> None:
    truth = np.array([[1.0, 0.0], [0.0, 1.0]])
    _expect(events.brier(truth, truth) == 0.0 and events.brier(1 - truth, truth) == 1.0, "brier")
    _expect(events.micro_f1(np.array([[0.4, 0.2], [0.1, 0.6]]), truth, 0.3) == 1.0, "f1 at 0.3")


def test_trainer_refuses_without_the_contract_flag(tmp_path: Path) -> None:
    paths = base._sealed(tmp_path)  # noqa: SLF001
    odds = _odds_file(tmp_path, paths["episodes"])
    inputs = trainer.run2.RunInputs(paths["manifest"], paths["episodes"], paths["splits"], tmp_path / "out", None,
                                    _config(odds["sha256"]))
    with pytest.raises(PermissionError):
        trainer.train_and_evaluate(trainer.Run4Inputs(inputs, Path(odds["path"])))
    _expect(not (tmp_path / "out").exists(), "refused run wrote outputs")


def test_end_to_end_on_synthetic_data(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    paths = base._sealed(tmp_path)  # noqa: SLF001
    odds = _odds_file(tmp_path, paths["episodes"])
    config = _config(odds["sha256"])
    auth = tmp_path / "authorization.json"
    auth.write_text(json.dumps({"status": "authorized", "run_id": config["run_id"], "dataset_id": "asm.dataset.fake",
                                "manifest_sha256": harness.sha256_file(paths["manifest"]), "ruling_id": "R",
                                "authorized_by": "owner", "source": "test"}), encoding="utf-8")
    monkeypatch.setattr(run1, "contract_flag", lambda *_: True)
    inputs = trainer.run2.RunInputs(paths["manifest"], paths["episodes"], paths["splits"], tmp_path / "out", auth,
                                    config)
    record = trainer.train_and_evaluate(trainer.Run4Inputs(inputs, Path(odds["path"])))
    test = json.loads((tmp_path / "out/evaluation_report.json").read_text())["scores"]["test"]
    _expect(test["candidate"]["event_brier"] < test["baselines"]["empirical_frequency"]["event_brier"], test)
    _expect(test["candidate"]["event_micro_f1"] == 1.0, test["candidate"])
    _expect(record["layer_scope"] == "L2" and record["belief_inputs"] == "stripped", record)
    first = json.loads((tmp_path / "out/predictions.jsonl").read_text().splitlines()[0])
    _expect("tick" in first["event_probabilities"] and first["belief_delta_summary"] == {}, first)
    head = events.load_head(tmp_path / "out/event_head.npz")
    _expect(head.record() == record["gates"]["events"], (head.record(), record["gates"]["events"]))


def test_config_points_at_the_sealed_asm_002d_manifest_and_odds() -> None:
    config = json.loads(trainer.CONFIG.read_text(encoding="utf-8"))
    _expect(config["dataset"]["dataset_id"] == "asm.dataset.asm-002d", config["dataset"])
    manifest = REPO_ROOT / config["dataset"]["manifest_path"]
    _expect(harness.sha256_file(manifest) == config["dataset"]["manifest_sha256"], "config manifest hash is stale")
    _expect(json.loads(manifest.read_text(encoding="utf-8"))["status"] == "frozen", "manifest not frozen")
    receipt = json.loads((REPO_ROOT / config["event_odds"]["receipt_path"]).read_text(encoding="utf-8"))
    _expect(receipt["event_odds_sha256"] == config["event_odds"]["sha256"], "config odds hash is stale")
    _expect(receipt["replicates"] == config["event_odds"]["replicates"], receipt)
    _expect(config["selection_split"] == "validation" and config["gate_split"] == harness.GATE_SPLIT, config)


def test_event_head_checkpoint_round_trips(tmp_path: Path) -> None:
    np = run1._np()  # noqa: SLF001
    x = np.array([[0.0, 1.0], [1.0, 0.0], [1.0, 1.0], [0.0, 0.0]])
    y = np.array([[0.1, 0.9], [0.8, 0.2], [0.6, 0.7], [0.2, 0.1]])
    head = events.OddsHead(run1.fit_ridge(x, y, 1.0), ("a", "b"), 1.0, 0.4)
    events.save_head(head, tmp_path / "event_head.npz")
    loaded = events.load_head(tmp_path / "event_head.npz")
    _expect(loaded.record() == head.record(), loaded.record())
    _expect(np.array_equal(loaded.probabilities(x), head.probabilities(x)), "reloaded head predicts differently")
