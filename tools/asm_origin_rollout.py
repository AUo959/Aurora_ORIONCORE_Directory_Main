#!/usr/bin/env python3
"""Score ASM rollouts from cold and warm origins against a turn-clock baseline (G4 metric 0.4.0)."""

# Predeclared in reports/analysis/aurora_llm/asm_run6/ASM_RUN6_DESIGN__2026-12-26.md. Metric 0.3.0 starts every rollout
# from the family's start world, which is the same for every world seed, so nothing in the input says how the dice
# will fall: no model can beat a table of per-turn event rates there, and a table of per-turn mean increments beats
# a learned state model. Metric 0.4.0 changes three things and keeps the 0.3.0 harness for the rest:
#   1. Origins: the cold start (turn 1) plus warm starts before turns 6 and 11, where the state carries the stream's
#      own history.
#   2. A turn-clock baseline: train mean increments and event rates by turn. Both increment baselines are clamped to
#      [0, 1] on bounded fields, so a baseline never leaves the bounds the candidate must keep.
#   3. Events are scored against teacher branch odds (asm_rollout_branches.py), not one realized draw. The captured
#      share is 0 for the clock and 1 for a forecaster that knows the origin state and the engine exactly.
# This tool runs no model and trains nothing.

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass, replace
from pathlib import Path
from typing import Any, Callable, Dict, Iterable, Iterator, List, Optional, Sequence, Tuple

sys.path.insert(0, str(Path(__file__).resolve().parent))

import asm_episode_validator as validator  # noqa: E402
import asm_eval_harness as harness  # noqa: E402
import asm_rollout_harness as rollout  # noqa: E402

HARNESS_VERSION = "asm-origin-rollout/0.1.0"
METRIC_VERSION = "asm-eval-metrics/0.4.0"
CLOCK_RECORD = "asm_turn_clock_statistics"
ORIGINS: Tuple[Tuple[int, int], ...] = ((1, 20), (6, 10), (11, 10))
COLD = 1
WARM = (6, 11)
BASELINES = ("persistence", "drift", "clock")
CAPTURE_STEPS = (1, 2, 3, 4, 5)
CLOCK_LABEL_THRESHOLD = 0.4

# Predeclared bars. Changing one after a run-6 score is seen needs a new predeclaration and a fresh family.
THRESHOLDS = {
    "cold_state_mae_ratio_max_at_h1_h5_h10_h20": 1.05,
    "warm_state_mae_ratio_max_at_h1_h5": 0.95,
    "warm_state_mae_ratio_max_at_h10": 1.0,
    "warm_event_captured_share_min_mean_h1_h5": 0.10,
    "expected_brier_skill_min_every_step": -0.01,
    "invalid_transition_rate_max_every_step": 0.01,
    "invariant_violation_rate_max_every_step": 0.01,
}

Record = Dict[str, Any]
Odds = Dict[Tuple[str, int], Record]


# --------------------------------------------------------------------------- clock statistics


@dataclass
class _TurnSums:
    """Running sums of one turn index over the train split."""

    episodes: int = 0
    increments: Dict[str, float] = None  # type: ignore[assignment]
    labels: Counter = None  # type: ignore[assignment]

    def __post_init__(self) -> None:
        self.increments = defaultdict(float)
        self.labels = Counter()

    def add(self, episode: Record) -> None:
        """Add one train episode."""
        self.episodes += 1
        for path, value in harness._increments(episode).items():  # noqa: SLF001
            self.increments[path] += value
        self.labels.update(set(episode["targets"].get("event_labels", [])))

    def means(self) -> Record:
        """Return mean increments and label rates over the turn's episodes."""
        return {
            "increments": {p: round(v / self.episodes, 9) for p, v in sorted(self.increments.items())},
            "label_rates": {label: round(n / self.episodes, 9) for label, n in sorted(self.labels.items())},
        }


def iter_jsonl(path: Path) -> Iterator[Record]:
    """Yield the records of a JSONL file one at a time (asm-002d is about 1 GB)."""
    with path.open(encoding="utf-8") as handle:
        for line in handle:
            if line.strip():
                yield json.loads(line)


