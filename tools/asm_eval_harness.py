#!/usr/bin/env python3
"""Score ASM one-step predictions and the trivial baselines on a frozen, family-split dataset (G3)."""

# Training-readiness gate TR-11 (charter section 3.1, plan ASM-007). The harness reads a dataset
# manifest, its episode shard and its splits file. It verifies the shard hash against the
# manifest, fits the trivial baselines on the train split only, and scores them (and, when given,
# a candidate's predictions) on the held-out splits with versioned metric definitions.
#
# G3 thresholds are predeclared here, before any model exists. Changing them is a new metric
# version, never an edit after a result is seen. The harness reads records only: it trains
# nothing, writes no canon and never changes a shard.

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable, Dict, Iterable, List, Optional, Sequence, Tuple

sys.path.insert(0, str(Path(__file__).resolve().parent))

import asm_episode_validator as validator  # noqa: E402

HARNESS_VERSION = "asm-eval-harness/0.2.0"
METRIC_VERSION = "asm-eval-metrics/0.2.0"
BASELINES = ("no_change", "empirical_frequency", "persistence")
EVAL_SPLITS = ("validation", "test")
GATE_SPLIT = "test"

# Predeclared G3 thresholds. A candidate passes G3 only on the GATE_SPLIT and only when every
# condition holds against the best baseline. Metric version 0.2.0 replaces the event micro-F1
# margin (+0.02, metric 0.1.x, runs 1 to 3) with a Brier skill bar on event probabilities, per
# RULING-2026-12-13-ASM-G3-EVENT-METRIC; micro-F1 must still not fall below the best baseline.
# Basis: reports/analysis/aurora_llm/asm_run3/ASM_G3_EVENT_GATE_PREDECLARATION__2026-12-13.md.
G3_THRESHOLDS = {
    "state_mae_relative_improvement_min": 0.05,
    "event_brier_skill_min": 0.03,
    "event_micro_f1_non_inferiority_margin": 0.0,
    "invalid_transition_rate_max": 0.01,
}

METRIC_DEFINITIONS = {
    "state_mae": "mean over episodes of the mean absolute error over numeric leaves of the true next state; "
    "the predicted next state is world_state_before with the predicted state_delta applied",
    "state_categorical_accuracy": "share of non-numeric leaves of the true next state that the prediction matches",
    "event_micro_f1": "micro-averaged F1 of predicted event_labels against the teacher's labels",
    "event_brier": "mean over valid episodes and event vocabulary labels of (p - y)^2, where y is 1 when the "
    "teacher emitted the label; p is the prediction's event_probabilities value, else 1 when the label is in "
    "its event_labels and 0 otherwise. The vocabulary is fixed per split: the train-split labels plus every label "
    "that occurs anywhere in the scored split, so each label is scored on its negative episodes too",
    "event_brier_skill": "1 - candidate event_brier / best baseline event_brier on the same split",
    "belief_mae": "mean absolute error over belief_delta_summary keys of the target; a missing key predicts 0",
    "probability_mae": "mean absolute error over probability_targets matched by tier rank; scored when present",
    "invalid_transition_rate": "share of episodes whose prediction is missing, whose state_delta cannot be "
    "applied to world_state_before, or whose next state removes a numeric leaf of world_state_before or "
    "makes a numeric leaf non-numeric",
}

Prediction = Dict[str, Any]
Episode = Dict[str, Any]


# --------------------------------------------------------------------------- data


def sha256_file(path: Path) -> str:
    """Return the hex sha256 of a file."""
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def read_jsonl(path: Path) -> List[Dict[str, Any]]:
    """Return the records of a JSONL file."""
    with path.open(encoding="utf-8") as handle:
        return [json.loads(line) for line in handle if line.strip()]


def verify_artifact(manifest: Dict[str, Any], path: Path, suffix: str) -> Dict[str, Any]:
    """Return the manifest artifact whose path ends with suffix; raise when the file hash differs."""
    digest = sha256_file(path)
    for artifact in manifest["artifacts"]:
        if artifact["path"].endswith(suffix):
            if artifact["sha256"] != digest:
                raise ValueError(f"{suffix} sha256 {digest} does not match manifest {artifact['sha256']}")
            return artifact
    raise ValueError(f"manifest lists no {suffix} artifact")


