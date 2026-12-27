# ASM run 3: go request (2026-12-12)

**Ask:** one owner decision covering (a) the ASM-002C license confirmation
(`ASM_002C_DISCLOSURE_REVIEW__2026-12-12.md` section 4) and (b) the go for one run of the run-3 model.

## Why run 3 looks like this

Run 2 passed G3 on state (28% better than persistence) and failed on events (F1 0.8072 against a bar of
0.8340; `asm_run2/ASM_RUN2_RESULT__2026-12-12.md`). The event diagnosis
(`asm_run2/ASM_RUN2_EVENT_DIAGNOSIS__2026-12-12.md`, label counts only) found that per-label hard gates chosen
on one validation family did not transfer. Run 3 keeps run 2's state model and replaces the event gates with a
count-based head: Markov rates pooled over all train families, pure turn rules, and one threshold chosen on
validation by micro-F1. Leave-one-family-out on asm-002b, that head beat the empirical baseline by +0.007 to
+0.048 (mean +0.026).

## Data

| Item | Value |
|---|---|
| Dataset | `asm.dataset.asm-002c` 0.1.0: 84 streams, 1,680 episodes; G0, G1, G1.5 passed; leakage check passed; G2 waits on (a) |
| Train | canonical + SCN-0805 + SCN-0903 + SCN-0307 + SCN-0009 (1,200 episodes) |
| Validation | SCN-0005 The Summit That Must Hold (240; used for choices in run 2 too) |
| Test | SCN-0006 The Infiltration Test (Core set, fresh, never used for any choice; 240) |
| Shard hashes (generated here at fc91d17, before the seal) | episodes b5c813f3…, splits a3dc6543… |

## Gate G3 on the test family (bars from the predeclared harness thresholds)

| Metric | Best baseline | Bar |
|---|---|---|
| State MAE | 0.007643 (persistence) | ≤ 0.007261 |
| Event micro-F1 | 0.822934 (empirical frequency) | ≥ 0.842934 |
| Invalid transitions | 0 | ≤ 1% |

Honest odds: the state side passed with a wide margin on run 2's test family. The event bar needs 2 points
over a frequency baseline that is stronger on SCN-0006 (0.823) than it was on SCN-0009 (0.814). In the
diagnosis, the new head cleared +0.02 on 4 of 6 held-out families. Passing is plausible, not assured.

## Model and compute

- State: `tools/asm_run2_model.py` (unchanged). Events: `tools/asm_run3_events.py` (asm-run3-event-head/0.1.0).
  Trainer: `tools/asm_run3_train.py` (asm-run3-trainer/0.1.0). Config: `catalog/asm_run3_config.json`.
- Alpha grid 1 … 100,000 on validation state MAE; event threshold from {0.30 … 0.50} on validation micro-F1.
  Deterministic, no random seed.
- Host: your Mac, CPU, under 10 seconds, $0. Outputs only in `~/dev/aurora-asm-data/asm-run3/`.

## On go

1. RULING recorded; G2 sealed by re-running the generator with `--licenses-ref` (about 4 minutes, here).
2. Shards regenerated on the Mac; episodes and splits verified against the sealed manifest there.
3. Same unlock pattern as runs 1 and 2: authorization record + transient contract flag on a branch, Codex
   review requested, one run from the branch head, receipts committed, flag relocked before merge.
