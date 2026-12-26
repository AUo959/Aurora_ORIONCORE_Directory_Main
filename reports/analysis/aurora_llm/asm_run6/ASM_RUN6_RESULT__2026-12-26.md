# ASM run 6: G3 passes on the fresh SCN-0301 family, G4 fails by one check (2026-12-26)

Status: RECEIPT (queue item `aurora-llm-asm-run6-owner-go`).
Authority: RULING-2026-12-26-ASM-RUN6-GO, RULING-2026-12-26-ASM-G4-METRIC-0-4-0 and RULING-2026-12-26-ASM-002G-LICENSE (Travis, one decision card, 2026-12-26 13:32:59 UTC; `ASM_002G_DISCLOSURE_REVIEW__2026-12-26.md` section 4).
Canon status: non-canonical; simulation authority only (ASM-INV-011). Layer: L2 only. No training: no weight changed, and the contract flag stayed false.

## 1. Outcome

- **G4 (metric 0.4.0): FAILED, 14 of 15 checks.** From turn 6, state error is 0.972 (h1) and 0.967 (h5) of the turn clock's. The bar is 0.95.
- **G3 (metric 0.2.0): passed.**
- The re-anchored model beats the clock on state at every step of both warm starts, and on events overall, so the approach works in the predicted direction. The state gain at turn 6 is too small.
- The bars were frozen before the run. The result is not re-scored, and no damping value is re-tuned on this family.

## 2. What ran

| Item | Value |
| --- | --- |
| Model | Frozen run-5 weights (checkpoint `015c5606...`, event head `47881d09...`), re-anchored on the clock, damping 0.85 |
| Test data | asm-002g 0.1.0 (SCN-0301, world seeds 20000-20049), generated at `c9aa111`, sealed at `c2f76cd` before scoring; manifest `1bcedbb6...`, episodes `cf31eed6...`; G0, G1, G1.5 and G2 passed |
| Clock | asm-002d train statistics `986db210...` |
| Branch odds | 64 copies, 2,000 records, `e020e1ac...`; all 150 origin states match the sealed episodes |
| Host | Rollouts and scoring in the Linux workspace on the owner's Mac (aarch64, Python 3.10.12, numpy 2.2.6), CPU, $0. Data and branches were generated in the cloud and hash-checked on the Mac |
| Pre-flight | The same tools on seen SCN-0708 reproduced the design check's rollout hash (`0272eed2...`) |
| Rollouts (Mac, outside Git) | Anchored `93cc1e47...`, one-step `a54b640d...` |

The tool also writes an unanchored run-5 rollout. It was not scored.

## 3. G4 (50 streams)

| Check | Result | Pass? |
| --- | --- | --- |
| Turn 1 state at h1, 5, 10, 20, at most 1.05 x best baseline | 1.008 / 1.030 / 0.998 / 0.997 | yes |
| **Turn 6 state at h1, 5, at most 0.95** | **0.972 / 0.967** | **no** |
| Turn 6 state at h10, at most 1.0 | 0.972 | yes |
| Turn 11 state at h1, 5, at most 0.95 | 0.705 / 0.831 | yes |
| Turn 11 state at h10, at most 1.0 | 0.918 | yes |
| Captured share of event odds, mean of turns 6 and 11, at least 0.10 | 0.202 (0.263 and 0.141) | yes |
| Expected Brier skill over the clock, every step, at least -0.01 | lowest is -0.0027 (turn 1, step 2) | yes |
| Invalid transitions and invariant violations, at most 0.01 | 0 | yes |

The clock is the best state baseline at every gated point (it ties drift at turn 1, h20).

## 4. G3 (one step, 1,000 turns)

| Predictor | State MAE | Event Brier skill | Micro-F1 |
| --- | --- | --- | --- |
| Best G3 baseline | 0.007544 | 0 | 0.8076 |
| Turn clock (no learning; also passes) | 0.006650 | 0.1139 | 0.8284 |
| **Run 6** | **0.005142** | **0.1276** | **0.8310** |

Run 6 is 23% below the clock on state.

## 5. Reading

- The two seen families gave 0.931 and 0.944 at turn 6, h1, close to the 0.95 bar. The fresh family gave 0.972. Design evidence on seen families was mildly optimistic, as disclosed.
- Room remains: at turn 6 the clock's error grows to 0.0406 by h10, and the branch medians reach 0.0257.
- Re-anchoring costs accuracy early. In the design check, unanchored run 5 scored 0.82 and 0.80 at turn 6, h1. The correction removes the average error but also some real signal. This is an inference from the seen families.

## 6. Next

Section 6 of the design applies: train a model of the residual from the clock, so the average error never enters the model. That is a training run. It needs a design with a new predeclared evaluation, a fresh family (SCN-0301 is now seen), a license ruling and the owner's go. The design work needs no approval and is queued as `aurora-llm-asm-run7-clock-residual-design`.