def fit_clock(episodes: Iterable[Record], families: Dict[str, str], source: Record) -> Record:
    """Return per-turn mean increments and event rates of the train split."""
    sums: Dict[int, _TurnSums] = defaultdict(_TurnSums)
    for episode in episodes:
        if families[episode["scenario"]["scenario_family"]] == "train":
            sums[episode["scenario"]["turn_index"]].add(episode)
    if not sums:
        raise ValueError("clock statistics need a non-empty train split")
    return dict(source, record_type=CLOCK_RECORD, metric_version=METRIC_VERSION, source_split="train",
                episodes=sum(s.episodes for s in sums.values()),
                by_turn={str(turn): s.means() for turn, s in sorted(sums.items())})


def load_clock(path: Path, expected_sha256: str) -> Record:
    """Return the clock statistics; raise when the file hash is not the pinned one."""
    digest = harness.sha256_file(path)
    if digest != expected_sha256:
        raise ValueError(f"clock statistics sha256 {digest} is not the pinned {expected_sha256}")
    clock = json.loads(path.read_text(encoding="utf-8"))
    if clock.get("record_type") != CLOCK_RECORD:
        raise ValueError(f"{path} is not an {CLOCK_RECORD} record")
    return dict(clock, sha256=digest)


# --------------------------------------------------------------------------- origins and baselines


def origin_stream(stream: rollout.Stream, origin: int, horizon: int) -> rollout.Stream:
    """Return the part of a stream that starts from the teacher state just before the origin turn."""
    start = stream.turns.index(origin)
    window = slice(start, start + horizon)
    initial = stream.initial if start == 0 else stream.states[start - 1]
    return replace(stream, initial=initial, turns=stream.turns[window], states=stream.states[window],
                   labels=stream.labels[window], interventions=stream.interventions[window])


def origin_inputs(stream: rollout.Stream, origin: int, horizon: int) -> Record:
    """Return the only teacher inputs a rollout may read: the origin state, the turn before it, and the schedule."""
    part = origin_stream(stream, origin, horizon)
    record = dict(rollout.rollout_inputs(part), origin=origin, previous=None)
    start = stream.turns.index(origin)
    if start:
        before = stream.initial if start == 1 else stream.states[start - 2]
        record["previous"] = {"world_state_before": before, "event_labels": list(stream.labels[start - 1])}
    return record


def _clamped(state: Dict[str, Any]) -> Dict[str, Any]:
    """Return the state with every out-of-bounds [0, 1] field moved to the bound."""
    leaves = harness.leaves(state)
    ops = [{"op": "set", "path": path, "value": min(1.0, max(0.0, leaves[path]))}
           for path in rollout.bound_violations(state)]
    return validator.apply_delta(state, ops) if ops else state


def _advance(state: Dict[str, Any], increments: Dict[str, float]) -> Dict[str, Any]:
    ops = [{"op": "increment", "path": path, "value": value} for path, value in increments.items()]
    return _clamped(validator.apply_delta(state, harness._applicable(ops, state)))  # noqa: SLF001


def _overall(clock: Record) -> Dict[str, float]:
    """Return mean increments over all turns (the drift baseline)."""
    totals: Dict[str, float] = defaultdict(float)
    for turn in clock["by_turn"].values():
        for path, value in turn["increments"].items():
            totals[path] += value / len(clock["by_turn"])
    return dict(totals)


def _baseline(stream: rollout.Stream, clock: Record, name: str) -> rollout.StepRecords:
    """Return one baseline rollout; every baseline reads the clock's per-turn event rates."""
    state, records = stream.initial, {}
    overall = _overall(clock) if name == "drift" else {}
    for step, turn in enumerate(stream.turns, start=1):
        by_turn = clock["by_turn"][str(turn)]
        state = _advance(state, by_turn["increments"] if name == "clock" else overall)
        records[step] = {"world_state": state, "event_probabilities": by_turn["label_rates"]}
    return records


# --------------------------------------------------------------------------- teacher branch odds


def load_branches(path: Path) -> Dict[int, Dict[str, Dict[int, Record]]]:
    """Return branch records by origin, stream id and step."""
    found: Dict[int, Dict[str, Dict[int, Record]]] = defaultdict(lambda: defaultdict(dict))
    for record in iter_jsonl(path):
        found[int(record["origin"])][record["stream_id"]][int(record["step"])] = record
    return found


