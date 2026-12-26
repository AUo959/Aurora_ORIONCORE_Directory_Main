"""ASM-002I grid (run 7 confirmation): the fresh SCN-0107 family on fresh world seeds, evaluation only."""

# L2 only (RULING-2026-12-13-AURORA-LLM-LAYERS). Design: reports/analysis/aurora_llm/asm_run7/
# ASM_RUN7_CONFIRMATION_DESIGN__2026-12-26.md section 3. Same epistemic seed and mask as asm-002d. World seeds
# 20100-20149 are in no sealed grid (asm-002h used 20050-20099; the nightly battery starts at 100000). The one family
# is a test family; leakage is checked against the asm-002d training grid (asm_evaluation_split.py). Family positions
# are generator choices, not canon. License: RULING-2026-12-26-ASM-002I-LICENSE (internal evaluation only).

from __future__ import annotations

import asm_001_generator as generator
import asm_002d_grid as grid_002d
import asm_scenario_families as families

WORLD_SEEDS = tuple(range(20100, 20150))


def spec() -> generator.GridSpec:
    """Return the evaluation-only grid: SCN-0107, all test, fresh world seeds."""
    compiled = families.compile_families(families.ASM_002I_EVALUATION)
    return generator.GridSpec(
        "asm-002i",
        "0.1.0",
        tuple(compiled),
        tuple((family.family_id, "test") for family in compiled),
        world_seeds=WORLD_SEEDS,
        epistemic_seeds=grid_002d.EPISTEMIC_SEEDS,
        masks=grid_002d.MASKS,
        evaluation_reference="asm-002d",
    )
