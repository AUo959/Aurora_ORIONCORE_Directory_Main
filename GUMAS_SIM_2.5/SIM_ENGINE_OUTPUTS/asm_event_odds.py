"""Replicate-rollout event probabilities for an ASM grid: a sidecar file keyed by episode_id."""

# GUMAS draws most events at random each turn. For every turn of every stream, this copies the engine
# K times just before the real step, reseeds each copy's single shared RNG and steps it once. The share
# of copies that emit a label is that label's probability in that exact state (L2 teacher odds). The
# original engine is never touched, so the real stream matches the generator's records. The output is a
# training aid kept beside the episode shard on the owner's Mac (TR-10); it never enters the episode
# schema and the evaluation harness does not read it.

from __future__ import annotations

import argparse
import copy
import hashlib
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any, Dict, Iterator, List, Optional, Sequence

import asm_001_generator as generator
import asm_world_adapter as adapter
import gumas_versions as versions

ODDS_VERSION = "asm-event-odds/0.1.0"
DEFAULT_REPLICATES = 32
REPLICATE_SEED_BASE = 1_000_003


def replicate_seed(world_seed: int, turn: int, replicate: int) -> int:
    """Return the RNG seed of one replicate, distinct per stream, turn and replicate."""
    return REPLICATE_SEED_BASE + world_seed * 100_000 + turn * 1_000 + replicate


def _labels(result: Any) -> List[str]:
    return sorted({event["event_type"] for event in adapter.tick_events(result, "odds")})


def _rollout_odds(engine: Any, world_seed: int, turn: int, replicates: int) -> Dict[str, float]:
    counts: Dict[str, int] = {}
    for replicate in range(replicates):
        twin = copy.deepcopy(engine)
        versions.reseed(twin, replicate_seed(world_seed, turn, replicate))
        for label in _labels(twin.step()):
            counts[label] = counts.get(label, 0) + 1
    return {label: round(count / replicates, 6) for label, count in sorted(counts.items())}


def stream_odds(config: adapter.WorldRunConfig, replicates: int) -> Iterator[Dict[str, Any]]:
    """Yield one odds record per turn of a stream, mirroring adapter.iter_world_turns step for step."""
    stream = adapter.start_world(config)
    by_turn = {spec.turn: spec for spec in config.interventions}
    for _ in range(config.total_turns):
        upcoming = stream.state.turn + 1
        if upcoming in by_turn:
            stream.engine.inject_event(by_turn[upcoming].as_event())
        before = adapter.world_slice(stream.state)
        odds = _rollout_odds(stream.engine, config.world_seed, upcoming, replicates)
        result = stream.engine.step()
        yield {
            "episode_id": f"asm.episode.{config.episode_key(result.turn)}",
            "turn_index": result.turn,
            "replicates": replicates,
            "realized_labels": _labels(result),
            "world_state_before_hash": adapter.sha256_ref(before),
            "event_probabilities": odds,
        }


def _family_records(args: Any) -> List[Dict[str, Any]]:
    configs, replicates = args
    return [record for config in configs for record in stream_odds(config, replicates)]


def grid_odds(spec: Any, replicates: int, workers: int) -> List[Dict[str, Any]]:
    """Return the odds records of every stream in the grid, in grid order."""
    configs = generator.grid_configs(spec)
    chunks = [[c for c in configs if c.scenario_id == family_id] for family_id in spec.family_ids()]
    with ProcessPoolExecutor(max_workers=workers) as pool:
        parts = list(pool.map(_family_records, [(chunk, replicates) for chunk in chunks]))
    return [record for part in parts for record in part]


def write_odds(out: Path, records: Sequence[Dict[str, Any]]) -> str:
    """Write the sidecar as canonical JSONL and return its sha256 hex digest."""
    text = "".join(json.dumps(r, sort_keys=True, separators=(",", ":")) + "\n" for r in records)
    out.write_text(text, encoding="utf-8")
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def main(argv: Optional[Sequence[str]] = None) -> int:
    """Write event_odds.jsonl and a receipt for a grid into an output directory."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--grid", choices=tuple(generator.GRIDS), default="asm-002d")
    parser.add_argument("--out", type=Path, required=True, help="output directory (outside Git)")
    parser.add_argument("--replicates", type=int, default=DEFAULT_REPLICATES)
    parser.add_argument("--workers", type=int, default=4)
    args = parser.parse_args(argv)
    spec = generator.GRIDS[args.grid]()
    records = grid_odds(spec, args.replicates, args.workers)
    args.out.mkdir(parents=True, exist_ok=True)
    sha = write_odds(args.out / "event_odds.jsonl", records)
    receipt = {
        "record_type": "asm_event_odds_receipt",
        "odds_version": ODDS_VERSION,
        "dataset_id": spec.dataset_id,
        "grid_hash": generator.grid_hash(spec),
        "replicates": args.replicates,
        "replicate_seed_rule": "REPLICATE_SEED_BASE + world_seed * 100000 + turn * 1000 + replicate",
        "records": len(records),
        "event_odds_sha256": sha,
        "layer": "L2",
    }
    (args.out / "event_odds_receipt.json").write_text(json.dumps(receipt, indent=2, sort_keys=True) + "\n")
    sys.stdout.write(json.dumps(receipt, indent=2, sort_keys=True) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
