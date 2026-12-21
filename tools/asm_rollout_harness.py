#!/usr/bin/env python3
"""Score ASM open-loop rollouts and their baselines against the predeclared G4 bars (metric 0.3.0)."""

# Gate G4 (rollout utility), predeclared in
# reports/analysis/aurora_llm/asm_run4/ASM_RUN4_FOLLOWUP_PLAN__2026-12-14.md section 3 and frozen when ORIONCORE
# #259 merged. A rollout starts from the teacher's world_state_before at the first turn of a stream and feeds the
# model its own predictions; the harness only reads what a candidate wrote. It runs no model, trains nothing and
# never changes a shard. The G3 report (metric 0.2.0, asm_eval_harness.py) is produced unchanged next to the g4
# block.
#
# Baseline reference statistics (empirical drift increments and event rates) are fitted once on the asm-002d train
# split, written to a statistics file outside Git, and pinned by sha256. They are never fitted on an evaluated
# family, so an evaluation-only dataset (no train split) still gets a real empirical baseline.

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Dict, Iterable, List, Optional, Sequence, Tuple

sys.path.insert(0, str(Path(__file__).resolve().parent))

import asm_episode_validator as validator  # noqa: E402
import asm_eval_harness as harness  # noqa: E402

ROLLOUT_HARNESS_VERSION = "asm-rollout-harness/0.1.0"
METRIC_VERSION = "asm-eval-metrics/0.3.0"
REFERENCE_RECORD = "asm_g4_reference_statistics"
REFERENCE_SUMMARY_KEYS = ("sha256", "source_dataset_id", "source_episode_shard_sha256", "episodes")
HORIZONS = (1, 5, 10, 20)
STRICT_HORIZONS = (1, 5, 10)
NON_INFERIOR_HORIZON = 20
BRIER_MEAN_STEPS = tuple(range(1, 11))
ROLLOUT_BASELINES = ("persistence", "empirical_drift")
COUNTERFACTUAL_MIN_DIFF = 1e-6
BOUNDED_FIELDS = ("military_strength", "economic_strength", "technology_level", "population_stability", "reputation")

# Predeclared G4 bars (plan section 3). Changing one after any rollout score is seen needs a new predeclaration
# and a fresh family.
G4_THRESHOLDS = {
    "state_mae_ratio_max_at_h1_h5_h10": 0.95,
    "state_mae_ratio_max_at_h20": 1.0,
    "event_brier_skill_mean_steps_1_10_min": 0.03,
    "event_brier_skill_min_at_every_horizon": 0.0,
    "invalid_transition_rate_max_every_step": 0.01,
    "invariant_violation_rate_max_every_step": 0.01,
}

G4_METRIC_DEFINITIONS = {
    "rollout_state_mae": "at step k, mean over streams of the mean absolute error over numeric leaves of the "
    "teacher's state after turn k against the predicted state after k self-fed steps",
    "rollout_event_brier": "at step k, mean over streams and event vocabulary labels of (p - y)^2; the vocabulary is "
    "the reference train labels plus every label in the scored split",
    "rollout_event_brier_skill": "1 - candidate Brier / best baseline Brier at the same step; when the best "
    "baseline Brier is 0 the skill is 0 for a tie and undefined (failing) otherwise",
    "rollout_invalid_transition_rate": "at step k, share of streams whose step-k prediction is missing, cannot be "
    "applied to the previous predicted state, or removes or un-numbers a numeric leaf of the initial state",
    "rollout_invariant_violation_rate": "at step k, share of streams whose predicted state puts a strength, "
    "stability, reputation or trust field outside [0,1] (asm_world_adapter.bound_violations)",
    "counterfactual_sign_agreement": "share of numeric leaves where the sign of the model's factual minus "
    "counterfactual difference matches the teacher's, among leaves where the teacher's difference exceeds 1e-6",
}

Episode = Dict[str, Any]
Record = Dict[str, Any]
StepRecords = Dict[int, Record]


# --------------------------------------------------------------------------- streams


@dataclass(frozen=True)
class Stream:
    """One teacher stream: its initial state, the teacher state and labels after each turn, and its inputs."""

    stream_id: str
    family: str
    initial: Dict[str, Any]
    turns: Tuple[int, ...]
    states: Tuple[Dict[str, Any], ...]
    labels: Tuple[Tuple[str, ...], ...]
    interventions: Tuple[Dict[str, Any], ...]


