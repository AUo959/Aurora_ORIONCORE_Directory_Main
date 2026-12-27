#!/usr/bin/env python3
"""Test the engine forecaster on GUMAS with the June 2026 mechanics, against tables made from the same version."""

# Queue item aurora-llm-gumas-forecast-with-mechanics. Design and pass marks:
# reports/analysis/aurora_llm/governed_forecast/. Every world is drawn afresh with the asm-003 recipe and played with
# the "governed" version (gumas_versions.py). The runs are test runs, not a dataset: they are made when needed, written
# only outside Git, and train nothing. The sealed asm-003 data and its scores describe the plain engine and are not
# touched. Two commands, so that forecasts are written before anything is scored:
#     forecast: play a block, and write the forecasts of the governed and of the plain forecaster and the branches
#     score:    compare the governed forecaster with the lookup tables, the turn clock and the plain forecaster

from __future__ import annotations

import argparse
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

sys.path.insert(0, str(Path(__file__).resolve().parent))

import asm_engine_forecast_check as check  # noqa: E402  (also puts the engine folders on the path)

import asm_001_generator as generator  # noqa: E402
import asm_003_grid as grid  # noqa: E402
import asm_drawn_worlds as drawn  # noqa: E402
import asm_rollout_branches as branches  # noqa: E402
import asm_world_adapter as adapter  # noqa: E402
import gumas_versions as versions  # noqa: E402

CHECK_VERSION = "asm-governed-forecast-check/0.1.0"
# Block -> (first world seed, worlds). Seeds up to 30899 belong to asm-003 and earlier data.
BLOCKS = {"tables": (31_000, 600), "trial": (31_600, 60), "test": (31_700, 100)}
# Smallest saving asked for, set after the trial and before the test block was played. "state" and "events" are measured
# against the tables and the turn clock, "version" is the state error saved against the plain forecaster. With every
# faction hidden no gain is expected, so that scene only guards against harm.
PASS_MARKS: Dict[str, Dict[str, float]] = {
    "nothing_hidden": {"state": 0.15, "events": 0.20, "version": 0.10},
    "every_second_faction_hidden": {"state": 0.02, "events": 0.10, "version": 0.03},
    "all_conflicts_hidden": {"state": 0.08, "events": 0.08, "version": 0.10},
    "all_factions_hidden": {"state": -0.05, "events": -0.10, "version": -0.02},
}
FORECASTERS = (versions.GOVERNED, versions.PLAIN)


def configs(block: str) -> List[adapter.WorldRunConfig]:
    """Return the runs of a block: one governed stream per freshly drawn world, half with one scheduled event."""
    first, count = BLOCKS[block]
    worlds = [drawn.DrawnWorld(seed) for seed in range(first, first + count)]
    spec = grid.spec()
    return [adapter.WorldRunConfig(world.draw_seed, spec.epistemic_seeds[0], generator.INTERVENTION_SEED,
                                   generator.SERIALIZATION_SEED, spec.masks[0], scenario_id=world.family_id,
                                   family=world, interventions=grid.interventions(world),
                                   gumas_version=versions.GOVERNED)
            for world in worlds]


def _as_stored(state: Dict[str, Any]) -> Dict[str, Any]:
    """Return a state as a sealed shard would give it back; the order of its entries steers the guesses' dice."""
    return json.loads(adapter.canonical_json(state))


def play(config: adapter.WorldRunConfig) -> check.rollout.Stream:
    """Play one run and return it as a stream, exactly as if it had been read from a dataset."""
    turns = list(adapter.iter_world_turns(adapter.start_world(config)))
    return check.rollout.Stream(
        branches.factual_stream_id(config), config.scenario_family, _as_stored(turns[0].world_state_before),
        tuple(turn.turn_index for turn in turns), tuple(_as_stored(turn.world_state_after) for turn in turns),
        tuple(tuple(sorted({event["event_type"] for event in turn.events})) for turn in turns),
        tuple(turn.intervention for turn in turns))


def play_block(block: str, workers: int) -> List[check.rollout.Stream]:
    """Play every run of a block, in seed order."""
    with ProcessPoolExecutor(max_workers=workers) as pool:
        return list(pool.map(play, configs(block), chunksize=8))