def verify_shard(manifest: Dict[str, Any], episodes_path: Path) -> Dict[str, Any]:
    """Return the manifest artifact matching the episode shard; raise when the hash differs."""
    return verify_artifact(manifest, episodes_path, "episodes.jsonl")


def split_episodes(episodes: Iterable[Episode], families: Dict[str, str]) -> Dict[str, List[Episode]]:
    """Group episodes by the split of their scenario family; refuse unassigned families."""
    grouped: Dict[str, List[Episode]] = defaultdict(list)
    for episode in episodes:
        family = episode["scenario"]["scenario_family"]
        if family not in families:
            raise ValueError(f"scenario family {family} has no split")
        grouped[families[family]].append(episode)
    return dict(grouped)


def stream_key(episode: Episode) -> str:
    """Return the stream id of an episode (its id without the turn suffix)."""
    return episode["episode_id"].rsplit(".", 1)[0]


def tier_rank(target_id: str) -> str:
    """Return a family-independent probability target key (qsfe.tier1.<family> -> qsfe.tier1)."""
    return ".".join(target_id.split(".")[:2])


# --------------------------------------------------------------------------- leaves


def _is_number(value: Any) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def leaves(node: Any, path: str = "") -> Dict[str, Any]:
    """Return JSON Pointer -> scalar for every leaf of node."""
    if isinstance(node, dict):
        found: Dict[str, Any] = {}
        for key, value in node.items():
            found.update(leaves(value, f"{path}/{key}"))
        return found
    if isinstance(node, list):
        found = {}
        for index, value in enumerate(node):
            found.update(leaves(value, f"{path}/{index}"))
        return found
    return {path or "/": node}


# --------------------------------------------------------------------------- baselines


def _no_change(_: Episode) -> Prediction:
    return {"state_delta": [], "event_labels": [], "belief_delta_summary": {}, "probability_targets": []}


@dataclass(frozen=True)
class Frequencies:
    """Train-split statistics for the empirical-frequency (majority-class) baseline."""

    increments: Dict[str, float]
    labels: Tuple[str, ...]
    label_rates: Dict[str, float]
    beliefs: Dict[str, float]
    probabilities: Dict[str, float]


def _mean_by_key(rows: Sequence[Dict[str, float]], count: int) -> Dict[str, float]:
    totals: Dict[str, float] = defaultdict(float)
    for row in rows:
        for key, value in row.items():
            totals[key] += value
    return {key: total / count for key, total in sorted(totals.items())}


def _increments(episode: Episode) -> Dict[str, float]:
    return {op["path"]: op["value"] for op in episode["targets"]["state_delta"] if op["op"] == "increment"}


def _probabilities(episode: Episode) -> Dict[str, float]:
    return {tier_rank(p["target_id"]): p["probability"] for p in episode["targets"].get("probability_targets", [])}


def _rates(counts: Counter, total: int) -> Dict[str, float]:
    return {key: seen / total for key, seen in sorted(counts.items())}


def fit_frequencies(train: Sequence[Episode]) -> Frequencies:
    """Return per-path mean increments, majority labels, mean beliefs and mean probabilities on train."""
    count = len(train)
    label_counts = Counter(label for e in train for label in set(e["targets"].get("event_labels", [])))
    return Frequencies(
        increments=_mean_by_key([_increments(e) for e in train], count),
        labels=tuple(sorted(label for label, seen in label_counts.items() if seen * 2 > count)),
        label_rates=_rates(label_counts, count),
        beliefs=_mean_by_key([e["targets"].get("belief_delta_summary", {}) for e in train], count),
        probabilities=_mean_by_key([_probabilities(e) for e in train], count),
    )


def _applicable(ops: Iterable[Dict[str, Any]], before: Dict[str, Any]) -> List[Dict[str, Any]]:
    present = leaves(before)
    return [op for op in ops if op["path"] in present]


