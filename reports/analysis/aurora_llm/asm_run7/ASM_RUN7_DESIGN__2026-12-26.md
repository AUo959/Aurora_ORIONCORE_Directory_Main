# ASM run 7 design and G4 metric 0.5.0 proposal (2026-12-26)

Status: ADOPTED 2026-12-26 by the owner (queue item `aurora-llm-asm-run7-owner-go`). Section 3 is frozen under RULING-2026-12-26-ASM-G4-METRIC-0-5-0, and section 4 allows one training run and one evaluation under RULING-2026-12-26-ASM-RUN7-GO. Source: `ASM_002H_DISCLOSURE_REVIEW__2026-12-26.md` section 4. Queue source: `aurora-llm-asm-run7-clock-residual-design`.
Layer: L2 only. Authority: simulation. No model was trained for this document.

## 1. Summary

1. **State no longer needs a trained model.** Two lookup tables, with no learning, pass every state check of G4 metric 0.4.0 on the three families checked, including the turn-6 checks run 6 missed.
2. **Two causes explain most of the state error the clock leaves.** The clock predicts the mean, but the metric is absolute error, which the median minimises. And no ASM model has ever read the conflict phase, which decides exactly when a conflict's turn counter advances.
3. **So G4 0.4.0 can be passed without learning.** The median table plus run 6's frozen event odds passes all 15 checks on SCN-0301. The bars stay frozen, but passing them no longer shows a learned state model.
4. **Learning still has room on events.** At turns 6 and 11, run 6 captures on average 14 to 35% of the event signal that perfect knowledge of the engine would give.
5. **Proposed run 7:** state from the phase table, untrained. Train only the event odds, as a residual from the clock. Test it on a fresh family against the 15 frozen checks plus stricter ones that a lookup table cannot pass.

This changes the plan in the run 6 design (section 6), which was to train a ridge on the state residual with the same inputs. A squared-error fit without the phase would keep both causes in point 2, so it would probably have missed the turn-6 bar again.

## 2. Findings

Inference and table-building only. Tables use the asm-002d train split (550 streams). They are scored with the unchanged 0.4.0 harness on SCN-0004 (asm-002d validation), SCN-0708 (asm-002f) and SCN-0301 (asm-002g), 50 streams each. **All three families were already seen**, so this is design evidence, not a G4 result. Evidence: `tables_0004.json`, `tables_0708.json`, `tables_0301.json`, `events_0004.json`.

### 2.1 Two lookup tables

- **Median table:** for each field, the median change from the origin turn to the target turn.
- **Phase table:** the same, except that fields of a conflict use the median for that conflict's phase at the origin (named conflict and phase with at least 30 training samples, else phase pooled over conflicts with at least 5, else the median table).

State error as a ratio to the best 0.4.0 baseline (bars: turn 1 at most 1.05; turns 6 and 11 at most 0.95, 0.95 and 1.0):

| Family | Table | Turn 1, h1 / 5 / 10 / 20 | Turn 6, h1 / 5 / 10 | Turn 11, h1 / 5 / 10 |
| --- | --- | --- | --- | --- |
| SCN-0004 | Median | 0.912 / 0.939 / 0.882 / 0.921 | 0.755 / 0.819 / 0.939 | 0.835 / 0.922 / 0.875 |
| | Phase | same as median | 0.627 / 0.621 / 0.718 | 0.373 / 0.542 / 0.579 |
| SCN-0708 | Median | 0.899 / 0.937 / 0.875 / 0.936 | 0.709 / 0.806 / 0.888 | 0.724 / 0.859 / 0.890 |
| | Phase | same as median | 0.598 / 0.618 / 0.717 | 0.353 / 0.486 / 0.564 |
| SCN-0301 | Median | 0.870 / 0.921 / 0.865 / 0.934 | 0.722 / 0.779 / 0.833 | 0.750 / 0.800 / 0.896 |
| | Phase | same as median | 0.633 / 0.625 / 0.706 | 0.369 / 0.449 / 0.628 |
| SCN-0301 | Run 6 | see its receipt | 0.972 / 0.967 / 0.972 | 0.706 / 0.831 / 0.918 |

With run 6's event odds attached, both tables pass all 15 checks on SCN-0301. On the other two families only the event check fails, because those reports used the clock's odds.

### 2.2 The missing input

`turns_active` of a conflict rises by exactly 1 each turn unless the conflict is in phase `resolution`. There are 0 exceptions in 34,758 training checks and 0 in 3,000 for each held-out family. The serializer keeps numeric fields only, and phase is a category, so runs 1 to 6 could not see it. That one counter makes up 49% of the clock's error one step after turn 11 on SCN-0301.

### 2.3 What this says about earlier runs

One-step state error, mean over all turns:

| Predictor | SCN-0004 | SCN-0708 | SCN-0301 |
| --- | --- | --- | --- |
| Turn clock | 0.00668 | 0.00663 | 0.00665 |
| Run 5 | 0.00460 | 0.00445 | not scored one step |
| Run 6 | 0.00509 | 0.00495 | 0.00514 |
| Median table | 0.00512 | 0.00507 | 0.00498 |
| Phase table | 0.00329 | 0.00321 | 0.00322 |

Run 5's one-step state gain over the clock is real, but a table with no learning reaches about three quarters of it, and the phase table goes well past it. The recorded results stand; their reading as "learned state dynamics" is weaker than the run 6 design said.

### 2.4 What is left to learn

- **State:** an exploratory comparison with the branch medians put the remaining gap after the phase table at about 5% or less one step ahead, 4 to 8% at turn 6 h10 and 11% at turn 11 h10. It is not in the committed evidence. It is too little to justify a trained state model on this data.
- **Events:** the phase of `ai_sovereignty_crisis` alone removes 19.1% of the clock's reducible one-step event error on SCN-0004. Two labels hold most of the reducible error: `DIPLOMATIC_AGREEMENT` (42%) and `MASS_CONSCRIPTION` (17%), followed by `REBELLION_ONSET` (14%). Phase explains 31% of the first and 2% of the second. Exploratory correlations tie conscription, civil war, escalation and economic shocks to low faction stability and trust, which is the reason for feature set B below.

### 2.5 A hole in the state metric

The state score walks the teacher's fields only, so a predicted field that does not exist costs nothing. Claiming every treaty ever seen in training cuts the turn-1 ratio to between 0.29 and 0.76. No run has used this, and the candidates here add no fields. Metric 0.5.0 closes it.

### 2.6 A limit of the data

Every asm-002d training stream has the same single intervention: `gumas.mediation_offer` at turn 5. A model trained on this data cannot learn what interventions do. Run 7 cannot fix that. It needs data with varied interventions and start worlds, which is the natural next dataset whatever run 7 shows.

## 3. Predeclaration: G4 metric `asm-eval-metrics/0.5.0`

G3 (metric 0.2.0) is unchanged and must also pass. **All 15 checks of 0.4.0 are kept with their bars unchanged.** Added checks, which can only make the test harder:

| Added check | Bar | Why |
| --- | --- | --- |
| Turn 6 and 11 state MAE at h1 and h5, against the median table | at most 0.95 x | The strongest table without phase becomes a baseline |
| Turn 6 and 11 state MAE at h10, against the median table | at most 1.0 x | Same |
| Turn 1 state MAE at h1, 5, 10 and 20, against the median table | at most 1.05 x | No loss from the start world |
| Predicted fields that are in neither the origin state nor the teacher's state | 0 | Closes the hole in 2.5 |
| Captured share, mean of turns 6 and 11, minus the same number for run 6's frozen event odds on the same streams | at least 0.05 | **The only check that tests what run 7 trains** |

G4 passes only if every check passes. The report must also show the clock, the median table, the phase table and frozen run 6 beside the candidate. The state checks test the phase table, not learning, and the receipt must say so.

**Reading of "feeds on its own output".** Metric 0.4.0 describes a self-fed rollout. Run 7 instead predicts each step directly from the origin, using the same allowed inputs: origin state, the turn before, and the intervention schedule. It never reads a later teacher state. Stepping the median table one turn at a time is worse (1.03 to 1.14 at turn 6 h10). Adopting 0.5.0 means accepting direct forecasts as rollouts.

**Disclosure.** The state bars were written knowing the phase table clears them on three seen families. The event bar was written knowing run 6's scores (mean 0.136, 0.348 and 0.202), but not any score of a trained run 7 model, since none exists.

Changing a bar after a run 7 score is seen needs a new predeclaration and another fresh family.

## 4. Run 7

| Item | Value |
| --- | --- |
| State | Phase table from 2.1, read directly by horizon. No training. |
| Trained part | Event odds only: one ridge regression per step k = 1 to 20, pooled over origins |
| Target | One-step odds at turn s + k (sealed asm-002d sidecar, `ab1565ec...`) minus the clock's rate for that turn. These are averages of 32 replicates, so they carry less noise than realized events |
| Inputs | At origin s only: numeric fields as deviations from the training mean for that turn, the phase of each of the three named conflicts, the previous turn's event residual, the turn fraction. Beliefs stay excluded |
| Feature sets | A: the inputs above. B: A plus hinge terms at the training 10th and 25th percentiles of each faction's economic strength and population stability |
| Selection | SCN-0004 only. Feature set and penalty per step by squared error against the odds. Penalty grid 1, 10, 100, 1000, 10000 |
| Bounds | Odds clipped to [0, 1] |
| Data | asm-002d train, already sealed and licensed. Nothing new is generated for training |
| Test set | asm-002h: one fresh family, 50 streams, evaluation-only against asm-002d, epistemic seed 2201, `mask-full`, world seeds 20050 to 20099 |
| Host and cost | Mac CPU, minutes, $0. Data, weights, rollouts and branches stay outside Git (TR-10) |

