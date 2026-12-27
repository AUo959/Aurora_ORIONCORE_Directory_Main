# ASM run 1 result (2026-12-12)

**Outcome: run 1 completed once and FAILED the G3 baseline-utility gate.** The training flag is relocked to `false` in the same PR.

| Item | Value |
|---|---|
| Authorization | RULING-2026-12-12-ASM-RUN1-GO (owner go 19:53:09Z, issue #211); Codex review of the unlock waived by the owner at 20:04:00Z (Codex usage limit) |
| Code | branch `claude/project-thread-300hdb` at 9085d8cfe482aa0c8d87431ab013ba934660961f |
| Host | owner's Mac, arm64, CPU, Python 3.12.13, numpy 2.5.1, $0, 2.8 s wall clock |
| Dataset | asm.dataset.asm-002a 0.1.0, manifest 442ce6d1…, shard hashes re-verified before the run |
| Model | multi-output ridge, alpha selected on validation = 1000 (top of grid) |
| Receipts | `provenance.json`, `evaluation_report.json` (byte-identical to the run outputs; sha256 in provenance) |
| Not in Git | `checkpoint.npz` (2fa1ef07…), `predictions.jsonl` (add05ed2…): owner data home only (TR-10) |

## G3 on the test split (SCN-0307 family, 240 episodes)

| Metric | Run 1 | Best baseline | Bar | Result |
|---|---|---|---|---|
| State MAE | 0.0241 | 0.007806 (persistence) | ≤ 0.00742 | fail (worse than no-change 0.017989) |
| Event micro-F1 | 0.7767 | 0.7988 (empirical frequency) | ≥ 0.8188 | fail |
| Invalid transition rate | 0.0 | 0.0 | ≤ 0.01 | pass |

Validation (SCN-0903): candidate state MAE 0.012266 vs persistence 0.007537.

## Reading (INFERRED, not yet tested)

- Out-of-family transfer is weak: train covers two families, and state error doubles from validation to test.
- The alpha sweep was still improving at the top of the grid, but validation error stayed well above persistence, so a wider grid alone is unlikely to pass.
- Candidate next design: predict a residual on top of persistence instead of the full delta; diagnose which state leaves drive the error from the saved predictions first.

## Notes

- `evaluation_report.json` carries `"training_authorized": false`; that field is a constant in `tools/asm_eval_harness.py`, not the guard result. The guard passed (see `provenance.json` → `authorization`).
- `probability_mae` 0.333333 for the candidate is not meaningful: the ridge model emits no probability targets.
- The test split has now been seen. Run 2 should be judged on a fresh held-out family. Any further run needs a new owner go.