def _probability_rows(episode: Episode, by_rank: Dict[str, float]) -> List[Dict[str, Any]]:
    targets = episode["targets"].get("probability_targets", [])
    return [{"target_id": p["target_id"], "probability": by_rank.get(tier_rank(p["target_id"]), 0.0)} for p in targets]


def empirical_predictor(freq: Frequencies) -> Callable[[Episode], Prediction]:
    """Return the empirical-frequency baseline fitted on the train split."""

    def predict(episode: Episode) -> Prediction:
        ops = [{"op": "increment", "path": path, "value": value} for path, value in freq.increments.items()]
        return {
            "state_delta": _applicable(ops, episode["input"]["world_state_before"]),
            "event_labels": list(freq.labels),
            "event_probabilities": dict(freq.label_rates),
            "belief_delta_summary": dict(freq.beliefs),
            "probability_targets": _probability_rows(episode, freq.probabilities),
        }

    return predict


def persistence_predictor(episodes: Sequence[Episode]) -> Callable[[Episode], Prediction]:
    """Return the persistence baseline: repeat the previous turn's targets of the same stream."""
    previous: Dict[str, Episode] = {}
    by_turn = {(stream_key(e), e["scenario"]["turn_index"]): e for e in episodes}
    for (key, turn), episode in by_turn.items():
        if (key, turn - 1) in by_turn:
            previous[episode["episode_id"]] = by_turn[(key, turn - 1)]

    def predict(episode: Episode) -> Prediction:
        prior = previous.get(episode["episode_id"])
        if prior is None:
            return _no_change(episode)
        targets = prior["targets"]
        return {
            "state_delta": _applicable(targets["state_delta"], episode["input"]["world_state_before"]),
            "event_labels": list(targets.get("event_labels", [])),
            "belief_delta_summary": dict(targets.get("belief_delta_summary", {})),
            "probability_targets": _probability_rows(episode, _probabilities(prior)),
        }

    return predict


# --------------------------------------------------------------------------- metrics


@dataclass
class Tally:
    """Running sums for one predictor on one split."""

    episodes: int = 0
    invalid: int = 0
    state_error: float = 0.0
    categorical_hits: int = 0
    categorical_total: int = 0
    true_positive: int = 0
    false_positive: int = 0
    false_negative: int = 0
    belief_error: float = 0.0
    probability_error: float = 0.0
    probability_episodes: int = 0
    brier_error: float = 0.0
    brier_terms: int = 0


def _numeric_error(value: float, guess: Any, existed: bool) -> Optional[float]:
    """Return the absolute error of one numeric leaf; None when the prediction broke a leaf that existed."""
    if _is_number(guess):
        return abs(value - guess)
    # A leaf the teacher adds that the prediction lacks is a wrong prediction (scored against 0);
    # a leaf that existed before and was removed or made non-numeric is an invalid transition.
    return None if existed or guess is not None else abs(value)


def _state_terms(
    truth: Dict[str, Any], predicted: Dict[str, Any], before: Dict[str, Any]
) -> Optional[Tuple[float, int, int]]:
    """Return (numeric MAE, categorical hits, total); None when the prediction broke a numeric leaf."""
    errors: List[float] = []
    hits = total = 0
    for path, value in truth.items():
        guess = predicted.get(path)
        if not _is_number(value):
            total += 1
            hits += int(guess == value)
            continue
        error = _numeric_error(value, guess, path in before)
        if error is None:
            return None
        errors.append(error)
    return (sum(errors) / len(errors) if errors else 0.0), hits, total


def _score_state(tally: Tally, episode: Episode, prediction: Prediction) -> bool:
    before = episode["input"]["world_state_before"]
    try:
        predicted_after = validator.apply_delta(before, prediction["state_delta"])
    except (KeyError, TypeError, ValueError, IndexError):
        return False
    truth_after = validator.apply_delta(before, episode["targets"]["state_delta"])
    terms = _state_terms(leaves(truth_after), leaves(predicted_after), leaves(before))
    if terms is None:
        return False
    error, hits, total = terms
    tally.state_error += error
    tally.categorical_hits += hits
    tally.categorical_total += total
    return True


