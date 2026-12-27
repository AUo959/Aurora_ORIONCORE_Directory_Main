#!/usr/bin/env python3
"""Run the engine forecaster over a split of asm-003 and score it against the untrained tables."""

# Queue item aurora-llm-gumas-engine-forecast. Design and pass marks:
# reports/analysis/aurora_llm/engine_forecast/. Two commands, so that forecasts are written before anything is scored:
#     forecast: play every stream of a split under every scene; the forecaster gets the shown part of the state before
#               each origin turn and the event schedule, and nothing else (no family id, seed, knob or label)
#     score:    compare the forecasts with the train split's lookup tables (state) and turn clock (events)
# State error is the mean absolute error over the faction and conflict fields that exist at the start. Events are
# scored against the odds of 64 copies of the true engine; the step on which a scheduled event is injected is left out,
# because it echoes as its own label. Nothing is trained.

from __future__ import annotations

import argparse
import json
import logging
import sys
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable, Dict, FrozenSet, Iterable, List, Optional, Sequence, Tuple

sys.path.insert(0, str(Path(__file__).resolve().parent))

import asm_eval_harness as harness  # noqa: E402
import asm_hidden_state_check as hidden  # noqa: E402  (also puts the engine folders on the path)
import asm_origin_rollout as origins  # noqa: E402
import asm_rollout_harness as rollout  # noqa: E402
import asm_run7_tables as tables  # noqa: E402

CHECK_VERSION = "asm-engine-forecast-check/0.2.0"
ORIGINS = origins.ORIGINS
REPORT_STEPS = (1, 5, 10, 20)
EVENT_STEPS = origins.CAPTURE_STEPS
NO_EVENT = "gumas.none"
WIDE = ".j25."
GUESSES = 64
# Weight of the guesses' event odds against the turn clock's, per scene; picked on 60 train worlds.
BLEND = {"nothing_hidden": 0.5, "all_factions_hidden": 0.3, "every_second_faction_hidden": 0.5,
         "all_conflicts_hidden": 0.4}
# Smallest share of the lookup's error that must go away; set before validation and test were read. With every faction
# hidden no gain is expected, so that scene only guards against harm.
PASS_MARKS: Dict[str, Dict[str, float]] = {
    "nothing_hidden": {"state": 0.10, "events": 0.15},
    "every_second_faction_hidden": {"state": 0.02, "events": 0.10},
    "all_conflicts_hidden": {"state": 0.02, "events": 0.05},
    "all_factions_hidden": {"state": -0.05, "events": -0.10},
}

Record = Dict[str, Any]
Pair = Tuple[float, float]


# --------------------------------------------------------------------------- what the forecaster is shown


def scene_mask(state: Record, scene: str) -> Tuple[FrozenSet[str], FrozenSet[str]]:
    """Return the groups and the factions a scene hides; hiding conflicts hides treaties too, as the contract does."""
    if scene == "all_conflicts_hidden":
        return frozenset({"conflicts", "treaties"}), frozenset()
    if scene == "all_factions_hidden":
        return frozenset({"factions"}), frozenset()
    paths = hidden.hidden_paths(tables._numeric(state), scene)  # noqa: SLF001
    return frozenset(), frozenset(path.split("/")[2] for path in paths)


def _schedule(stream: rollout.Stream) -> Tuple[Any, ...]:
    """Return the stream's scheduled events as engine inputs."""
    import asm_world_adapter as adapter
    from models import EventType

    found = []
    for item in stream.interventions:
        if item.get("intervention_type", NO_EVENT) != NO_EVENT:
            event = EventType(item["intervention_type"].split(".", 1)[1])
            found.append(adapter.InterventionSpec(item["intervention_id"], event_type=event, **item["payload"]))
    return tuple(found)


def _rounded(values: Dict[str, float], wanted: Iterable[str]) -> Dict[str, float]:
    return {name: round(values[name], 6) for name in wanted if name in values}


