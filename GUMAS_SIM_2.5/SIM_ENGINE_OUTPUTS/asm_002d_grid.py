"""ASM-002D grid (run 4): eleven L2 families, 50 world seeds each, one epistemic seed and one mask."""

# L2 only (RULING-2026-12-13-AURORA-LLM-LAYERS). Events depend only on the world seed, so this grid
# spends its budget on world seeds instead of masks and epistemic seeds. QSFE still runs because the v2
# episode schema requires belief fields; the run-4 learner does not read them. Family positions are
# generator choices, not canon (asm_scenario_families.py).

from __future__ import annotations

import asm_001_generator as generator
import asm_qsfe_bridge as bridge
import asm_scenario_families as families
import asm_world_adapter as adapter

WORLD_SEEDS = tuple(range(10000, 10050))
EPISTEMIC_SEEDS = (2201,)
MASKS = (bridge.ASM_001_MASKS[0],)
TRAIN = (
    families.ASM_002A_FAMILIES
    + families.ASM_002B_HELD_OUT
    + families.ASM_002C_TEST
    + families.ASM_002D_NEW_TRAIN
)


def spec() -> generator.GridSpec:
    """Return the run-4 grid: all earlier families plus four new ones train; SCN-0004 validates; SCN-0010 tests."""
    compiled = families.compile_families(TRAIN + families.ASM_002D_VALIDATION + families.ASM_002D_TEST)
    roles = ("train",) * len(TRAIN) + ("validation", "test")
    split = ((adapter.SCENARIO_FAMILY, "train"),) + tuple((f.family_id, r) for f, r in zip(compiled, roles))
    return generator.GridSpec(
        "asm-002d",
        "0.1.0",
        (None, *compiled),
        split,
        world_seeds=WORLD_SEEDS,
        epistemic_seeds=EPISTEMIC_SEEDS,
        masks=MASKS,
    )
