# ASM G1.5: probability-target entropy per mask (2026-12-21)

Queue item: `aurora-llm-asm-g15-tier-saturation` (finding F1 of `ASM_002_QSFE_BRIDGE_RECEIPT__2026-12-09.md`). Layer: L2. Authority: simulation.

## Result

The QSFE tier-probability target is a constant under `mask-full` and `mask-factions` (0 bits), and moves under `mask-conflicts-treaties` (0.51 bits given the previous turn, above the predeclared 0.05-bit G1.5 floor). **Decision: accept, scoped.** Use it as a signal only under `mask-conflicts-treaties`. Under the other two masks it is not a training target and a probability error there is not evidence of skill. No CloudBank change.

## Measurements (Linux, CloudBank 33b78102, QSFE 1.1.0)

Entropy is over the rounded (6 dp) three-tier vector. The conditional figure is given the same stream's previous turn, the same baseline G1.5 uses for events.

| Dataset | Mask | Turn records | Distinct vectors | Entropy (bits) | Given previous turn (bits) | Turns that changed |
| --- | --- | --- | --- | --- | --- | --- |
| asm-002b (sealed generator 5f690a57; episodes match the seal) | mask-full | 480 | 1 | 0 | 0 | 0 of 456 |
| asm-002b | mask-factions | 480 | 1 | 0 | 0 | 0 of 456 |
| asm-002b | mask-conflicts-treaties | 480 | 237 | 6.92 | 0.508 | 247 of 456 |
| asm-002e (regenerated; probability targets come from QSFE, which is pinned) | mask-full | 3,000 | 1 | 0 | 0 | 0 of 2,850 |

Every constant record is the tier-bound corner (0.66, 0.25, 0.09). asm-002d and asm-002e use `mask-full` only, so in the run-4 datasets the target carries no information at all.

## Why no CloudBank change

- The L2 learner drops `probability_targets` and `belief_delta_summary` from its features and targets from run 4 on (RULING-2026-12-13-AURORA-LLM-LAYERS; `tools/asm_run4_train.py` strips them).
- Moving the saturated corner would change QSFE forecasts, which the ASM rules treat as a QSFE major bump that re-seals every dataset. Nothing currently consumes the target, so the cost buys nothing.
- If a later learner wants these targets, it should train under `mask-conflicts-treaties` or ask CloudBank for the QSFE change then.

## What changed

- `asm_001_generator.py`: `probability_target_information` measures this per mask, and every new G1.5 report carries the measurement and the routed decision as a known limitation (the v2 report schema has no other place for it). Committed reports are unchanged.
- `tests/test_asm_probability_target_information.py` (3 tests).