def forecast_scene(stream: rollout.Stream, scene: str, guesses: int, version: str = "plain") -> List[Record]:
    """Return one record per origin and step of a stream under a scene, from guesses played with one GUMAS version."""
    import asm_engine_forecaster as engine

    mask = scene_mask(stream.initial, scene)
    states = [engine.visible_part(state, *mask) for state in (stream.initial, *stream.states)]
    forecaster = engine.EngineForecaster(states[0], _schedule(stream), guesses, version=version)
    tracked = set(hidden._tracked(tables._numeric(stream.initial)))  # noqa: SLF001
    records, turn = [], 0
    for origin, horizon in ORIGINS:
        for shown in states[turn + 1:origin]:
            forecaster.observe(shown)
        turn = origin - 1
        for step, ahead in enumerate(forecaster.forecast(horizon), 1):
            records.append({"stream_id": stream.stream_id, "gumas_version": version, "scene": scene,
                            "origin": origin, "step": step,
                            "odds": _rounded(ahead.odds, ahead.odds),
                            "medians": _rounded(ahead.medians, tracked if step in REPORT_STEPS else ())})
    return records


def _forecast_lines(args: Tuple[rollout.Stream, str, int, str]) -> List[str]:
    logging.disable(logging.CRITICAL)
    return [json.dumps(record, sort_keys=True) + "\n" for record in forecast_scene(*args)]


def write_forecasts(out: Path, streams: Sequence[rollout.Stream], guesses: int, workers: int,
                    version: str = "plain") -> None:
    """Write every stream's forecasts under every scene, in stream order."""
    jobs = [(stream, scene, guesses, version) for stream in streams for scene in hidden.SCENES]
    with ProcessPoolExecutor(max_workers=workers) as pool, out.open("w", encoding="utf-8") as handle:
        for lines in pool.map(_forecast_lines, jobs):
            handle.writelines(lines)


# --------------------------------------------------------------------------- lookup tables


@dataclass(frozen=True)
class Lookup:
    """The untrained comparison, read off the train streams."""

    medians: tables.Tables
    levels: List[Dict[str, float]]
    rates: List[Dict[str, float]]


def _snaps(stream: rollout.Stream) -> List[tables.Snapshot]:
    return hidden._start_fields_only(tables.snapshots(stream))  # noqa: SLF001


def _label_rates(streams: Sequence[rollout.Stream], index: int) -> Dict[str, float]:
    counts = Counter(label for stream in streams for label in set(stream.labels[index]))
    return {label: count / len(streams) for label, count in counts.items()}


def fit_lookup(streams: Iterable[rollout.Stream]) -> Lookup:
    """Return the run-7 tables, the median level of every field per turn, and the event rates per turn."""
    kept = list(streams)
    worlds = [hidden.World(stream.family, _snaps(stream), [], []) for stream in kept]
    turns = len(kept[0].turns)
    return Lookup(hidden._fit(worlds),  # noqa: SLF001
                  [hidden._median_levels(worlds, turn) for turn in range(turns + 1)],  # noqa: SLF001
                  [_label_rates(kept, index) for index in range(turns)])


def table_guess(before: tables.Snapshot, window: Tuple[int, int], lookup: Lookup,
                unseen: FrozenSet[str]) -> Dict[str, float]:
    """Return the table's state: seen fields plus their median change, unseen fields at their usual level."""
    phases = {"conflicts": {name: {"phase": phase} for name, phase in before.phases.items()}}
    changes = tables._changes(phases, window, lookup.medians, "phase")  # noqa: SLF001
    usual = lookup.levels[sum(window)]
    moved = {path: hidden._clamped(path, value + changes.get(path, 0.0))  # noqa: SLF001
             for path, value in before.leaves.items()}
    return {path: usual[path] if path in unseen else value for path, value in moved.items()}


# --------------------------------------------------------------------------- scoring


def saved_share(pairs: Sequence[Pair]) -> Record:
    """Return 1 - (sum of first / sum of second) over streams, with its leave-one-out standard error."""
    top, base = (sum(column) for column in zip(*pairs))
    if base <= 0:
        return {"share": None, "error": None}
    left_out = [1 - (top - a) / (base - b) for a, b in pairs]
    centre, count = sum(left_out) / len(pairs), len(pairs)
    spread = (count - 1) / count * sum((value - centre) ** 2 for value in left_out)
    return {"share": round(1 - top / base, 4), "error": round(spread**0.5, 4)}


def _error(guess: Dict[str, float], truth: Dict[str, float], paths: Iterable[str]) -> float:
    gaps = [abs(guess[path] - truth[path]) for path in paths]
    return sum(gaps) / len(gaps)


@dataclass(frozen=True)
class Scored:
    """Everything one stream is scored with."""

    stream: rollout.Stream
    snaps: List[tables.Snapshot]
    forecasts: Dict[Tuple[str, int, int], Record]
    branches: Dict[Tuple[int, int], Record]


