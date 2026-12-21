#!/usr/bin/env python3
"""Break down ASM one-step state error by field group for a candidate and the trivial baselines."""

# Diagnosis for ASM training runs (queue item aurora-llm-asm-run1-diagnosis). It reads a frozen
# dataset and, optionally, a run's predictions.jsonl, and reports where state error comes from:
# per field group (JSON Pointer with list indices and named keys folded), split into leaves the
# teacher changed and leaves it left unchanged, plus how many increment ops each predictor emits.
# It fits nothing and trains nothing: the only fitted baseline is the harness's empirical frequency.

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Sequence

sys.path.insert(0, str(Path(__file__).resolve().parent))

import asm_eval_harness as harness  # noqa: E402
import asm_episode_validator as validator  # noqa: E402

DIAGNOSTICS_VERSION = "asm-run-diagnostics/0.1.1"
TOP_GROUPS = 12

Episode = Dict[str, Any]


def field_group(path: str) -> str:
    """Return the field group of a leaf path: top-level section plus the final key."""
    parts = [part for part in path.split("/") if part]
    if len(parts) <= 2:
        return "/" + "/".join(re.sub(r"^\d+$", "*", part) for part in parts)
    return f"/{parts[0]}/*/{parts[-1]}"


@dataclass
class GroupTally:
    """Error sums for one predictor on one split, per field group."""

    episodes: int = 0
    changed: Dict[str, float] = field(default_factory=lambda: defaultdict(float))
    unchanged: Dict[str, float] = field(default_factory=lambda: defaultdict(float))
    predicted_ops: int = 0
    true_ops: int = 0
    skipped: int = 0


def _after(before: Dict[str, Any], ops: Sequence[Dict[str, Any]]) -> Optional[Dict[str, Any]]:
    try:
        return harness.leaves(validator.apply_delta(before, list(ops)))
    except (KeyError, TypeError, ValueError, IndexError):
        return None


def _numeric_errors(truth: Dict[str, Any], guess: Dict[str, Any]) -> Dict[str, float]:
    errors = {}
    for path, value in truth.items():
        if harness._is_number(value):  # noqa: SLF001
            predicted = guess.get(path)
            errors[path] = abs(value - predicted) if harness._is_number(predicted) else abs(value)  # noqa: SLF001
    return errors


def changed_leaves(before: Dict[str, Any], after: Dict[str, Any]) -> set:
    """Return leaf paths whose value the true transition added or changed (subtree additions included)."""
    return {path for path, value in after.items() if path not in before or before[path] != value}


def _add_errors(tally: GroupTally, errors: Dict[str, float], changed_paths: set) -> None:
    weight = 1.0 / len(errors) if errors else 0.0
    for path, error in errors.items():
        bucket = tally.changed if path in changed_paths else tally.unchanged
        bucket[field_group(path)] += error * weight


def tally_episode(tally: GroupTally, episode: Episode, prediction: Optional[Dict[str, Any]]) -> None:
    """Add one episode's per-leaf errors, each weighted by 1/leaf count as in state_mae."""
    before = episode["input"]["world_state_before"]
    truth_ops = episode["targets"]["state_delta"]
    truth = _after(before, truth_ops)
    guess = _after(before, (prediction or {}).get("state_delta", []))
    if truth is None or guess is None:
        tally.skipped += 1
        return
    _add_errors(tally, _numeric_errors(truth, guess), changed_leaves(harness.leaves(before), truth))
    tally.episodes += 1
    tally.true_ops += len(truth_ops)
    tally.predicted_ops += len((prediction or {}).get("state_delta", []))


def _top(groups: Dict[str, float], episodes: int) -> List[Dict[str, Any]]:
    ranked = sorted(groups.items(), key=lambda item: (-item[1], item[0]))[:TOP_GROUPS]
    return [{"group": name, "mae_contribution": round(total / episodes, 6)} for name, total in ranked]


def summarize(tally: GroupTally) -> Dict[str, Any]:
    """Return the per-predictor summary: changed/unchanged split, top groups, op counts."""
    count = max(tally.episodes, 1)
    changed, unchanged = sum(tally.changed.values()), sum(tally.unchanged.values())
    return {
        "episodes": tally.episodes,
        "skipped_invalid": tally.skipped,
        "state_mae": round((changed + unchanged) / count, 6),
        "mae_from_changed_leaves": round(changed / count, 6),
        "mae_from_unchanged_leaves": round(unchanged / count, 6),
        "mean_true_ops": round(tally.true_ops / count, 2),
        "mean_predicted_ops": round(tally.predicted_ops / count, 2),
        "top_changed_groups": _top(tally.changed, count),
        "top_unchanged_groups": _top(tally.unchanged, count),
    }


def diagnose_split(episodes: Sequence[Episode], predictors: Dict[str, Callable]) -> Dict[str, Any]:
    """Return the summary of every predictor on one split."""
    result = {}
    for name, predict in predictors.items():
        tally = GroupTally()
        for episode in episodes:
            tally_episode(tally, episode, predict(episode))
        result[name] = summarize(tally)
    return result


def build_diagnostics(manifest_path: Path, episodes_path: Path, splits_path: Path,
                      predictions_path: Optional[Path]) -> Dict[str, Any]:
    """Return the diagnostics report for a frozen dataset and an optional run's predictions."""
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    splits = json.loads(splits_path.read_text(encoding="utf-8"))
    artifact = harness.verify_shard(manifest, episodes_path)
    harness.verify_artifact(manifest, splits_path, "splits.json")
    grouped = harness.split_episodes(harness.read_jsonl(episodes_path), splits["families"])
    everything = [episode for split in grouped.values() for episode in split]
    predictors = harness.baseline_predictors(grouped.get("train", []), everything)
    predictions = harness._load_predictions(predictions_path)  # noqa: SLF001
    if predictions is not None:
        predictors["candidate"] = lambda e: predictions.get(e["episode_id"])
    return {
        "record_type": "asm_run_diagnostics",
        "diagnostics_version": DIAGNOSTICS_VERSION,
        "dataset_id": manifest["dataset_id"],
        "episode_shard_sha256": artifact["sha256"],
        "predictions_scored": predictions is not None,
        "splits": {split: diagnose_split(grouped[split], predictors)
                   for split in harness.EVAL_SPLITS if grouped.get(split)},
    }


def main(argv: Optional[Sequence[str]] = None) -> int:
    """Print or write the diagnostics report."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--episodes", type=Path, required=True)
    parser.add_argument("--splits", type=Path, required=True)
    parser.add_argument("--predictions", type=Path, help="a run's predictions.jsonl (optional)")
    parser.add_argument("--out", type=Path, help="write the report here instead of stdout")
    args = parser.parse_args(argv)
    report = build_diagnostics(args.manifest, args.episodes, args.splits, args.predictions)
    text = json.dumps(report, indent=2, sort_keys=True) + "\n"
    if args.out:
        args.out.write_text(text, encoding="utf-8")
    else:
        sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
