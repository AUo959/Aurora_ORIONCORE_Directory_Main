"""Tests for the nightly engine-only ASM battery (queue item aurora-llm-asm-nightly-battery)."""

from __future__ import annotations

import datetime as dt
import sys
from pathlib import Path
from unittest import TestCase

REPO_ROOT = Path(__file__).resolve().parents[1]
SIM_DIR = REPO_ROOT / "GUMAS_SIM_2.5" / "SIM_ENGINE_OUTPUTS"
FORGE_DIR = REPO_ROOT / "GUMAS_SIM_2.5" / "FORGE__GUMAS_v3.0__2026-02-19"
for _path in (str(SIM_DIR), str(FORGE_DIR), str(REPO_ROOT / "tools")):
    if _path not in sys.path:
        sys.path.insert(0, _path)

import asm_001_generator as generator  # noqa: E402
import asm_002d_grid as grid_002d  # noqa: E402
import asm_nightly_battery as battery  # noqa: E402

CHECK = TestCase()
EPOCH = battery.BATTERY_EPOCH


def test_nights_get_disjoint_seed_blocks_above_every_sealed_grid():
    first, second = battery.night_seeds(EPOCH), battery.night_seeds(EPOCH + dt.timedelta(days=1))
    CHECK.assertEqual(len(first), battery.SEEDS_PER_NIGHT)
    CHECK.assertFalse(set(first) & set(second))
    sealed = set(grid_002d.WORLD_SEEDS) | set(generator.WORLD_SEEDS)
    CHECK.assertTrue(min(first) > max(sealed))


def test_changing_the_seed_count_never_reuses_another_nights_seeds():
    full = battery.night_seeds(EPOCH)
    small = battery.night_seeds(EPOCH + dt.timedelta(days=1), per_night=4)
    CHECK.assertFalse(set(full) & set(small))
    for count in (0, battery.SEEDS_PER_NIGHT + 1):
        with CHECK.assertRaises(ValueError):
            battery.night_seeds(EPOCH, per_night=count)


def test_a_night_before_the_epoch_is_refused():
    with CHECK.assertRaises(ValueError):
        battery.night_seeds(EPOCH - dt.timedelta(days=1))


def test_the_battery_never_spends_an_evaluation_family():
    spec = battery.battery_spec(EPOCH)
    CHECK.assertFalse(set(spec.family_ids()) & battery.EVALUATION_FAMILIES)
    CHECK.assertTrue(all(role == "train" for _, role in spec.split_by_family))
    CHECK.assertEqual(len(spec.families), len(grid_002d.TRAIN) + 1)


def test_output_dir_must_be_outside_the_repo_and_new(tmp_path):
    with CHECK.assertRaises(ValueError):
        battery.check_output_dir(REPO_ROOT / "battery" / "x")
    existing = tmp_path / "night"
    existing.mkdir()
    with CHECK.assertRaises(ValueError):
        battery.check_output_dir(existing)
    battery.check_output_dir(tmp_path / "fresh")


def test_world_records_are_engine_only_and_deterministic():
    config = generator.grid_configs(battery.battery_spec(EPOCH, per_night=1))[0]
    first = list(battery.world_records(config))
    CHECK.assertEqual(len(first), config.total_turns)
    CHECK.assertEqual(first[0]["world_seed"], battery.FIRST_BATTERY_SEED)
    CHECK.assertNotIn("belief_delta_summary", first[0])
    CHECK.assertEqual(first, list(battery.world_records(config)))