def _state_after(episode: Episode) -> Dict[str, Any]:
    after = episode.get("teacher", {}).get("world_state_after")
    if after is not None:
        return after
    return validator.apply_delta(episode["input"]["world_state_before"], episode["targets"]["state_delta"])


def _stream_from(stream_id: str, episodes: List[Episode]) -> Stream:
    ordered = sorted(episodes, key=lambda e: e["scenario"]["turn_index"])
    turns = tuple(e["scenario"]["turn_index"] for e in ordered)
    if list(turns) != list(range(turns[0], turns[0] + len(turns))):
        raise ValueError(f"stream {stream_id} has non-contiguous turns {turns}")
    return Stream(
        stream_id=stream_id,
        family=ordered[0]["scenario"]["scenario_family"],
        initial=ordered[0]["input"]["world_state_before"],
        turns=turns,
        states=tuple(_state_after(e) for e in ordered),
        labels=tuple(tuple(sorted(e["targets"].get("event_labels", []))) for e in ordered),
        interventions=tuple(e["input"].get("intervention", {}) for e in ordered),
    )


def build_streams(episodes: Iterable[Episode]) -> List[Stream]:
    """Group episodes into turn-ordered teacher streams, sorted by stream id."""
    grouped: Dict[str, List[Episode]] = defaultdict(list)
    for episode in episodes:
        grouped[harness.stream_key(episode)].append(episode)
    return [_stream_from(key, rows) for key, rows in sorted(grouped.items())]


def rollout_inputs(stream: Stream) -> Record:
    """Return the only teacher inputs a rollout may read: initial state, family, turn indices, interventions."""
    return {
        "stream_id": stream.stream_id,
        "scenario_family": stream.family,
        "initial_world_state": stream.initial,
        "turns": list(stream.turns),
        "interventions": {str(turn): item for turn, item in zip(stream.turns, stream.interventions)},
    }


# --------------------------------------------------------------------------- reference statistics


def _rates_by_turn(train: Sequence[Episode]) -> Dict[str, Dict[str, float]]:
    by_turn: Dict[int, List[Episode]] = defaultdict(list)
    for episode in train:
        by_turn[episode["scenario"]["turn_index"]].append(episode)
    rates: Dict[str, Dict[str, float]] = {}
    for turn, rows in sorted(by_turn.items()):
        counts = Counter(label for e in rows for label in set(e["targets"].get("event_labels", [])))
        rates[str(turn)] = {label: seen / len(rows) for label, seen in sorted(counts.items())}
    return rates


def fit_reference(train: Sequence[Episode], dataset_id: str, shard_sha256: str) -> Record:
    """Return the frozen G4/G3 reference statistics fitted on a train split."""
    if not train:
        raise ValueError("reference statistics need a non-empty train split")
    freq = harness.fit_frequencies(train)
    return {
        "record_type": REFERENCE_RECORD,
        "metric_version": METRIC_VERSION,
        "source_dataset_id": dataset_id,
        "source_episode_shard_sha256": shard_sha256,
        "source_split": "train",
        "episodes": len(train),
        "increments": freq.increments,
        "labels": list(freq.labels),
        "label_rates": freq.label_rates,
        "label_rates_by_turn": _rates_by_turn(train),
        "beliefs": freq.beliefs,
        "probabilities": freq.probabilities,
    }


def load_reference(path: Path, expected_sha256: str) -> Record:
    """Return the reference statistics; raise when the file hash is not the pinned one."""
    digest = harness.sha256_file(path)
    if digest != expected_sha256:
        raise ValueError(f"reference statistics sha256 {digest} is not the pinned {expected_sha256}")
    reference = json.loads(path.read_text(encoding="utf-8"))
    if reference.get("record_type") != REFERENCE_RECORD:
        raise ValueError(f"{path} is not an {REFERENCE_RECORD} record")
    return dict(reference, sha256=digest)


def reference_frequencies(reference: Record) -> harness.Frequencies:
    """Return the reference statistics as the G3 empirical-frequency baseline."""
    return harness.Frequencies(
        increments=dict(reference["increments"]),
        labels=tuple(reference["labels"]),
        label_rates=dict(reference["label_rates"]),
        beliefs=dict(reference["beliefs"]),
        probabilities=dict(reference["probabilities"]),
    )


# --------------------------------------------------------------------------- rollouts


