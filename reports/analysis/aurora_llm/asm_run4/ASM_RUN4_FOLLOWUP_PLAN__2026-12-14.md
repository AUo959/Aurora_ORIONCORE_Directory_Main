# ASM run 4 follow-up plan and G4 rollout predeclaration (2026-12-14)

Status: PLAN (steward weekly check-in, queue item `aurora-llm-asm-run4-followup`)
Canon status: non-canonical operating document. Learner output carries `simulation` authority only (ASM-INV-011).
Layer: L2 only (RULING-2026-12-13-AURORA-LLM-LAYERS).
Authorizes: nothing. No training, inference run, dataset release, or spend is authorized by this document.

## 1. Where the program stands

Run 4 passed G3 on 2026-12-13, the first ASM run to do so (`ASM_RUN4_RESULT__2026-12-13.md`). G3 is a
**one-step** gate on **one** held-out family (SCN-0010). Two questions are still open:

1. **Generalization.** Does the pass hold on families the model has never seen, or was SCN-0010 a
   favourable draw? Runs 2 and 3 cleared state on their families but missed events, so one family is thin
   evidence.
2. **Rollout.** G4 (rollout utility, system spec section "Gate G4") has no metric, harness, or thresholds.
   A one-step model can still diverge quickly when it is fed its own predictions.

The nightly Mac simulation battery (Travis 2026-12-13: the learner needs real simulation output at volume)
is the data path for both, but it is not needed for the first answer to either question.

## 2. Ordered next steps

| # | Step | Owner platform | Needs from Travis | Effort |
|---|---|---|---|---|
| A | **G4 rollout harness** (`aurora-llm-asm-g4-rollout-harness`): implement metric `asm-eval-metrics/0.3.0` in `tools/asm_eval_harness.py` per section 3, with baseline rollouts and tests on fixture streams. No model is run. | Claude Code | Merge only | 1 session |
| B | **Fresh-family dataset asm-002e** (`aurora-llm-asm-002e-fresh-families`): compile the four unseen Core-set cards SCN-0001, SCN-0002, SCN-0007, SCN-0008 as evaluation-only families (50 world seeds each, same mask and epistemic seed as asm-002d), seal G1/G1.5/G2, compute the G4 baseline report. Disclosure review drafted with it. | Claude Code (cloud generation ~15 min, or Mac) | License ruling for asm-002e (first-party Core-set cards only, as with the six asm-002d Core cards) | 1 session |
| C | **Frozen-checkpoint evaluation** (`aurora-llm-asm-run4-generalization`): score the unchanged run-4 checkpoint (sha 775c644d…, event head 49240c3c…) on asm-002e for G3 per family and G4. Inference only, on the Mac where the checkpoint lives; no weights change. | Claude Code via Mac Remote Control | One go card for the evaluation (it is not a training run, but it executes the model on a new dataset) | < 1 h |
| D | **Nightly Mac battery** (`aurora-llm-asm-nightly-battery`): scheduled engine-only GUMAS rollouts with event-odds sidecars into `~/dev/aurora-asm-data/`, manifests and hashes only in Git. Feeds run 5 volume. | Claude Code (design) + Mac | Approve a local scheduled job on the Mac | 1 session |
| E | **Run 5** (later): only if C shows a gap. Needs its own fresh held-out family and owner go. | — | Go card | — |

A and B are independent and can run in parallel. C needs A and B. D is independent of all three.

## 3. G4 predeclaration (proposed, freezes when this PR merges)

Predeclared before any model is scored on a rollout. Thresholds are relative to the best baseline on the same
split, as G3's are, so they do not depend on numbers nobody has measured yet.

### Setup

- Unit: one stream (one family, world seed, epistemic seed and mask); asm-002d streams are 20 turns.
- Open loop: start from the teacher's `world_state_before` at turn 0 and feed the model's own predicted state
  (and its own predicted events, if it consumes them) forward. Allowed teacher inputs: turn index, the
  family's static configuration, and the exogenous intervention schedule prescribed by the scenario
  configuration (for example the mediation scheduled at turn 5), given at the step it applies. Teacher states,
  events and outcomes after turn 0 are never inputs.
- Horizons scored: h = 1, 5, 10, 20.
- Baselines: (a) persistence rollout (state at turn 0 held); (b) empirical drift rollout (mean increments
  applied h times, empirical event frequencies at each step). The best baseline is chosen per metric and
  horizon.
- Reference statistics: the empirical baseline and the train-label part of the event vocabulary are fitted
  once on the **asm-002d train split** (manifest ca406eab…, the run-4 training data), frozen to a hashed
  statistics file, and reused for every evaluation dataset. They are never fitted on the evaluated families;
  an evaluation-only dataset such as asm-002e has no train split, and an empty fit would silently reduce the
  baseline to no-change. The same frozen statistics serve the per-family G3 re-score in step C.

### Gate G4 passes on a split when all of these hold

| Metric | Bar |
|---|---|
| Rollout state MAE at h = 1, 5, 10 | ≤ 0.95 × best baseline at that horizon |
| Rollout state MAE at h = 20 | ≤ best baseline (non-inferiority) |
| Event Brier skill vs best baseline, mean over steps 1–10 | ≥ 0.03 |
| Event Brier skill at every scored horizon | ≥ 0.0 |
| Invalid transition rate at every step | ≤ 0.01 |
| Invariant violation rate at every step: share of streams whose predicted state fails `asm_world_adapter.py::bound_violations` ([0,1] on strength, stability, reputation and trust) | ≤ 0.01 |

### Reported, not gating (first G4 evaluation)

- Divergence curve: state MAE at every step 1–20, per family.
- Invariant violations per step 1–20, per family, with the violated field paths counted.
- Counterfactual sensitivity: on asm-002d-style counterfactual pairs (same world seed, intervention at the
  first divergent turn), the share of numeric leaves where the sign of the model's factual-minus-counterfactual
  difference matches the teacher's, among leaves where the teacher's difference exceeds 1e-6. A threshold is set
  only after this first report, by a later predeclaration.

### Rules

- The bars above are fixed before step C. Changing them after any rollout score is seen requires a new
  predeclaration and a fresh family.
- G4 is evaluated on validation and test splits; the gate reads the test split.
- Passing G4 unlocks serving *design* work only. Serving, deployment, and promotion stay owner gates.

## 4. Not changed by this plan

- `first_slice.model_training_authorized` stays `false`.
- No model routing change (T1 work order #90 still needs its own eval receipt, which needs paid API spend).
- SCN-0010 is now seen and is not reused as a test family.
