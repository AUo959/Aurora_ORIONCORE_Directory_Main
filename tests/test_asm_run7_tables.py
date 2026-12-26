"""Tests for the run-7 design checks: median tables, the phase lookup, the invented-leaf probe and event shares."""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any, Dict, List

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
for _path in (str(REPO_ROOT / "tools"), str(REPO_ROOT / "tests")):
    if _path not in sys.path:
        sys.path.insert(0, _path)

import asm_eval_harness as harness  # noqa: E402
import asm_origin_rollout as origins  # noqa: E402
import asm_rollout_harness as rollout  # noqa: E402
import asm_run7_event_check as event_check  # noqa: E402
import asm_run7_tables as tables  # noqa: E402

TURNS = 20
NAME = "border"
COUNTER = f"/conflicts/{NAME}/turns_active"
TREATY = {"enforcement_level": 0.65, "is_active": True, "phase": "ratification"}


def _expect(condition: object, message: object) -> None:
    """Fail the test with message when condition is falsy."""
    if not condition:
        pytest.fail(str(message))


def _state(played: int, resolves_at: int, jump: float = 0.0) -> Dict[str, Any]:
    """Return a state whose conflict counter stops once the conflict resolves."""
    phase = tables.RESOLVED if played >= resolves_at else "tension"
    return {"conflicts": {NAME: {"phase": phase, "turns_active": float(min(played, resolves_at))}},
            "factions": {"f1": {"economic_strength": 0.5 + jump * (played > 0)}}}


def _stream(index: int, resolves_at: int, jump: float = 0.0) -> rollout.Stream:
    """Return a 20-turn teacher stream."""
    states = [_state(played, resolves_at, jump) for played in range(TURNS + 1)]
    return rollout.Stream(f"s{index}", "fam", states[0], tuple(range(1, TURNS + 1)), tuple(states[1:]),
                          (("clash",),) * TURNS, ({"intervention_type": "gumas.none"},) * TURNS)


def _train() -> List[rollout.Stream]:
    """Return 60 train streams: two thirds resolve after turn 3, one third never; one in ten jumps."""
    return [_stream(i, 3 if i % 3 else 99, 0.4 if i % 10 == 0 else 0.0) for i in range(60)]


def _fitted() -> tables.Tables:
    """Return the tables of the train streams."""
    return tables.fit_tables([tables.snapshots(stream) for stream in _train()])


def test_the_median_table_ignores_rare_jumps_that_move_the_mean() -> None:
    """One stream in ten jumps by 0.4 on turn 1; the median change stays zero."""
    _expect(_fitted().by_path[(0, 1)]["/factions/f1/economic_strength"] == 0.0, "rare jumps must not move the median")


def test_the_phase_lookup_knows_whether_the_counter_still_runs() -> None:
    """At turn 6 the same table is right for resolved and running conflicts only when it reads the phase."""
    fitted = _fitted()
    for resolves_at, expected in ((3, 3.0), (99, 10.0)):
        start = _state(5, resolves_at)
        value = harness.leaves(tables.forecast(start, (5, 5), fitted, "phase"))[COUNTER]
        _expect(value == expected, (resolves_at, value))
    running = harness.leaves(tables.forecast(_state(5, 99), (5, 5), fitted, "median"))[COUNTER]
    _expect(running == 5.0, "the plain median follows the resolved majority")


def test_an_unknown_conflict_falls_back_to_the_pooled_phase() -> None:
    """A conflict name absent from train uses every train conflict in the same phase."""
    start = {"conflicts": {"new": _state(5, 99)["conflicts"][NAME]}, "factions": {}}
    guess = tables.forecast(start, (5, 1), _fitted(), "phase")
    _expect(guess["conflicts"]["new"]["turns_active"] == 6.0, guess)


def test_counter_rule_counts_exceptions() -> None:
    """The rule holds on the fixture and a broken stream is reported."""
    good = tables.snapshots(_stream(0, 3))
    _expect(tables.counter_rule([good]) == {"checked": TURNS, "exceptions": 0}, tables.counter_rule([good]))
    broken = [good[0], good[0], *good[2:]]
    _expect(tables.counter_rule([broken])["exceptions"] == 2, "a skipped and a doubled step")