def _score_events(tally: Tally, truth: Sequence[str], predicted: Sequence[str]) -> None:
    true_set, guess_set = set(truth), set(predicted)
    tally.true_positive += len(true_set & guess_set)
    tally.false_positive += len(guess_set - true_set)
    tally.false_negative += len(true_set - guess_set)


def _event_probability(prediction: Prediction, label: str) -> float:
    """Return the predicted probability of label; hard 0/1 from event_labels when none is given."""
    given = prediction.get("event_probabilities") or {}
    if label in given:
        return min(1.0, max(0.0, float(given[label])))
    return 1.0 if label in prediction.get("event_labels", []) else 0.0


def _score_brier(tally: Tally, truth: Sequence[str], prediction: Prediction, vocabulary: Iterable[str]) -> None:
    true_set = set(truth)
    for label in sorted(set(vocabulary) | true_set):
        outcome = 1.0 if label in true_set else 0.0
        tally.brier_error += (_event_probability(prediction, label) - outcome) ** 2
        tally.brier_terms += 1


def _mean_abs(truth: Dict[str, float], predicted: Dict[str, float]) -> float:
    if not truth:
        return 0.0
    return sum(abs(value - predicted.get(key, 0.0)) for key, value in truth.items()) / len(truth)


def _score_beliefs(tally: Tally, episode: Episode, prediction: Prediction) -> None:
    targets = episode["targets"]
    tally.belief_error += _mean_abs(targets.get("belief_delta_summary", {}), prediction["belief_delta_summary"])
    truth = _probabilities(episode)
    if truth:
        guess = {tier_rank(p["target_id"]): p["probability"] for p in prediction.get("probability_targets", [])}
        tally.probability_error += _mean_abs(truth, guess)
        tally.probability_episodes += 1


def score_episode(
    tally: Tally, episode: Episode, prediction: Optional[Prediction], vocabulary: Sequence[str] = ()
) -> None:
    """Add one episode's terms to tally; a missing or unappliable prediction counts as invalid."""
    tally.episodes += 1
    if prediction is None or not _score_state(tally, episode, prediction):
        tally.invalid += 1
        return
    truth = episode["targets"].get("event_labels", [])
    _score_events(tally, truth, prediction.get("event_labels", []))
    _score_brier(tally, truth, prediction, vocabulary)
    _score_beliefs(tally, episode, prediction)


def _ratio(numerator: float, denominator: float) -> Optional[float]:
    return round(numerator / denominator, 6) if denominator else None


def summarize(tally: Tally) -> Dict[str, Any]:
    """Return the metric values of a tally (means over the valid episodes)."""
    valid = tally.episodes - tally.invalid
    f1_denominator = 2 * tally.true_positive + tally.false_positive + tally.false_negative
    return {
        "episodes": tally.episodes,
        "state_mae": _ratio(tally.state_error, valid),
        "state_categorical_accuracy": _ratio(tally.categorical_hits, tally.categorical_total),
        "event_micro_f1": _ratio(2 * tally.true_positive, f1_denominator),
        "event_brier": _ratio(tally.brier_error, tally.brier_terms),
        "belief_mae": _ratio(tally.belief_error, valid),
        "probability_mae": _ratio(tally.probability_error, tally.probability_episodes),
        "invalid_transition_rate": _ratio(tally.invalid, tally.episodes),
    }


def evaluate(
    episodes: Sequence[Episode], predict: Callable[[Episode], Optional[Prediction]], vocabulary: Sequence[str] = ()
) -> Dict[str, Any]:
    """Return the metrics of predict over episodes; vocabulary is the split's fixed event label set."""
    tally = Tally()
    for episode in episodes:
        score_episode(tally, episode, predict(episode), vocabulary)
    return summarize(tally)


