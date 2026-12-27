# ASM run 5 design and predeclaration (2026-12-21)

Status: DESIGN (queue item `aurora-llm-asm-run5-rollout-design`). Basis: `asm_run4/generalization_002e/ASM_RUN4_GENERALIZATION_RESULT__2026-12-19.md` section 5.
Layer: L2 only. Authority: simulation. Authorizes nothing: no dataset is built, no model is trained and no weights change until the owner's go.

## 1. Summary

Run 4 passes G3 and fails G4 for three reasons. Run 5 keeps run 4's model and data and changes only those three things, then tests on a family no ASM run has seen:

| Run-4 failure (asm-002e) | Run-5 change | Evidence on asm-002d validation (SCN-0004, teacher only) |
| --- | --- | --- |
| `technology_level` drifts past 1.0 from step 2; 14,350 invariant hits | **Bounds-aware state update:** apply each predicted increment as `clamp(state + inc, lo, hi) − state` on bounded fields | The field sits at its cap in 86.2% of faction-turns. A proxy rollout that keeps adding a learned increment leaves all 50 streams out of bounds by step 2 (field error 2.79 at h20); the same proxy with the clamp has 0 streams out of bounds and 0.000 field error from h5 |
| Event odds go stale when the head reads its own previous labels | **Event head without previous-label inputs:** state, turn and intervention only | The true previous labels are worth only 2.35% Brier skill over per-label rates; fed its own thresholded guesses, the same model keeps 0.42%. So dropping them costs at most about 2 points of one-step skill and removes the self-feed path |
| No intervention signal: the no-op record is truthy, so every turn looks like an intervention | **Intervention flag = type is not `gumas.none`** | Run 1's flag is on for 1,000 of 1,000 turns; the corrected flag is on for the 50 scheduled mediation turns only |

## 2. Fresh held-out family

Every Core-set card (SCN-0001 to SCN-0013) is now used or excluded (SCN-0001 compiles to the identity). The test family is chosen by a fixed rule, not by preference: **the highest-scoring card in `catalog/l2_scenario_seed_catalog.json` `fixture_ready_shortlist` that no ASM grid has used and whose knobs do not compile to the identity.**

- SCN-0903 (9.75) is used (asm-002a onward). **SCN-0708 "The One vs the Many Selves" (9.5)** is next and has never been used. Its knobs ("hidden" transparency, "fluid" mobility, "strong" institutions and norms) do not compile to the identity.
- SCN-0708 is in the action-cinema expansion block (SCN-0701–0799, setting-neutral abstractions). Earlier datasets used third-party-derived cards only after a per-dataset license ruling (RULING-2026-12-12-ASM-002A-LICENSE onward), so **asm-002f needs its own license ruling** before it is built.
- Knob positions follow the existing compiler's reading rules (`asm_scenario_families.py`); they are generator choices, labelled and hashed, not canon.

## 3. Predeclaration (freezes when this receipt merges)

- **Data.** Train on the asm-002d train split and validate on asm-002d validation (SCN-0004), exactly as run 4, so the only changes are the three in section 1. Test on **asm-002f**: SCN-0708, world seeds 10000–10049, epistemic seed 2201, `mask-full`, all test, evaluation-only like asm-002e.
- **Model.** Run 4's ridge state model and odds event head, with the three changes. Bounded fields and bounds: `bound_violations`' [0, 1] fields plus `technology_level` [0, 1]. No other hyperparameter changes; alpha is selected on validation as in run 4.
- **Gates.** G3 (metric 0.2.0) and G4 (metric 0.3.0) with their bars unchanged (`asm_run4/ASM_RUN4_FOLLOWUP_PLAN__2026-12-14.md` section 3). The G4 reference statistics stay the pinned asm-002d train file (`3cda06cd…`). The gate reads the asm-002f test split.
- **Run 5 must still pass G3.** Dropping previous labels may lower one-step event skill (section 1 bounds the loss near 2 points); if G3 fails on validation, run 5 stops there and is reported, not re-tuned on test.
- **Reported, not gating:** counterfactual sign agreement (run 4: 0.0), per-step invariant violations, per-family curves.
- Changing anything here after a run-5 score is seen needs a new predeclaration and another fresh family.

## 4. What needs the owner

One go card, two parts, both his:

1. **asm-002f license ruling** for SCN-0708 (internal evaluation only, as with asm-002a to asm-002e).
2. **Go for run 5** on the Mac: build asm-002f, train run 5 on asm-002d with the three changes, score G3 and G4. Nothing runs in the cloud.

## 5. Reproduce the evidence

`python3 tools/asm_run5_design_checks.py <episodes.jsonl>` on the SCN-0004 validation streams. The shard here was regenerated in the cloud with ORIONCORE main and CloudBank `33b78102` (50 streams, 1,000 turns, sha256 `0c4be4bf…`); the checks read only engine world states, deltas and labels.

## Correction (2026-12-27)

The text above is the frozen predeclaration and is left as merged. Two statements in it overstate their evidence: section 1 says dropping previous labels "costs at most about 2 points of one-step skill", and section 3 says section 1 "bounds the loss near 2 points". The 2.35% figure comes from a restricted proxy (per-label rates conditioned on the true previous labels, SCN-0004 only), so it is an estimate of the loss, not an upper bound. The model that uses state and turn as well could lose more or less. No gate or bar used the figure.
