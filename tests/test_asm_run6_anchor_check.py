"""Tests for the run-6 design check: the frozen run-5 model re-anchored on the turn clock."""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any, Dict

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
for _path in (str(REPO_ROOT / "tools"), str(REPO_ROOT / "tests")):
    if _path not in sys.path:
        sys.path.insert(0, _path)

np = pytest.importorskip("numpy")

import asm_eval_harness as harness  # noqa: E402
import asm_origin_rollout as origins  # noqa: E402
import asm_run6_anchor_check as anchor_check  # noqa: E402
import test_asm_run5 as run5_tests  # noqa: E402


def _expect(condition: object, message: object) -> None:
    """Fail the test with message when condition is falsy."""
    if not condition:
        pytest.fail(str(message))


def _anchor(clock_odds: float = 0.4) -> anchor_check.Anchor:
    """Return a one-column anchor for turn 1."""
    return anchor_check.Anchor({1: np.array([0.02])}, {1: np.array([clock_odds])},
                               {1: np.array([0.05])}, {1: np.array([0.6])})


def test_anchored_step_replaces_the_mean_and_damps_the_deviation() -> None:
    """The formula is clock + weight * (model - model mean) for increments and odds."""
    raw = (np.array([0.07]), np.array([0.7]))
    inc, odds = anchor_check._combine(_anchor(), 1, 0.5, raw)  # noqa: SLF001
    _expect(inc[0] == pytest.approx(0.03) and odds[0] == pytest.approx(0.45), (inc, odds))
    inc, odds = anchor_check._combine(_anchor(), 1, 0.0, raw)  # noqa: SLF001
    _expect(inc[0] == pytest.approx(0.02) and odds[0] == pytest.approx(0.4), "weight 0 must be the clock")
    _expect(anchor_check._combine(None, 1, 0.5, raw) is raw, "no anchor must leave run 5 unchanged")  # noqa: SLF001


def test_anchored_odds_stay_probabilities() -> None:
    """Odds are clipped inside (0, 1)."""
    low = anchor_check._combine(_anchor(0.0), 1, 1.0, (np.array([0.0]), np.array([0.1])))[1]  # noqa: SLF001
    high = anchor_check._combine(_anchor(0.9), 1, 1.0, (np.array([0.0]), np.array([1.0])))[1]  # noqa: SLF001
    _expect(low[0] == anchor_check.ODDS_FLOOR and high[0] == 1.0 - anchor_check.ODDS_FLOOR, (low, high))


def test_prior_turn_is_rebuilt_from_the_two_observed_states() -> None:
    """A warm start's previous delta is the change between the states; a cold start has none."""
    item = {"previous": {"world_state_before": {"f": {"a": 0.2, "b": 1.0}}, "event_labels": ["clash"]},
            "initial_world_state": {"f": {"a": 0.25, "b": 1.0}}}
    targets = anchor_check._prior_targets(item)["targets"]  # noqa: SLF001
    _expect(targets["state_delta"] == [{"op": "increment", "path": "/f/a", "value": 0.05}], targets)
    _expect(targets["event_labels"] == ["clash"], targets)
    _expect(anchor_check._prior_targets({"previous": None}) is None, "cold start")  # noqa: SLF001


def _setup(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Dict[str, Any]:
    """Train run 5 on synthetic data and write a clock and rollout inputs for the check."""
    trained = run5_tests._trained(tmp_path, monkeypatch)  # noqa: SLF001
    paths = trained["paths"]
    (tmp_path / "out/provenance.json").write_text(json.dumps(trained["record"]), encoding="utf-8")
    clock = tmp_path / "clock.json"
    origins.main(["fit-clock", "--manifest", str(paths["manifest"]), "--episodes", str(paths["episodes"]),
                  "--splits", str(paths["splits"]), "--out", str(clock)])
    turn = min(int(t) for t in json.loads(clock.read_text(encoding="utf-8"))["by_turn"])
    start = {"f": {"a": {"count": 1.0, "noise": 0.5}}, "phase": "calm"}
    item = {"stream_id": "asm.episode.c.w1", "origin": turn, "previous": None, "initial_world_state": start,
            "turns": [turn], "interventions": {str(turn): run5_tests.NONE}}
    inputs = tmp_path / "inputs.jsonl"
    inputs.write_text(json.dumps(item) + "\n", encoding="utf-8")
    args = ["--run-dir", str(tmp_path / "out"), "--train-manifest", str(paths["manifest"]),
            "--train-episodes", str(paths["episodes"]), "--train-splits", str(paths["splits"]),
            "--clock", str(clock), "--inputs", str(inputs), "--damping", "0.85"]
    return {"args": args, "sha": harness.sha256_file(clock), "paths": paths, "item": item}


def test_check_runs_on_a_frozen_model_without_changing_it(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """The CLI writes raw, anchored and one-step files and leaves the checkpoint bytes alone."""
    setup = _setup(tmp_path, monkeypatch)
    before = {p.name: harness.sha256_file(p) for p in (tmp_path / "out").iterdir()}
    first = next(origins.iter_jsonl(setup["paths"]["episodes"]))
    family = first["scenario"]["scenario_family"]
    out = tmp_path / "check"
    anchor_check.main(setup["args"] + ["--clock-sha256", setup["sha"], "--out", str(out), "--eval-episodes",
                                       str(setup["paths"]["episodes"]), "--family", family])
    _expect(sorted(p.name for p in out.iterdir()) == ["anchored_0.85.jsonl", "one_step.jsonl", "raw.jsonl"],
            list(out.iterdir()))
    record = harness.read_jsonl(out / "anchored_0.85.jsonl")[0]
    _expect(record["origin"] == setup["item"]["origin"] and "tick" in record["event_probabilities"], record)
    _expect(before == {p.name: harness.sha256_file(p) for p in (tmp_path / "out").iterdir()}, "checkpoint changed")


def test_check_refuses_an_unpinned_clock_and_an_output_inside_git(tmp_path: Path,
                                                                  monkeypatch: pytest.MonkeyPatch) -> None:
    """Both guards stop before any rollout is written."""
    setup = _setup(tmp_path, monkeypatch)
    with pytest.raises(ValueError):
        anchor_check.main(setup["args"] + ["--clock-sha256", "0" * 64, "--out", str(tmp_path / "check")])
    inside = REPO_ROOT / "reports" / "asm-run6-must-not-exist"
    with pytest.raises((ValueError, SystemExit, RuntimeError)):
        anchor_check.main(setup["args"] + ["--clock-sha256", setup["sha"], "--out", str(inside)])
    _expect(not inside.exists(), "wrote inside the repository")


def test_check_refuses_a_split_file_that_is_not_the_sealed_one(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Relabelling a held-out family as train must not reach the vocabulary or the anchor."""
    setup = _setup(tmp_path, monkeypatch)
    splits = json.loads(setup["paths"]["splits"].read_text(encoding="utf-8"))
    splits["families"] = {family: "train" for family in splits["families"]}
    altered = tmp_path / "altered" / "splits.json"
    altered.parent.mkdir()
    altered.write_text(json.dumps(splits), encoding="utf-8")
    args = [str(altered) if value == str(setup["paths"]["splits"]) else value for value in setup["args"]]
    with pytest.raises(ValueError):
        anchor_check.main(args + ["--clock-sha256", setup["sha"], "--out", str(tmp_path / "check")])
