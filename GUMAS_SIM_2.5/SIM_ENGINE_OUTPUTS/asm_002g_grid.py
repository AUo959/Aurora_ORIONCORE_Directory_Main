"""ASM-002G grid (run 6): the fresh SCN-0301 family on fresh world seeds, evaluation only."""

# L2 only (RULING-2026-12-13-AURORA-LLM-LAYERS). Design: reports/analysis/aurora_llm/asm_run6/
# ASM_RUN6_DESIGN__2026-12-26.md section 4. The epistemic seed and mask are those of asm-002d. The world seeds are not:
# asm-002d to asm-002f all use 10000-10049, so their held-out streams share dice with training streams. No sealed grid
# uses 20000-20049, and the nightly battery starts at 100000. The one family is a test family; leakage is checked
# against the asm-002d training grid (asm_evaluation_split.py). Family positions are generator choices, not canon.
# License: RULING-2026-12-26-ASM-002G-LICENSE (internal evaluation only).

from __future__ import annotations

import asm_001_generator as generator
import asm_002d_grid as grid_002d
import asm_scenario_families as families

WORLD_SEEDS = tuple(range(20000, 20050))


def spec() -> generator.GridSpec:
    """Return the evaluation-only grid: SCN-0301, all test, fresh world seeds."""
    compiled = families.compile_families(families.ASM_002G_EVALUATION)
    return generator.GridSpec(
        "asm-002g",
        "0.1.0",
        tuple(compiled),
        tuple((family.family_id, "test") for family in compiled),
        world_seeds=WORLD_SEEDS,
        epistemic_seeds=grid_002d.EPISTEMIC_SEEDS,
        masks=grid_002d.MASKS,
        evaluation_reference="asm-002d",
    )
