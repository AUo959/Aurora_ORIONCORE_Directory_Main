# ASM run 7 confirmation: one no-training test on a second fresh family (2026-12-26)

Status: DESIGN, predeclared (queue item `aurora-llm-asm-run7-confirmation`). APPROVED by the owner on 2026-12-26 (RULING-2026-12-26-ASM-RUN7-CONFIRM-GO, RULING-2026-12-26-ASM-002I-LICENSE).
Canon status: non-canonical; simulation authority only (ASM-INV-011). Layer: L2 only.

## 1. Why

Run 7 passed G4 metric 0.5.0 on SCN-0108 (`ASM_RUN7_RESULT__2026-12-26.md`). Its design requires a second fresh family before any serving work. Families do differ: run 6 failed metric 0.4.0 on SCN-0301 and passed it on SCN-0108.

## 2. What is tested

- The frozen run 7, unchanged: `event_encoder.json` `2c7de992...`, `event_heads.npz` `6465ad70...`, label threshold 0.40, and the untrained phase table for state.
- Same tools and same bars: G4 metric 0.5.0 and G3 metric 0.2.0, as frozen in the run-7 design section 3.
- Run 6 (frozen run 5 on the clock, damping 0.85) is rolled out on the same streams, because the event margin is measured against it.
- No training, no refit, no change of threshold or bar. The contract flag stays false.

## 3. The family: SCN-0107 Foreknowledge Trap

The run-7 rule applies again: among the unused shortlist cards with at least five of six knobs that state a readable position, take the one farthest from every used family.

| Card | Sum of knob differences to the nearest used family |
| --- | --- |
| **SCN-0107** | **0.45** (SCN-0010) |
| SCN-0106 | 0.2 (SCN-0011) |
| SCN-0103 | 0.1 (SCN-0002) |

**Correction:** the run-7 design headed this column "largest knob distance". The figures were always the sum over the knobs. The ranking and the choice of SCN-0108 do not change.

Knob positions do not show how far apart the start worlds are, so that was measured too. Each figure is the sum of absolute differences over the numeric fields of the start state.

| Test family | Distance to the nearest training family |
| --- | --- |
| SCN-0108 (run 7) | 1.87 |
| SCN-0301 (run 6) | 1.63 |
| **SCN-0107 (proposed)** | **1.49** |
| SCN-0004 (validation) | 1.26 |
| SCN-0106 | 1.04 |
| SCN-0010 (run 4) | 0.98 |
| SCN-0708 (run 5) | 0.48 |

- SCN-0107 is a real test but an easier one than SCN-0108: it is closer to training, and only 0.51 from SCN-0010. That family was run 4's test set. Run 7 never trained on it or was tuned on it.
- Proposed knobs, read as before: scarcity 0.6 ("strained"), institution 0.5 ("moderate"), power 0.15 ("rare"), transparency 0.5 ("hidden->public"), mobility 0.8 ("fluid"), norms 0.75 ("strong"). These are generator choices, not canon.
- Dataset asm-002i 0.1.0, evaluation only: 50 streams on world seeds 20100-20149, which no grid uses. Branch odds use 64 copies, as before.

## 4. What the result means

- **Pass:** G4 is confirmed. Design work on serving forecasts may start. Deployment still needs its own approval.
- **Fail:** reported as is, G4 stays open, and nothing is re-tuned on this family.
- Either way, the next training data should vary interventions and start worlds. All of run 7's training streams share one intervention, so no result here shows that the model knows what interventions do.

## 5. Decision reserved for the owner

1. License asm-002i (SCN-0107) for internal evaluation (`../ASM_002I_DISCLOSURE_REVIEW__2026-12-26.md`).
2. Go for one evaluation of the frozen run 7, on the owner's Mac, CPU only, $0.

After a yes: add the grid, get it reviewed, generate and seal the data, score once, commit the receipt.