def load_rollouts(path: Optional[Path]) -> Dict[Tuple[str, str], StepRecords]:
    """Return candidate rollout records keyed by (variant, stream_id) then step."""
    found: Dict[Tuple[str, str], StepRecords] = defaultdict(dict)
    if path is None:
        return found
    for record in harness.read_jsonl(path):
        key = (record.get("variant", "factual"), record["stream_id"])
        found[key][int(record["step"])] = record
    return found


def _next_state(previous: Dict[str, Any], record: Optional[Record]) -> Optional[Dict[str, Any]]:
    if record is None:
        return None
    if "world_state" in record:
        return record["world_state"] if isinstance(record["world_state"], dict) else None
    try:
        return validator.apply_delta(previous, record["state_delta"])
    except (KeyError, TypeError, ValueError, IndexError):
        return None


def predicted_states(initial: Dict[str, Any], records: StepRecords, steps: int) -> List[Optional[Dict[str, Any]]]:
    """Return the chained predicted state after each step; None from the first missing or unappliable step on."""
    states: List[Optional[Dict[str, Any]]] = []
    current: Optional[Dict[str, Any]] = initial
    for step in range(1, steps + 1):
        current = None if current is None else _next_state(current, records.get(step))
        states.append(current)
    return states


def persistence_rollout(stream: Stream, _: Record) -> StepRecords:
    """Return the persistence rollout: the initial state held, no events."""
    steps = range(1, len(stream.turns) + 1)
    return {step: {"world_state": stream.initial, "event_probabilities": {}} for step in steps}


def _drift_state(initial: Dict[str, Any], increments: Dict[str, float], times: int) -> Dict[str, Any]:
    ops = [{"op": "increment", "path": path, "value": value * times} for path, value in increments.items()]
    return validator.apply_delta(initial, harness._applicable(ops, initial))


def drift_rollout(stream: Stream, reference: Record) -> StepRecords:
    """Return the empirical drift rollout: mean increments applied k times, reference event rates per turn."""
    by_turn, overall = reference["label_rates_by_turn"], reference["label_rates"]
    records: StepRecords = {}
    for step, turn in enumerate(stream.turns, start=1):
        rates = by_turn.get(str(turn), overall)
        records[step] = {"world_state": _drift_state(stream.initial, reference["increments"], step),
                         "event_probabilities": dict(rates)}
    return records


ROLLOUT_BASELINE_FUNCTIONS: Dict[str, Callable[[Stream, Record], StepRecords]] = {
    "persistence": persistence_rollout,
    "empirical_drift": drift_rollout,
}


# --------------------------------------------------------------------------- scoring


@dataclass
class StepTally:
    """Running sums for one predictor at one rollout step."""

    streams: int = 0
    invalid: int = 0
    violations: int = 0
    state_error: float = 0.0
    brier_error: float = 0.0
    brier_terms: int = 0
    violated_paths: Counter = field(default_factory=Counter)


def bound_violations(snapshot: Dict[str, Any]) -> List[str]:
    """Return [0,1] bound violations of a predicted slice, as in asm_world_adapter.bound_violations."""
    problems: List[str] = []
    for fid, faction in sorted(snapshot.get("factions", {}).items()):
        values = [(name, faction.get(name)) for name in BOUNDED_FIELDS]
        values += [(f"trust_scores/{other}", score) for other, score in sorted(faction.get("trust_scores", {}).items())]
        problems += [f"/factions/{fid}/{name}" for name, value in values if _out_of_bounds(value)]
    return problems


def _out_of_bounds(value: Any) -> bool:
    return harness._is_number(value) and not 0 <= value <= 1


def _path_pattern(path: str) -> str:
    parts = path.split("/")
    parts[2] = "*"
    if len(parts) > 4:
        parts[4] = "*"
    return "/".join(parts)


def _score_step(tally: StepTally, stream: Stream, index: int, state: Optional[Dict[str, Any]], record: Record,
                vocabulary: Sequence[str]) -> None:
    tally.streams += 1
    terms = None
    if state is not None:
        truth = harness.leaves(stream.states[index])
        terms = harness._state_terms(truth, harness.leaves(state), harness.leaves(stream.initial))
    if terms is None:
        tally.invalid += 1
        return
    tally.state_error += terms[0]
    problems = bound_violations(state)
    tally.violations += int(bool(problems))
    tally.violated_paths.update(_path_pattern(path) for path in problems)
    harness._score_brier(tally, stream.labels[index], record, vocabulary)


