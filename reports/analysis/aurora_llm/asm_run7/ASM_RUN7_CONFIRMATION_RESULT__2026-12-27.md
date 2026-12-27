# ASM run 7 confirmation: G4 and G3 pass again on SCN-0107, with thin event margins (2026-12-27)

Status: RECEIPT (queue item `aurora-llm-asm-run7-confirmation-go`).
Authority: RULING-2026-12-26-ASM-RUN7-CONFIRM-GO and RULING-2026-12-26-ASM-002I-LICENSE (Travis, decision card, 2026-12-26 20:15:49 UTC; `../ASM_002I_DISCLOSURE_REVIEW__2026-12-26.md` section 4).
Canon status: non-canonical; simulation authority only (ASM-INV-011). Layer: L2 only. No training: no weight, threshold or bar changed, and the contract flag stayed false.

## 1. Outcome

- **G4 (metric 0.5.0): passed, all 22 checks.** With SCN-0108, the frozen run 7 has now passed on two fresh families, which is what its design required.
- **G3 (metric 0.2.0): passed.**
- **The event forecast is much weaker here.** It captured 0.123 of the possible gain over the clock against a bar of 0.10. On SCN-0108 it captured 0.404.
- By the predeclared rule, design work on serving forecasts may start. Deployment still needs its own approval.

## 2. What ran

| Item | Value |
| --- | --- |
| Model | Frozen run 7: `event_encoder.json` `2c7de992...`, `event_heads.npz` `6465ad70...`, threshold 0.40, untrained phase table for state |
| Test data | asm-002i 0.1.0 (SCN-0107, world seeds 20100-20149), generated at `9171db4`, sealed at `ca7ba91` before scoring; manifest `aed17283...`, episodes `f575a6bd...`; G0, G1, G1.5 and G2 passed |
| Branch odds | 64 copies, 2,000 records, `4cc8ecf9...`; every origin state matches a sealed episode |
| Host | Linux workspace on the owner's Mac, CPU, $0, code exported from `d973420`. Data was generated in the cloud and hash-checked on the Mac |
| Rollouts (Mac, outside Git) | Candidate `607823f6...`, median table `cf62e3e5...`, run 6 `965ecebf...`, one-step `61e40efc...` |

Codex reviewed `ca7ba91` with no major issues. Scored once.

## 3. Events, the trained part

Captured share of the possible gain over the clock, steps 1 to 5:

| Start | SCN-0107 run 7 | SCN-0107 run 6 | SCN-0108 run 7 |
| --- | --- | --- | --- |
| Turn 6 | 0.180 | -0.064 | 0.593 |
| Turn 11 | 0.067 | -0.033 | 0.214 |
| **Warm mean (gated)** | **0.123** | **-0.049** | **0.404** |
| Turn 1 (not gated) | 0.558 | -0.618 | 0.814 |

- The bars are 0.10 for the warm mean and 0.05 above run 6. The second margin is 0.172, but run 6 is worse than the clock here, so it is an easy one to beat.
- Lowest expected Brier skill over the clock at any step: -0.0078 (turn 11, step 8). The bar is -0.01.
- The start-world distance predicted the reverse: SCN-0107 is closer to training than SCN-0108. That distance does not tell how hard a family is for the event forecast.

## 4. State, untrained

| Start, step | Phase table (run 7) | Clock | Run 7 / clock (bar) | Run 7 / median table (bar) |
| --- | --- | --- | --- | --- |
| Turn 1, h1 | 0.00740 | 0.00813 | 0.910 (1.05) | 1.000 (1.05) |
| Turn 1, h20 | 0.0714 | 0.0770 | 0.926 (1.05) | 1.000 (1.05) |
| Turn 6, h1 | 0.00332 | 0.00509 | 0.652 (0.95) | 0.862 (0.95) |
| Turn 6, h5 | 0.0145 | 0.0211 | 0.688 (0.95) | 0.917 (0.95) |
| Turn 6, h10 | 0.0334 | 0.0430 | 0.776 (1.0) | 0.899 (1.0) |
| Turn 11, h1 | 0.00244 | 0.00715 | 0.341 (0.95) | 0.401 (0.95) |
| Turn 11, h5 | 0.0144 | 0.0292 | 0.502 (0.95) | 0.565 (0.95) |
| Turn 11, h10 | 0.0328 | 0.0508 | 0.647 (1.0) | 0.696 (1.0) |

The ratio to the clock uses the best of the 0.4.0 baselines, which is drift at turn 11, h5.

## 5. G3 (one step, 1,000 turns)

| Predictor | State MAE | Event Brier skill | Micro-F1 |
| --- | --- | --- | --- |
| Best G3 baseline | 0.007642 | 0 | 0.7994 |
| Turn clock (no learning; also passes) | 0.006960 | 0.0986 | 0.8141 |
| **Run 7** | **0.003349** | **0.1122** | **0.8185** |

## 6. Reading

- The state result is stable across both families. It comes from a lookup table.
- The event result is positive on both families, but its size varies about threefold. Two families of 50 streams are not enough to say how it does on a typical one.
- From turn 11 the model misses over 90% of the possible event gain on this family.
- Every training stream shares one start world per family and one intervention. Neither result says anything about forecasting what an intervention does.

## 7. Next

Design a dataset with varied interventions and start worlds (queue item `aurora-llm-asm-varied-intervention-dataset`). It is the direct answer to sections 3 and 6, and it is more useful than serving a forecast that adds little over the clock. Design needs no approval; generating a licensed dataset or training on it does.

SCN-0107 is now a seen family, and world seeds up to 20149 are used.
