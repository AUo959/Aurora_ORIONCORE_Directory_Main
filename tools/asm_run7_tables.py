#!/usr/bin/env python3
"""Run-7 design check: how far per-horizon median tables get on G4 metric 0.4.0 without a trained model."""

# Queue item aurora-llm-asm-run7-clock-residual-design. The turn clock adds mean increments, but the state metric is an
# absolute error, which a median minimizes. This tool measures two forecasters made only of medians over the asm-002d
# train split, both read directly for a horizon instead of being stepped:
#     median: median change from the origin turn to the target turn, per state path
#     phase:  the same, except that a conflict's fields use the median change of train conflicts that were in the same
#             phase at the origin: the same named conflict when there are enough, else every conflict in that phase
#             (the phase is an input that no ASM model has read so far)
# Event odds are the clock's, or those of an existing rollout file. Nothing here has a weight or an optimizer. It is
# scored with the frozen metric 0.4.0 harness on families that earlier runs already used, so a pass is design evidence,
# never a G4 result.

from __future__ import annotations

import argparse
import json
import statistics
import sys
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable, Dict, Iterable, Iterator, List, Optional, Sequence, Tuple

sys.path.insert(0, str(Path(__file__).resolve().parent))

import asm_episode_validator as validator  # noqa: E402
import asm_eval_harness as harness  # noqa: E402
import asm_origin_rollout as origins  # noqa: E402
import asm_rollout_harness as rollout  # noqa: E402

TABLES_VERSION = "asm-run7-tables/0.1.0"
CONFLICT_FIELDS = ("turns_active", "stalemate_index", "deescalation_probability", "casualty_index")
COUNTER = "turns_active"
RESOLVED = "resolution"
MIN_NAMED_SAMPLES = 30
MIN_PHASE_SAMPLES = 5
VARIANTS = ("median", "phase")
REPORT_STEPS = (1, 5, 10, 20)

Record = Dict[str, Any]
Leaves = Dict[str, Any]
Window = Tuple[int, int]


# --------------------------------------------------------------------------- tables


def _numeric(state: Record) -> Leaves:
    return {path: value for path, value in harness.leaves(state).items() if harness._is_number(value)}  # noqa: SLF001


def _boundary_states(stream: rollout.Stream) -> List[Record]:
    """Return the state before turn 1 followed by the state after every turn."""
    return [stream.initial, *stream.states]


def _phases(state: Record) -> Dict[str, str]:
    return {name: conflict["phase"] for name, conflict in state.get("conflicts", {}).items()}


@dataclass(frozen=True)
class Snapshot:
    """The numeric leaves and conflict phases of one state."""

    leaves: Leaves
    phases: Dict[str, str]


def snapshots(stream: rollout.Stream) -> List[Snapshot]:
    """Return one snapshot per turn boundary of a stream."""
    return [Snapshot(_numeric(state), _phases(state)) for state in _boundary_states(stream)]


@dataclass(frozen=True)
class Tables:
    """Median changes by (turns already played, horizon): per path, per (path, origin phase), per (field, phase)."""

    by_path: Dict[Window, Dict[str, float]]
    by_named: Dict[Window, Dict[Tuple[str, str], float]]
    by_phase: Dict[Window, Dict[Tuple[str, str], float]]


def _field(path: str) -> str:
    return "trust_scores" if "/trust_scores/" in path else path.rsplit("/", 1)[-1]


def _path_changes(before: Snapshot, after: Snapshot) -> Iterator[Tuple[str, float]]:
    for path, value in before.leaves.items():
        if path in after.leaves:
            yield path, after.leaves[path] - value


def _named_changes(before: Snapshot, after: Snapshot) -> Iterator[Tuple[Tuple[str, str], float]]:
    for name, phase in before.phases.items():
        for field in CONFLICT_FIELDS:
            path = f"/conflicts/{name}/{field}"
            if path in before.leaves and path in after.leaves:
                yield (path, phase), after.leaves[path] - before.leaves[path]


def _phase_changes(before: Snapshot, after: Snapshot) -> Iterator[Tuple[Tuple[str, str], float]]:
    for (path, phase), change in _named_changes(before, after):
        yield (_field(path), phase), change