def _state_errors(item: Scored, lookup: Lookup, scene: str, window: Tuple[int, int]) -> Dict[str, Dict[str, float]]:
    """Return field group -> error of the forecaster, the table and the full-information engine."""
    before, truth = item.snaps[window[0]], item.snaps[sum(window)].leaves
    unseen = hidden.hidden_paths(truth, scene)
    key = (window[0] + 1, window[1])
    guesses = {"forecaster": item.forecasts[(scene, *key)]["medians"],
               "table": table_guess(before, window, lookup, unseen),
               "full_information": item.branches[key]["median_leaves"]}
    groups = {"all": list(truth), "shown": [p for p in truth if p not in unseen], "hidden": sorted(unseen)}
    return {name: {who: _error(guess, truth, paths) for who, guess in guesses.items()}
            for name, paths in groups.items() if paths}


def _state_entry(items: Sequence[Scored], lookup: Lookup, scene: str, window: Tuple[int, int]) -> Record:
    rows = [_state_errors(item, lookup, scene, window) for item in items]
    entry: Record = {}
    for group in rows[0]:
        errors = {who: [row[group][who] for row in rows] for who in rows[0][group]}
        entry[group] = {who: round(sum(values) / len(values), 6) for who, values in errors.items()}
        entry[group]["saved_against_table"] = saved_share(list(zip(errors["forecaster"], errors["table"])))
    return entry


def _excess(odds: Dict[str, float], branch: Record, vocabulary: Sequence[str]) -> float:
    return origins._event_terms({"event_probabilities": odds}, branch, vocabulary)[0]  # noqa: SLF001


def _event_pair(item: Scored, lookup: Lookup, scene: str, origin: int, blend: float) -> Optional[Pair]:
    """Return a stream's (forecaster, clock) excess Brier over the first steps, without injection steps."""
    pairs = []
    for step in EVENT_STEPS:
        index = origin + step - 2
        if item.stream.interventions[index].get("intervention_type", NO_EVENT) != NO_EVENT:
            continue
        clock, branch = lookup.rates[index], item.branches[(origin, step)]
        guess = item.forecasts[(scene, origin, step)]["odds"]
        vocabulary = sorted({*clock, *guess, *branch["event_probabilities"]})
        mixed = {name: blend * guess.get(name, 0.0) + (1 - blend) * clock.get(name, 0.0) for name in vocabulary}
        scale = len(vocabulary)
        pairs.append((_excess(mixed, branch, vocabulary) * scale, _excess(clock, branch, vocabulary) * scale))
    return (sum(p[0] for p in pairs), sum(p[1] for p in pairs)) if pairs else None


def event_entry(items: Sequence[Scored], lookup: Lookup, scene: str, origin: int, blend: float) -> Record:
    """Return the share of the clock's avoidable event error that the forecaster removes over the first steps."""
    pairs = [_event_pair(item, lookup, scene, origin, blend) for item in items]
    return saved_share([pair for pair in pairs if pair is not None])


def score(items: Sequence[Scored], lookup: Lookup) -> Record:
    """Return state and event scores per scene and origin."""
    report: Record = {}
    for scene in hidden.SCENES:
        report[scene] = {}
        for origin, horizon in ORIGINS:
            steps = [step for step in REPORT_STEPS if step <= horizon]
            report[scene][f"origin_{origin}"] = {
                "state": {f"step_{step}": _state_entry(items, lookup, scene, (origin - 1, step)) for step in steps},
                "events_captured_h1_h5": event_entry(items, lookup, scene, origin, BLEND[scene])}
    return report


def join(streams: Sequence[rollout.Stream], forecasts: Iterable[Record], branches: Iterable[Record]) -> List[Scored]:
    """Return each stream with its forecasts and full-information branches."""
    items = {s.stream_id: Scored(s, _snaps(s), {}, {}) for s in streams}
    for record in forecasts:
        items[record["stream_id"]].forecasts[(record["scene"], record["origin"], record["step"])] = record
    for record in branches:
        if record["stream_id"] in items:
            items[record["stream_id"]].branches[(record["origin"], record["step"])] = record
    return list(items.values())


# --------------------------------------------------------------------------- pass marks


