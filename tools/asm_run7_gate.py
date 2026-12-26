#!/usr/bin/env python3
"""Score a candidate under G4 metric 0.5.0: every 0.4.0 check, unchanged, plus stricter ones."""

# Predeclared in reports/analysis/aurora_llm/asm_run7/ASM_RUN7_DESIGN__2026-12-26.md section 3 and adopted by
# RULING-2026-12-26-ASM-G4-METRIC-0-5-0. The 0.4.0 scorer (asm_origin_rollout.py) runs untouched on the candidate, on
# the untrained median table and on run 6's frozen odds. Added on top: state error against the median table, no
# invented fields, and a captured event share at least 0.05 above run 6's on the same streams. No model runs here.

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

sys.path.insert(0, str(Path(__file__).resolve().parent))

import asm_eval_harness as harness  # noqa: E402
import asm_origin_rollout as origins  # noqa: E402
import asm_rollout_harness as rollout  # noqa: E402

GATE_VERSION = "asm-run7-gate/0.1.0"
METRIC_VERSION = "asm-eval-metrics/0.5.0"

# Predeclared bars. Changing one after a run-7 score is seen needs a new predeclaration and a fresh family.
THRESHOLDS = {
    "cold_state_ratio_to_median_table_max_at_h1_h5_h10_h20": 1.05,
    "warm_state_ratio_to_median_table_max_at_h1_h5": 0.95,
    "warm_state_ratio_to_median_table_max_at_h10": 1.0,
    "invented_leaves_max": 0,
    "warm_captured_share_margin_over_run6_min": 0.05,
}

Record = Dict[str, Any]
Rollouts = Dict[Tuple[int, str], rollout.StepRecords]


def _require_complete(name: str, streams: Sequence[rollout.Stream], rollouts: Rollouts) -> None:
    """Raise when a reference rollout lacks a stream, origin or step (a gap would make it easier to beat)."""
    for origin, horizon in origins.ORIGINS:
        for stream in streams:
            if set(rollouts.get((origin, stream.stream_id), {})) != set(range(1, horizon + 1)):
                raise ValueError(f"{name} rollout is incomplete at origin {origin}, stream {stream.stream_id}")


def invented_leaves(streams: Sequence[rollout.Stream], rollouts: Rollouts) -> int:
    """Count predicted fields that exist neither in the origin state nor in the teacher's state at that step."""
    count = 0
    for origin, horizon in origins.ORIGINS:
        for stream in streams:
            part = origins.origin_stream(stream, origin, horizon)
            known = set(harness.leaves(part.initial))
            records = rollouts.get((origin, stream.stream_id), {})
            for state, truth in zip(rollout.predicted_states(part.initial, records, horizon), part.states):
                if state is not None:
                    count += len(set(harness.leaves(state)) - known - set(harness.leaves(truth)))
    return count


def median_ratios(candidate: Record, median: Record) -> List[Optional[float]]:
    """Return the candidate's state MAE over the median table's at every step of one origin."""
    pairs = zip(candidate["state_curves"]["candidate"], median["state_curves"]["candidate"])
    return [origins._state_ratio(ours["state_mae"], theirs["state_mae"]) for ours, theirs in pairs]  # noqa: SLF001


def _within(ratios: Sequence[Optional[float]], steps: Sequence[int], limit: float) -> bool:
    return all(ratios[step - 1] is not None and ratios[step - 1] <= limit for step in steps)


def _median_checks(ratios: Dict[int, List[Optional[float]]]) -> Dict[str, bool]:
    checks = {"origin_1_state_near_median_table": _within(
        ratios[origins.COLD], (1, 5, 10, 20), THRESHOLDS["cold_state_ratio_to_median_table_max_at_h1_h5_h10_h20"])}
    for origin in origins.WARM:
        checks[f"origin_{origin}_state_beats_median_table_h1_h5"] = _within(
            ratios[origin], (1, 5), THRESHOLDS["warm_state_ratio_to_median_table_max_at_h1_h5"])
        checks[f"origin_{origin}_state_not_above_median_table_h10"] = _within(
            ratios[origin], (10,), THRESHOLDS["warm_state_ratio_to_median_table_max_at_h10"])
    return checks


def _at_least(value: Optional[float], limit: float) -> bool:
    return value is not None and value >= limit


def _margin(ours: Optional[float], run6: Optional[float]) -> Optional[float]:
    return None if ours is None or run6 is None else round(ours - run6, 6)


def build_report(streams: Sequence[rollout.Stream], scoring: origins.Scoring, rollouts: Dict[str, Rollouts]) -> Record:
    """Return the metric 0.5.0 report; rollouts holds candidate, median and run6."""
    for name in ("median", "run6"):
        _require_complete(name, streams, rollouts[name])
    scored = {name: origins.build_report(streams, origins.Scoring(scoring.clock, scoring.branches, found))
              for name, found in rollouts.items()}
    shares = {name: report["quality_gate"]["warm_event_captured_share"] for name, report in scored.items()}
    margin = _margin(shares["candidate"], shares["run6"])
    ratios = {entry["origin"]: median_ratios(entry, other)
              for entry, other in zip(scored["candidate"]["origins"], scored["median"]["origins"])}
    invented = invented_leaves(streams, rollouts["candidate"])
    added = dict(
        _median_checks(ratios), no_invented_leaves=invented <= THRESHOLDS["invented_leaves_max"],
        warm_captured_share_beats_run6=_at_least(margin, THRESHOLDS["warm_captured_share_margin_over_run6_min"]))
    kept = scored["candidate"]["quality_gate"]["checks"]
    passed = all([*kept.values(), *added.values()])
    return {"gate_version": GATE_VERSION, "metric_version": METRIC_VERSION,
            "thresholds": {**origins.THRESHOLDS, **THRESHOLDS}, "metric_0_4_0_reports": scored,
            "state_ratio_to_median_table": {str(origin): values for origin, values in ratios.items()},
            "invented_leaves": invented, "warm_event_captured_share": dict(shares, margin_over_run6=margin),
            "quality_gate": {"id": "G4", "metric_version": METRIC_VERSION, "status": "passed" if passed else "failed",
                             "checks_0_4_0": kept, "added_checks": added}}


def main(argv: Optional[Sequence[str]] = None) -> int:
    """Write the metric 0.5.0 report; exit 1 when the gate fails."""
    parser = argparse.ArgumentParser(description=__doc__)
    names = ("candidate", "median", "run6")
    for name in ("episodes", "clock", "branches", "out", *names):
        parser.add_argument(f"--{name}", type=Path, required=True)
    parser.add_argument("--clock-sha256", required=True)
    parser.add_argument("--family", required=True)
    args = parser.parse_args(argv)
    scoring = origins.Scoring(origins.load_clock(args.clock, args.clock_sha256), origins.load_branches(args.branches))
    streams = origins._family_streams(args.episodes, args.family)  # noqa: SLF001
    report = build_report(streams, scoring, {name: origins.load_rollouts(getattr(args, name)) for name in names})
    report["inputs_sha256"] = {name: harness.sha256_file(getattr(args, name))
                               for name in ("episodes", "branches", *names)}
    args.out.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(report["quality_gate"], indent=2))
    return 0 if report["quality_gate"]["status"] == "passed" else 1


if __name__ == "__main__":
    sys.exit(main())