def _medians(streams: Sequence[List[Snapshot]], window: Window, changes: Callable[..., Iterable[Tuple[Any, float]]],
             least: int) -> Dict[Any, float]:
    """Return key -> median change over a window, for keys seen at least `least` times."""
    found: Dict[Any, List[float]] = defaultdict(list)
    start, horizon = window
    for stream in streams:
        for key, change in changes(stream[start], stream[start + horizon]):
            found[key].append(change)
    return {key: statistics.median(values) for key, values in found.items() if len(values) >= least}


def scored_windows(turns: int) -> List[Window]:
    """Return every (turns played, horizon) that G3 and G4 read: all single steps plus the G4 origins."""
    windows = {(start, 1) for start in range(turns)}
    for origin, horizon in origins.ORIGINS:
        windows.update((origin - 1, step) for step in range(1, horizon + 1))
    return sorted(windows)


def fit_tables(streams: Sequence[List[Snapshot]]) -> Tables:
    """Return the median tables of the train streams."""
    windows = scored_windows(len(streams[0]) - 1)
    return Tables({w: _medians(streams, w, _path_changes, 1) for w in windows},
                  {w: _medians(streams, w, _named_changes, MIN_NAMED_SAMPLES) for w in windows},
                  {w: _medians(streams, w, _phase_changes, MIN_PHASE_SAMPLES) for w in windows})


# --------------------------------------------------------------------------- forecasts


def _changes(state: Record, window: Window, tables: Tables, variant: str) -> Dict[str, float]:
    chosen = dict(tables.by_path[window])
    if variant == "phase":
        for name, phase in _phases(state).items():
            for path in (f"/conflicts/{name}/{field}" for field in CONFLICT_FIELDS):
                pooled = tables.by_phase[window].get((_field(path), phase), chosen.get(path, 0.0))
                chosen[path] = tables.by_named[window].get((path, phase), pooled)
    return chosen


def forecast(state: Record, window: Window, tables: Tables, variant: str) -> Record:
    """Return the forecast state a horizon after the given origin state; bounded fields stay in [0, 1]."""
    ops = [{"op": "increment", "path": path, "value": value}
           for path, value in _changes(state, window, tables, variant).items()]
    return origins._clamped(validator.apply_delta(state, harness._applicable(ops, state)))  # noqa: SLF001


def table_rollouts(streams: Sequence[rollout.Stream], tables: Tables, variant: str,
                   odds: Callable[[int, str, int, int], Dict[str, float]]) -> Dict[Tuple[int, str], Any]:
    """Return metric 0.4.0 rollouts: table states, and event odds by (origin, stream, step, turn)."""
    found: Dict[Tuple[int, str], Any] = {}
    for origin, horizon in origins.ORIGINS:
        for stream in streams:
            start = origins.origin_stream(stream, origin, horizon).initial
            found[(origin, stream.stream_id)] = {
                step: {"world_state": forecast(start, (origin - 1, step), tables, variant),
                       "event_probabilities": odds(origin, stream.stream_id, step, origin + step - 1)}
                for step in range(1, horizon + 1)}
    return found


# --------------------------------------------------------------------------- measurements


def _mae(truth: Record, guess: Record, before: Record) -> float:
    terms = harness._state_terms(*(harness.leaves(state) for state in (truth, guess, before)))  # noqa: SLF001
    if terms is None:
        raise ValueError("a table forecast broke a numeric leaf")
    return terms[0]


def one_step_mae(streams: Sequence[rollout.Stream], tables: Tables, variant: str) -> float:
    """Return the mean one-step state MAE over every turn of every stream (the G3 state metric)."""
    errors = []
    for stream in streams:
        states = _boundary_states(stream)
        errors += [_mae(after, forecast(before, (turn, 1), tables, variant), before)
                   for turn, (before, after) in enumerate(zip(states, states[1:]))]
    return round(sum(errors) / len(errors), 6)


def counter_rule(streams: Sequence[List[Snapshot]]) -> Dict[str, int]:
    """Check that the turns-active counter rises by 1 exactly when the conflict is not resolved."""
    checked = exceptions = 0
    for stream in streams:
        for before, after in zip(stream, stream[1:]):
            for (field, phase), change in _phase_changes(before, after):
                if field == COUNTER:
                    checked += 1
                    exceptions += int(change != (0.0 if phase == RESOLVED else 1.0))
    return {"checked": checked, "exceptions": exceptions}


