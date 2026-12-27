# ASM run 2 result (2026-12-12)

**Outcome: run 2 completed once and FAILED G3 on event F1 only.** State error passes with a wide margin (about 28% better than persistence). The training flag is relocked to `false` in the same PR.

| Item | Value |
|---|---|
| Authorization | RULING-2026-12-12-ASM-RUN2-GO (owner go 20:33:59Z, decision card); data license RULING-2026-12-12-ASM-002B-LICENSE |
| Code | branch `claude/project-thread-300hdb` at 2b890dfa (Codex review clean at this head) |
| Host | owner's Mac, arm64, CPU, Python 3.12.13, $0, 4.0 s wall clock |
| Dataset | asm.dataset.asm-002b 0.1.0, manifest c131a3f3…; episodes and splits re-verified against the committed manifest before the run |
| Model | asm-run2-gated-residual/0.1.0: persistence plus a ridge correction, gated per field group and per event label on validation; alpha = 1000 |
| Receipts | `provenance.json`, `evaluation_report.json`, `gates.json` (byte-identical to the run outputs; sha256 below) |
| Not in Git | `checkpoint.npz` (8f27e5a2…), `predictions.jsonl` (1664fac6…), `diagnostics.json` (d7408b5b…): owner data home only (TR-10) |

## G3 on the test split (SCN-0009 family, 240 episodes)

| Metric | Run 2 | Best baseline | Bar | Result |
|---|---|---|---|---|
| State MAE | 0.005614 | 0.007815 (persistence) | ≤ 0.007424 | pass (28.2% better) |
| Event micro-F1 | 0.807249 | 0.813953 (empirical frequency) | ≥ 0.833953 | **fail** (0.0067 below baseline) |
| Invalid transition rate | 0.0 | 0.0 | ≤ 0.01 | pass |

Validation (SCN-0005): state MAE 0.006729 vs persistence 0.008788; event F1 0.822764 vs empirical 0.79803. The event lead on validation did not transfer to the test family.

## Diagnostics (asm-run-diagnostics/0.1.1, no fitting)

| Split | Predictor | State MAE | Changed leaves | Unchanged leaves |
|---|---|---|---|---|
| test | run 2 | 0.005614 | 0.004665 | 0.000949 |
| test | persistence | 0.007815 | 0.006728 | 0.001086 |
| test | empirical frequency | 0.011116 | 0.007363 | 0.003753 |
| validation | run 2 | 0.006729 | 0.005432 | 0.001296 |
| validation | persistence | 0.008788 | 0.007442 | 0.001347 |

Run 2 emits about 33 ops per episode on test (true mean 95.3), against 198 for run 1. The over-emission found in the run-1 diagnosis is gone.

## Run 1 vs run 2 (test split)

| Metric | Run 1 | Run 2 | Bar |
|---|---|---|---|
| State MAE | 0.0241 (fail) | 0.005614 (pass) | ≤ 5% under best baseline |
| Event micro-F1 | 0.7767 (fail) | 0.8072 (fail) | ≥ best baseline + 0.02 |

Run 1 and run 2 use different test families (SCN-0307 vs SCN-0009), so the comparison is directional only.

## Reading (INFERRED, not yet tested)

- The state side of the design works: gating a residual on persistence beats persistence on a family the model never saw.
- Event labels are the remaining gap. Eight labels are gated to a fixed `always` or `never` from validation; those choices are brittle when label base rates shift between families. The empirical-frequency baseline already uses per-family-agnostic rates and wins by a small margin.
- Candidate next step (no run needed): per-label error breakdown on the saved test predictions, and a label head that blends empirical frequency with persistence instead of hard gates. Judged on a third fresh held-out family, since SCN-0009 has now been seen.

## Hashes (run outputs)

| File | sha256 |
|---|---|
| provenance.json | 8955cfba5858cfadc8a6475d8446f855c96fe273c36dbcb6e19f880c148bfcd3 |
| evaluation_report.json | 04161403b2dd623c8dd998289e423ec24e4f94620e53229367515f2f87a2f71e |
| gates.json | de59b9bdefea5dab6186e6b46cfdc69df80ab6ea2e947d8a9fa735aec0da9ce8 |
| checkpoint.npz | 8f27e5a2fe0ede84f974444513ea35c663240250a577f3736972f29b421436b7 |
| predictions.jsonl | 1664fac6bc12c77123f67b46adec65e4d5efc37684b8149ab356bd366f966741 |
| diagnostics.json | d7408b5bfa6fc62f8e238b46ed9d86d88c267471beb26db5d6156f7b5a283137 |

## Notes

- `evaluation_report.json` carries `"training_authorized": false`; that field is a constant in the harness, not the guard result. The guard passed (see `provenance.json` → `authorization`).
- The asm-002b traces regenerated on the Mac differ from the sealed traces shard (episodes and splits are byte-identical). The trainer reads only episodes and splits, so the run is unaffected; cross-platform trace determinism is queued as a follow-up.
- Any further run needs a new owner go and a fresh held-out family.
