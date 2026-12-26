#!/usr/bin/env python3
"""Write run 7's forecasts for one held-out family: phase-table states plus the trained event odds."""

# Inference only. Reads the allowed inputs of tools/asm_origin_rollout.py (origin state, the turn before, schedule) and
# predicts every step directly from the origin (design section 3); no later teacher state is read. Refuses to run
# when the stop rule failed or a checkpoint hash differs from the provenance record, so the fresh family stays unseen
# after a stop. Also writes the median-table rollout that metric 0.5.0 compares with.

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, Iterator, List, Optional, Sequence

sys.path.insert(0, str(Path(__file__).resolve().parent))

import asm_eval_harness as harness  # noqa: E402
import asm_origin_rollout as origins  # noqa: E402
import asm_run1_train as run1  # noqa: E402
import asm_run5_model as bounds  # noqa: E402
import asm_run7_model as learner  # noqa: E402
import asm_run7_tables as tables  # noqa: E402
import asm_run7_train as trainer  # noqa: E402

Record = Dict[str, Any]


def load_model(run_dir: Path) -> learner.EventModel:
    """Return the trained event model after checking its hashes and the stop rule."""
    provenance = json.loads((run_dir / "provenance.json").read_text(encoding="utf-8"))
    for name, expected in provenance["artifacts"].items():
        if harness.sha256_file(run_dir / name) != expected:
            raise ValueError(f"{name} differs from the training provenance")
    if provenance["stop_rule"]["status"] != "passed":
        raise PermissionError("the stop rule failed: run 7 ends without scoring a fresh family")
    return learner.load(run_dir)


def rollout_records(item: Record, fitted: tables.Tables, variant: str,
                    model: learner.EventModel) -> Iterator[Record]:
    """Yield one record per step of an origin input; the median variant carries the clock's odds."""
    row, encoder = trainer.item_row(item), model.encoder
    for step in range(1, len(item["turns"]) + 1):
        if variant == "phase":
            odds = model.odds(row, step)
        else:
            odds = dict(zip(encoder.labels, encoder.clock_odds(row.played + step)))
        yield {"stream_id": item["stream_id"], "origin": item["origin"], "step": step, "event_probabilities": odds,
               "world_state": tables.forecast(item["initial_world_state"], (row.played, step), fitted, variant)}


def state_ops(before: Record, after: Record) -> List[Record]:
    """Return the increments that turn one state's numeric fields into another's, landing inside bounds."""
    present, landed = harness.leaves(before), harness.leaves(after)
    ops = [{"op": "increment", "path": path, "value": landed[path] - value} for path, value in present.items()
           if harness._is_number(value) and landed[path] != value]  # noqa: SLF001
    return bounds.bound_ops(ops, present)


def one_step(episodes: Sequence[Record], fitted: tables.Tables, model: learner.EventModel) -> List[Record]:
    """Return one-step predictions in the G3 harness format."""
    labels = {(harness.stream_key(e), e["scenario"]["turn_index"]): e["targets"]["event_labels"] for e in episodes}
    out = []
    for episode in episodes:
        turn, before = episode["scenario"]["turn_index"], episode["input"]["world_state_before"]
        row = learner.origin_row(before, turn - 1, labels.get((harness.stream_key(episode), turn - 1)))
        odds = model.odds(row, 1)
        after = tables.forecast(before, (turn - 1, 1), fitted, "phase")
        out.append({"episode_id": episode["episode_id"], "state_delta": state_ops(before, after),
                    "event_labels": [x for x, p in odds.items() if p >= model.threshold],
                    "event_probabilities": odds, "belief_delta_summary": {}, "probability_targets": []})
    return out


def _write(path: Path, records: Sequence[Record]) -> None:
    path.write_text("".join(json.dumps(r, sort_keys=True) + "\n" for r in records), encoding="utf-8")
    print(path.name, harness.sha256_file(path))


def _parse(argv: Optional[Sequence[str]]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("--run-dir", "--manifest", "--episodes", "--splits", "--inputs", "--eval-episodes", "--out"):
        parser.add_argument(name, type=Path, required=True)
    parser.add_argument("--family", required=True)
    return parser.parse_args(argv)


def main(argv: Optional[Sequence[str]] = None) -> int:
    """Write candidate.jsonl, median.jsonl and one_step.jsonl; exit 2 when the stop rule failed."""
    args = _parse(argv)
    run1.check_output_dir(args.out)
    try:
        model = load_model(args.run_dir)
    except PermissionError as refusal:
        print(f"refused: {refusal}", file=sys.stderr)
        return 2
    fitted = tables._train(args)[0]  # noqa: SLF001
    args.out.mkdir(parents=True, exist_ok=True)
    items = harness.read_jsonl(args.inputs)
    for name, variant in (("candidate", "phase"), ("median", "median")):
        _write(args.out / f"{name}.jsonl", [r for i in items for r in rollout_records(i, fitted, variant, model)])
    episodes = [e for e in origins.iter_jsonl(args.eval_episodes) if e["scenario"]["scenario_family"] == args.family]
    _write(args.out / "one_step.jsonl", one_step(episodes, fitted, model))
    return 0


if __name__ == "__main__":
    sys.exit(main())
