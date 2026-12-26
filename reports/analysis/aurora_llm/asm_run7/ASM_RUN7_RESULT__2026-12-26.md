# ASM run 7: G4 metric 0.5.0 and G3 both pass on the fresh SCN-0108 family (2026-12-26)

Status: RECEIPT (queue item `aurora-llm-asm-run7-owner-go`).
Authority: RULING-2026-12-26-ASM-RUN7-GO, RULING-2026-12-26-ASM-G4-METRIC-0-5-0 and RULING-2026-12-26-ASM-002H-LICENSE (Travis, one decision card, 2026-12-26 19:44:52 UTC; `ASM_002H_DISCLOSURE_REVIEW__2026-12-26.md`).
Canon status: non-canonical; simulation authority only (ASM-INV-011). Layer: L2 only.

## 1. Outcome

- **Stop rule (SCN-0004): passed.** Captured share 0.325, with 0.186 needed.
- **G4 (metric 0.5.0): passed, all 22 checks.** This is the first G4 pass by any ASM run.
- **G3 (metric 0.2.0): passed.**
- The trained part is the event odds. The state forecast is an untrained lookup table, so the state checks say nothing about learning.
- **One family does not open serving.** The design requires a second fresh family first. Run 6 shows why: it failed metric 0.4.0 on SCN-0301 and passes it here.

## 2. What ran

| Item | Value |
| --- | --- |
| Training data | asm-002d 0.1.0, manifest `ca406eab...`; 11,000 train and 1,000 validation (SCN-0004) turns |
| Model | One ridge per step 1 to 20 on odds minus the clock rate (`event_encoder.json` `2c7de992...`, `event_heads.npz` `6465ad70...`), label threshold 0.40; state from the phase table |
| Training | Once, at `d973420`, 27.3 s in the Linux workspace on the owner's Mac (aarch64, Python 3.10.12, numpy 2.2.6), CPU, $0 |
| Test data | asm-002h 0.1.0 (SCN-0108, world seeds 20050-20099), generated at `b20cd2b`, sealed at `fc2f81e` before training; manifest `cc383b8d...`, episodes `87a1c318...` |
| Branch odds | 64 copies, 2,000 records, `f23b7e6b...`; all 150 origin states match the sealed episodes |
| Rollouts (Mac, outside Git) | Candidate `0730c396...`, median table `605b2ee1...`, run 6 `e602bc6f...`, one-step `e0f66fca...` |

One earlier launch was refused by the authorization guard before any data was read. It pointed at the Mac's own copy of the asm-002d manifest, whose hash for `traces.jsonl` differs from the sealed one. The episodes and splits hashes agree, and the trainer does not read traces. The run then used the committed manifest.

## 3. Stop rule on SCN-0004

| Measure | Run 7 | Phase rate table | Needed |
| --- | --- | --- | --- |
| Captured share, mean of turns 6 and 11 | 0.325 (0.399 and 0.251) | 0.178 | at least 0.186 |
| Squared error over the clock's noise floor, branch odds | 0.0179 | 0.0209 | below the table |
| Squared error, one-step odds | 0.00621 | 0.00661 | below the table |

SCN-0004 also chose the settings, so these figures are optimistic.

## 4. G4 on SCN-0108 (50 streams)

Events, the trained part. Captured share is the part of the possible gain over the clock that a forecaster gets, over steps 1 to 5.

| Start | Run 7 | Run 6 | Clock and median table |
| --- | --- | --- | --- |
| Turn 6 | **0.593** | 0.188 | 0 |
| Turn 11 | **0.214** | 0.163 | 0 |
| **Warm mean (gated)** | **0.404** | 0.176 | 0 |
| Turn 1 (not gated) | 0.814 | 0.158 | 0 |

- The warm mean must be at least 0.10, and at least 0.05 above run 6. The margin is 0.228.
- Lowest expected Brier skill over the clock at any step: -0.0025 (turn 6, step 8). The bar is -0.01.

State error (MAE), untrained:

| Start, step | Phase table (run 7) | Run 6 | Median table | Clock | Run 7 / clock | Run 7 / median table |
| --- | --- | --- | --- | --- | --- | --- |
| Turn 1, h1 | 0.00817 | 0.00886 | 0.00817 | 0.00879 | 0.930 | 1.000 |
| Turn 1, h20 | 0.0719 | 0.0780 | 0.0719 | 0.0784 | 0.916 | 1.000 |
| Turn 6, h1 | 0.00304 | 0.00441 | 0.00342 | 0.00467 | 0.651 | 0.887 |
| Turn 6, h5 | 0.0138 | 0.0205 | 0.0178 | 0.0221 | 0.625 | 0.774 |
| Turn 6, h10 | 0.0303 | 0.0421 | 0.0397 | 0.0444 | 0.682 | 0.763 |
| Turn 11, h1 | 0.00250 | 0.00473 | 0.00634 | 0.00755 | 0.332 | 0.395 |
| Turn 11, h5 | 0.0129 | 0.0227 | 0.0254 | 0.0287 | 0.449 | 0.507 |
| Turn 11, h10 | 0.0287 | 0.0442 | 0.0451 | 0.0502 | 0.571 | 0.636 |

Bars: warm h1 and h5 at most 0.95, warm h10 at most 1.0, turn 1 at most 1.05, against both the best baseline and the median table. No invented fields, invalid transitions or invariant violations.

## 5. G3 (one step, 1,000 turns)

| Predictor | State MAE | Event Brier skill | Micro-F1 |
| --- | --- | --- | --- |
| Best G3 baseline | 0.007459 | 0 | 0.8085 |
| Turn clock (no learning; also passes) | 0.006805 | 0.1181 | 0.8268 |
| **Run 7** | **0.003242** | **0.1318** | **0.8281** |

## 6. Reading

- Event odds can be learned from this data beyond the clock. The gain is large from turn 6 and small from turn 11, where most of the possible gain is still missed.
- Conflict phase, which no earlier run could see, carries the state gain. No training was needed for it.
- The evidence is one family with 50 streams that share one start world and one intervention. The model cannot know what an intervention does.
- Codex reviewed the code and the sealed test set at `fc2f81e` with no major issues. It hit its usage limit on the unlock commit `d973420`, and the owner waived that check on a decision card on 2026-12-26 (19:59 UTC).

## 7. Next

1. Confirm the frozen run 7 on a second fresh family, with no training and the same bars (queue item `aurora-llm-asm-run7-confirmation`). It needs a license ruling and the owner's go.
2. Design a dataset with varied interventions and start worlds, so a model can learn what interventions do.

SCN-0108 is now a seen family. The contract flag is back to false, and any later training run needs a new go.
