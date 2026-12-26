# ASM run 6 design and G4 metric 0.4.0 predeclaration (2026-12-26)

Status: ADOPTED 2026-12-26 by the owner (queue items `aurora-llm-asm-run6-g4-design` and `aurora-llm-asm-run6-owner-go`). Section 3 is frozen under RULING-2026-12-26-ASM-G4-METRIC-0-4-0, and section 4 runs once under RULING-2026-12-26-ASM-RUN6-GO. Source: `ASM_002G_DISCLOSURE_REVIEW__2026-12-26.md` section 4.
Layer: L2 only. Authority: simulation. No training is authorized; `first_slice.model_training_authorized` stays false.

## 1. Summary

1. **The current G4 event bar cannot be met by any model.** It asks for a mean event Brier skill of 0.03 over steps 1 to 10 from the start world. The start world is the same for every world seed, so it says nothing about how the dice will fall. A forecaster that knows the engine exactly reaches 0.008 on SCN-0004 and 0.010 on SCN-0708.
2. **The current baselines are too weak on state.** A lookup table of average change per turn (the "turn clock", no learning) beats run 5 at every horizon from the start world.
3. **G3 has the same weakness.** The turn clock alone passes G3 on both checked families. Run 5 still beats it clearly on state, but only by about 0.01 on event skill. Run 4 was not compared with it.
4. **Proposed fix to the test:** G4 metric 0.4.0. It adds the clock as a baseline, starts some rollouts mid-stream, and scores events against true branch odds instead of one dice roll.
5. **Proposed run 6 needs no training.** Keep run 5's frozen weights, replace their per-turn averages with the clock's, and fade the model's deviation by 0.85 per step. This passes metric 0.4.0 on both families already seen. Those families cannot prove it, so it needs one evaluation on a fresh family.

## 2. Findings

All numbers come from inference-only checks on SCN-0004 (asm-002d validation) and SCN-0708 (asm-002f test), 50 streams each. Both were already scored by earlier runs. Full curves: `run5_anchor_check.json`.

### 2.1 What is reachable

Branch odds: copy the engine 64 times from the true state at an origin, reseed each copy, and count events. The same branches give the median state.

| Origin | Best possible event skill over the clock, mean of steps 1 to 10 (SCN-0004 / SCN-0708) | Clock state MAE at the last step | Branch-median state MAE at the last step |
| --- | --- | --- | --- |
| Turn 1 (all streams identical) | 0.008 / 0.010 | 0.0748 / 0.0759 (h20) | 0.0544 / 0.0558 |
| Turn 6 | 0.014 / 0.017 | 0.0414 / 0.0400 (h10) | 0.0267 / 0.0253 |
| Turn 11 | 0.038 / 0.035 | 0.0486 / 0.0492 (h10) | 0.0249 / 0.0246 |

So a learned model can only show event skill from a state that already carries the stream's history.

### 2.2 The turn clock against run 5

State error as a ratio to the best baseline (below 1 is better than every baseline), run 5 unchanged:

| Family | Turn 1, h1 | Turn 1, h20 | Turn 6, h1 | Turn 6, h10 | Turn 11, h1 | Turn 11, h10 |
| --- | --- | --- | --- | --- | --- | --- |
| SCN-0004 | 1.153 | 1.415 | 0.818 | 1.210 | 0.581 | 1.050 |
| SCN-0708 | 1.167 | 1.327 | 0.802 | 1.074 | 0.586 | 0.980 |

Run 5 has learned real one-step dynamics (0.58 at turn 11). It loses over longer rollouts because its average error for a given turn repeats every stream and adds up.

### 2.3 G3 with the clock beside it (metric 0.2.0, unchanged)

| Family | Predictor | State MAE | Event Brier skill | Micro-F1 | G3 checks |
| --- | --- | --- | --- | --- | --- |
| SCN-0004 | Best G3 baseline | 0.007559 | 0 | 0.8075 | |
| | Turn clock | 0.006682 | 0.1099 | 0.8279 | all pass |
| | Run 5 | 0.004597 | 0.1155 | 0.8285 | all pass |
| | Run 5, re-anchored | 0.005093 | 0.1171 | 0.8290 | all pass |
| SCN-0708 | Best G3 baseline | 0.007376 | 0 | 0.8128 | |
| | Turn clock | 0.006632 | 0.1193 | 0.8323 | all pass |
| | Run 5 | 0.004445 | 0.1297 | 0.8327 | all pass |
| | Run 5, re-anchored | 0.004946 | 0.1339 | 0.8341 | all pass |