def score_stream(tallies: List[StepTally], stream: Stream, records: StepRecords, vocabulary: Sequence[str]) -> None:
    """Add one stream's rollout to the per-step tallies."""
    states = predicted_states(stream.initial, records, len(stream.turns))
    for index, state in enumerate(states):
        _score_step(tallies[index], stream, index, state, records.get(index + 1, {}), vocabulary)


def summarize_step(step: int, tally: StepTally) -> Record:
    """Return the metric values of one step's tally (state and Brier means over valid streams)."""
    valid = tally.streams - tally.invalid
    return {
        "step": step,
        "streams": tally.streams,
        "state_mae": harness._ratio(tally.state_error, valid),
        "event_brier": harness._ratio(tally.brier_error, tally.brier_terms),
        "invalid_transition_rate": harness._ratio(tally.invalid, tally.streams),
        "invariant_violation_rate": harness._ratio(tally.violations, tally.streams),
    }


def evaluate_rollouts(streams: Sequence[Stream], rollout_for: Callable[[Stream], StepRecords],
                      vocabulary: Sequence[str]) -> Record:
    """Return the per-step curve and violated field paths of a rollout predictor over streams."""
    steps = max((len(s.turns) for s in streams), default=0)
    tallies = [StepTally() for _ in range(steps)]
    for stream in streams:
        score_stream(tallies, stream, rollout_for(stream), vocabulary)
    paths: Counter = Counter()
    for tally in tallies:
        paths.update(tally.violated_paths)
    curve = [summarize_step(i + 1, t) for i, t in enumerate(tallies)]
    return {"curve": curve, "violated_paths": dict(sorted(paths.items()))}


# --------------------------------------------------------------------------- G4


def _at(curve: Sequence[Record], step: int) -> Optional[Record]:
    return curve[step - 1] if 0 < step <= len(curve) else None


def _best(rows: Dict[str, Record], metric: str) -> Tuple[Optional[float], Optional[str]]:
    scored = [(row[metric], name) for name, row in rows.items() if row.get(metric) is not None]
    return min(scored) if scored else (None, None)


def best_baseline_curve(baselines: Dict[str, Record]) -> List[Record]:
    """Return, per step, the lowest baseline state MAE and Brier and which baseline set each."""
    steps = min((len(b["curve"]) for b in baselines.values()), default=0)
    best = []
    for step in range(1, steps + 1):
        rows = {name: _at(b["curve"], step) for name, b in baselines.items()}
        state, state_from = _best(rows, "state_mae")
        brier, brier_from = _best(rows, "event_brier")
        best.append({"step": step, "state_mae": state, "state_mae_from": state_from,
                     "event_brier": brier, "event_brier_from": brier_from})
    return best


def _skill(candidate: Optional[Record], best: Optional[Record]) -> Optional[float]:
    if candidate is None or best is None or candidate.get("event_brier") is None:
        return None
    if best.get("event_brier") == 0:
        # A perfect baseline leaves no skill to gain: a tie scores 0, anything worse is undefined and fails.
        return 0.0 if candidate["event_brier"] == 0 else None
    return harness.brier_skill(candidate, best)


def step_skills(candidate: Sequence[Record], best: Sequence[Record]) -> List[Optional[float]]:
    """Return the candidate's Brier skill against the best baseline at every step."""
    return [_skill(_at(candidate, row["step"]), row) for row in best]


def _state_within(candidate: Sequence[Record], best: Sequence[Record], step: int, ratio: float) -> bool:
    ours, theirs = _at(candidate, step), _at(best, step)
    if ours is None or theirs is None or ours["state_mae"] is None or theirs["state_mae"] is None:
        return False
    return ours["state_mae"] <= ratio * theirs["state_mae"]


def _mean_skill(skills: Sequence[Optional[float]]) -> Optional[float]:
    chosen = [skills[step - 1] if step <= len(skills) else None for step in BRIER_MEAN_STEPS]
    if any(value is None for value in chosen):
        return None
    return round(sum(chosen) / len(chosen), 6)


def _rate_ok(curve: Sequence[Record], metric: str, limit: float) -> bool:
    return bool(curve) and all(row[metric] is not None and row[metric] <= limit for row in curve)


