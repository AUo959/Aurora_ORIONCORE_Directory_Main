"""Tests for the ASM-002E evaluation-only grid (unseen Core-set families for G4 and run-4 generalization)."""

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
import asm_002e_grid as grid  # noqa: E402
import asm_scenario_families as families  # noqa: E402
import asm_world_adapter as adapter  # noqa: E402


def _expect(condition: object, message: object) -> None:
    """Fail the test with message when condition is falsy."""
    if not condition:
        pytest.fail(str(message))


def test_asm_002e_is_three_unseen_test_families_on_the_asm_002d_seeds() -> None:
    spec = grid.spec()
    _expect(spec.family_ids() == list(families.ASM_002E_EVALUATION), spec.family_ids())
    _expect(all(role == "test" for _, role in spec.split_by_family), spec.split_by_family)
    _expect(spec.world_seeds == grid_002d.WORLD_SEEDS and spec.masks == grid_002d.MASKS, "asm-002d seeds and mask")
    _expect(len(generator.grid_configs(spec)) == 3 * 50, "150 streams")
    seen = set(grid_002d.spec().family_ids())
    _expect(not seen & set(spec.family_ids()), "no asm-002d family is reused")


def test_asm_002d_grid_hash_is_unchanged_by_the_additive_families() -> None:
    receipt = json.loads((REPO_ROOT / "reports/analysis/aurora_llm/asm_002d/generation_receipt.json").read_text())
    _expect(generator.grid_hash(grid_002d.spec()) == receipt["grid_hash"], "asm-002d grid hash moved")


def test_excluded_scn_0001_would_compile_to_the_canonical_world() -> None:
    cards = families.load_cards()
    knobs = cards["SCN-0001"]["knobs"]
    spans = [knobs[name] for name in families.NUMERIC_KNOBS]
    _expect(all("->" in text for text in spans), spans)
    settings = tuple(families.KnobSetting(name, knobs[name], 0.5) for name in families.NUMERIC_KNOBS)
    identity = families.CompiledFamily("probe", "SCN-0001", "probe", settings)
    canonical = families.build_default_scenario(scenario_id="probe", seed=10000)
    _expect(adapter.world_slice(identity.build_state(10000)) == adapter.world_slice(canonical), "identity transform")
    _expect("SCN-0001" in families.ASM_002E_EXCLUDED, families.ASM_002E_EXCLUDED)


def test_counterfactual_teacher_pairs_with_factual_streams_and_departs_at_the_intervention() -> None:
    import asm_counterfactual_teacher as counterfactual

    config = generator.grid_configs(grid.spec())[0]
    records = list(counterfactual.counterfactual_states(config))
    factual = list(adapter.iter_world_turns(adapter.start_world(config)))
    _expect(len(records) == len(factual) == config.total_turns, len(records))
    _expect(records[0]["stream_id"] == "asm.episode." + factual[0].episode_key.rsplit(".", 1)[0], records[0])
    same = [r["world_state"] == t.world_state_after for r, t in zip(records, factual)]
    first = same.index(False) + 1 if False in same else None
    _expect(first is not None and all(same[: first - 1]), same)
