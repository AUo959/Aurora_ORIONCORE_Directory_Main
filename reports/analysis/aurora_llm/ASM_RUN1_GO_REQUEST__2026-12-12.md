# ASM run 1: package (TR-12) and go request (TR-13)

Station assignment: Emily Roberts (ORION.ENTITY.0013) via OPPY (ORION.ENTITY.0045)

- Recorded: 2026-12-12, Claude Code (project thread "Get the Aurora LLM ready to train")
- Status: **package ready; run NOT authorized.** This file is the evidence for the owner's go.
- Config: `catalog/asm_run1_config.json`. Code: `tools/asm_run1_features.py`, `tools/asm_run1_train.py`.
  Provenance template: `ASM_RUN1_PROVENANCE_TEMPLATE.json`.

## 1. Gate evidence (TR-01 to TR-12)

| Gate | State | Evidence |
| --- | --- | --- |
| TR-01 contract conformance (G0) | met | `tests/test_aurora_state_model_contract.py` |
| TR-02, TR-03 world and epistemic teachers | met | ORIONCORE #173, #178; CloudBank #1763, #1780 |
| TR-04 semantic validator | met | `tools/asm_episode_validator.py`; 0 rejections on 960 records |
| TR-05, TR-06 generation and replay (G1) | met | ASM-001 and ASM-002A receipts; 48/48 streams `byte_stable` |
| TR-07 teacher sufficiency (G1.5) | met | `ASM_002A_GENERATION_RECEIPT__2026-12-12.md`: 4 effective families, peak spread 0.117 |
| TR-08 scenario families | met | `asm_scenario_families.py` (generator choices, not canon) |
| TR-09 sealed dataset (G2) | met | `asm_002a/dataset_manifest.json` `status: frozen`; RULING-2026-12-12-ASM-002A-LICENSE |
| TR-10 data home | met | `~/dev/aurora-asm-data/` on the owner's Mac, hashes verified |
| TR-11 eval harness, predeclared G3 | met | `tools/asm_eval_harness.py`, metrics `asm-eval-metrics/0.1.1`, `asm_002a/baseline_report.json` |
| TR-12 run-1 package | met | this file, the config, serializer, trainer and template |
| TR-13 owner go | **owner** | requested below |

## 2. What run 1 is

| Item | Value |
| --- | --- |
| Dataset | `asm.dataset.asm-002a` 0.1.0, 960 records; train 480 (canonical + SCN-0805), validation 240 (SCN-0903), test 240 (SCN-0307) |
| Model | Multi-output ridge regression (closed form, standardized features, unpenalized intercept). Deterministic, no random seed |
| Inputs (503 columns) | Current state's numeric leaves; the previous turn's increments, event labels and belief deltas in the same stream; intervention flag; turn fraction |
| Targets (253 columns) | Minimum run-1 targets only: state increments, event labels (threshold 0.5), belief deltas |
| Observer | Privileged world model (decision D2); no epistemic trace input |
| Selection | Ridge strength from {0.1, 1, 10, 100, 1000}, chosen on validation state MAE. Test is scored once |
| Size | About 127,000 weights |
| Pass bar (G3, on the held-out test family) | State MAE ≤ 0.00742, event micro-F1 ≥ 0.8188, invalid transitions ≤ 1% |

The serializer was checked on the sealed shard without fitting anything. It is deterministic, and
the serialization hash is `f6ba1cde0e8f701953516b164d57217bdf5814552bd95ac28587d18ce655ed9b`.

## 3. Host and cost

| Item | Value |
| --- | --- |
| Host | Owner's Mac, CPU only, from the data home. The code needs Python 3.9+ and numpy |
| Measured compute | The fit and prediction, sized like run 1 (all 5 ridge strengths plus the final fit), took 0.08 s on random arrays of the same shape. No ASM data was used. With serialization and scoring, the whole run should take under 30 seconds |
| Cost | $0. No cloud, no accelerator and no paid API |
| Outputs | `checkpoint.npz`, `predictions.jsonl`, `evaluation_report.json` and `provenance.json` in `~/dev/aurora-asm-data/asm-run1/`. Afterwards, the provenance record and the evaluation report (no weights) are committed to `asm_run1/` |

## 4. Safeguards built into the trainer

- It refuses to fit unless the contract flag `first_slice.model_training_authorized` is `true`.
  The flag is `false` today; tested.
- It refuses to fit unless there is an authorization record that names this `run_id`, this
  `dataset_id` and the exact manifest sha256, along with the owner's ruling. Tested.
- It refuses a manifest that is not frozen, a shard or split file whose hash doesn't match, and
  any output directory inside the repository.
- The output has `simulation` authority, is never canon (ASM-INV-011) and is not eligible for
  release.

## 5. What happens on a go

1. The go is recorded as a RULING, and a training issue is opened in ORIONCORE (charter section 3.1).
2. A small PR adds the authorization record and sets `first_slice.model_training_authorized` to
   `true`. That is a contract change, so Codex review is mandatory.
3. Run 1 runs on the Mac through a Remote Control session. If G3 passes or fails, the result is
   committed either way. A failed G3 is a valid outcome and stops multi-step work (contract G3
   unlocks multi-step training).
4. The flag goes back to `false` after the run, so each later run needs its own go.
