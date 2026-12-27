"""Tests for the ASM-003 drawn-world grid."""

from __future__ import annotations

import sys
from dataclasses import replace
from pathlib import Path
from types import SimpleNamespace

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
SIM_DIR = REPO_ROOT / "GUMAS_SIM_2.5" / "SIM_ENGINE_OUTPUTS"
FORGE_DIR = REPO_ROOT / "GUMAS_SIM_2.5" / "FORGE__GUMAS_v3.0__2026-02-19"
for _path in (str(SIM_DIR), str(FORGE_DIR), str(REPO_ROOT / "tools")):
    if _path not in sys.path:
        sys.path.insert(0, _path)

import asm_001_generator as generator  # noqa: E402
import asm_003_grid as grid  # noqa: E402
import asm_family_split as family_split  # noqa: E402
import asm_world_adapter as adapter  # noqa: E402

# Hashes at the merge of the asm-003 design, before the generator learned about drawn grids.
SEALED = {
    "asm-002d": "sha256:d7e6c50ca7b889557466a565556d561f14636e5ec372f7ee468e5c391e468158",
    "asm-002i": "sha256:505fb064c5f9a2fe8d83f9b56a7ddf89b05e0d2781f261644554a541bca46c6e",
}


def _expect(condition: object, message: object) -> None:
    """Fail the test with message when condition is falsy."""
    if not condition:
        pytest.fail(str(message))


def test_earlier_grid_hashes_do_not_move() -> None:
    """Drawn-grid support leaves sealed grids exactly as they were."""
    for name, expected in SEALED.items():
        _expect(generator.grid_hash(generator.GRIDS[name]()) == expected, name)


def test_grid_is_900_worlds_with_unused_seeds_and_one_stream_each() -> None:
    """Every family has its own seed, and no seed was used by another grid."""
    spec = grid.spec()
    configs = generator.grid_configs(spec)
    families, seeds = {c.scenario_family for c in configs}, {c.world_seed for c in configs}
    _expect(len(configs) == len(families) == len(seeds) == 900, len(configs))
    for name in generator.GRIDS:
        if name != "asm-003":
            _expect(not set(generator.GRIDS[name]().world_seeds) & set(spec.world_seeds), name)


def test_start_worlds_differ_and_splits_have_the_planned_sizes() -> None:
    """No two streams start from the same world."""
    listed = grid.worlds()
    starts = {adapter.sha256_ref(adapter.world_slice(w.build_state(w.draw_seed))) for _, w in listed}
    _expect(len(starts) == 900, len(starts))
    sizes = {split: sum(1 for s, _ in listed if s == split) for split in ("train", "validation", "test")}
    _expect(sizes == {"train": 600, "validation": 100, "test": 200}, sizes)


def test_interventions_are_valid_and_cover_half_the_streams() -> None:
    """Events use known, distinct parties and stay in the drawn ranges."""
    drawn = [(world, item) for _, world in grid.worlds() for item in grid.interventions(world)]
    _expect(len(drawn) == 450 and {i.event_type for _, i in drawn} == set(grid.EVENT_TYPES), len(drawn))
    for world, item in drawn:
        state = world.build_state(world.draw_seed)
        _expect(item.target_faction in state.factions and item.source_faction != item.target_faction, item)
        _expect(grid.FIRST_TURN <= item.turn <= grid.LAST_TURN and 0.3 <= item.severity <= 0.9, item)


def test_mediators_are_outside_the_conflict_they_mediate() -> None:
    """A mediation offer names a real conflict and comes from a faction that is not a party to it."""
    offers = [(world, item) for _, world in grid.worlds() for item in grid.interventions(world) if item.parameters]
    _expect(len(offers) > 20, len(offers))
    for world, item in offers:
        conflict = world.build_state(world.draw_seed).conflicts[item.parameters["conflict_id"]]
        _expect(item.source_faction not in conflict.parties and item.target_faction in conflict.parties, item)


def test_mismatched_drawn_grid_is_refused() -> None:
    """A drawn grid needs one seed and one schedule per family."""
    spec = grid.spec()
    with pytest.raises(ValueError, match="one world seed"):
        generator.grid_configs(replace(spec, world_seeds=spec.world_seeds[:-1]))


def test_shared_start_world_fails_the_leakage_check() -> None:
    """Two families that start from the same world fail, even when their trajectories differ."""
    def result(family: str, start: int) -> SimpleNamespace:
        pairs = [({"input": {"world_state_before": {"value": start}}}, {})]
        return SimpleNamespace(config=SimpleNamespace(scenario_family=family), pairs=pairs)

    split = {"leakage_check": "passed"}
    good = family_split.with_start_world_check(split, [result("a", 1), result("b", 2)])
    bad = family_split.with_start_world_check(split, [result("a", 1), result("b", 1)])
    _expect(good["leakage_check"] == "passed" and good["start_worlds"] == 2, good)
    _expect(bad["leakage_check"] == "failed" and bad["shared_start_worlds"] == 1, bad)