def _event_terms(record: Record, branch: Record, vocabulary: Sequence[str]) -> Tuple[float, float]:
    """Return (excess, irreducible) Brier terms, both corrected for the finite number of replicates."""
    count = branch["replicates"]
    excess = noise = 0.0
    for label in vocabulary:
        odds = branch["event_probabilities"].get(label, 0.0)
        spread = odds * (1.0 - odds) / (count - 1)
        excess += (harness._event_probability(record, label) - odds) ** 2 - spread  # noqa: SLF001
        noise += spread * count
    return excess / len(vocabulary), noise / len(vocabulary)


def event_curve(streams: Sequence[rollout.Stream], records_for: Callable[[rollout.Stream], rollout.StepRecords],
                branches: Dict[str, Dict[int, Record]], vocabulary: Sequence[str]) -> List[Tuple[float, float]]:
    """Return per step the mean (excess, irreducible) Brier over streams."""
    steps = max(len(stream.turns) for stream in streams)
    sums = [[0.0, 0.0] for _ in range(steps)]
    for stream in streams:
        records = records_for(stream)
        for step in range(1, steps + 1):
            terms = _event_terms(records.get(step, {}), branches[stream.stream_id][step], vocabulary)
            sums[step - 1] = [total + term for total, term in zip(sums[step - 1], terms)]
    return [(excess / len(streams), noise / len(streams)) for excess, noise in sums]


def expected_skill(candidate: Tuple[float, float], clock: Tuple[float, float]) -> float:
    """Return 1 - expected Brier over the clock's (excess + irreducible); against an exact clock, 0 or -1."""
    if sum(clock) <= 0:
        return 0.0 if sum(candidate) <= 0 else -1.0
    return round(1.0 - (candidate[0] + candidate[1]) / (clock[0] + clock[1]), 6)


def captured_share(candidate: Sequence[Tuple[float, float]], clock: Sequence[Tuple[float, float]]) -> Optional[float]:
    """Return the share of the clock's excess Brier removed, pooled over steps 1-5; None when none is left."""
    chosen = [step - 1 for step in CAPTURE_STEPS]
    reachable = sum(clock[i][0] for i in chosen)
    if reachable <= 0:
        return None
    return round(1.0 - sum(candidate[i][0] for i in chosen) / reachable, 6)


def ceiling_state_mae(streams: Sequence[rollout.Stream], branches: Dict[str, Dict[int, Record]]) -> List[float]:
    """Return per step the state MAE of the teacher's branch medians (reported, not gating)."""
    curve = []
    for step in range(1, max(len(stream.turns) for stream in streams) + 1):
        errors = []
        for stream in streams:
            truth, before = harness.leaves(stream.states[step - 1]), harness.leaves(stream.initial)
            median = branches[stream.stream_id][step]["median_leaves"]
            terms = harness._state_terms(truth, median, before)  # noqa: SLF001
            if terms is not None:
                errors.append(terms[0])
        curve.append(harness._ratio(sum(errors), len(errors)))  # noqa: SLF001
    return curve


# --------------------------------------------------------------------------- scoring one origin


@dataclass(frozen=True)
class Scoring:
    """What one evaluation reads besides the teacher streams."""

    clock: Record
    branches: Dict[int, Dict[str, Dict[int, Record]]]
    rollouts: Optional[Dict[Tuple[int, str], rollout.StepRecords]] = None


def _predictors(origin: int, scoring: Scoring) -> Dict[str, Callable[[rollout.Stream], rollout.StepRecords]]:
    predictors: Dict[str, Callable[[rollout.Stream], rollout.StepRecords]] = {
        "persistence": lambda s: rollout.persistence_rollout(s, {}),
        "drift": lambda s: _baseline(s, scoring.clock, "drift"),
        "clock": lambda s: _baseline(s, scoring.clock, "clock"),
    }
    if scoring.rollouts is not None:
        predictors["candidate"] = lambda s: scoring.rollouts.get((origin, s.stream_id), {})
    return predictors