The recorded G3 passes stand: the bars were predeclared and met. They should be read as "learned state dynamics (about 31 to 33% below the clock) plus mostly per-turn event rates". From run 6 on, every G3 report also shows the clock.

### 2.4 Shared dice between training and test

asm-002d and asm-002f use world seeds 10000 to 10049 for every family, so a held-out stream shares its dice sequence with 11 training streams. Copying the training families' outcomes at the same seed scores 0.34 to 0.55 event skill on turn 1. No ASM model reads the seed, so this is not known to have inflated a result, but the test should not allow it. Run 6's family uses seeds no grid has used. Branch-odds scoring is immune, because it does not score the realized roll.

### 2.5 Re-anchoring run 5

For turn `t` and rollout step `k`, with no weight changed:

```
increment = clock_increment(t) + g^(k-1) * (run5_increment - run5_mean_increment(t))
odds      = clock_rate(t)      + g^(k-1) * (run5_odds      - run5_mean_odds(t))
```

The run-5 means are averages of its frozen predictions over the asm-002d train split.

| Variant | SCN-0004 (selection) | Captured share | SCN-0708 (check) | Captured share |
| --- | --- | --- | --- | --- |
| Run 5 unchanged | fails 8 checks | -0.292 | fails 7 checks | 0.065 |
| g = 1.0 | fails 5 checks | 0.012 | fails 3 checks | 0.307 |
| **g = 0.85** | **passes all** | **0.136** | **passes all** | **0.348** |
| g = 0.6 | fails 1 (turn 6 h5 ratio 0.951) | 0.159 | passes all | 0.272 |

g = 0.85 is the only value tried that passes every bar on SCN-0004, so it is the selected value. The margin there is thin: resampling the 50 streams gives a captured share of 0.133 with a standard deviation of 0.041, which clears 0.10 in about 80% of resamples. On SCN-0708 it is 0.347 with a standard deviation of 0.023, and every resample clears.

## 3. Predeclaration: G4 metric `asm-eval-metrics/0.4.0`

Implemented in `tools/asm_origin_rollout.py`. It replaces metric 0.3.0 for run 6 onward. Metric 0.3.0's results for runs 4 and 5 stay as recorded (failed).

- **Origins:** before turn 1 (horizon 20), turn 6 (horizon 10) and turn 11 (horizon 10). The candidate reads the origin state, the turn before it, and the intervention schedule. It then feeds on its own output.
- **Baselines:** persistence, drift and the turn clock, all fitted on the asm-002d train split only (clock statistics sha256 `986db210d518bd4ee68d989d2f9f2ccf1620aee1cbc4019f2197afeb6fd7ff8c`).
- **Baseline bound violations** (the open question from run 5): baselines are clamped to [0, 1] on bounded fields, so they never violate. The 1% invariant bar applies to the candidate as before.
- **Events:** squared distance from the branch odds (64 copies, `asm_rollout_branches.py`), corrected for the finite number of copies. "Captured share" is 0 for the clock and 1 for the exact odds, pooled over steps 1 to 5.

| Check | Bar | Compared with metric 0.3.0 |
| --- | --- | --- |
| Turn 1 state MAE at h1, 5, 10, 20 | at most 1.05 x best baseline | Ratio looser (was 0.95 and 1.0), baseline much stronger |
| Turn 6 and 11 state MAE at h1 and 5 | at most 0.95 x best baseline | New |
| Turn 6 and 11 state MAE at h10 | at most 1.0 x best baseline | New |
| Captured share, mean of turn 6 and 11 | at least 0.10 | Replaces the 0.03 mean skill |
| Expected Brier skill over the clock, every step and origin | at least -0.01 | Was at least 0 at each horizon |
| Invalid transitions, invariant violations, every step | at most 0.01 each | Unchanged |

Every check must pass. Changing a bar after a run-6 score is seen needs a new predeclaration and another fresh family.

**G3 is unchanged** (metric 0.2.0 and its bars). Run 6 must also pass it.

**Disclosure.** These bars were written after exploratory rollouts of the same re-anchored variants on the same two families, scored on realized events. They were written before any branch-odds score. So the passes in 2.5 are design evidence, not a G4 result. This is a real loosening on two lines and a tightening on others, which is why the owner decides whether to adopt it.

