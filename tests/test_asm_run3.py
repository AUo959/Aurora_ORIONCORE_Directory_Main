"""Tests for the run-3 event head and trainer on synthetic data only."""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any, Dict, List

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
for extra in (REPO_ROOT / "tools", REPO_ROOT / "tests"):
    if str(extra) not in sys.path:
        sys.path.insert(0, str(extra))

import asm_eval_harness as harness  # noqa: E402
import asm_run1_train as run1  # noqa: E402
import asm_run3_events as events  # noqa: E402
import asm_run3_train as trainer  # noqa: E402
import test_asm_run2 as base  # noqa: E402

np = pytest.importorskip("numpy")
CONFIG = {"run_id": "asm-run3-test", "dataset": {"dataset_id": "asm.dataset.fake"}, "alpha_grid": [1.0, 100.0],
          "selection_split": "validation", "event_head": {"min_rule_count": 2, "threshold_grid": [0.3, 0.5]}}


def _expect(condition: object, message: object) -> None:
    """Fail the test with message when condition is falsy."""
    if not condition:
        pytest.fail(str(message))


def _stream(labels: List[List[str]], stream: int = 1) -> List[Dict[str, Any]]:
    """Return one stream whose turn t carries labels[t - 1]."""
    out = []
    for turn, chosen in enumerate(labels, start=1):
        episode = base._episode("a", stream, turn)  # noqa: SLF001
        episode["targets"]["event_labels"] = chosen
        out.append(episode)
    return out


def test_markov_rates_and_pure_turn_rules() -> None:
    train = _stream([["x"], ["x"], []]) + _stream([["x"], ["x"], ["x"]], stream=2)
    previous = events.previous_episodes(train)
    head = events.fit_head(train, ("x",), previous, min_rule_count=2)
    _expect(head.rates["x"] == {"first": 0.75, "after_on": 0.666667, "after_off": 0.5}, head.rates)
    _expect(head.rules == {"x|1|first": 1.0, "x|2|after_on": 1.0}, head.rules)
    third = train[2]
    _expect(events.probability(head, third, previous[third["episode_id"]], "x") == 0.666667, "rate fallback")


def test_threshold_maximizes_micro_f1_and_prefers_the_earlier_grid_value() -> None:
    probs = np.array([[0.9, 0.4], [0.2, 0.45]])
    truth = np.array([[1.0, 1.0], [0.0, 1.0]])
    threshold, sweep = events.choose_threshold(probs, truth, [0.3, 0.5])
    _expect(threshold == 0.3 and sweep[0]["event_micro_f1"] == 1.0, sweep)
    tied, _ = events.choose_threshold(np.array([[0.9]]), np.array([[1.0]]), [0.3, 0.5])
    _expect(tied == 0.3, tied)


def test_trainer_refuses_without_the_contract_flag(tmp_path: Path) -> None:
    paths = base._sealed(tmp_path)  # noqa: SLF001
    inputs = trainer.run2.RunInputs(paths["manifest"], paths["episodes"], paths["splits"], tmp_path / "out", None,
                                    CONFIG)
    with pytest.raises(PermissionError):
        trainer.train_and_evaluate(inputs)
    _expect(not (tmp_path / "out").exists(), "refused run wrote outputs")


def test_end_to_end_on_synthetic_data(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    paths = base._sealed(tmp_path)  # noqa: SLF001
    auth = tmp_path / "authorization.json"
    auth.write_text(json.dumps({"status": "authorized", "run_id": CONFIG["run_id"], "dataset_id": "asm.dataset.fake",
                                "manifest_sha256": harness.sha256_file(paths["manifest"]), "ruling_id": "R",
                                "authorized_by": "owner", "source": "test"}), encoding="utf-8")
    monkeypatch.setattr(run1, "contract_flag", lambda *_: True)
    record = trainer.train_and_evaluate(trainer.run2.RunInputs(
        paths["manifest"], paths["episodes"], paths["splits"], tmp_path / "out", auth, CONFIG))
    test = json.loads((tmp_path / "out/evaluation_report.json").read_text())["scores"]["test"]
    _expect(test["candidate"]["state_mae"] < test["baselines"]["persistence"]["state_mae"], test)
    _expect(test["candidate"]["event_micro_f1"] == 1.0, test["candidate"])
    _expect(record["trainer_version"] == trainer.TRAINER_VERSION, record)
    _expect(record["gates"]["events"]["version"] == events.HEAD_VERSION, record["gates"])


def test_config_points_at_the_sealed_asm_002c_manifest() -> None:
    config = json.loads(trainer.CONFIG.read_text(encoding="utf-8"))
    _expect(config["dataset"]["dataset_id"] == "asm.dataset.asm-002c", config["dataset"])
    manifest = REPO_ROOT / config["dataset"]["manifest_path"]
    _expect(harness.sha256_file(manifest) == config["dataset"]["manifest_sha256"], "config manifest hash is stale")
    _expect(json.loads(manifest.read_text(encoding="utf-8"))["status"] == "frozen", "manifest not frozen")
    _expect(config["selection_split"] == "validation" and config["gate_split"] == harness.GATE_SPLIT, config)
    _expect(0.0 < min(config["event_head"]["threshold_grid"]) and config["event_head"]["min_rule_count"] > 0, config)
