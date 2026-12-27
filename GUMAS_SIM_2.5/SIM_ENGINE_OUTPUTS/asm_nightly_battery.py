"""Nightly engine-only GUMAS battery for the ASM learner: fresh world seeds, world turns and event odds."""

# Queue item aurora-llm-asm-nightly-battery (plan: reports/analysis/aurora_llm/asm_run4/
# ASM_RUN4_FOLLOWUP_PLAN__2026-12-14.md step D). L2 only (RULING-2026-12-13-AURORA-LLM-LAYERS); the learner reads
# no QSFE fields from run 4 on, so this battery runs the GUMAS engine only.
#
# Each night N (days since BATTERY_EPOCH) gets its own block of SEEDS_PER_NIGHT world seeds starting at
# FIRST_BATTERY_SEED + N * SEEDS_PER_NIGHT, so no night repeats another's seeds and none overlaps a sealed grid
# (sealed grids use seeds below 100000). Only asm-002d training families run: held-out and evaluation families
# (asm-002d validation and test, asm-002e) are refused, so the battery never spends a fresh family.
#
# Outputs go to <data home>/battery/<night>/ (TR-10, outside Git): world_turns.jsonl, event_odds.jsonl and
# battery_manifest.json with hashes, counts, seeds, families and versions. Nothing is committed by the job; a
# session commits manifests later if wanted. The job never overwrites a night that already exists.

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import sys
from pathlib import Path
from typing import Any, Dict, Iterable, Optional, Sequence, Tuple

import asm_002d_grid as grid_002d
import asm_001_generator as generator
import asm_event_odds as odds
import asm_qsfe_bridge as bridge
import asm_scenario_families as families
import asm_world_adapter as adapter

BATTERY_VERSION = "asm-nightly-battery/0.1.0"
BATTERY_EPOCH = dt.date(2026, 12, 22)
FIRST_BATTERY_SEED = 100_000
SEEDS_PER_NIGHT = 10  # also the fixed block size: a run may use fewer seeds, never more
REPO_ROOT = Path(__file__).resolve().parents[2]
EVALUATION_FAMILIES = frozenset(
    families.ASM_002D_VALIDATION + families.ASM_002D_TEST + families.ASM_002E_EVALUATION
)


def night_index(night: dt.date) -> int:
    """Return the night number; nights before the epoch are refused."""
    index = (night - BATTERY_EPOCH).days
    if index < 0:
        raise ValueError(f"night {night} is before the battery epoch {BATTERY_EPOCH}")
    return index


def night_seeds(night: dt.date, per_night: int = SEEDS_PER_NIGHT) -> Tuple[int, ...]:
    """Return the night's world seeds: a block no other night and no sealed grid uses."""
    if not 1 <= per_night <= SEEDS_PER_NIGHT:
        raise ValueError(f"seeds per night must be 1 to {SEEDS_PER_NIGHT}, the size of one night's block")
    start = FIRST_BATTERY_SEED + night_index(night) * SEEDS_PER_NIGHT
    return tuple(range(start, start + per_night))


def battery_spec(night: dt.date, per_night: int = SEEDS_PER_NIGHT) -> generator.GridSpec:
    """Return the night's grid: asm-002d training families, one epistemic seed and mask, fresh world seeds."""
    compiled = families.compile_families(grid_002d.TRAIN)
    leaked = sorted({f.family_id for f in compiled} & EVALUATION_FAMILIES)
    if leaked:
        raise ValueError(f"battery would spend evaluation families: {leaked}")
    split = ((adapter.SCENARIO_FAMILY, "train"),) + tuple((f.family_id, "train") for f in compiled)
    return generator.GridSpec(
        f"asm-battery-{night.isoformat()}",
        "0.1.0",
        (None, *compiled),
        split,
        world_seeds=night_seeds(night, per_night),
        epistemic_seeds=grid_002d.EPISTEMIC_SEEDS,
        masks=grid_002d.MASKS,
    )