def event_vocabulary(*splits: Sequence[Episode]) -> Tuple[str, ...]:
    """Return the sorted event labels seen in any of the given splits."""
    return tuple(sorted({label for split in splits for e in split for label in e["targets"].get("event_labels", [])}))


# --------------------------------------------------------------------------- G3


def best_baseline(baselines: Dict[str, Dict[str, Any]]) -> Dict[str, Any]:
    """Return the best baseline value of each gated metric and which baseline set it."""
    state = min(baselines.items(), key=lambda item: item[1]["state_mae"])
    events = max(baselines.items(), key=lambda item: item[1]["event_micro_f1"] or 0.0)
    brier = min(baselines.items(), key=lambda item: _brier_or_worst(item[1]))
    return {
        "state_mae": state[1]["state_mae"],
        "state_mae_from": state[0],
        "event_micro_f1": events[1]["event_micro_f1"] or 0.0,
        "event_micro_f1_from": events[0],
        "event_brier": brier[1].get("event_brier"),
        "event_brier_from": brier[0],
    }


def _brier_or_worst(scores: Dict[str, Any]) -> float:
    value = scores.get("event_brier")
    return 1.0 if value is None else value


def brier_skill(candidate: Dict[str, Any], best: Dict[str, Any]) -> Optional[float]:
    """Return 1 - candidate Brier / best baseline Brier; None when either is missing or the best is 0."""
    ours, theirs = candidate.get("event_brier"), best.get("event_brier")
    if ours is None or not theirs:
        return None
    return round(1.0 - ours / theirs, 6)


def g3_checks(candidate: Dict[str, Any], best: Dict[str, Any]) -> Dict[str, bool]:
    """Return each predeclared G3 condition for a candidate against the best baseline."""
    state_bar = best["state_mae"] * (1.0 - G3_THRESHOLDS["state_mae_relative_improvement_min"])
    f1_floor = best["event_micro_f1"] - G3_THRESHOLDS["event_micro_f1_non_inferiority_margin"]
    state = candidate["state_mae"]
    skill = brier_skill(candidate, best)
    return {
        "beats_best_baseline_state_mae": state is not None and state <= state_bar,
        "beats_best_baseline_event_brier_skill": skill is not None and skill >= G3_THRESHOLDS["event_brier_skill_min"],
        "event_micro_f1_not_below_best_baseline": (candidate["event_micro_f1"] or 0.0) >= f1_floor,
        "invalid_transition_rate_within_max": (candidate["invalid_transition_rate"] or 0.0)
        <= G3_THRESHOLDS["invalid_transition_rate_max"],
    }


def g3_gate(split_scores: Dict[str, Dict[str, Any]]) -> Dict[str, Any]:
    """Return the G3 result on GATE_SPLIT; not_run without a candidate."""
    scores = split_scores.get(GATE_SPLIT)
    if not scores or "candidate" not in scores:
        return {"id": "G3", "status": "not_run", "reason": "no candidate predictions were scored"}
    best = best_baseline(scores["baselines"])
    checks = g3_checks(scores["candidate"], best)
    status = "passed" if all(checks.values()) else "failed"
    skill = brier_skill(scores["candidate"], best)
    return {
        "id": "G3",
        "status": status,
        "split": GATE_SPLIT,
        "best_baseline": best,
        "candidate_event_brier_skill": skill,
        "checks": checks,
    }


# --------------------------------------------------------------------------- report


def baseline_predictors(
    train: Sequence[Episode], everything: Sequence[Episode], frozen: Optional[Frequencies] = None
) -> Dict[str, Callable]:
    """Return the trivial baselines; empirical_frequency is fitted on train unless frozen statistics are given."""
    return {
        "no_change": _no_change,
        "empirical_frequency": empirical_predictor(frozen if frozen is not None else fit_frequencies(train)),
        "persistence": persistence_predictor(everything),
    }


def _split_vocabulary(
    train: Sequence[Episode], episodes: Sequence[Episode], frozen: Optional[Frequencies]
) -> Tuple[str, ...]:
    labels = set(event_vocabulary(train, episodes))
    if frozen is not None:
        labels |= set(frozen.label_rates)
    return tuple(sorted(labels))