def _state_curves(parts: Sequence[rollout.Stream], predictors: Dict[str, Any], vocabulary: Sequence[str]) -> Record:
    keep = ("step", "state_mae", "invalid_transition_rate", "invariant_violation_rate")
    curves = {}
    for name, predictor in predictors.items():
        curve = rollout.evaluate_rollouts(parts, predictor, vocabulary)["curve"]
        curves[name] = [{key: row[key] for key in keep} for row in curve]
    return curves


def _state_ratio(error: Optional[float], low: float) -> Optional[float]:
    """Return error over the best baseline's: 0 for an exact tie with an exact baseline, None (fails) if above it."""
    if error is None or (low == 0 and error > 0):
        return None
    return round(error / low, 6) if low else 0.0


def _candidate_block(curves: Record, events: Dict[str, List[Tuple[float, float]]]) -> Record:
    best = [min(curves[name][i]["state_mae"] for name in BASELINES) for i in range(len(curves["clock"]))]
    ratios = [_state_ratio(row["state_mae"], low) for row, low in zip(curves["candidate"], best)]
    return {
        "state_mae_ratio_to_best_baseline": ratios,
        "expected_brier_skill": [expected_skill(c, k) for c, k in zip(events["candidate"], events["clock"])],
        "event_captured_share_h1_h5": captured_share(events["candidate"], events["clock"]),
    }


def _vocabulary(parts: Sequence[rollout.Stream], clock: Record) -> List[str]:
    """Return the clock's labels plus every label that occurs in the scored streams."""
    known = [set(turn["label_rates"]) for turn in clock["by_turn"].values()]
    seen = [set(labels) for part in parts for labels in part.labels]
    return sorted(set().union(*known, *seen))


def score_origin(streams: Sequence[rollout.Stream], origin: Tuple[int, int], scoring: Scoring) -> Record:
    """Return baseline, ceiling and (when given) candidate results for one origin."""
    parts = [origin_stream(stream, *origin) for stream in streams]
    vocabulary = _vocabulary(parts, scoring.clock)
    predictors = _predictors(origin[0], scoring)
    curves = _state_curves(parts, predictors, vocabulary)
    branches = scoring.branches[origin[0]]
    events = {name: event_curve(parts, predictor, branches, vocabulary) for name, predictor in predictors.items()}
    entry = {
        "origin": origin[0], "horizon": origin[1], "streams": len(parts), "state_curves": curves,
        "ceiling_state_mae": ceiling_state_mae(parts, branches),
        "ceiling_expected_brier_skill": [expected_skill((0.0, noise), (excess, noise))
                                         for excess, noise in events["clock"]],
    }
    if "candidate" in predictors:
        entry["candidate"] = _candidate_block(curves, events)
    return entry


# --------------------------------------------------------------------------- gate


def _ratios_ok(entry: Record, steps: Sequence[int], limit: float) -> bool:
    ratios = entry["candidate"]["state_mae_ratio_to_best_baseline"]
    return all(ratios[step - 1] is not None and ratios[step - 1] <= limit for step in steps)


def _rates_ok(entry: Record, metric: str, limit: float) -> bool:
    return rollout._rate_ok(entry["state_curves"]["candidate"], metric, limit)  # noqa: SLF001


def _state_checks(entry: Record) -> Dict[str, bool]:
    if entry["origin"] == COLD:
        limit = THRESHOLDS["cold_state_mae_ratio_max_at_h1_h5_h10_h20"]
        return {"state_near_best_baseline": _ratios_ok(entry, (1, 5, 10, 20), limit)}
    return {
        "state_beats_best_baseline_h1_h5": _ratios_ok(entry, (1, 5), THRESHOLDS["warm_state_mae_ratio_max_at_h1_h5"]),
        "state_not_above_best_baseline_h10": _ratios_ok(entry, (10,), THRESHOLDS["warm_state_mae_ratio_max_at_h10"]),
    }


