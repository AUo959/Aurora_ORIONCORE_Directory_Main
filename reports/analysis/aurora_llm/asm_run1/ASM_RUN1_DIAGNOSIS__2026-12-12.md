# ASM run 1 diagnosis (2026-12-12)

Read-only breakdown of run 1's predictions with `tools/asm_run_diagnostics.py` (asm-run-diagnostics/0.1.0)
on the owner's Mac. Nothing was trained or fitted beyond the harness's own empirical-frequency baseline.
Inputs: `asm.dataset.asm-002a` 0.1.0 (shard `30481a5b…`), run-1 `predictions.jsonl` (`add05ed2…`).
Output: `diagnostics.json` (`0fb9ef27…`), owner data home only.

## State error split by leaves the teacher changed vs left unchanged (240 episodes per split)

| Split | Predictor | state MAE | from changed | from unchanged | ops/episode (pred / true) |
|---|---|---|---|---|---|
| test | run 1 | 0.024100 | 0.012217 | 0.011882 | 198.0 / 90.05 |
| test | persistence | 0.007806 | 0.005970 | 0.001836 | 84.7 / 90.05 |
| test | no change | 0.017989 | 0.017171 | 0.000818 | 0 / 90.05 |
| validation | run 1 | 0.012266 | 0.009528 | 0.002737 | 198.0 / 98.75 |
| validation | persistence | 0.007537 | 0.005821 | 0.001716 | 93.25 / 98.75 |

## Findings

1. **Over-emission.** Run 1 emits an increment on all 198 vocabulary paths every turn; 56% of its test
   ops land on leaves the teacher did not change. Its unchanged-leaf error on test (0.011882) is 14x
   persistence's.
2. **Suppression alone is not enough.** With unchanged-leaf error at the no-change floor, test MAE would
   still be about 0.0130 against persistence 0.0078: on changed leaves it is worse than persistence
   (0.012217 vs 0.005970).
3. **Concentrated transfer failure.** `/factions/*/technology_level` on unchanged leaves is 0.006181 on test
   (about 26% of test MAE) but 0.000785 on validation. INFERRED: poor transfer to the SCN-0307 family.
4. **Worse than no change on some changed fields** (test): `economic_strength` 0.001976 vs 0.000728,
   `military_strength` 0.001170 vs 0.000484. `turns_active` improves on no change (0.004403 vs 0.012165)
   but loses to persistence (0.000845).
5. **Not predicted at all:** probability targets (MAE 0.333333 = no change) and `set`/`add` ops
   (conflict phase, new treaties and conflicts).

## Consequences for run 2

- Start from persistence and learn only a correction; gate each field group on validation among
  persistence, corrected and no change; gate each event label among persistence, always, never and ridge.
- Carry persistence for beliefs, probability targets and `set`/`add` ops.
- The SCN-0307 test family has been seen. Run 2 is judged on fresh Core-set families (`asm-002b`:
  SCN-0005 validation, SCN-0009 test) never used for any choice.
