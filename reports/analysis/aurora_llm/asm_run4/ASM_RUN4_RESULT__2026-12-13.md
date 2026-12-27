# ASM run 4 result (2026-12-13)

**Outcome: run 4 completed once and PASSED G3 (metric asm-eval-metrics/0.2.0).** This is the first ASM run to pass. State is 37% better than persistence, and the event head has Brier skill 0.119 (bar 0.03) with micro-F1 above the best baseline, on a fresh held-out family. The training flag is relocked to `false` in the same PR.

| Item | Value |
|---|---|
| Authorization | RULING-2026-12-13-ASM-RUN4-GO (owner go 2026-12-13 15:44:58Z, decision card); license RULING-2026-12-13-ASM-002D-LICENSE |
| Layer | L2 only (RULING-2026-12-13-AURORA-LLM-LAYERS); QSFE belief values stripped from inputs and outputs |
| Code | branch `claude/project-thread-300hdb` at b27ea43 (Codex review clean at b27ea43, after its P2 on event-head persistence was fixed) |
| Host | owner's Mac, arm64, CPU, Python 3.12.13, $0, 47.7 s wall clock |
| Dataset | asm.dataset.asm-002d 0.1.0, manifest ca406eab…; sealed at 7fd8b7a; regenerated on the Mac at the same commit, and the episodes (978ab7b2…), splits and event-odds (ab1565ec…) hashes match the seal |
| Model | state: asm-run2-gated-residual/0.1.0, alpha 1000; events: asm-run4-event-head/0.1.0 (ridge on K=32 replicate-rollout odds), alpha 100, threshold 0.45 (both chosen on validation) |
| Receipts | `provenance.json`, `evaluation_report.json`, `gates.json` (byte-identical to the run outputs) |
| Not in Git | `checkpoint.npz`, `event_head.npz`, `predictions.jsonl`: owner data home only (TR-10) |

## G3 on the test split (SCN-0010 family, 1,000 episodes)

| Metric | Run 4 | Best baseline | Bar | Result |
|---|---|---|---|---|
| State MAE | 0.004873 | 0.007709 (persistence) | ≤ 0.007324 | pass (36.8% better) |
| Event Brier | 0.089961 | 0.102170 (empirical frequency) | skill ≥ 0.03 | pass (skill 0.119) |
| Event micro-F1 | 0.820960 | 0.795171 (empirical frequency) | ≥ 0.795171 | pass (+0.026) |
| Invalid transition rate | 0.0 | 0.0 | ≤ 0.01 | pass |

Validation (SCN-0004): state MAE 0.004677 vs persistence 0.007559; event Brier 0.084382 vs 0.096329 (skill 0.124); event F1 0.829840 vs 0.807515.

The teacher-odds ceiling on SCN-0010 was Brier skill 0.145 (trial receipt), so the head recovers about 82% of what perfect replicate odds would give.

## Four runs side by side (each on its own fresh test family)

| Run | Test family | State MAE vs persistence | Events vs best baseline | G3 |
|---|---|---|---|---|
| 1 | SCN-0307 | 0.0241 vs 0.0078 (worse) | F1 0.7767 vs 0.7988 | fail |
| 2 | SCN-0009 | 0.0056 vs 0.0078 (28% better) | F1 0.8072 vs 0.8140 | fail (events) |
| 3 | SCN-0006 | 0.0065 vs 0.0076 (15% better) | F1 0.8267 vs 0.8229 | fail (events) |
| 4 | SCN-0010 | 0.0049 vs 0.0077 (37% better) | Brier skill 0.119; F1 0.8210 vs 0.7952 | **pass** |

Runs 1 to 3 were judged by metric 0.1.x (F1 margin +0.02); run 4 by metric 0.2.0 (RULING-2026-12-13-ASM-G3-EVENT-METRIC), predeclared before the run.

## Reading (INFERRED)

- More data (50 world seeds per family, 13 families) plus probability targets were what the event side needed; the state model also improved with volume (alpha moved to 1000).
- Belief stripping cost nothing on state: the L2-only model beats runs 2 and 3.
- `provenance.json` → `alpha_sweep` shows a constant validation event Brier of 0.132628. That sweep scores the state alpha with hard event labels only; it does not affect selection (state alpha is chosen on state MAE) or the G3 result, which uses the head's probabilities.

## Hashes (run outputs)

| File | sha256 |
|---|---|
| provenance.json | d2a1ee427db330251cf5c0fdc818392807f3b3c4fa6cbed65e781f1c7da1d0a4 |
| evaluation_report.json | ecb5579f174351614ce9c459e7fdc749a25c1e39f61c9e9bbc4bef1c6054ac17 |
| gates.json | 25440657baf187c6f956b832c822b1bec7b3376066c57cb73b093272eef37087 |
| checkpoint.npz | 775c644dfd7a4522dde8cbf1b9838752de8f42c0d3d6f4e86ee5e7c01f825336 |
| event_head.npz | 49240c3c69b0a1cf0d8fe66010539f0a39c9393ce7e4cf4573081f958fd04812 |
| predictions.jsonl | 26e69e5f0f85012400a3da83aa049f455b4626ef47d76540a231238a9f53195a |

## Notes

- `evaluation_report.json` carries `"training_authorized": false`. That field is a constant in the harness, not the guard result; the guard passed (see `provenance.json` → `authorization`).
- The Mac-regenerated traces differ from the Linux seal again (episodes, splits and odds are identical); traces are not a model input. Queue item `aurora-llm-asm-trace-determinism`.
- A G3 pass does not authorize deployment, release, or promotion: learner output carries simulation authority and is never canon (ASM-INV-011). Public release stays out of scope.
- SCN-0010 has now been seen. Any further run needs a new owner go and a fresh held-out family.