**Stop rule.** Before the fresh family is scored, the selected model must beat run 6's captured share on SCN-0004 (0.136) by at least 0.05 and, over steps 1 to 5 from turns 6 and 11, have a lower squared error against the odds than a table of training event rates per turn and `ai_sovereignty_crisis` phase. If it does not, the run ends there, the fresh family stays unseen, and the result is reported.

**Details fixed while building, before any training or score** (`catalog/asm_run7_config.json`):

- "The odds" in the stop rule can mean one-step odds or branch odds. The model must beat the phase table on both.
- That table reads the phase at the origin, and falls back to the clock where fewer than 10 training rows exist.
- The label threshold needed for G3's F1 is picked on SCN-0004 from the run 5 grid (0.30 to 0.50).
- A numeric field that is absent, or that training never saw at that turn, reads 0. The hinge percentiles pool all training turns.
- Run 6's captured share on SCN-0004 is 0.13618, so the stop rule needs at least 0.18618.

**One evaluation.** G3 and G4 are each scored once on asm-002h.

- **Pass:** a second fresh family must confirm it before any serving work.
- **Fail:** reported as is, with no re-tuning.

### Fresh family

The run 6 rule takes the highest-scoring unused card with at least five of six knobs that state a readable position. No scored card is left: the others state contrasts, repeat a used family's knobs (SCN-0403, SCN-0405) or have too few readable knobs. So the rule moves to the unscored part of the shortlist, where four cards qualify.

| Card | Sum of knob differences to the nearest used family (header corrected 2026-12-26) |
| --- | --- |
| **SCN-0108 Human Specialist Guilds** | **0.65** |
| SCN-0107 | 0.45 |
| SCN-0106 | 0.2 |
| SCN-0103 | 0.1 (close to a copy of SCN-0002) |

The rule's tie-break was lowest id, which would pick SCN-0103. **This is changed to the largest distance**, because a near copy of a used family is a weak test. The choice was made from the cards alone, before any data exists.

- Proposed SCN-0108 knobs: scarcity 0.6, institution 0.9, power 0.15, transparency 0.5, mobility 0.8, norms 0.85. These are generator choices, not canon.
- The card is in the block labelled "Dune-derived expansion". Its text is a setting-neutral pattern, and only the family id would reach a record. It needs its own license ruling before anything is built.

## 5. Decisions reserved for the owner

1. Adopt metric 0.5.0 (section 3).
2. License asm-002h (SCN-0108) for internal evaluation.
3. Go for one training run and one evaluation (section 4).

After a yes: build the trainer, the extended scorer and the grid; get them reviewed; seal asm-002h; unlock the contract flag for the one run and relock it before merge; score once; commit the receipt.

**Alternative:** build a richer dataset first (varied start worlds, intervention timing and type). It removes the limit in 2.6 and makes lookup tables weaker, so learning would matter more. It delays run 7 and needs its own design.

## 6. If run 7 fails

If events fail, the sealed data probably does not support better odds than run 6's, and the richer dataset comes next. If state fails, the phase table did not carry over to an unusual family, and that is the first thing to diagnose.

## 7. Limits

- Three families, all seen. Only a fresh one counts.
- The tables work because every GUMAS stream starts from a similar world and runs 20 turns. They would not carry over to a longer or more varied simulation.
- The event bar is close to the noise. In the run 6 design, resampling streams gave a standard deviation of 0.02 to 0.04 for a captured share. The paired difference should be steadier, but it has not been measured.
- Section 2.4 includes exploratory numbers that no committed tool reproduces. They are marked there and no bar depends on them.

## 8. Reproduce

`D` is the data home outside Git. Branch files: SCN-0004 `0f86faf7...`, SCN-0708 `fa4fe1f3...`, SCN-0301 `e020e1ac...`. `M`, `E` and `S` are the asm-002d manifest, episodes and splits.

```
python3 tools/asm_run7_tables.py --manifest M --episodes E --splits S --clock $D/clock.json --clock-sha256 986db210... \
  --eval-episodes E --family l2.scn-0004.equalizer-emerges --branches $D/br.jsonl --out tables_0004.json
python3 tools/asm_run7_tables.py ... --family l2.scn-0301.occupation-and-insurgency \
  --event-rollouts $D/asm-run6/rollouts/anchored_0.85.jsonl --out tables_0301.json
python3 tools/asm_run7_event_check.py --manifest M --episodes E --splits S --odds $D/odds.jsonl --odds-sha256 ab1565ec... \
  --out events_0004.json
```

The three table reports were regenerated on the Mac with the committed tool and are byte-identical.