def g4_checks(candidate: Sequence[Record], best: Sequence[Record]) -> Dict[str, bool]:
    """Return each predeclared G4 condition for a candidate curve against the best-baseline curve."""
    limits = G4_THRESHOLDS
    skills = step_skills(candidate, best)
    mean_skill = _mean_skill(skills)
    horizon_skills = [skills[h - 1] if h <= len(skills) else None for h in HORIZONS]
    strict = limits["state_mae_ratio_max_at_h1_h5_h10"]
    checks = {f"state_mae_h{h}_within_0.95x_best": _state_within(candidate, best, h, strict) for h in STRICT_HORIZONS}
    checks["state_mae_h20_not_above_best"] = _state_within(candidate, best, NON_INFERIOR_HORIZON,
                                                           limits["state_mae_ratio_max_at_h20"])
    checks["event_brier_skill_mean_steps_1_10_at_least_min"] = (
        mean_skill is not None and mean_skill >= limits["event_brier_skill_mean_steps_1_10_min"])
    checks["event_brier_skill_non_negative_at_every_horizon"] = all(
        s is not None and s >= limits["event_brier_skill_min_at_every_horizon"] for s in horizon_skills)
    checks["invalid_transition_rate_within_max_every_step"] = _rate_ok(
        candidate, "invalid_transition_rate", limits["invalid_transition_rate_max_every_step"])
    checks["invariant_violation_rate_within_max_every_step"] = _rate_ok(
        candidate, "invariant_violation_rate", limits["invariant_violation_rate_max_every_step"])
    return checks


def g4_gate(split_scores: Dict[str, Record]) -> Record:
    """Return the G4 result on the gate split; not_run without candidate rollouts."""
    scores = split_scores.get(harness.GATE_SPLIT)
    if not scores or "candidate" not in scores:
        return {"id": "G4", "status": "not_run", "reason": "no candidate rollouts were scored"}
    best = scores["best_baseline"]
    candidate = scores["candidate"]["curve"]
    checks = g4_checks(candidate, best)
    skills = step_skills(candidate, best)
    return {
        "id": "G4",
        "status": "passed" if all(checks.values()) else "failed",
        "split": harness.GATE_SPLIT,
        "horizons": list(HORIZONS),
        "candidate_event_brier_skill_by_step": skills,
        "candidate_event_brier_skill_mean_steps_1_10": _mean_skill(skills),
        "checks": checks,
    }


# --------------------------------------------------------------------------- counterfactual (reported only)


def load_teacher_states(path: Optional[Path]) -> Dict[str, Dict[int, Dict[str, Any]]]:
    """Return counterfactual teacher states keyed by stream id then step."""
    found: Dict[str, Dict[int, Dict[str, Any]]] = defaultdict(dict)
    if path is not None:
        for record in harness.read_jsonl(path):
            found[record["stream_id"]][int(record["step"])] = record["world_state"]
    return found


def _sign(value: float) -> int:
    return (value > 0) - (value < 0)


def _numeric_diff(left: Any, right: Any) -> Optional[float]:
    if harness._is_number(left) and harness._is_number(right):
        return left - right
    return None


def _leaf_agreement(teacher: Tuple[Dict[str, Any], Dict[str, Any]], model: Tuple[Any, Any]) -> Tuple[int, int]:
    """Return (scored leaves, agreeing leaves) for one step of one factual/counterfactual pair."""
    factual, counter = (harness.leaves(state) for state in teacher)
    model_f, model_c = (harness.leaves(state) if state is not None else {} for state in model)
    scored = agree = 0
    for path, value in factual.items():
        teacher_diff = _numeric_diff(value, counter.get(path))
        if teacher_diff is None or abs(teacher_diff) <= COUNTERFACTUAL_MIN_DIFF:
            continue
        scored += 1
        model_diff = _numeric_diff(model_f.get(path), model_c.get(path))
        agree += int(model_diff is not None and _sign(model_diff) == _sign(teacher_diff))
    return scored, agree


@dataclass(frozen=True)
class CounterfactualInputs:
    """Teacher counterfactual states and the candidate's rollouts (both variants)."""

    teacher: Dict[str, Dict[int, Dict[str, Any]]]
    rollouts: Dict[Tuple[str, str], StepRecords]