def origin_checks(entry: Record) -> Dict[str, bool]:
    """Return the predeclared conditions of one origin."""
    checks = _state_checks(entry)
    skills = entry["candidate"]["expected_brier_skill"]
    checks["events_not_worse_than_clock"] = min(skills) >= THRESHOLDS["expected_brier_skill_min_every_step"]
    for metric in ("invalid_transition_rate", "invariant_violation_rate"):
        checks[f"{metric}_ok"] = _rates_ok(entry, metric, THRESHOLDS[f"{metric}_max_every_step"])
    return checks


def _warm_share(entries: Sequence[Record]) -> Optional[float]:
    """Return the mean captured share over the warm origins; None when one is undefined."""
    shares = [e["candidate"]["event_captured_share_h1_h5"] for e in entries if e["origin"] in WARM]
    return None if not shares or None in shares else round(sum(shares) / len(shares), 6)


def gate(entries: Sequence[Record]) -> Record:
    """Return the G4 result under metric 0.4.0; not_run without candidate rollouts."""
    if not entries or any("candidate" not in entry for entry in entries):
        return {"id": "G4", "metric_version": METRIC_VERSION, "status": "not_run"}
    checks = {f"origin_{e['origin']}_{name}": ok for e in entries for name, ok in origin_checks(e).items()}
    share = _warm_share(entries)
    limit = THRESHOLDS["warm_event_captured_share_min_mean_h1_h5"]
    checks["warm_event_captured_share_at_least_min"] = share is not None and share >= limit
    return {"id": "G4", "metric_version": METRIC_VERSION, "status": "passed" if all(checks.values()) else "failed",
            "warm_event_captured_share": share, "checks": checks}


def build_report(streams: Sequence[rollout.Stream], scoring: Scoring) -> Record:
    """Return the metric 0.4.0 report for one set of held-out streams."""
    entries = [score_origin(streams, origin, scoring) for origin in ORIGINS]
    return {"harness_version": HARNESS_VERSION, "metric_version": METRIC_VERSION, "thresholds": THRESHOLDS,
            "clock_sha256": scoring.clock.get("sha256"), "families": sorted({s.family for s in streams}),
            "origins": entries, "quality_gate": gate(entries)}


# --------------------------------------------------------------------------- one-step comparison (reported only)


def clock_predictor(clock: Record) -> Callable[[Record], Record]:
    """Return the turn clock as a one-step predictor: per-turn mean increments, rates, and labels at or above 0.4."""

    def predict(episode: Record) -> Record:
        by_turn = clock["by_turn"][str(episode["scenario"]["turn_index"])]
        ops = [{"op": "increment", "path": path, "value": value} for path, value in by_turn["increments"].items()]
        applicable = harness._applicable(ops, episode["input"]["world_state_before"])  # noqa: SLF001
        labels = [label for label, rate in by_turn["label_rates"].items() if rate >= CLOCK_LABEL_THRESHOLD]
        return {"state_delta": applicable, "event_labels": labels, "event_probabilities": by_turn["label_rates"],
                "belief_delta_summary": {}, "probability_targets": []}

    return predict


def one_step_report(episodes: Sequence[Record], clock: Record, reference: Record,
                    predictions: Optional[Dict[str, Record]] = None) -> Record:
    """Return G3 (metric 0.2.0) results for the turn clock and an optional candidate on one family."""
    frequencies = rollout.reference_frequencies(reference)
    vocabulary = sorted(set(frequencies.label_rates) | set(harness.event_vocabulary(episodes)))
    predictors = {"no_change": harness._no_change,  # noqa: SLF001
                  "empirical_frequency": harness.empirical_predictor(frequencies),
                  "persistence": harness.persistence_predictor(episodes)}
    best = harness.best_baseline({name: harness.evaluate(episodes, fn, vocabulary) for name, fn in predictors.items()})
    scored = {"clock": harness.evaluate(episodes, clock_predictor(clock), vocabulary)}
    if predictions is not None:
        scored["candidate"] = harness.evaluate(episodes, lambda e: predictions.get(e["episode_id"]), vocabulary)
    return {"best_g3_baseline": best,
            **{name: dict(scores, event_brier_skill=harness.brier_skill(scores, best),
                          g3_checks=harness.g3_checks(scores, best)) for name, scores in scored.items()}}


# --------------------------------------------------------------------------- CLI


