"""Tests for the ASM-002F evaluation-only grid (fresh SCN-0708 family for run 5)."""

from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
SIM_DIR = REPO_ROOT / "GUMAS_SIM_2.5" / "SIM_ENGINE_OUTPUTS"
FORGE_DIR = REPO_ROOT / "GUMAS_SIM_2.5" / "FORGE__GUMAS_v3.0__2026-02-19"
for _path in (str(SIM_DIR), str(FORGE_DIR), str(REPO_ROOT / "tools")):
    if _path not in sys.path:
        sys.path.insert(0, _path)

import asm_001_generator as generator  # noqa: E402
import asm_002d_grid as grid_002d  # noqa: E402
import asm_002e_grid as grid_002e  # noqa: E402
import asm_002f_grid as grid  # noqa: E402
import asm_scenario_families as families  # noqa: E402
import asm_world_adapter as adapter  # noqa: E402


def _expect(condition: object, message: object) -> None:
    """Fail the test with message when condition is falsy."""
    if not condition:
        pytest.fail(str(message))


def test_asm_002f_is_one_unseen_test_family_on_the_asm_002d_seeds() -> None:
    """The grid is SCN-0708 only, all test, on the asm-002d seeds, and reuses no earlier family."""
    spec = grid.spec()
    _expect(spec.family_ids() == ["l2.scn-0708.one-vs-many-selves"], spec.family_ids())
    _expect(all(role == "test" for _, role in spec.split_by_family), spec.split_by_family)
    _expect(spec.world_seeds == grid_002d.WORLD_SEEDS and spec.masks == grid_002d.MASKS, "asm-002d seeds and mask")
    _expect(len(generator.grid_configs(spec)) == 50, "50 streams")
    seen = set(grid_002d.spec().family_ids()) | set(grid_002e.spec().family_ids())
    _expect(not seen & set(spec.family_ids()), "no earlier family is reused")


def test_earlier_grid_hashes_are_unchanged_by_the_additive_family() -> None:
    """Adding SCN-0708 leaves the asm-002d and asm-002e grid hashes as sealed."""
    for name, spec in (("asm_002d", grid_002d.spec()), ("asm_002e", grid_002e.spec())):
        receipt = json.loads((REPO_ROOT / f"reports/analysis/aurora_llm/{name}/generation_receipt.json").read_text())
        _expect(generator.grid_hash(spec) == receipt["grid_hash"], f"{name} grid hash moved")


def test_scn_0708_does_not_compile_to_the_canonical_world() -> None:
    """The family's worlds differ from gumas_canonical_v1 (not the identity transform)."""
    family = families.compile_families(families.ASM_002F_EVALUATION)[0]
    canonical = families.build_default_scenario(scenario_id="probe", seed=10000)
    _expect(adapter.world_slice(family.build_state(10000)) != adapter.world_slice(canonical), "identity transform")
