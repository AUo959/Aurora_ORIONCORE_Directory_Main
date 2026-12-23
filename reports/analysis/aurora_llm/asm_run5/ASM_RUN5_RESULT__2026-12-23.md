# ASM run 5: G3 passes on the fresh SCN-0708 family, G4 fails (2026-12-23)

Status: RECEIPT (queue item `aurora-llm-asm-run5-rollout-design`)
Authority: RULING-2026-12-23-ASM-RUN5-GO and RULING-2026-12-23-ASM-002F-LICENSE (Travis, one decision card,
2026-12-23 01:02:21 UTC). One training run plus its scoring, owner's Mac, CPU, $0.
Canon status: non-canonical; simulation authority only (ASM-INV-011). Layer: L2 only.
Relock: `first_slice.model_training_authorized` is back to `false` in the commit that adds this receipt.

## 1. What ran

| Item | Value |
| --- | --- |
| Host | Owner's Mac (Darwin arm64, Python 3.12.13, numpy 2.5.1), via Remote Control |
| Design | `ASM_RUN5_DESIGN__2026-12-21.md` (#372): run 4 plus three changes, nothing else |
| Training data | asm-002d 0.1.0, manifest `ca406eab…`; episodes `978ab7b2…`, splits `16c30019…`, odds `ab1565ec…` (all match the seal) |
| Test data | asm-002f 0.1.0 (SCN-0708), regenerated on the Mac at seal `8f44e08`; episodes `69d6053a…` and splits `2ff375d2…` match the cloud seal; traces differ (platform-scoped, known) |
| G4 reference | asm-002d train statistics `3cda06cd…` (matches the pinned hash, no refit) |
| Trainer | `tools/asm_run5_train.py` at `0511e10` (transient unlock), exit 0, 44 s |
| Rollout and scoring | `tools/asm_run5_rollout.py`, counterfactual teacher and `asm_rollout_harness.py score` at `b78a42f` (Codex P2 bounds fix; trainer code unchanged) |
| Outputs (Mac, outside Git) | checkpoint `015c5606…`, event head `47881d09…`, test predictions `a2ffaccd…`, rollouts `ae448756…`, counterfactual teacher `dee3f783…` |
| Committed receipts | `provenance.json`, `gates.json`, `evaluation_report.json`, `evaluation_002f/evaluation_report.json`, `evaluation_002f/runner_record.json` (sha256-verified against the Mac files) |

The trainer ran once. Scoring ran once, after the trainer, with no re-scoring after a result was seen.

## 2. G3 (one-step, metric 0.2.0)

| Split | State MAE vs best baseline | Event Brier skill | Micro-F1 vs best | Result |
| --- | --- | --- | --- | --- |
| Validation, SCN-0004 (stop rule) | 0.004597 vs 0.007559 | 0.1155 | 0.8285 vs 0.8075 | passed |
| Test, SCN-0010 (seen by run 4; reported, not gating) | 0.004796 vs 0.007709 | 0.1149 | 0.8211 vs 0.7952 | passed |
| **Test, SCN-0708 (fresh, gating)** | **0.004445 vs 0.007376** (40% better than persistence) | **0.1297** | **0.8327 vs 0.8128** | **passed** |

Invalid transition rate is 0.0 on every split.

## 3. G4 (20-step self-fed rollout, metric 0.3.0, SCN-0708, 50 streams): FAILED, 3 of 8 checks

| Check | Result | Pass? |
| --- | --- | --- |
| State MAE h=1 / 5 / 10 ≤ 0.95 × best | 0.008946 / 0.026591 / 0.047923 vs 0.024823 / 0.060699 / 0.070767 (ratios 0.36 / 0.44 / 0.68) | yes |
| State MAE h=20 ≤ best | 0.100681 vs 0.075864 (ratio 1.33) | **no** |
| Event Brier skill, mean steps 1–10 ≥ 0.03 | −0.026861 | **no** |
| Event Brier skill ≥ 0 at every horizon | positive only at step 2 (0.0036) | **no** |
| Invalid transition rate ≤ 0.01 every step | 0.0 | yes |
| Invariant violation rate ≤ 0.01 every step | 0.0 | yes |

Counterfactual sign agreement (reported, not gating): 0.138 over 39,668 leaves (run 4 on asm-002e: 0.0).

## 4. What the three changes did (against run 4 on asm-002e; different family, rough comparison)

1. **Bounds-aware increments worked.** Invariant violations went from 1.0 from step 2 on to 0.0 at every step. The
   drift baseline itself breaks the technology_level bound at step 20.
2. **The corrected intervention flag gives the model a signal.** Sign agreement rose from 0.0 to 0.138, still low.
3. **The state-only event head did not fix events.** Mean skill over steps 1–10 moved from −0.033 to −0.027. Skill is
   already −0.009 at step 1, where the input is the true initial state, so the gap is not only self-feeding error:
   the drift baseline's per-turn frequencies beat a head that reads state, flag and turn fraction.
4. **State error still grows about linearly** (≈0.005 per step), while the drift baseline levels off near 0.07. The
   residual's learned increments carry a bias that compounds, so it wins to h=10 and loses by h=20.

## 5. Consequences

- G3 on a fresh family is now shown twice (run 4 on SCN-0010, run 5 on SCN-0708). G4 is the open gate.
- SCN-0708 is now seen. A run 6 needs a fresh held-out family and a new owner go.
- Candidate run-6 design directions, all no-training work first:
  (a) blend the event head with the reference per-turn frequencies, with the blend weight chosen on validation;
  (b) shrink state increments toward the drift baseline as the horizon grows, or debias them on validation rollouts;
  (c) check whether the drift baseline's step-20 bound violation should count against the baseline in G4 (metric question,
  needs a predeclared change if adopted).

## 6. Post-run amendment: teacher report field (Codex P2, no data change)

The v2 teacher-report schema now admits `scenario_diversity.status = not_evaluated` on a passed G1.5 report only when
the report names `evaluation_only_reference`, so training reports still need diversity passed with at least two
effective families. The asm-002f report was regenerated at `e2d0d5e` to add that field. The regenerated report differs
from the sealed one only by `"evaluation_only_reference": "asm-002d"`. `splits.json` is byte-identical. The sealed manifest
(`6bfe0efd…`) and every score above are unchanged.