def world_records(config: adapter.WorldRunConfig) -> Iterable[Dict[str, Any]]:
    """Yield one engine-only record per turn of a stream (no QSFE, no beliefs)."""
    stream = adapter.start_world(config)
    for turn in adapter.iter_world_turns(stream):
        yield {
            "episode_id": f"asm.episode.{turn.episode_key}",
            "scenario_family": config.scenario_family,
            "world_seed": config.world_seed,
            "turn_index": turn.turn_index,
            "total_turns": config.total_turns,
            "world_state_before": turn.world_state_before,
            "intervention": turn.intervention,
            "state_delta": turn.state_delta,
            "event_labels": sorted({e["event_type"] for e in turn.events}),
            "constraint_violations": turn.constraint_violations,
        }


def _write_jsonl(path: Path, records: Iterable[Dict[str, Any]]) -> Tuple[str, int]:
    digest, count = hashlib.sha256(), 0
    with path.open("w", encoding="utf-8") as handle:
        for record in records:
            line = json.dumps(record, sort_keys=True, separators=(",", ":")) + "\n"
            handle.write(line)
            digest.update(line.encode("utf-8"))
            count += 1
    return digest.hexdigest(), count


def check_output_dir(out: Path, repo_root: Path = REPO_ROOT) -> None:
    """Refuse a night directory inside the repository (TR-10) or one that already exists."""
    resolved, root = out.resolve(), repo_root.resolve()
    if resolved == root or root in resolved.parents:
        raise ValueError(f"{out} is inside the repository; use the TR-10 data home")
    if out.exists():
        raise ValueError(f"{out} already exists; a night is never overwritten")


def run_night(night: dt.date, data_home: Path, per_night: int, replicates: int, families_limit: Optional[int]) -> Dict[str, Any]:
    """Generate one night into data_home/battery/<night>/ and return its manifest."""
    spec = battery_spec(night, per_night)
    if families_limit is not None:
        spec = generator.GridSpec(spec.name, spec.version, spec.families[:families_limit],
                                  spec.split_by_family[:families_limit], spec.world_seeds,
                                  spec.epistemic_seeds, spec.masks)
    out = data_home / "battery" / night.isoformat()
    check_output_dir(out)
    out.mkdir(parents=True)
    configs = generator.grid_configs(spec)
    started = dt.datetime.now(dt.timezone.utc)
    world_sha, world_count = _write_jsonl(out / "world_turns.jsonl",
                                          (r for c in configs for r in world_records(c)))
    odds_sha, odds_count = _write_jsonl(out / "event_odds.jsonl",
                                        (r for c in configs for r in odds.stream_odds(c, replicates)))
    manifest = {
        "record_type": "asm_nightly_battery_manifest",
        "battery_version": BATTERY_VERSION,
        "night": night.isoformat(),
        "authority": "simulation",
        "layer": "L2",
        "grid_hash": generator.grid_hash(spec),
        "families": spec.family_ids(),
        "world_seeds": list(spec.world_seeds),
        "replicates": replicates,
        "odds_version": odds.ODDS_VERSION,
        "artifacts": [
            {"path": "world_turns.jsonl", "sha256": world_sha, "record_count": world_count},
            {"path": "event_odds.jsonl", "sha256": odds_sha, "record_count": odds_count},
        ],
        "source_revision": bridge.git_revision(REPO_ROOT),
        "generator_paths_clean": bridge.generator_paths_clean(REPO_ROOT),
        "host": generator.host_platform(),
        "started_at": started.isoformat(timespec="seconds"),
        "finished_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
        "training_authorized": False,
    }
    (out / "battery_manifest.json").write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return manifest


def main(argv: Optional[Sequence[str]] = None) -> int:
    """Run one night of the battery."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-home", type=Path, required=True, help="TR-10 data home, e.g. ~/dev/aurora-asm-data")
    parser.add_argument("--night", type=dt.date.fromisoformat, default=None, help="YYYY-MM-DD (default: today, local)")
    parser.add_argument("--seeds-per-night", type=int, default=SEEDS_PER_NIGHT)
    parser.add_argument("--replicates", type=int, default=odds.DEFAULT_REPLICATES)
    parser.add_argument("--families-limit", type=int, default=None, help="dry runs only: first N families")
    args = parser.parse_args(argv)
    night = args.night or dt.date.today()
    manifest = run_night(night, args.data_home.expanduser(), args.seeds_per_night, args.replicates, args.families_limit)
    print(json.dumps({k: manifest[k] for k in ("night", "world_seeds", "artifacts", "generator_paths_clean")}, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