def _evaluation(streams: List[rollout.Stream], clash: float = 1.0) -> tables.Evaluation:
    """Return an evaluation whose clock and branches are built from the streams themselves."""
    by_turn = {str(t): {"increments": {COUNTER: 0.5}, "label_rates": {"clash": 0.5}} for t in range(1, TURNS + 1)}
    branches: Dict[int, Dict[str, Dict[int, Any]]] = {}
    for origin in origins.ORIGINS:
        branches[origin[0]] = {s.stream_id: {
            step: {"replicates": 64, "event_probabilities": {"clash": clash},
                   "median_leaves": {k: v for k, v in harness.leaves(state).items() if isinstance(v, float)}}
            for step, state in enumerate(origins.origin_stream(s, *origin).states, 1)} for s in streams}
    return tables.Evaluation(streams, {"by_turn": by_turn, "sha256": "f" * 64}, branches)


def test_report_scores_both_tables_with_the_frozen_gate() -> None:
    """The phase table is exact at warm origins; clock odds fail only the event-share check."""
    report = tables.evaluate_family(_evaluation([_stream(0, 3), _stream(1, 99)]), _fitted(), {})
    warm = report["metric_0_4_0"]["phase"]["origins"]["6"]
    _expect(warm["state_mae"] == [0.0, 0.0, 0.0], warm)
    _expect("warm_event_captured_share_at_least_min" in report["metric_0_4_0"]["phase"]["failed_checks"], report)
    _expect(report["one_step_state_mae"]["phase"] <= report["one_step_state_mae"]["median"], report)
    fields = report["error_by_field"]["6"]["clock"]["1"]
    _expect(fields["turns_active"] > 0 and fields["economic_strength"] == 0.0, fields)


def test_invented_leaves_cost_nothing_under_the_frozen_metric() -> None:
    """Metric 0.4.0 walks the teacher's leaves only, so claiming every treaty never raises the error."""
    streams = [_stream(0, 3)]
    evaluation = _evaluation(streams)
    records = tables.table_rollouts(streams, _fitted(), "median", tables._odds(evaluation))  # noqa: SLF001
    claimed = tables.add_every_treaty(records, {"t1": TREATY})
    _expect("t1" in claimed[(1, "s0")][1]["world_state"]["treaties"], claimed[(1, "s0")][1])
    _expect("treaties" not in records[(1, "s0")][1]["world_state"], "the original rollouts must not change")
    plain, probe = (tables._scored(evaluation, found)["origins"]["1"]["state_mae"]  # noqa: SLF001
                    for found in (records, claimed))
    _expect(plain == probe, (plain, probe))


def test_event_odds_can_come_from_a_rollout_file() -> None:
    """With event rollouts given, the table states carry those odds instead of the clock's."""
    streams = [_stream(0, 3)]
    chosen = {(o, "s0"): {k: {"event_probabilities": {"clash": 0.9}} for k in range(1, h + 1)}
              for o, h in origins.ORIGINS}
    base = _evaluation(streams)
    evaluation = tables.Evaluation(base.streams, base.clock, base.branches, chosen)
    records = tables.table_rollouts(streams, _fitted(), "phase", tables._odds(evaluation))  # noqa: SLF001
    _expect(records[(6, "s0")][3]["event_probabilities"] == {"clash": 0.9}, records[(6, "s0")][3])


def _rows(count: int) -> List[event_check.Row]:
    """Return rows whose odds depend only on the phase of one conflict."""
    return [event_check.Row(1, {"a": "calm" if i % 2 else "war", "b": "calm"}, {"clash": 0.0 if i % 2 else 1.0})
            for i in range(count)]


def test_event_share_finds_the_conflict_that_sets_the_odds() -> None:
    """The informative conflict captures everything and the constant one nothing."""
    report = event_check.check({"train": _rows(40), "validation": _rows(20)}, 32)
    found = {name: entry["all_labels"] for name, entry in report["captured_by_phase_of"].items()}
    _expect(found == {"a": 1.0, "b": 0.0}, found)


def test_event_share_ignores_rare_phases_and_removes_replicate_noise() -> None:
    """A phase with too few train rows falls back to the clock; matching odds leave only the noise term."""
    _expect((1, "war") not in event_check.mean_odds(_rows(10), "a"), "five rows are too few")
    rows = [event_check.Row(1, {}, {"clash": 0.5})]
    clock = event_check.mean_odds(rows, None)
    error = event_check.reducible_error(rows, clock, clock, None, 26)
    _expect(error["clash"] == pytest.approx(-0.01), error)