def counterfactual_report(streams: Sequence[Stream], inputs: CounterfactualInputs) -> Record:
    """Return the counterfactual sign-agreement report; not_run without teacher or candidate counterfactuals."""
    scored = agree = pairs = 0
    for stream in streams:
        teacher_cf = inputs.teacher.get(stream.stream_id)
        cand_cf = inputs.rollouts.get(("counterfactual", stream.stream_id))
        if not teacher_cf or cand_cf is None:
            continue
        pairs += 1
        steps = len(stream.turns)
        model_f = predicted_states(stream.initial, inputs.rollouts.get(("factual", stream.stream_id), {}), steps)
        model_c = predicted_states(stream.initial, cand_cf, steps)
        for index in range(steps):
            if index + 1 in teacher_cf:
                pair = _leaf_agreement((stream.states[index], teacher_cf[index + 1]), (model_f[index], model_c[index]))
                scored, agree = scored + pair[0], agree + pair[1]
    if not pairs:
        return {"status": "not_run", "reason": "no teacher and candidate counterfactual pairs"}
    return {"status": "reported", "gating": False, "pairs": pairs, "scored_leaves": scored,
            "sign_agreement": harness._ratio(agree, scored)}


# --------------------------------------------------------------------------- report


def split_vocabulary(reference: Record, streams: Sequence[Stream]) -> Tuple[str, ...]:
    """Return the reference train labels plus every label that occurs in the scored streams."""
    seen = {label for stream in streams for labels in stream.labels for label in labels}
    return tuple(sorted(set(reference["label_rates"]) | seen))


def _per_family(streams: Sequence[Stream], predictors: Dict[str, Callable[[Stream], StepRecords]],
                vocabulary: Sequence[str]) -> Record:
    families: Dict[str, List[Stream]] = defaultdict(list)
    for stream in streams:
        families[stream.family].append(stream)
    report: Record = {}
    for family, rows in sorted(families.items()):
        scored = {name: evaluate_rollouts(rows, fn, vocabulary) for name, fn in predictors.items()}
        report[family] = {name: {"state_mae_by_step": [r["state_mae"] for r in s["curve"]],
                                 "invariant_violations_by_step": [r["invariant_violation_rate"] for r in s["curve"]],
                                 "violated_paths": s["violated_paths"]} for name, s in scored.items()}
    return report


def _predictors(reference: Record, rollouts: Dict[Tuple[str, str], StepRecords],
                with_candidate: bool) -> Dict[str, Callable[[Stream], StepRecords]]:
    predictors: Dict[str, Callable[[Stream], StepRecords]] = {
        name: (lambda s, fn=fn: fn(s, reference)) for name, fn in ROLLOUT_BASELINE_FUNCTIONS.items()
    }
    if with_candidate:
        predictors["candidate"] = lambda s: rollouts.get(("factual", s.stream_id), {})
    return predictors


def score_split(streams: Sequence[Stream], reference: Record, rollouts: Dict[Tuple[str, str], StepRecords],
                with_candidate: bool) -> Record:
    """Return baseline (and candidate) rollout curves, the best-baseline curve and per-family curves for one split."""
    vocabulary = split_vocabulary(reference, streams)
    predictors = _predictors(reference, rollouts, with_candidate)
    scored = {name: evaluate_rollouts(streams, fn, vocabulary) for name, fn in predictors.items()}
    baselines = {name: scored[name] for name in ROLLOUT_BASELINES}
    entry: Record = {"streams": len(streams), "baselines": baselines, "best_baseline": best_baseline_curve(baselines),
                     "per_family": _per_family(streams, predictors, vocabulary)}
    if with_candidate:
        entry["candidate"] = scored["candidate"]
    return entry


@dataclass(frozen=True)
class RolloutOptions:
    """Files one G4 evaluation reads besides the dataset."""

    reference: Path
    reference_sha256: str
    rollouts: Optional[Path] = None
    counterfactual_teacher: Optional[Path] = None


def g4_block(grouped: Dict[str, List[Episode]], reference: Record, options: RolloutOptions) -> Record:
    """Return the g4 report block for a split dataset."""
    rollouts = load_rollouts(options.rollouts)
    cf_inputs = CounterfactualInputs(load_teacher_states(options.counterfactual_teacher), rollouts)
    scores: Record = {}
    counterfactual: Record = {}
    for split in harness.EVAL_SPLITS:
        streams = build_streams(grouped.get(split, []))
        if streams:
            scores[split] = score_split(streams, reference, rollouts, options.rollouts is not None)
            counterfactual[split] = counterfactual_report(streams, cf_inputs)
    return {
        "rollout_harness_version": ROLLOUT_HARNESS_VERSION,
        "metric_version": METRIC_VERSION,
        "metric_definitions": G4_METRIC_DEFINITIONS,
        "g4_thresholds": G4_THRESHOLDS,
        "reference_statistics": {key: reference[key] for key in REFERENCE_SUMMARY_KEYS},
        "scores": scores,
        "counterfactual_sensitivity": counterfactual,
        "quality_gate": g4_gate(scores),
    }


