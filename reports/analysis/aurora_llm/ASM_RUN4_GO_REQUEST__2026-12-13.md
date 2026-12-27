# ASM run 4: go request (2026-12-13)

Station assignment: Emily Roberts (ORION.ENTITY.0013) via OPPY (ORION.ENTITY.0045)

**Ask:** confirm the ASM-002D license (`ASM_002D_DISCLOSURE_REVIEW__2026-12-13.md`) and give the go for one run-4 training run on the Mac.

## What run 4 is

| Item | Value |
|---|---|
| Layer | L2 only (RULING-2026-12-13-AURORA-LLM-LAYERS); belief values stripped from inputs and outputs |
| Dataset | `asm.dataset.asm-002d` 0.1.0: 13 L2 families × 50 world seeds × 20 turns = 13,000 episodes |
| Split | 11 families train (canonical, SCN-0805, 0903, 0307, 0005, 0009, 0006, 0003, 0011, 0012, 0013); SCN-0004 validation; **SCN-0010 test (never scored)** |
| Event-odds sidecar | 32 replicate rollouts per episode, 13,000 records, keyed by episode id |
| Model | Run 2's state model; ridge event head fitted to the odds (`tools/asm_run4_train.py`) |
| Gate | Metric 0.2.0 on test: state MAE ≤ 0.95 × best baseline; event Brier skill ≥ 0.03; F1 not below best baseline; invalid ≤ 1% |
| Host and cost | Owner's Mac, CPU, about 1 minute, $0 |

## Trial generation evidence (cloud, 2026-12-13, receipts in `asm_002d/`)

- Gates: G0 passed, G1 passed, G1.5 passed, and the leakage check passed. G2 is not run yet: it needs the license confirmation, and the dataset is then re-sealed.
- The event-odds sidecar covers all 13,000 episodes (odds sha256 `ab1565ec…` for this trial).
- Baselines on test (SCN-0010):

| Baseline | State MAE | Event F1 | Event Brier |
|---|---|---|---|
| empirical_frequency | 0.011153 | 0.795171 | 0.102170 |
| persistence | 0.007709 | 0.726441 | 0.195682 |
| no_change | 0.015222 | 0 | 0.367091 |

- Bars this gives: state MAE ≤ 0.007324, Brier ≤ 0.099105, F1 ≥ 0.795171.
- Ceiling check: the simulator's own replicate odds (the teacher, not a model) score a Brier skill of 0.133 on SCN-0004 and 0.145 on SCN-0010 against the train-rate baseline. A 0.03 bar is therefore reachable in principle.
  - This check looked at the realized test labels through the teacher odds only. No model was fitted or scored.
  - The bar was committed before this check (PR 229).

## Steps after a go

1. Record the ruling and confirm the disclosure review.
2. Re-seal with `--licenses-ref`, then regenerate the shard and the odds on the Mac at the seal commit and verify the hashes.
3. Commit the authorization record and flip the contract flag on the branch only.
4. Run once from the branch head.
5. Commit receipts byte-identical to the run outputs, then relock before merge.

## Owner answer

RULING-2026-12-13-ASM-RUN4-GO: Travis (AUo959) chose "Confirm license and go for run 4" on the decision
card "Confirm the new data's license and go for training run 4?" on 2026-12-13 at 15:44:58 UTC (project
thread "Get the Aurora LLM ready to train"). It authorizes one run 4 on the Mac with the package above.
The same answer is the license confirmation RULING-2026-12-13-ASM-002D-LICENSE.