def _dataset(root: Path) -> Dict[str, Path]:
    """Write a sealed two-family fixture (train and validation) and return its paths."""
    episodes = []
    for family, worlds in (("fam-a", range(6)), ("fam-b", range(6, 8))):
        for world in worlds:
            episodes += _episodes(family, world)
    paths = {name: root / f"{name}.json" for name in ("manifest", "splits", "clock", "branches", "odds")}
    paths["episodes"] = root / "episodes.jsonl"
    _write_jsonl(paths["episodes"], episodes)
    paths["splits"].write_text(json.dumps({"families": {"fam-a": "train", "fam-b": "validation"}}), encoding="utf-8")
    artifacts = [{"path": f"fx/{name}", "sha256": harness.sha256_file(root / name)}
                 for name in ("episodes.jsonl", "splits.json")]
    manifest = {"dataset_id": "asm.dataset.fixture", "artifacts": artifacts}
    paths["manifest"].write_text(json.dumps(manifest), encoding="utf-8")
    return paths


def _episodes(family: str, world: int) -> List[Dict[str, Any]]:
    """Return the episodes of one fixture stream."""
    stream = _stream(world, 3 if world % 2 else 99)
    before = [stream.initial, *stream.states[:-1]]
    return [{"episode_id": f"asm.episode.{family}.w{world}.t{turn:02d}",
             "scenario": {"scenario_family": family, "turn_index": turn, "total_turns": TURNS},
             "input": {"world_state_before": state, "intervention": {"intervention_type": "gumas.none"}},
             "teacher": {"world_state_after": after}, "targets": {"state_delta": [], "event_labels": ["clash"]}}
            for turn, state, after in zip(stream.turns, before, stream.states)]


def _write_jsonl(path: Path, rows: List[Dict[str, Any]]) -> None:
    """Write one JSON object per line."""
    path.write_text("".join(json.dumps(row) + "\n" for row in rows), encoding="utf-8")


def _write_scoring_files(paths: Dict[str, Path], episodes: List[Dict[str, Any]]) -> None:
    """Write clock statistics, branch records and an odds sidecar for the fixture."""
    held_out = rollout.build_streams([e for e in episodes if e["scenario"]["scenario_family"] == "fam-b"])
    evaluation = _evaluation(held_out)
    paths["clock"].write_text(json.dumps({"record_type": origins.CLOCK_RECORD, **evaluation.clock}), encoding="utf-8")
    rows = [dict(record, origin=origin, stream_id=stream_id, step=step)
            for origin, found in evaluation.branches.items() for stream_id, steps in found.items()
            for step, record in steps.items()]
    _write_jsonl(paths["branches"], rows)
    _write_jsonl(paths["odds"], [{"episode_id": e["episode_id"], "event_probabilities": {"clash": 0.5}}
                                 for e in episodes])


def test_both_tools_run_on_a_sealed_dataset_and_refuse_a_changed_split(tmp_path: Path) -> None:
    """The CLIs write reports that say no training happened; relabelled splits are refused."""
    paths = _dataset(tmp_path)
    _write_scoring_files(paths, harness.read_jsonl(paths["episodes"]))
    sealed = [f"--{name}={paths[name]}" for name in ("manifest", "episodes", "splits")]
    states, shares = tmp_path / "states.json", tmp_path / "shares.json"
    table_args = sealed + [f"--clock={paths['clock']}", f"--clock-sha256={harness.sha256_file(paths['clock'])}",
                           f"--eval-episodes={paths['episodes']}", f"--branches={paths['branches']}",
                           "--family=fam-b", f"--out={states}"]
    odds_args = sealed + [f"--odds={paths['odds']}", f"--odds-sha256={harness.sha256_file(paths['odds'])}",
                          f"--out={shares}"]
    _expect(tables.main(table_args) == 0 and event_check.main(odds_args) == 0, "both tools must succeed")
    for path in (states, shares):
        _expect(json.loads(path.read_text(encoding="utf-8"))["training_performed"] is False, path)
    _expect(json.loads(states.read_text(encoding="utf-8"))["train"]["streams"] == 6, "only train streams are fitted")
    paths["splits"].write_text(json.dumps({"families": {"fam-a": "train", "fam-b": "train"}}), encoding="utf-8")
    for run, args in ((tables.main, table_args), (event_check.main, odds_args)):
        with pytest.raises(ValueError):
            run(args)