def _paths(folder: Path, block: str) -> Dict[str, Path]:
    names = {version: f"{block}_forecasts_{version}.jsonl" for version in FORECASTERS}
    return {name: folder / file for name, file in {**names, "branches": f"{block}_branches.jsonl"}.items()}


def cmd_forecast(args: argparse.Namespace) -> int:
    """Write a block's forecasts and full-information branches."""
    args.folder.mkdir(parents=True, exist_ok=True)
    paths = _paths(args.folder, args.block)
    streams = play_block(args.block, args.workers)
    for version in FORECASTERS:
        check.write_forecasts(paths[version], streams, args.guesses, args.workers, version)
    branches.write_branches(paths["branches"], configs(args.block), branches.BranchPlan(), args.workers)
    return 0


# --------------------------------------------------------------------------- scoring


def _against_plain(items: Sequence[check.Scored], plain: Sequence[check.Scored], lookup: check.Lookup, scene: str,
                   window: Tuple[int, int]) -> Dict[str, Any]:
    """Return the share of the plain forecaster's state error that the governed one removes."""
    pairs = [tuple(check._state_errors(item, lookup, scene, window)["all"]["forecaster"]  # noqa: SLF001
                   for item in pair) for pair in zip(items, plain)]
    return check.saved_share(pairs)


def plain_comparison(items: Sequence[check.Scored], plain: Sequence[check.Scored],
                     lookup: check.Lookup) -> Dict[str, Any]:
    """Return, per scene, origin and step, what using the right GUMAS version saves."""
    return {scene: {f"origin_{origin}": {
        f"step_{step}": _against_plain(items, plain, lookup, scene, (origin - 1, step))
        for step in check.REPORT_STEPS if step <= horizon} for origin, horizon in check.ORIGINS}
        for scene in PASS_MARKS}


def version_marks(saved: Dict[str, Any]) -> Dict[str, bool]:
    """Return the predeclared conditions on the lead over the plain forecaster."""
    return {f"{scene}/{origin}/{step}/version": check._at_least(entry, PASS_MARKS[scene]["version"])  # noqa: SLF001
            for scene, by_origin in saved.items() for origin, steps in by_origin.items()
            for step, entry in steps.items()}


def cmd_score(args: argparse.Namespace) -> int:
    """Write a block's report."""
    paths = _paths(args.folder, args.block)
    lookup = check.fit_lookup(play_block("tables", args.workers))
    streams = play_block(args.block, args.workers)
    full = list(check.origins.iter_jsonl(paths["branches"]))
    scored = {version: check.join(streams, check.origins.iter_jsonl(paths[version]), full) for version in FORECASTERS}
    scenes, saved = check.score(scored[versions.GOVERNED], lookup), plain_comparison(*scored.values(), lookup)
    report = {"record_type": "asm_governed_forecast_check", "check_version": CHECK_VERSION, "layer": "L2",
              "training_performed": False, "gumas_version": versions.GOVERNED, "block": args.block,
              "world_seeds": {name: [first, first + count - 1] for name, (first, count) in BLOCKS.items()
                              if name in ("tables", args.block)},
              "files_sha256": {name: check.harness.sha256_file(path) for name, path in paths.items()},
              "event_blend": check.BLEND, "pass_marks": PASS_MARKS, "scenes": scenes,
              "plain_forecaster": check.score(scored[versions.PLAIN], lookup),
              "state_error_saved_against_plain_forecaster": saved,
              "gate": check.gate({**check.pass_marks(scenes, PASS_MARKS), **version_marks(saved)})}
    args.out.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return 0


def main(argv: Optional[Sequence[str]] = None) -> int:
    """Run one command."""
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    for name, run in (("forecast", cmd_forecast), ("score", cmd_score)):
        command = commands.add_parser(name)
        command.set_defaults(run=run)
        command.add_argument("--block", choices=("trial", "test"), required=True)
        command.add_argument("--folder", type=Path, required=True, help="forecasts and branches, outside Git")
        command.add_argument("--workers", type=int, default=4)
    commands.choices["forecast"].add_argument("--guesses", type=int, default=check.GUESSES)
    commands.choices["score"].add_argument("--out", type=Path, required=True)
    args = parser.parse_args(argv)
    return args.run(args)


if __name__ == "__main__":
    sys.exit(main())
