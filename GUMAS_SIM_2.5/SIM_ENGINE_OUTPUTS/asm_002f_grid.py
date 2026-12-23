"""ASM-002F grid (run 5): the fresh SCN-0708 family, evaluation only."""

# L2 only (RULING-2026-12-13-AURORA-LLM-LAYERS). Design: reports/analysis/aurora_llm/asm_run5/
# ASM_RUN5_DESIGN__2026-12-21.md sections 2 and 3. Same world seeds, epistemic seed and mask as asm-002d and asm-002e,
# so the only change is the family. The one family is a test family: the dataset has no train split, and baselines
# read the frozen asm-002d reference statistics (asm_rollout_harness.py). Family positions are generator choices,
# not canon. With one family the in-grid leakage check cannot run, so leakage is checked against the
# asm-002d training grid instead (asm_evaluation_split.py). License: RULING-2026-12-23-ASM-002F-LICENSE
# (internal evaluation only).

from __future__ import annotations

import asm_001_generator as generator
import asm_002d_grid as grid_002d
import asm_scenario_families as families


def spec() -> generator.GridSpec:
    """Return the evaluation-only grid: SCN-0708, all test, asm-002d seeds and mask."""
    compiled = families.compile_families(families.ASM_002F_EVALUATION)
    return generator.GridSpec(
        "asm-002f",
        "0.1.0",
        tuple(compiled),
        tuple((family.family_id, "test") for family in compiled),
        world_seeds=grid_002d.WORLD_SEEDS,
        epistemic_seeds=grid_002d.EPISTEMIC_SEEDS,
        masks=grid_002d.MASKS,
        evaluation_reference="asm-002d",
    )