def error_by_field(parts: Sequence[rollout.Stream], records_for: Callable[[rollout.Stream], Any],
                   step: int) -> Dict[str, float]:
    """Return each field's contribution to the state MAE at one step (the values add up to the MAE)."""
    totals: Dict[str, float] = defaultdict(float)
    for part in parts:
        truth, guess = _numeric(part.states[step - 1]), harness.leaves(records_for(part)[step]["world_state"])
        for path, value in truth.items():
            totals[_field(path)] += abs(value - guess.get(path, 0.0)) / len(truth) / len(parts)
    return {name: round(value, 6) for name, value in sorted(totals.items(), key=lambda kv: -kv[1])}


def add_every_treaty(records: Record, treaties: Dict[str, Record]) -> Record:
    """Return rollouts that also claim every treaty seen in train, to test whether invented leaves cost."""
    found: Record = {}
    for key, steps in records.items():
        found[key] = {}
        for step, record in steps.items():
            state = dict(record["world_state"])
            state["treaties"] = {**treaties, **state.get("treaties", {})}
            found[key][step] = dict(record, world_state=state)
    return found


# --------------------------------------------------------------------------- report


@dataclass(frozen=True)
class Evaluation:
    """One held-out family and the frozen files that score it."""

    streams: List[rollout.Stream]
    clock: Record
    branches: Any
    events: Optional[Dict[Tuple[int, str], Any]] = None


def _odds(evaluation: Evaluation) -> Callable[[int, str, int, int], Dict[str, float]]:
    def odds(origin: int, stream_id: str, step: int, turn: int) -> Dict[str, float]:
        if evaluation.events is not None:
            return evaluation.events[(origin, stream_id)][step]["event_probabilities"]
        return evaluation.clock["by_turn"][str(turn)]["label_rates"]

    return odds


def _origin_summary(entry: Record) -> Record:
    """Return the clock MAE, the candidate's ratio to the best baseline and the branch ceiling at the scored steps."""
    steps = [step for step in REPORT_STEPS if step <= entry["horizon"]]
    clock = entry["state_curves"]["clock"]
    candidate = entry["state_curves"]["candidate"]
    return {"steps": steps, "state_mae": [candidate[s - 1]["state_mae"] for s in steps],
            "clock_state_mae": [clock[s - 1]["state_mae"] for s in steps],
            "ratio_to_best_baseline": [entry["candidate"]["state_mae_ratio_to_best_baseline"][s - 1] for s in steps],
            "branch_median_state_mae": [entry["ceiling_state_mae"][s - 1] for s in steps],
            "event_captured_share_h1_h5": entry["candidate"]["event_captured_share_h1_h5"]}


def _scored(evaluation: Evaluation, rollouts: Record) -> Record:
    report = origins.build_report(evaluation.streams,
                                  origins.Scoring(evaluation.clock, evaluation.branches, rollouts))
    return {"origins": {str(e["origin"]): _origin_summary(e) for e in report["origins"]},
            "failed_checks": sorted(k for k, ok in report["quality_gate"]["checks"].items() if not ok)}


def ratio_to_median(scored: Record, variant: str) -> Dict[str, List[Optional[float]]]:
    """Return a variant's state MAE over the median table's, per origin at the reported steps."""
    ratios = {}
    for origin, entry in scored[variant]["origins"].items():
        pairs = zip(entry["state_mae"], scored["median"]["origins"][origin]["state_mae"])
        ratios[origin] = [origins._state_ratio(error, median) for error, median in pairs]  # noqa: SLF001
    return ratios


def _field_block(evaluation: Evaluation, rollouts: Dict[str, Record]) -> Record:
    """Return error by field for the clock and each variant, at the warm origins."""
    block: Record = {}
    for origin, horizon in origins.ORIGINS[1:]:
        parts = [origins.origin_stream(stream, origin, horizon) for stream in evaluation.streams]
        predictors = {"clock": lambda part: origins._baseline(part, evaluation.clock, "clock")}  # noqa: SLF001
        for name, records in rollouts.items():
            predictors[name] = lambda part, chosen=records, at=origin: chosen[(at, part.stream_id)]
        block[str(origin)] = {name: {str(step): error_by_field(parts, fn, step) for step in (1, 10)}
                              for name, fn in predictors.items()}
    return block