def _at_least(entry: Record, least: float) -> bool:
    """Return whether a saved share reaches a bar and, where a gain is asked for, exceeds two standard errors."""
    share = entry["share"]
    return share is not None and share >= least and (least < 0 or share > 2 * entry["error"])


def pass_marks(report: Record, marks: Dict[str, Dict[str, float]]) -> Dict[str, bool]:
    """Return every predeclared condition on a report's scenes."""
    checks = {}
    for scene, bars in marks.items():
        for origin, entry in report[scene].items():
            for step, state in entry["state"].items():
                checks[f"{scene}/{origin}/{step}/state"] = _at_least(state["all"]["saved_against_table"], bars["state"])
            checks[f"{scene}/{origin}/events"] = _at_least(entry["events_captured_h1_h5"], bars["events"])
    return checks


# --------------------------------------------------------------------------- commands


def _sealed_families(args: argparse.Namespace) -> Tuple[Record, Dict[str, str]]:
    """Check the shard and the splits against the sealed manifest; return it with family -> split."""
    sealed = json.loads(args.manifest.read_text(encoding="utf-8"))
    harness.verify_shard(sealed, args.episodes)
    harness.verify_artifact(sealed, args.splits, "splits.json")
    return sealed, json.loads(args.splits.read_text(encoding="utf-8"))["families"]


def _read(path: Path, families: Dict[str, str], wanted: Callable[[str], bool]) -> List[rollout.Stream]:
    return list(tables._streams(path, lambda family: wanted(families[family])))  # noqa: SLF001


def cmd_forecast(args: argparse.Namespace) -> int:
    """Write the forecasts of one split."""
    _, families = _sealed_families(args)
    streams = _read(args.episodes, families, lambda split: split == args.split)
    write_forecasts(args.out, streams, args.guesses, args.workers)
    return 0


def _scored_worlds(items: Sequence[Scored], lookup: Lookup) -> Record:
    """Return the scores of the standard worlds and, where the split has them, of the wide ones."""
    groups = {"standard": [item for item in items if WIDE not in item.stream.family],
              "wide": [item for item in items if WIDE in item.stream.family]}
    return {name: {"streams": len(chosen), "scenes": score(chosen, lookup)} for name, chosen in groups.items()
            if chosen}


def gate(checks: Dict[str, bool]) -> Record:
    """Return the verdict over a set of conditions, naming the failed ones."""
    return {"passed": all(checks.values()), "checks": len(checks),
            "failed_checks": [name for name, ok in checks.items() if not ok]}


def cmd_score(args: argparse.Namespace) -> int:
    """Write the report of one split; the wide test worlds are reported apart and never gated."""
    sealed, families = _sealed_families(args)
    streams = _read(args.episodes, families, lambda split: split in ("train", args.split))
    lookup = fit_lookup(stream for stream in streams if families[stream.family] == "train")
    held_out = [stream for stream in streams if families[stream.family] == args.split]
    items = join(held_out, origins.iter_jsonl(args.forecasts), origins.iter_jsonl(args.branches))
    report = {"record_type": "asm_engine_forecast_check", "check_version": CHECK_VERSION, "layer": "L2",
              "training_performed": False, "gumas_version": "plain", "dataset_id": sealed["dataset_id"],
              "split": args.split, "forecasts_sha256": harness.sha256_file(args.forecasts),
              "branches_sha256": harness.sha256_file(args.branches), "event_blend": BLEND, "pass_marks": PASS_MARKS}
    report.update(_scored_worlds(items, lookup))
    report["gate"] = gate(pass_marks(report["standard"]["scenes"], PASS_MARKS))
    args.out.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return 0


def main(argv: Optional[Sequence[str]] = None) -> int:
    """Run one command."""
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    for name, run, extra in (("forecast", cmd_forecast, ()), ("score", cmd_score, ("--forecasts", "--branches"))):
        command = commands.add_parser(name)
        command.set_defaults(run=run)
        command.add_argument("--split", choices=("train", "validation", "test"), required=True)
        for path in ("--manifest", "--episodes", "--splits", "--out", *extra):
            command.add_argument(path, type=Path, required=True)
    commands.choices["forecast"].add_argument("--guesses", type=int, default=GUESSES)
    commands.choices["forecast"].add_argument("--workers", type=int, default=4)
    args = parser.parse_args(argv)
    return args.run(args)


if __name__ == "__main__":
    sys.exit(main())