## 4. Run 6

| Item | Value |
| --- | --- |
| Model | Frozen run-5 weights (state ridge `015c5606...`, event head `47881d09...`), re-anchored as in 2.5 with g = 0.85 |
| Training | None. The clock and the run-5 means are averages over asm-002d train |
| Dataset | asm-002g: one fresh family, 50 streams, evaluation-only against asm-002d (as asm-002f), epistemic seed 2201, `mask-full` |
| World seeds | 20000 to 20049 (no sealed grid uses them; the nightly battery starts at 100000) |
| Gates | G3 metric 0.2.0 and G4 metric 0.4.0, once each |
| Host and cost | Mac CPU, minutes, $0. Data, rollouts and branches stay outside Git (TR-10) |
| Pass | G4 passes for this composite model on one family. Then a second fresh family confirms before any serving work |
| Fail | Reported as is, no re-tuning. Next is section 6 |

### Fresh family

Rule: the highest-scoring card in the catalog's `fixture_ready_shortlist` that no grid has used, with at least five of six numeric knobs stating a position the compiler already reads, that is not the identity and does not repeat a used family's knobs. Ties go to the lowest id.

- SCN-0928, SCN-0906 and SCN-0902 (7.75) state contrasts, not positions. SCN-0403 repeats SCN-0006 and SCN-0405 repeats SCN-0005.
- **Pick: SCN-0301 "Occupation and Insurgency" (7.5).** Proposed knobs: scarcity 0.6, institution 0.9, power 0.4, transparency 0.5, mobility 0.3, norms 0.75. These are generator choices, not canon.
- The card is in the block labelled "Star Wars-derived expansion". Its text is a setting-neutral pattern, and only the family id reaches a record. It still needs its own license ruling, as asm-002f did, before anything is built.

The position rule is new in this run. It was added because the 7.75 cards would have needed invented readings.

## 5. Decisions reserved for the owner

1. Adopt metric 0.4.0 (section 3).
2. License asm-002g (SCN-0301) for internal evaluation.
3. Go for one inference-only run 6 (section 4).

After a yes: add the family and grid, seal asm-002g, compute its branches, score once, commit the receipt.

## 6. If run 6 fails

Train a model of the residual from the clock (ridge on increment minus clock and on odds minus clock, damping chosen on SCN-0004), which removes the repeated average error at the source instead of correcting it afterwards. That is a training run. It needs its own go, its own fresh family and the contract flag.

## 7. Limits

- Two families, both seen, both with training seeds. Only the fresh family counts.
- The clock works because every GUMAS stream starts from a similar world and runs 20 turns. A longer or more varied simulation would weaken it, and would be a better teacher.
- Branch odds were generated in the cloud and hash-checked after transfer. Regeneration on the Mac was not completed, so cross-platform byte equality of branches is not shown.
- The bootstrap in 2.5 resamples streams within a family and says nothing about variation between families.

## 8. Reproduce

`D` is the data home outside Git. Branch files: SCN-0004 `0f86faf7...`, SCN-0708 `fa4fe1f3...` (full hashes in `run5_anchor_check.json`).

```
python3 GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/asm_rollout_branches.py --grid asm-002d --family l2.scn-0004.equalizer-emerges --out $D/br.jsonl
python3 tools/asm_origin_rollout.py fit-clock --manifest M --episodes E --splits S --out $D/clock.json
python3 tools/asm_origin_rollout.py inputs --episodes E --family F --out $D/in.jsonl
python3 tools/asm_run6_anchor_check.py --run-dir $D/asm-run5 --train-manifest M --train-episodes E --train-splits S \
  --clock $D/clock.json --clock-sha256 986db210... --inputs $D/in.jsonl --out $D/check --damping 0.85 --eval-episodes E --family F
python3 tools/asm_origin_rollout.py score --episodes E --family F --clock $D/clock.json --clock-sha256 986db210... \
  --branches $D/br.jsonl --rollouts $D/check/anchored_0.85.jsonl --out $D/report.json
python3 tools/asm_origin_rollout.py one-step --episodes E --family F --clock $D/clock.json --clock-sha256 986db210... \
  --reference $D/asm-g4-reference-asm002d-train.json --predictions $D/check/one_step.jsonl --out $D/g3.json
```
