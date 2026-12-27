# ASM run 4 on unseen families (asm-002e): G3 holds, G4 fails (2026-12-19)

Status: RECEIPT (queue item `aurora-llm-asm-run4-generalization`, plan step C)
Authority: RULING-2026-12-19-ASM-RUN4-EVAL-GO (one inference-only evaluation; Travis, decision card 2026-12-19 23:00:36 UTC).
Canon status: non-canonical; simulation authority only (ASM-INV-011). Layer: L2 only.
Weights changed: **no**. `first_slice.model_training_authorized` stays `false`.

## 1. What ran

| Item | Value |
| --- | --- |
| Host | Owner's Mac (arm64, ORIONCORE .venv, Python 3.12), 2026-12-19, via Remote Control |
| Model | Frozen run-4 checkpoint `775c644d…`, event head `49240c3c…`, run-4 vocabulary rebuilt from asm-002d (serialization `406d0f1b…` reproduced) |
| Dataset | asm-002e 0.1.0, regenerated on the Mac at seal `7de9e157`; episodes `75d355b5…` (matches the cloud seal), 3 families × 50 streams × 20 turns, all test |
| Reference statistics | asm-002d train, refit on the Mac: `3cda06cd…` (matches the pinned hash) |
| Code | `tools/asm_run4_rollout.py` 0.1.0 and `tools/asm_rollout_harness.py` 0.1.0 at `7ff86d18` |
| Outputs (Mac, outside Git) | `~/dev/aurora-asm-data/asm-run4-eval-002e/`: predictions `9810db26…`, rollouts `8f8a9370…`, counterfactual teacher `3c33e74b…`, evaluation report `633fc1bb…` |
| Wall clock | regenerate 273 s, refit 7 s, run-4 inference 16 s, scoring 16 s |

Each command ran once; nothing was re-scored after a result was seen.

## 2. G3 (one-step, metric 0.2.0): PASSED on all three unseen families

| Metric (test, 3,000 episodes) | Run 4 | Best baseline | Bar |
| --- | --- | --- | --- |
| State MAE | **0.004880** | 0.007731 (persistence) | ≤ 0.007344 |
| Event Brier skill | **0.11825** | Brier 0.10044 (empirical, frozen reference) | ≥ 0.03 |
| Event micro-F1 | **0.823849** | 0.799602 (empirical) | ≥ best |
| Invalid transition rate | 0.0 | — | ≤ 0.01 |

The SCN-0010 pass (run 4: 37% better than persistence on state, Brier skill 0.119) holds on three families the model
never saw: 37% better than persistence on state, Brier skill 0.118.

## 3. G4 (20-step self-fed rollout, metric 0.3.0): FAILED

| Check | Result | Pass? |
| --- | --- | --- |
| State MAE h=1 / 5 / 10 ≤ 0.95 × best | 0.008819 / 0.025436 / 0.044915 vs 0.025144 / 0.060743 / 0.074068 | yes |
| State MAE h=20 ≤ best | 0.096098 vs 0.078865 | **no** |
| Event Brier skill, mean steps 1–10 ≥ 0.03 | −0.033172 | **no** |
| Event Brier skill ≥ 0 at every horizon | −0.0249 (h1), −0.0597 (h5), −0.0256 (h10), −0.1326 (h20) | **no** |
| Invalid transition rate ≤ 0.01 every step | 0.0 | yes |
| Invariant violation rate ≤ 0.01 every step | 1.0 from step 2 on | **no** |

The three families behave alike (h20 state MAE 0.0978 / 0.0948 / 0.0957), so this is a model property, not a family draw.

## 4. Why it fails (diagnosis from the outputs; no extra runs)

1. **Unbounded drift on a saturating field.** Every invariant violation is `/factions/*/technology_level` (14,350 hits).
   The teacher clamps that field at 1.0 (asm-002e teacher range 0.5–1.0), but the run-4 residual keeps adding its
   learned increment, so rollouts pass 1.0 at step 2 and the state error grows roughly linearly. It beats the drift
   baseline to h=10 and loses by h=20.
2. **Events go stale when self-fed.** The odds head reads the previous turn's labels; in a rollout those are its own
   thresholded guesses, so its probabilities fall below the drift baseline's per-turn rates at every step.
3. **No intervention signal.** Run-1 features mark an intervention by truthiness, and the no-op record is truthy,
   so every turn looks like an intervention turn. Factual and counterfactual rollouts are identical: sign agreement
   0.0 over 119,131 scored leaves (reported, not gating).

## 5. Consequences

- G3 is now evidenced on four unseen families (SCN-0010 plus asm-002e). The one-step model is sound.
- G4 is not passed, so serving-design work stays locked (plan §3 rules).
- A run 5 aimed at G4 would need: bounds-aware state updates (clamp or saturating residual on bounded fields),
  an event head trained or calibrated for self-fed inputs (or one that does not read its own previous labels),
  and an intervention feature that distinguishes the no-op record. It needs a fresh held-out family and a new go;
  asm-002e is now seen. Queue item `aurora-llm-asm-run5-rollout-design`.
