"""Teacher branch rollouts for G4 metric 0.4.0: event odds and median states from a fixed origin."""

# From the true state just before an origin turn, copy the engine K times, reseed each copy's single shared RNG and
# step it for the horizon. For each step this records the share of copies that emit a label and the median of every
# numeric leaf. Those are what a forecaster who knew the origin state and the engine exactly could say, so they are
# the ceiling for any model, and the odds are the noise-free event target tools/asm_origin_rollout.py scores against.
# L2 only, engine only (no QSFE, no model). The real stream is never touched. Output stays outside Git (TR-10).

from __future__ import annotations

import argparse
import copy
import hashlib
import json
import statistics
import sys
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, Iterator, List, Optional, Sequence, Tuple

import asm_001_generator as generator
import asm_event_odds as event_odds
import asm_world_adapter as adapter
import gumas_versions as versions
from asm_counterfactual_teacher import factual_stream_id

BRANCH_VERSION = "asm-rollout-branches/0.1.0"
RECORD_TYPE = "asm_rollout_branch"
DEFAULT_REPLICATES = 64
# (origin turn, horizon): one cold start and two warm starts, as predeclared for metric 0.4.0.
ORIGINS: Tuple[Tuple[int, int], ...] = ((1, 20), (6, 10), (11, 10))
BRANCH_SEED_BASE = 7_000_000_003


@dataclass(frozen=True)
class BranchPlan:
    """Origins, horizons and the replicate count of one branch run."""

    origins: Tuple[Tuple[int, int], ...] = ORIGINS
    replicates: int = DEFAULT_REPLICATES


def branch_seed(world_seed: int, origin: int, replicate: int) -> int:
    """Return the RNG seed of one branch, distinct per stream, origin and replicate."""
    return BRANCH_SEED_BASE + world_seed * 100_000 + origin * 1_000 + replicate


def _numeric_leaves(state: Dict[str, Any], prefix: str = "") -> Iterator[Tuple[str, float]]:
    for key, value in state.items():
        path = f"{prefix}/{adapter.pointer_token(str(key))}"
        if isinstance(value, dict):
            yield from _numeric_leaves(value, path)
        elif isinstance(value, (int, float)) and not isinstance(value, bool):
            yield path, float(value)


def _step(engine: Any, by_turn: Dict[int, Any]) -> Tuple[List[str], Dict[str, Any]]:
    """Step an engine once, with the scheduled intervention, and return its labels and world slice."""
    spec = by_turn.get(engine.get_state().turn + 1)
    if spec is not None:
        engine.inject_event(spec.as_event())
    labels = event_odds._labels(engine.step())  # noqa: SLF001
    return labels, adapter.world_slice(engine.get_state())


class _StepSamples:
    """Labels and leaf values collected over the replicates of one step."""

    def __init__(self) -> None:
        self.counts: Dict[str, int] = {}
        self.values: Dict[str, List[float]] = {}

    def add(self, labels: Sequence[str], state: Dict[str, Any]) -> None:
        """Add one replicate."""
        for label in labels:
            self.counts[label] = self.counts.get(label, 0) + 1
        for path, value in _numeric_leaves(state):
            self.values.setdefault(path, []).append(value)

    def record(self, replicates: int) -> Dict[str, Any]:
        """Return the odds, and the median of each leaf over the replicates where it exists."""
        return {
            "event_probabilities": {k: round(v / replicates, 6) for k, v in sorted(self.counts.items())},
            "median_leaves": {p: round(statistics.median(v), 6) for p, v in sorted(self.values.items())},
        }


def _branches(engine: Any, config: adapter.WorldRunConfig, origin: Tuple[int, int],
              replicates: int) -> List[_StepSamples]:
    by_turn = {spec.turn: spec for spec in config.interventions}
    samples = [_StepSamples() for _ in range(origin[1])]
    for replicate in range(replicates):
        twin = copy.deepcopy(engine)
        versions.reseed(twin, branch_seed(config.world_seed, origin[0], replicate))
        for sample in samples:
            sample.add(*_step(twin, by_turn))
    return samples


def stream_branches(config: adapter.WorldRunConfig, plan: BranchPlan) -> Iterator[Dict[str, Any]]:
    """Yield one record per origin and step of a stream; the real stream keeps its own dice."""
    horizons = dict(plan.origins)
    stream = adapter.start_world(config)
    by_turn = {spec.turn: spec for spec in config.interventions}
    stream_id = factual_stream_id(config)
    for turn in range(1, config.total_turns + 1):
        if turn in horizons:
            horizon = min(horizons[turn], config.total_turns - turn + 1)
            before = adapter.sha256_ref(adapter.world_slice(stream.state))
            for step, sample in enumerate(_branches(stream.engine, config, (turn, horizon), plan.replicates), 1):
                yield {"record_type": RECORD_TYPE, "stream_id": stream_id, "origin": turn, "step": step,
                       "replicates": plan.replicates, "origin_state_hash": before, **sample.record(plan.replicates)}
        _step(stream.engine, by_turn)


def _stream_lines(args: Tuple[adapter.WorldRunConfig, BranchPlan]) -> List[str]:
    return [adapter.canonical_json(record) + "\n" for record in stream_branches(*args)]


def held_out_configs(spec: generator.GridSpec, families: Optional[Sequence[str]] = None) -> List[Any]:
    """Return the grid's validation and test stream configs, optionally only for the named families."""
    held_out = {family for family, role in spec.split_by_family if role != "train"}
    unknown = sorted(set(families or ()) - held_out)
    if unknown:
        raise ValueError(f"not held-out families of {spec.name}: {unknown}")
    wanted = set(families) if families else held_out
    return [config for config in generator.grid_configs(spec) if config.scenario_family in wanted]


def write_branches(out: Path, configs: Sequence[Any], plan: BranchPlan, workers: int) -> Tuple[str, int]:
    """Write every stream's branch records in grid order; return the file's sha256 and record count."""
    digest, count = hashlib.sha256(), 0
    with ProcessPoolExecutor(max_workers=workers) as pool, out.open("w", encoding="utf-8") as handle:
        for lines in pool.map(_stream_lines, [(config, plan) for config in configs], chunksize=2):
            for line in lines:
                handle.write(line)
                digest.update(line.encode("utf-8"))
                count += 1
    return digest.hexdigest(), count


def main(argv: Optional[Sequence[str]] = None) -> int:
    """Write the branch records of a grid's held-out families and print a receipt."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--grid", choices=tuple(generator.GRIDS), required=True)
    parser.add_argument("--family", action="append", help="only this held-out family (repeatable)")
    parser.add_argument("--out", type=Path, required=True, help="JSONL path outside Git")
    parser.add_argument("--replicates", type=int, default=DEFAULT_REPLICATES)
    parser.add_argument("--workers", type=int, default=4)
    args = parser.parse_args(argv)
    spec = generator.GRIDS[args.grid]()
    plan = BranchPlan(replicates=args.replicates)
    sha, count = write_branches(args.out, held_out_configs(spec, args.family), plan, args.workers)
    receipt = {"record_type": "asm_rollout_branches_receipt", "branch_version": BRANCH_VERSION,
               "dataset_id": spec.dataset_id, "grid_hash": generator.grid_hash(spec), "families": args.family,
               "origins": [list(origin) for origin in plan.origins], "replicates": plan.replicates,
               "records": count, "sha256": sha, "layer": "L2"}
    sys.stdout.write(json.dumps(receipt, indent=2, sort_keys=True) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