def load_rollouts(path: Path) -> Dict[Tuple[int, str], rollout.StepRecords]:
    """Return factual candidate records keyed by (origin, stream id), then step."""
    found: Dict[Tuple[int, str], rollout.StepRecords] = defaultdict(dict)
    for record in iter_jsonl(path):
        if record.get("variant", "factual") == "factual":
            found[(int(record["origin"]), record["stream_id"])][int(record["step"])] = record
    return found


def _family_streams(path: Path, family: str) -> List[rollout.Stream]:
    keep = (e for e in iter_jsonl(path) if e["scenario"]["scenario_family"] == family)
    streams = rollout.build_streams(keep)
    if not streams:
        raise ValueError(f"no streams of {family} in {path}")
    return streams


def cmd_fit_clock(args: argparse.Namespace) -> int:
    """Write the clock statistics of a sealed dataset's train split and print their sha256."""
    manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
    shard = harness.verify_shard(manifest, args.episodes)
    harness.verify_artifact(manifest, args.splits, "splits.json")
    families = json.loads(args.splits.read_text(encoding="utf-8"))["families"]
    source = {"source_dataset_id": manifest["dataset_id"], "source_episode_shard_sha256": shard["sha256"]}
    text = json.dumps(fit_clock(iter_jsonl(args.episodes), families, source), indent=2, sort_keys=True) + "\n"
    args.out.write_text(text, encoding="utf-8")
    print(hashlib.sha256(text.encode("utf-8")).hexdigest())
    return 0


def cmd_inputs(args: argparse.Namespace) -> int:
    """Write the allowed rollout inputs, one line per origin and stream."""
    streams = _family_streams(args.episodes, args.family)
    lines = [json.dumps(origin_inputs(stream, *origin), sort_keys=True) for origin in ORIGINS for stream in streams]
    args.out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return 0


def cmd_score(args: argparse.Namespace) -> int:
    """Write the metric 0.4.0 report; exit 1 when a candidate was scored and failed."""
    rollouts = load_rollouts(args.rollouts) if args.rollouts else None
    scoring = Scoring(load_clock(args.clock, args.clock_sha256), load_branches(args.branches), rollouts)
    report = build_report(_family_streams(args.episodes, args.family), scoring)
    report["branches_sha256"] = harness.sha256_file(args.branches)
    args.out.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return 1 if report["quality_gate"]["status"] == "failed" else 0


def cmd_one_step(args: argparse.Namespace) -> int:
    """Write G3 metrics for the turn clock and, when given, a candidate's one-step predictions."""
    episodes = [e for e in iter_jsonl(args.episodes) if e["scenario"]["scenario_family"] == args.family]
    reference = json.loads(args.reference.read_text(encoding="utf-8"))
    predictions = None
    if args.predictions:
        predictions = {p["episode_id"]: p for p in iter_jsonl(args.predictions)}
    report = one_step_report(episodes, load_clock(args.clock, args.clock_sha256), reference, predictions)
    args.out.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return 0


COMMANDS: Dict[str, Tuple[Callable[[argparse.Namespace], int], Tuple[str, ...]]] = {
    "fit-clock": (cmd_fit_clock, ("manifest", "episodes", "splits", "out")),
    "inputs": (cmd_inputs, ("episodes", "out")),
    "one-step": (cmd_one_step, ("episodes", "clock", "reference", "out")),
    "score": (cmd_score, ("episodes", "clock", "branches", "out")),
}


def _add_command(commands: Any, name: str) -> None:
    """Add one subcommand with its required paths and options."""
    sub = commands.add_parser(name)
    for path in COMMANDS[name][1]:
        sub.add_argument(f"--{path}", type=Path, required=True)
    if name != "fit-clock":
        sub.add_argument("--family", required=True)
    if name in ("score", "one-step"):
        sub.add_argument("--clock-sha256", required=True)
        sub.add_argument("--rollouts" if name == "score" else "--predictions", type=Path)


def main(argv: Optional[Sequence[str]] = None) -> int:
    """Run one subcommand."""
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    for name in COMMANDS:
        _add_command(commands, name)
    args = parser.parse_args(argv)
    return COMMANDS[args.command][0](args)


if __name__ == "__main__":
    sys.exit(main())