def evaluate_family(evaluation: Evaluation, tables: Tables, treaties: Dict[str, Record]) -> Record:
    """Return every measurement of one held-out family."""
    streams, odds = evaluation.streams, _odds(evaluation)
    rollouts = {variant: table_rollouts(streams, tables, variant, odds) for variant in VARIANTS}
    invented = add_every_treaty(rollouts["median"], treaties)
    scored = {name: _scored(evaluation, records) for name, records in rollouts.items()}
    return {
        "streams": len(streams),
        "event_odds": "clock" if evaluation.events is None else "rollout file",
        "metric_0_4_0": scored,
        "phase_ratio_to_median_table": ratio_to_median(scored, "phase"),
        "invented_leaf_probe": _scored(evaluation, invented),
        "one_step_state_mae": {variant: one_step_mae(streams, tables, variant) for variant in VARIANTS},
        "counter_rule": counter_rule([snapshots(stream) for stream in streams]),
        "error_by_field": _field_block(evaluation, rollouts),
    }


# --------------------------------------------------------------------------- CLI


def _train(args: argparse.Namespace) -> Tuple[Tables, Dict[str, Record], Record]:
    """Return the tables, every treaty seen, and facts about the sealed train split."""
    manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
    harness.verify_shard(manifest, args.episodes)
    harness.verify_artifact(manifest, args.splits, "splits.json")
    families = json.loads(args.splits.read_text(encoding="utf-8"))["families"]
    snaps, treaties, scheduled = [], {}, set()
    for stream in _streams(args.episodes, lambda family: families[family] == "train"):
        snaps.append(snapshots(stream))
        treaties.update(stream.states[-1].get("treaties", {}))
        scheduled.add(tuple((t, i.get("intervention_type")) for t, i in zip(stream.turns, stream.interventions)
                            if i.get("intervention_type") != "gumas.none"))
    facts = {"dataset_id": manifest["dataset_id"], "streams": len(snaps), "counter_rule": counter_rule(snaps),
             "distinct_intervention_schedules": sorted(scheduled)}
    return fit_tables(snaps), treaties, facts


def _streams(path: Path, wanted: Callable[[str], bool]) -> Iterator[rollout.Stream]:
    """Yield the wanted streams one at a time (the shard is in stream order, and asm-002d is about 1 GB)."""
    rows: List[Record] = []
    for episode in origins.iter_jsonl(path):
        if not wanted(episode["scenario"]["scenario_family"]):
            continue
        if rows and harness.stream_key(rows[-1]) != harness.stream_key(episode):
            yield from rollout.build_streams(rows)
            rows = []
        rows.append(episode)
    yield from rollout.build_streams(rows)


def _parse(argv: Optional[Sequence[str]]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("--manifest", "--episodes", "--splits", "--clock", "--eval-episodes", "--branches", "--out"):
        parser.add_argument(name, type=Path, required=True)
    parser.add_argument("--clock-sha256", required=True)
    parser.add_argument("--family", required=True, help="an already seen held-out family in --eval-episodes")
    parser.add_argument("--event-rollouts", type=Path, help="take event odds from this metric 0.4.0 rollout file")
    return parser.parse_args(argv)


def main(argv: Optional[Sequence[str]] = None) -> int:
    """Fit the tables on the sealed train split, score one seen family and write the report."""
    args = _parse(argv)
    tables, treaties, facts = _train(args)
    events = origins.load_rollouts(args.event_rollouts) if args.event_rollouts else None
    evaluation = Evaluation(list(_streams(args.eval_episodes, lambda family: family == args.family)),
                            origins.load_clock(args.clock, args.clock_sha256),
                            origins.load_branches(args.branches), events)
    report = {"record_type": "asm_run7_table_check", "tables_version": TABLES_VERSION, "training_performed": False,
              "metric_version": origins.METRIC_VERSION, "clock_sha256": args.clock_sha256, "train": facts,
              "family": args.family, "branches_sha256": harness.sha256_file(args.branches),
              **evaluate_family(evaluation, tables, treaties)}
    args.out.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
