"""Tests for metric 0.4.0: clock statistics, origins, clamped baselines, branch-odds scoring, the gate and the CLI."""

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
import test_asm_rollout_harness as base  # noqa: E402

LEAF = "/factions/f1/military_strength"
REPLICATES = 64


def _expect(condition: object, message: object) -> None:
    """Fail the test with message when condition is falsy."""
    if not condition:
        pytest.fail(str(message))


def _clock(episodes: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Return clock statistics fitted on family a."""
    return origins.fit_clock(episodes, {"a": "train", "b": "test"}, {"source_dataset_id": "asm.dataset.fixture"})


def _branches(streams: List[rollout.Stream], odds: float) -> Dict[int, Dict[str, Dict[int, Dict[str, Any]]]]:
    """Return branch records whose medians are the teacher's states and whose clash odds are constant."""
    found: Dict[int, Dict[str, Dict[int, Dict[str, Any]]]] = {}
    for origin in origins.ORIGINS:
        found[origin[0]] = {}
        for stream in streams:
            part = origins.origin_stream(stream, *origin)
            found[origin[0]][stream.stream_id] = {
                step: {"replicates": REPLICATES, "event_probabilities": {"clash": odds},
                       "median_leaves": {k: v for k, v in harness.leaves(state).items() if isinstance(v, float)}}
                for step, state in enumerate(part.states, 1)}
    return found


def _candidate(streams: List[rollout.Stream], odds: float) -> Dict[Any, Any]:
    """Return candidate rollouts with the teacher's states and constant clash odds."""
    return {(origin[0], s.stream_id): {
        step: {"world_state": state, "event_probabilities": {"clash": odds}}
        for step, state in enumerate(origins.origin_stream(s, *origin).states, 1)}
        for origin in origins.ORIGINS for s in streams}


def _slow_clock(streams: List[rollout.Stream]) -> Dict[str, Any]:
    """Return a clock that understates the teacher's increment and says 0.5 for every event."""
    by_turn = {str(t): {"increments": {LEAF: base.STEP / 2}, "label_rates": {"clash": 0.5}}
               for t in streams[0].turns}
    return {"by_turn": by_turn, "sha256": "f" * 64}


def test_clock_reads_only_the_train_split_by_turn() -> None:
    """Rates and increments are per-turn means of train episodes."""
    held_out = base._episodes("b")  # noqa: SLF001
    for episode in held_out:
        episode["targets"]["event_labels"] = ["leak"]
    clock = _clock(base._episodes("a") + held_out)  # noqa: SLF001
    _expect(clock["episodes"] == 40, clock["episodes"])
    _expect(clock["by_turn"]["2"]["label_rates"] == {"clash": 1.0}, clock["by_turn"]["2"])
    _expect(clock["by_turn"]["3"]["label_rates"] == {}, clock["by_turn"]["3"])
    _expect(clock["by_turn"]["3"]["increments"][LEAF] == pytest.approx(base.STEP), clock["by_turn"]["3"])
    with pytest.raises(ValueError):
        origins.fit_clock(held_out, {"b": "test"}, {})


def test_load_clock_refuses_a_file_that_is_not_the_pinned_one(tmp_path: Path) -> None:
    """The pinned hash and the record type are both checked."""
    path = tmp_path / "clock.json"
    path.write_text(json.dumps(_clock(base._episodes("a"))), encoding="utf-8")  # noqa: SLF001
    digest = harness.sha256_file(path)
    _expect(origins.load_clock(path, digest)["sha256"] == digest, digest)
    with pytest.raises(ValueError):
        origins.load_clock(path, "0" * 64)
    path.write_text("{}", encoding="utf-8")
    with pytest.raises(ValueError):
        origins.load_clock(path, harness.sha256_file(path))


def test_warm_origin_starts_from_the_teacher_state_before_the_turn() -> None:
    """A warm input holds the origin state and one earlier turn, never a later teacher value."""
    stream = rollout.build_streams(base._episodes("a", 1))[0]  # noqa: SLF001
    part = origins.origin_stream(stream, 6, 10)
    _expect(part.turns == tuple(range(6, 16)) and part.initial == stream.states[4], part.turns)
    item = origins.origin_inputs(stream, 6, 10)
    _expect(item["initial_world_state"] == stream.states[4], item["initial_world_state"])
    _expect(item["previous"] == {"world_state_before": stream.states[3], "event_labels": []}, item["previous"])
    _expect(sorted(map(int, item["interventions"])) == list(range(6, 16)), item["interventions"])
    _expect(set(item) == set(rollout.rollout_inputs(part)) | {"origin", "previous"}, sorted(item))
    _expect(origins.origin_inputs(stream, 1, 20)["previous"] is None, "a cold start has no earlier turn")


def test_increment_baselines_never_leave_the_bounds() -> None:
    """A clock and a drift that would overshoot 1.0 are clamped."""
    stream = rollout.build_streams(base._episodes("a", 1))[0]  # noqa: SLF001
    by_turn = {str(t): {"increments": {LEAF: 0.3}, "label_rates": {}} for t in stream.turns}
    for name in ("clock", "drift"):
        records = origins._baseline(stream, {"by_turn": by_turn}, name)  # noqa: SLF001
        values = [records[step]["world_state"]["factions"]["f1"]["military_strength"] for step in sorted(records)]
        _expect(max(values) == 1.0 and values[0] == pytest.approx(0.5), values)


def test_captured_share_is_zero_for_the_clock_and_one_for_the_branch_odds() -> None:
    """The two reference points of the event score hold, up to the finite-sample correction."""
    streams = rollout.build_streams(base._episodes("a"))  # noqa: SLF001
    branches = _branches(streams, 0.2)[6]
    parts = [origins.origin_stream(s, 6, 10) for s in streams]

    def constant(odds: float):
        """Return a predictor with constant clash odds."""
        return lambda s: {k: {"event_probabilities": {"clash": odds}} for k in range(1, len(s.turns) + 1)}

    clock = origins.event_curve(parts, constant(0.5), branches, ["clash"])
    exact = origins.event_curve(parts, constant(0.2), branches, ["clash"])
    _expect(origins.captured_share(clock, clock) == 0.0, clock)
    _expect(origins.captured_share(exact, clock) == pytest.approx(1.0, abs=0.05), exact)
    _expect(origins.expected_skill(clock[0], clock[0]) == 0.0, clock[0])
    _expect(origins.captured_share(exact, [(0.0, 0.1)] * 5) is None, "no reachable excess means no share")


def test_gate_passes_the_teacher_and_fails_the_clock_odds() -> None:
    """Teacher states with exact odds pass every check; the clock's own odds fail only the share check."""
    streams = rollout.build_streams(base._episodes("a"))  # noqa: SLF001
    clock, branches = _slow_clock(streams), _branches(streams, 0.2)
    good = origins.build_report(streams, origins.Scoring(clock, branches, _candidate(streams, 0.2)))
    _expect(good["quality_gate"]["status"] == "passed", good["quality_gate"])
    bad = origins.build_report(streams, origins.Scoring(clock, branches, _candidate(streams, 0.5)))["quality_gate"]
    failed = [name for name, ok in bad["checks"].items() if not ok]
    _expect(bad["status"] == "failed" and failed == ["warm_event_captured_share_at_least_min"], failed)
    _expect(bad["warm_event_captured_share"] == 0.0, bad)


def test_gate_fails_missing_rollouts_and_is_not_run_without_a_candidate() -> None:
    """A stream without records fails; a baselines-only report does not claim a result."""
    streams = rollout.build_streams(base._episodes("a"))  # noqa: SLF001
    clock, branches = _slow_clock(streams), _branches(streams, 0.2)
    missing = _candidate(streams, 0.2)
    del missing[(6, streams[0].stream_id)]
    gate = origins.build_report(streams, origins.Scoring(clock, branches, missing))["quality_gate"]
    _expect(gate["status"] == "failed" and not gate["checks"]["origin_6_invalid_transition_rate_ok"], gate)
    only = origins.build_report(streams, origins.Scoring(clock, branches))["quality_gate"]
    _expect(only["status"] == "not_run", only)


def test_exact_baselines_are_compared_instead_of_divided_by() -> None:
    """With a clock that is exact on state, a tied candidate meets the state bars and a worse one fails them."""
    streams = rollout.build_streams(base._episodes("b"))  # noqa: SLF001
    clock, branches = _clock(base._episodes("a")), _branches(streams, 0.2)  # noqa: SLF001
    exact = _candidate(streams, 0.2)
    checks = origins.build_report(streams, origins.Scoring(clock, branches, exact))["quality_gate"]["checks"]
    _expect(all(ok for name, ok in checks.items() if "_state_" in name), checks)
    worse = {key: {step: dict(record, world_state=base._state(0.9)) for step, record in steps.items()}  # noqa: SLF001
             for key, steps in exact.items()}
    checks = origins.build_report(streams, origins.Scoring(clock, branches, worse))["quality_gate"]["checks"]
    _expect(not any(ok for name, ok in checks.items() if "_state_" in name), checks)
    _expect(origins.expected_skill((0.0, 0.0), (0.0, 0.0)) == 0.0, "exact tie on events")
    _expect(origins.expected_skill((0.1, 0.0), (0.0, 0.0)) == -1.0, "worse than an exact clock")


def test_thresholds_are_the_predeclared_ones() -> None:
    """The bars match section 3 of the run-6 design."""
    _expect(origins.THRESHOLDS == {
        "cold_state_mae_ratio_max_at_h1_h5_h10_h20": 1.05,
        "warm_state_mae_ratio_max_at_h1_h5": 0.95,
        "warm_state_mae_ratio_max_at_h10": 1.0,
        "warm_event_captured_share_min_mean_h1_h5": 0.10,
        "expected_brier_skill_min_every_step": -0.01,
        "invalid_transition_rate_max_every_step": 0.01,
        "invariant_violation_rate_max_every_step": 0.01,
    }, origins.THRESHOLDS)


def test_one_step_report_scores_the_clock_beside_a_candidate() -> None:
    """On a teacher that follows the clock, the clock is exact and an empty candidate is invalid."""
    episodes = base._episodes("b")  # noqa: SLF001
    train = base._episodes("a")  # noqa: SLF001
    report = origins.one_step_report(episodes, _clock(train), base._reference(train), {})  # noqa: SLF001
    _expect(report["clock"]["state_mae"] == pytest.approx(0.0, abs=1e-6), report["clock"])
    _expect(report["clock"]["event_brier"] == 0.0 and report["clock"]["event_micro_f1"] == 1.0, report["clock"])
    _expect(report["candidate"]["invalid_transition_rate"] == 1.0, report["candidate"])


def _write_jsonl(path: Path, records: List[Dict[str, Any]]) -> str:
    """Write records and return the path as a string."""
    path.write_text("".join(json.dumps(r) + "\n" for r in records), encoding="utf-8")
    return str(path)


def _files(tmp_path: Path, odds: float) -> Dict[str, str]:
    """Write one family's score inputs and return their paths."""
    episodes = base._episodes("b")  # noqa: SLF001
    streams = rollout.build_streams(episodes)
    branches = [dict(record, origin=origin, stream_id=stream_id, step=step)
                for origin, by_stream in _branches(streams, 0.2).items()
                for stream_id, steps in by_stream.items() for step, record in steps.items()]
    rows = []
    for (origin, stream_id), steps in _candidate(streams, odds).items():
        rows += [{"origin": origin, "stream_id": stream_id, "step": k,
                  "state_delta": [{"op": "increment", "path": LEAF, "value": base.STEP}],
                  "event_probabilities": r["event_probabilities"]} for k, r in steps.items()]
    clock = tmp_path / "clock.json"
    clock.write_text(json.dumps(dict(_slow_clock(streams), record_type=origins.CLOCK_RECORD)), encoding="utf-8")
    return {"episodes": _write_jsonl(tmp_path / "episodes.jsonl", episodes), "clock": str(clock),
            "branches": _write_jsonl(tmp_path / "branches.jsonl", branches),
            "rollouts": _write_jsonl(tmp_path / "rollouts.jsonl", rows), "sha": harness.sha256_file(clock)}


@pytest.mark.parametrize(("odds", "code"), [(0.2, 0), (0.5, 1)])
def test_score_command_exit_code_follows_the_gate(tmp_path: Path, odds: float, code: int) -> None:
    """The CLI writes the report, applies candidate deltas and exits 1 on a failed gate."""
    files = _files(tmp_path, odds)
    out = tmp_path / "report.json"
    result = origins.main(["score", "--episodes", files["episodes"], "--family", "b", "--clock", files["clock"],
                           "--clock-sha256", files["sha"], "--branches", files["branches"],
                           "--rollouts", files["rollouts"], "--out", str(out)])
    report = json.loads(out.read_text(encoding="utf-8"))
    _expect(result == code, report["quality_gate"])
    _expect(report["branches_sha256"] == harness.sha256_file(Path(files["branches"])), report["branches_sha256"])


def test_inputs_command_writes_every_origin_and_rejects_an_unknown_family(tmp_path: Path) -> None:
    """One line per origin and stream."""
    episodes = _write_jsonl(tmp_path / "e.jsonl", base._episodes("b"))  # noqa: SLF001
    out = tmp_path / "inputs.jsonl"
    _expect(origins.main(["inputs", "--episodes", episodes, "--family", "b", "--out", str(out)]) == 0, "exit code")
    items = harness.read_jsonl(out)
    _expect(sorted(i["origin"] for i in items) == [1, 1, 6, 6, 11, 11], [i["origin"] for i in items])
    with pytest.raises(ValueError):
        origins.main(["inputs", "--episodes", episodes, "--family", "zzz", "--out", str(out)])
