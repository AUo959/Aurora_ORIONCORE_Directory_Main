"""Tests for the intervention and start-world study behind the asm-003 design."""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
SIM_DIR = REPO_ROOT / "GUMAS_SIM_2.5" / "SIM_ENGINE_OUTPUTS"
FORGE_DIR = REPO_ROOT / "GUMAS_SIM_2.5" / "FORGE__GUMAS_v3.0__2026-02-19"
for _path in (str(SIM_DIR), str(FORGE_DIR), str(REPO_ROOT / "tools")):
    if _path not in sys.path:
        sys.path.insert(0, _path)

import asm_intervention_study as study  # noqa: E402

PLAN = study.Plan(copies=4, horizon=2, origins=(2,))


def _expect(condition: object, message: object) -> None:
    """Fail the test with message when condition is falsy."""
    if not condition:
        pytest.fail(str(message))


def test_start_worlds_are_reproducible_and_stay_in_bounds() -> None:
    """A drawn start world depends only on its seed, and every level stays between 0 and 1."""
    first, again, other = (study.start_state("knobs_and_jitter", seed) for seed in (7, 7, 8))
    _expect(study._leaves(first) == study._leaves(again), "same seed, different world")
    _expect(study._leaves(first) != study._leaves(other), "different seed, same world")
    levels = [getattr(f, level) for f in first.factions.values() for level in study.LEVELS]
    _expect(all(0.0 <= value <= 1.0 for value in levels), levels)


def test_only_the_sham_arm_has_its_own_dice_and_halves_never_share() -> None:
    """Arms reuse the control's dice, the sham arm does not, and the two halves are disjoint."""
    control, treated, sham = (study.copy_seeds(10_000, 5, arm, 8) for arm in (study.CONTROL, "economic_boom", "sham"))
    _expect(control == treated, (control, treated))
    _expect(not set(sum(control, [])) & set(sum(sham, [])), (control, sham))
    _expect(not set(control[0]) & set(control[1]), control)


def test_noise_free_size_and_table_share() -> None:
    """Independent noise adds nothing to a size, and a constant effect is fully explained by the training mean."""
    rng = np.random.default_rng(0)
    noise = [rng.normal(size=(4000, 3)) for _ in range(2)]
    _expect(abs(study._size(*noise)) < 0.15, study._size(*noise))
    constant = [np.full((5, 3), 2.0)] * 2
    _expect(study._shares(constant, constant) == {"size": 12.0, "after_table": 0.0}, "constant effect")


def test_start_skill_is_zero_for_identical_worlds() -> None:
    """Worlds with equal odds leave a forecaster nothing to gain over the clock."""
    same = np.full((6, 2, 3), 0.3)
    _expect(abs(study._start_skill((same, same))) < 1e-12, "identical worlds")


def test_effects_report_shocks_and_skips_the_echoed_label() -> None:
    """A shock lowers the target's economy, and the injected event's own label never counts as an effect."""
    records = study.effects_world((None, study.FIRST_SEED, PLAN))
    arms = records[0]["arms"]
    path = "/factions/galactic_union/economic_strength"
    drop = arms[study.CONTROL][0][0][1][path] - arms["economic_shock/strong"][0][0][1][path]
    _expect(drop > 0.1, drop)
    _expect(arms["economic_boom"][0][0][0].get("gumas.economic_boom") == 1.0, "the engine echoes the injected event")
    held = [{**r, "family": study.HELD_OUT[0]} for r in records]
    report = study.summarise_effects(records + held)["2"]["arms"]["technology_breakthrough"]
    _expect(max(report["events"]["size"]) < 0.5, report["events"])
