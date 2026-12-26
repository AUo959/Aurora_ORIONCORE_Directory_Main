#!/usr/bin/env python3
"""Run-7 design check: how much of the event odds the turn clock misses is explained by conflict phase alone."""

# Queue item aurora-llm-asm-run7-clock-residual-design. The asm-002d odds sidecar gives, for every episode, the share of
# 32 one-step engine copies that emit each label. The clock's one-step forecast is the train mean of those odds per
# turn. This check replaces it with the train mean per (turn, phase of one named conflict) and measures, on the
# validation family, the share of the clock's reducible squared error that goes away. Averages only; no model is fitted.

from __future__ import annotations

import argparse
import json
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any, Dict, Iterable, List, NamedTuple, Optional, Sequence, Tuple

sys.path.insert(0, str(Path(__file__).resolve().parent))

import asm_eval_harness as harness  # noqa: E402
import asm_origin_rollout as origins  # noqa: E402
import asm_run4_events as events  # noqa: E402

CHECK_VERSION = "asm-run7-event-check/0.1.0"
MIN_SAMPLES = 10
Odds = Dict[str, float]


class Row(NamedTuple):
    """One episode: its turn, the conflict phases before the turn, and its one-step event odds."""

    turn: int
    phases: Dict[str, str]
    odds: Odds


def read_rows(path: Path, families: Dict[str, str], odds: Dict[str, Odds]) -> Dict[str, List[Row]]:
    """Return the train and validation rows of a sealed shard."""
    rows: Dict[str, List[Row]] = {"train": [], "validation": []}
    for episode in origins.iter_jsonl(path):
        split = families[episode["scenario"]["scenario_family"]]
        if split in rows:
            conflicts = episode["input"]["world_state_before"].get("conflicts", {})
            rows[split].append(Row(episode["scenario"]["turn_index"], {k: v["phase"] for k, v in conflicts.items()},
                                   odds[episode["episode_id"]]))
    return rows


def _key(row: Row, conflict: Optional[str]) -> Tuple[int, Optional[str]]:
    return row.turn, None if conflict is None else row.phases.get(conflict)


def mean_odds(rows: Iterable[Row], conflict: Optional[str]) -> Dict[Tuple[int, Optional[str]], Odds]:
    """Return mean odds per turn, or per (turn, phase of the conflict) where at least MIN_SAMPLES rows exist."""
    grouped: Dict[Tuple[int, Optional[str]], List[Odds]] = defaultdict(list)
    for row in rows:
        grouped[_key(row, conflict)].append(row.odds)
    means = {}
    for key, found in grouped.items():
        if conflict is None or len(found) >= MIN_SAMPLES:
            labels = set().union(*found)
            means[key] = {label: sum(o.get(label, 0.0) for o in found) / len(found) for label in labels}
    return means


def reducible_error(rows: Sequence[Row], clock: Dict[Any, Odds], table: Dict[Any, Odds], conflict: Optional[str],
                    replicates: int) -> Odds:
    """Return per label the mean squared error against the odds, less the noise of a finite replicate count."""
    totals: Odds = defaultdict(float)
    for row in rows:
        guess = table.get(_key(row, conflict), clock[(row.turn, None)])
        for label in set(guess) | set(row.odds):
            true = row.odds.get(label, 0.0)
            totals[label] += (guess.get(label, 0.0) - true) ** 2 - true * (1.0 - true) / (replicates - 1)
    return {label: total / len(rows) for label, total in totals.items()}


def _share(error: Odds, base: Odds, labels: Iterable[str]) -> Optional[float]:
    names = list(labels)
    total = sum(base.get(label, 0.0) for label in names)
    return round(1.0 - sum(error.get(label, 0.0) for label in names) / total, 4) if total > 0 else None


def check(rows: Dict[str, List[Row]], replicates: int) -> Dict[str, Any]:
    """Return the share of the clock's reducible error removed by each conflict's phase, overall and per label."""
    clock = mean_odds(rows["train"], None)
    base = reducible_error(rows["validation"], clock, clock, None, replicates)
    total = sum(base.values())
    report: Dict[str, Any] = {"validation_rows": len(rows["validation"]),
                              "label_share_of_reducible_error": {k: round(v / total, 4) for k, v in sorted(
                                  base.items(), key=lambda kv: -kv[1])}, "captured_by_phase_of": {}}
    for conflict in sorted(rows["validation"][0].phases):
        error = reducible_error(rows["validation"], clock, mean_odds(rows["train"], conflict), conflict, replicates)
        report["captured_by_phase_of"][conflict] = {
            "all_labels": _share(error, base, base), "by_label": {k: _share(error, base, [k]) for k in sorted(base)}}
    return report


def main(argv: Optional[Sequence[str]] = None) -> int:
    """Check the sealed inputs, measure and write the report."""
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("--manifest", "--episodes", "--splits", "--odds", "--out"):
        parser.add_argument(name, type=Path, required=True)
    parser.add_argument("--odds-sha256", required=True)
    parser.add_argument("--replicates", type=int, default=32)
    args = parser.parse_args(argv)
    manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
    harness.verify_shard(manifest, args.episodes)
    harness.verify_artifact(manifest, args.splits, "splits.json")
    families = json.loads(args.splits.read_text(encoding="utf-8"))["families"]
    rows = read_rows(args.episodes, families, events.load_odds(args.odds, args.odds_sha256))
    report = {"record_type": "asm_run7_event_check", "check_version": CHECK_VERSION, "training_performed": False,
              "dataset_id": manifest["dataset_id"], "odds_sha256": args.odds_sha256, **check(rows, args.replicates)}
    args.out.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
