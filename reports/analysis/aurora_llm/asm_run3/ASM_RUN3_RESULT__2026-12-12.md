# ASM run 3 result (2026-12-12)

**Outcome: run 3 completed once and FAILED G3 on event F1 again.** State passes (15% better than persistence on a fresh family). Events beat the best baseline by only +0.0037 against a required +0.02. The training flag is relocked to `false` in the same PR.

| Item | Value |
|---|---|
| Authorization | RULING-2026-12-12-ASM-RUN3-GO (owner go 21:16:38Z, decision card); license RULING-2026-12-12-ASM-002C-LICENSE; Codex review of the unlock waived by the owner on 2026-12-13 at 02:24:53Z (Codex usage limit) |
| Code | branch `claude/project-thread-300hdb` at 0145d002 (run-3 code reviewed clean by Codex at f88ac09) |
| Host | owner's Mac, arm64, CPU, Python 3.12.13, $0, 4.6 s wall clock |
| Dataset | asm.dataset.asm-002c 0.1.0, manifest 49256742…; regenerated on the Mac at a091349, and the episodes and splits hashes match the seal |
| Model | state: asm-run2-gated-residual/0.1.0, alpha 100; events: asm-run3-event-head/0.1.0, threshold 0.5 (chosen on validation) |
| Receipts | `provenance.json`, `evaluation_report.json`, `gates.json` (byte-identical to the run outputs) |
| Not in Git | `checkpoint.npz` (c1391799…), `predictions.jsonl` (ed056cb4…), `diagnostics.json` (d33677d1…): owner data home only (TR-10) |

## G3 on the test split (SCN-0006 family, 240 episodes)

| Metric | Run 3 | Best baseline | Bar | Result |
|---|---|---|---|---|
| State MAE | 0.006488 | 0.007643 (persistence) | ≤ 0.007261 | pass (15.1% better) |
| Event micro-F1 | 0.826667 | 0.822934 (empirical frequency) | ≥ 0.842934 | **fail** (+0.0037) |
| Invalid transition rate | 0.0 | 0.0 | ≤ 0.01 | pass |

Validation (SCN-0005): state MAE 0.006651 vs persistence 0.008788; event F1 0.820350 vs empirical 0.798030 (+0.022). As in run 2, the event lead on validation did not carry over to the test family.

## Three runs side by side (each on its own fresh test family)

| Run | Test family | State MAE vs persistence | Event F1 vs best baseline | G3 |
|---|---|---|---|---|
| 1 | SCN-0307 | 0.0241 vs 0.0078 (worse) | 0.7767 vs 0.7988 | fail |
| 2 | SCN-0009 | 0.0056 vs 0.0078 (28% better) | 0.8072 vs 0.8140 | fail (events) |
| 3 | SCN-0006 | 0.0065 vs 0.0076 (15% better) | 0.8267 vs 0.8229 | fail (events) |

## Reading (INFERRED, not yet tested)

- The state model now passes reliably on unseen families. Events are the only remaining G3 blocker.
- Count statistics alone (previous label, turn) add about +0.004 to +0.03 over the frequency baseline, depending on the family. The leave-one-out estimate of +0.026 was optimistic for SCN-0006.
- The threshold chosen on validation (0.5) was the highest in the grid. That makes the head conservative and close to the frequency baseline's majority rule.
- Getting a further +0.016 is likely to need state-conditioned event prediction (for example, conflicts active, stability falling), which is a learned model and would need a run.
- Candidate next steps, no run needed: per-label errors on the SCN-0006 test predictions (on the Mac), and a look at which state features co-occur with the noisy labels on train data only.

## Hashes (run outputs)

| File | sha256 |
|---|---|
| provenance.json | e1bc9dfec7010055b6532966948dcc6effa6d1985bf74c3a26e7680c5160cbc5 |
| evaluation_report.json | 88e86ddf1dbe0898e4bbe7e5d4576e530da66cc1d255b0d8a6131cdd5b7cd7a4 |
| gates.json | c2525a8bfda307e009cf0ab976a7d139049f7c00fa9406a0ee6e18bd2f53252f |
| checkpoint.npz | c1391799c4c4b515f0c53dbd06bd734d7657aad74b727fdb6542a3b058188906 |
| predictions.jsonl | ed056cb476461d0247a620b45aead6e6a85b859369ad159ecf45df6668e5ca03 |
| diagnostics.json | d33677d1e99d90c886c6df8a1a728dabc0a1e51b3aaf10304ed940662d81314e |

## Notes

- `evaluation_report.json` carries `"training_authorized": false`. That field is a constant in the harness, not the guard result; the guard passed (see `provenance.json` → `authorization`).
- `provenance.json` → `model_version` names the state model (run 2's). The event head version is recorded separately as `event_head_version`.
- The traces regenerated on the Mac differ from the Linux seal (episodes and splits are identical), as they did for asm-002b. Queue item `aurora-llm-asm-trace-determinism`.
- SCN-0006 has now been seen. Any further run needs a new owner go and a fresh held-out family.
