# ASM run 2: go request (2026-12-12)

**Ask:** one owner decision covering (a) the ASM-002B license confirmation
(`ASM_002B_DISCLOSURE_REVIEW__2026-12-12.md` section 4) and (b) the go for one run of the run-2 model.

## Why run 2 looks like this

Run 1 failed G3 (`asm_run1/ASM_RUN1_RESULT__2026-12-12.md`). The diagnosis
(`asm_run1/ASM_RUN1_DIAGNOSIS__2026-12-12.md`) found it emitted an increment on every path and lost to
persistence even on fields that changed. Run 2 starts from persistence and learns only a correction,
gated per field group and per event label on the validation family.

## Data

| Item | Value |
|---|---|
| Dataset | `asm.dataset.asm-002b` 0.1.0: 72 streams, 1,440 episodes; G0, G1, G1.5 passed; leakage check passed; G2 waits on (a) |
| Train | canonical + SCN-0805 + SCN-0903 + SCN-0307 (960 episodes) |
| Validation | SCN-0005 The Summit That Must Hold (Core set, fresh; 240) |
| Test | SCN-0009 The Disaster With a Human Cause (Core set, fresh, never used for any choice; 240) |

## Gate G3 on the test family (bars from the predeclared harness thresholds)

| Metric | Best baseline | Bar |
|---|---|---|
| State MAE | 0.007815 (persistence) | ≤ 0.007424 |
| Event micro-F1 | 0.813953 (empirical frequency) | ≥ 0.833953 |
| Invalid transitions | 0 | ≤ 1% |

Honest odds: the state bar is reachable only if the correction beats persistence by 5% on a family it
has not seen; the event bar needs about 2 points over the frequency baseline. Passing is not assured.
A failed G3 is still a recorded result and costs nothing but the run.

## Model and compute

- `tools/asm_run2_model.py` + `tools/asm_run2_train.py` (gated-residual/0.1.0), same serializer as run 1.
- Alpha grid 1 … 100,000 and every gate chosen on validation only. Deterministic, no random seed.
- Host: your Mac, CPU, about 30 seconds, $0. Outputs only in `~/dev/aurora-asm-data/asm-run2/`.

## On go

1. RULING recorded; G2 sealed by re-running the generator with `--licenses-ref` (about 4 minutes, here).
2. Sealed shards copied to the Mac data home; hashes verified there.
3. Same unlock pattern as run 1: authorization record + transient contract flag on a branch, Codex review
   requested, one run from the branch head, receipts committed, flag relocked before merge.
