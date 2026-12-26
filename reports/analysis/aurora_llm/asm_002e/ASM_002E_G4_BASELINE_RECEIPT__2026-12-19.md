# ASM-002E generation and G4 baseline receipt (2026-12-19)

Status: RECEIPT (queue items `aurora-llm-asm-g4-rollout-harness`, `aurora-llm-asm-002e-fresh-families`)
Canon status: non-canonical operating record; simulation authority only. Layer: L2 only.
Authorizes: nothing. No model was run. `first_slice.model_training_authorized` stays `false`.

## 1. asm-002e (evaluation-only, three unseen Core-set families)

| Item | Value |
| --- | --- |
| Grid / seal commit | `asm-002e` 0.1.0 at root `7de9e157`, CloudBank QSFE at pin `33b78102`, `generator_paths_clean: true` |
| Families (all `test`) | `l2.scn-0002.contested-claim`, `l2.scn-0007.heist-of-meaning`, `l2.scn-0008.untrusted-messenger` |
| Excluded | SCN-0001: all knobs full-range spans, compiles to the identity, equal to the `gumas_canonical_v1` training world |
| Streams / episodes | 150 streams (50 world seeds 10000–10049 each, epistemic seed 2201, mask-full) / 3,000 episodes |
| episodes.jsonl | `75d355b50c318f312994fd68661cd5bc563d9406e59b88a97b33337f514ce67d` |
| traces.jsonl | `490def148cfcb52da478b05f3c56a35cdbb963fbb8d15d412622267f4723c7c5` |
| splits.json | `3ad5cf2cb59d55ff2bd447c85ea92ef523687ca329d2d1366598eec514599a80` (leakage check passed) |
| Gates | G0, G1, G1.5 and G2 passed. G2 was resealed at `7de9e157` with `--licenses-ref` after RULING-2026-12-19-ASM-002E-LICENSE; shard hashes unchanged |
| Counterfactual teacher (`asm_counterfactual_teacher.py`) | 3,000 states, sha `3c33e74b…`; every stream first diverges at turn 5 (the scheduled mediation) |

Generated in the cloud because the Mac was offline. Shards are not committed. Episodes are byte-identical across
platforms (asm-002b finding), so the Mac regenerates them at `7de9e157` before step C and checks the hashes above.

## 2. Frozen G4/G3 reference statistics

- Fitted with `tools/asm_rollout_harness.py fit-reference` on the **asm-002d train split** (episodes `978ab7b2…`,
  regenerated in the cloud at seal `7fd8b7af` and matching the sealed hash; splits `16c30019…`).
- **Pinned sha256: `3cda06cd41e9d26db522d1f85fb3fb5181de766bdff74d10f03d1cf8c5e8506a`.** The file stays outside Git;
  the fit is deterministic, so the Mac reproduces it from its own asm-002d shard and must get the same hash.

## 3. Baselines on asm-002e test (`g4_baseline_report.json`)

G3 one-step (metric 0.2.0, empirical baseline from the frozen statistics): persistence state MAE 0.007731,
empirical Brier 0.10044, best micro-F1 0.799602 (empirical).

G4 best baseline (empirical drift wins every gated metric at every horizon):

| Horizon | Best state MAE | Candidate bar | Best Brier | Persistence state MAE |
| --- | --- | --- | --- | --- |
| h=1 | 0.025144 | ≤ 0.023887 | 0.075279 | 0.036230 |
| h=5 | 0.060743 | ≤ 0.057706 | 0.092794 | 0.118813 |
| h=10 | 0.074068 | ≤ 0.070365 | 0.076214 | 0.191342 |
| h=20 | 0.078865 | ≤ 0.078865 | 0.093476 | 0.284992 |

Plus: Brier skill ≥ 0.03 averaged over steps 1–10, ≥ 0 at each horizon, invalid and invariant rates ≤ 0.01 at
every step. The drift baseline itself leaves [0,1] by step 20 (invariant rate 1.0); baselines are not gated on it.

## 4. Next

Step C (score the frozen run-4 checkpoint on asm-002e, inference only, on the Mac) has the owner's go
(RULING-2026-12-19-ASM-RUN4-EVAL-GO) and waits on the Mac being online. It also needs a rollout runner for the run-4 model that reads only
`asm_rollout_harness.py inputs` output; that runner is written with step C, not here.