def build_report(inputs: harness.HarnessInputs, options: RolloutOptions) -> Record:
    """Return the G3 report (metric 0.2.0, frozen reference baseline) with the g4 block attached."""
    reference = load_reference(options.reference, options.reference_sha256)
    report = harness.build_report(inputs, frozen=reference_frequencies(reference))
    report["empirical_frequency_source"] = f"frozen_reference:{reference['sha256']}"
    splits = json.loads(inputs.splits.read_text(encoding="utf-8"))
    grouped = harness.split_episodes(harness.read_jsonl(inputs.episodes), splits["families"])
    report["g4"] = g4_block(grouped, reference, options)
    return report


# --------------------------------------------------------------------------- CLI


def _load_dataset(args: argparse.Namespace) -> Tuple[Record, Dict[str, List[Episode]], str]:
    manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
    artifact = harness.verify_shard(manifest, args.episodes)
    harness.verify_artifact(manifest, args.splits, "splits.json")
    splits = json.loads(args.splits.read_text(encoding="utf-8"))
    return manifest, harness.split_episodes(harness.read_jsonl(args.episodes), splits["families"]), artifact["sha256"]


def _write(path: Optional[Path], text: str) -> None:
    if path is None:
        sys.stdout.write(text)
    else:
        path.write_text(text, encoding="utf-8")


def cmd_fit_reference(args: argparse.Namespace) -> int:
    """Write the reference statistics fitted on the dataset's train split and print their sha256."""
    manifest, grouped, shard_sha = _load_dataset(args)
    reference = fit_reference(grouped.get("train", []), manifest["dataset_id"], shard_sha)
    args.out.write_text(json.dumps(reference, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(harness.sha256_file(args.out))
    return 0


def cmd_inputs(args: argparse.Namespace) -> int:
    """Write the allowed rollout inputs (one line per evaluated stream) for a candidate runner."""
    _, grouped, _ = _load_dataset(args)
    lines = [json.dumps(dict(rollout_inputs(stream), split=split), sort_keys=True)
             for split in harness.EVAL_SPLITS for stream in build_streams(grouped.get(split, []))]
    _write(args.out, "\n".join(lines) + "\n")
    return 0


def cmd_score(args: argparse.Namespace) -> int:
    """Write the G3 plus G4 report; exit 1 when a candidate was scored and G3 or G4 failed."""
    inputs = harness.HarnessInputs(args.manifest, args.episodes, args.splits, args.predictions, args.model_release_id)
    options = RolloutOptions(args.reference, args.reference_sha256, args.rollouts, args.counterfactual_teacher)
    report = build_report(inputs, options)
    _write(args.out, json.dumps(report, indent=2, sort_keys=True) + "\n")
    statuses = (report["quality_gate"]["status"], report["g4"]["quality_gate"]["status"])
    return 1 if "failed" in statuses else 0


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    commands = {"fit-reference": cmd_fit_reference, "inputs": cmd_inputs, "score": cmd_score}
    for name, handler in commands.items():
        child = sub.add_parser(name, help=handler.__doc__)
        child.set_defaults(handler=handler)
        for flag in ("--manifest", "--episodes", "--splits"):
            child.add_argument(flag, type=Path, required=True)
        child.add_argument("--out", type=Path, required=name == "fit-reference")
    score = sub.choices["score"]
    score.add_argument("--reference", type=Path, required=True, help="reference statistics file (outside Git)")
    score.add_argument("--reference-sha256", required=True, help="pinned sha256 of the reference statistics")
    score.add_argument("--predictions", type=Path, help="one-step candidate predictions JSONL (G3)")
    score.add_argument("--rollouts", type=Path, help="candidate rollout JSONL: stream_id, step, variant, state")
    score.add_argument("--counterfactual-teacher", type=Path, help="teacher states without the intervention")
    score.add_argument("--model-release-id", help="candidate model release id")
    return parser


def main(argv: Optional[Sequence[str]] = None) -> int:
    """Run one subcommand: fit-reference, inputs or score."""
    args = _parser().parse_args(argv)
    return args.handler(args)


if __name__ == "__main__":
    sys.exit(main())
