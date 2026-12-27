"""Tests for the ASM-002I evaluation-only grid (fresh SCN-0107 family and fresh world seeds to confirm run 7)."""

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
import asm_002i_grid as grid  # noqa: E402
import asm_scenario_families as families  # noqa: E402
import asm_world_adapter as adapter  # noqa: E402

EARLIER = ("asm-002a", "asm-002b", "asm-002c", "asm-002d", "asm-002e", "asm-002f", "asm-002g", "asm-002h")


def _expect(condition: object, message: object) -> None:
    """Fail the test with message when condition is falsy."""
    if not condition:
        pytest.fail(str(message))


def test_asm_002i_is_one_unseen_test_family_on_unused_world_seeds() -> None:
    """No earlier grid shares its family or any of its world seeds."""
    spec = grid.spec()
    _expect(dict(spec.split_by_family) == {"l2.scn-0107.foreknowledge-trap": "test"}, spec.split_by_family)
    _expect(len(generator.grid_configs(spec)) == 50, "50 streams")
    for name in EARLIER:
        earlier = generator.GRIDS[name]()
        _expect(not set(earlier.family_ids()) & set(spec.family_ids()), f"family reused from {name}")
        _expect(not set(earlier.world_seeds) & set(spec.world_seeds), f"world seed reused from {name}")


@pytest.mark.parametrize("name", ["asm-002d", "asm-002e", "asm-002f", "asm-002g", "asm-002h"])
def test_earlier_grid_hashes_are_unchanged_by_the_additive_family(name: str) -> None:
    """Adding SCN-0107 leaves the sealed grid hashes alone."""
    folder = name.replace("-", "_")
    receipt = json.loads((REPO_ROOT / f"reports/analysis/aurora_llm/{folder}/generation_receipt.json").read_text())
    _expect(generator.grid_hash(generator.GRIDS[name]()) == receipt["grid_hash"], f"{name} grid hash moved")


def test_scn_0107_world_is_neither_canonical_nor_an_earlier_family() -> None:
    """The family's start world differs from the canonical one and from every compiled family's."""
    chosen = families.ASM_002I_EVALUATION[0]
    ours = adapter.world_slice(families.compile_families((chosen,))[0].build_state(20100))
    canonical = families.build_default_scenario(scenario_id="probe", seed=20100)
    _expect(ours != adapter.world_slice(canonical), "identity transform")
    others = families.compile_families(tuple(f for f in families.FAMILY_TABLE if f != chosen))
    same = [f.family_id for f in others if adapter.world_slice(f.build_state(20100)) == ours]
    _expect(not same, same)


def test_split_passes_the_evaluation_only_leakage_check() -> None:
    """SCN-0107 shares no start world with any asm-002d family."""
    split = generator.evaluation_split_assignment(grid.spec())
    _expect(split["leakage_check"] == "passed" and split["reference_grid"] == "asm-002d", split)