def score_splits(
    grouped: Dict[str, List[Episode]],
    predictions: Optional[Dict[str, Prediction]],
    frozen: Optional[Frequencies] = None,
) -> Dict[str, Dict[str, Any]]:
    """Return baseline (and candidate) metrics for every evaluated split."""
    everything = [episode for split in grouped.values() for episode in split]
    predictors = baseline_predictors(grouped.get("train", []), everything, frozen)
    scores: Dict[str, Dict[str, Any]] = {}
    for split in EVAL_SPLITS:
        episodes = grouped.get(split, [])
        if not episodes:
            continue
        vocabulary = _split_vocabulary(grouped.get("train", []), episodes, frozen)
        entry: Dict[str, Any] = {
            "baselines": {name: evaluate(episodes, fn, vocabulary) for name, fn in predictors.items()}
        }
        if predictions is not None:
            entry["candidate"] = evaluate(episodes, lambda e: predictions.get(e["episode_id"]), vocabulary)
        scores[split] = entry
    return scores


@dataclass(frozen=True)
class HarnessInputs:
    """Files one evaluation reads."""

    manifest: Path
    episodes: Path
    splits: Path
    predictions: Optional[Path] = None
    model_release_id: Optional[str] = None


def _load_predictions(path: Optional[Path]) -> Optional[Dict[str, Prediction]]:
    if path is None:
        return None
    return {record["episode_id"]: record for record in read_jsonl(path)}


def build_report(inputs: HarnessInputs, frozen: Optional[Frequencies] = None) -> Dict[str, Any]:
    """Return the evaluation report; frozen replaces the train-split fit of the empirical baseline."""
    manifest = json.loads(inputs.manifest.read_text(encoding="utf-8"))
    splits = json.loads(inputs.splits.read_text(encoding="utf-8"))
    if splits.get("leakage_check") != "passed":
        raise ValueError("splits leakage_check is not passed; evaluation needs a family-grouped split")
    artifact = verify_shard(manifest, inputs.episodes)
    verify_artifact(manifest, inputs.splits, "splits.json")
    grouped = split_episodes(read_jsonl(inputs.episodes), splits["families"])
    scores = score_splits(grouped, _load_predictions(inputs.predictions), frozen)
    return {
        "record_type": "asm_evaluation_report",
        "harness_version": HARNESS_VERSION,
        "metric_version": METRIC_VERSION,
        "metric_definitions": METRIC_DEFINITIONS,
        "g3_thresholds": G3_THRESHOLDS,
        "dataset_id": manifest["dataset_id"],
        "episode_shard_sha256": artifact["sha256"],
        "split_families": splits["families"],
        "split_sizes": {split: len(episodes) for split, episodes in sorted(grouped.items())},
        "model_release_id": inputs.model_release_id,
        "scores": scores,
        "quality_gate": g3_gate(scores),
        "training_authorized": False,
    }


def main(argv: Optional[Sequence[str]] = None) -> int:
    """Write the evaluation report; exit 1 when a candidate was scored and G3 failed."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path, required=True, help="dataset_manifest.json")
    parser.add_argument("--episodes", type=Path, required=True, help="episodes.jsonl shard named by the manifest")
    parser.add_argument("--splits", type=Path, required=True, help="splits.json written by the generator")
    parser.add_argument("--predictions", type=Path, help="candidate predictions JSONL, one record per episode_id")
    parser.add_argument("--model-release-id", help="candidate model release id")
    parser.add_argument("--out", type=Path, help="report path (default: stdout)")
    args = parser.parse_args(argv)
    inputs = HarnessInputs(args.manifest, args.episodes, args.splits, args.predictions, args.model_release_id)
    report = build_report(inputs)
    text = json.dumps(report, indent=2, sort_keys=True) + "\n"
    if args.out:
        args.out.write_text(text, encoding="utf-8")
    else:
        sys.stdout.write(text)
    return 1 if report["quality_gate"]["status"] == "failed" else 0


if __name__ == "__main__":
    sys.exit(main())
