"""ASM-002E grid (G4 and run-4 generalization): three unseen Core-set families, evaluation only."""

# L2 only (RULING-2026-12-13-AURORA-LLM-LAYERS). Plan: reports/analysis/aurora_llm/asm_run4/
# ASM_RUN4_FOLLOWUP_PLAN__2026-12-14.md step B. Same world seeds, epistemic seed and mask as asm-002d, so the only
# change is the family. Every family is a test family: the dataset has no train split, and baselines read the
# frozen asm-002d reference statistics instead (asm_rollout_harness.py). SCN-0001 is excluded because it
# compiles to the canonical training world (asm_scenario_families.ASM_002E_EXCLUDED). Family positions are
# generator choices, not canon.

from __future__ import annotations

import asm_001_generator as generator
import asm_002d_grid as grid_002d
import asm_scenario_families as families


def spec() -> generator.GridSpec:
    """Return the evaluation-only grid: SCN-0002, SCN-0007 and SCN-0008, all test, asm-002d seeds and mask."""
    compiled = families.compile_families(families.ASM_002E_EVALUATION)
    return generator.GridSpec(
        "asm-002e",
        "0.1.0",
        tuple(compiled),
        tuple((family.family_id, "test") for family in compiled),
        world_seeds=grid_002d.WORLD_SEEDS,
        epistemic_seeds=grid_002d.EPISTEMIC_SEEDS,
        masks=grid_002d.MASKS,
    )
