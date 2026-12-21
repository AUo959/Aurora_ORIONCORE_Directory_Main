# ASM training-readiness gates (path to the first authorized training run)

Station assignment: Emily Roberts (ORION.ENTITY.0013) via OPPY (ORION.ENTITY.0045)

- Track: T2 Aurora State Model (with T3 mapped onto it, charter section 1)
- Recorded: 2026-12-12, Claude Code (project thread "Get the Aurora LLM ready to train")
- Root revision read: `a2dfa1e` (main). CloudBank pin: `33b78102`.
- Machine-readable twin: `catalog/aurora_llm_program.json → training_readiness`
- Owner clarification recorded: OC-2026-12-12 (section 1)

## 1. Why this receipt exists

The charter said "Training is not authorized." On 2026-12-12 Travis clarified
what that rule means, in the project thread:

> "training is only not authorized before we have the prerequisite capability. I am eager to start training"

So the rule is a **prerequisite gate**, not a standing prohibition. This
receipt lists the prerequisites, their state with evidence, and the order to
close them. Training stays an owner gate (charter section 5): each run still
needs Travis's explicit go, given with the gate evidence, the compute host and
the cost in front of him. Nothing here authorizes a run.

## 2. Gate list

State: **met**, **partial**, **missing**, or **owner** (only Travis can close it).

| ID | Prerequisite | Contract link | State | Evidence |
| --- | --- | --- | --- | --- |
| TR-01 | Contract conformance | G0 | met | `tests/test_aurora_state_model_contract.py`; contract v0.2 (ORIONCORE #170) |
| TR-02 | World teacher adapter | ASM-002 | met | `GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/asm_world_adapter.py` (ORIONCORE #173) |
| TR-03 | Epistemic teacher export and bridge | ASM-003 | met | CloudBank #1763, #1780; root `asm_qsfe_bridge.py` (#178); live CI tests after repin #180 |
| TR-04 | Semantic episode validator (review finding f4) | ASM-005 | met | `tools/asm_episode_validator.py`, codes ASM-V001..V007 and V101..V102; 0 rejections on the ASM-001 grid (`ASM_001_GENERATION_RECEIPT__2026-12-12.md`). CanonRec adoption stays under ASM-005 |
| TR-05 | ASM-001 generation: 12 episodes (2 world seeds × 2 epistemic seeds × 3 masks, 20 turns), traces, manifest, replay receipts, validation report | ASM-001, spec §16 | met | `asm_001_generator.py`; 240/240 episodes and traces schema-valid; manifest and receipts in `asm_001/` (`ASM_001_GENERATION_RECEIPT__2026-12-12.md`) |
| TR-06 | Generator reproducibility over the full grid | G1 | met | 12/12 streams `byte_stable` (`ASM_001_GENERATION_RECEIPT__2026-12-12.md`) |
| TR-07 | G1.5 teacher sufficiency **passed** on the dataset proposed for training, against thresholds predeclared before evaluation | G1.5 (implementation plan Phase 4 entry; spec §17) | met | ASM-001 failed on diversity only (1 family). ASM-002A, the dataset proposed for training, **passed** on the same predeclared thresholds: conditional entropy 0.4547, peak spread 0.1169, 4 effective families (`ASM_002A_GENERATION_RECEIPT__2026-12-12.md`) |
| TR-08 | At least two effective scenario families | ASM-002A | met | `asm_scenario_families.py` compiles SCN-0805, SCN-0903 and SCN-0307 (labeled `generator_choice_not_canon`); 4 effective families (`ASM_002A_GENERATION_RECEIPT__2026-12-12.md`) |
| TR-09 | Dataset integrity: family-grouped split, hashes, classification and disclosure review, sealed frozen manifest | G2, ASM-006, ASM-INV-006/010 | met | G2 passed on `asm.dataset.asm-002a` 0.1.0: leakage check passed, hashes recorded, owner confirmed the disclosure review (RULING-2026-12-12-ASM-002A-LICENSE); manifest frozen (`asm_002a/dataset_manifest.json`) |
| TR-10 | Dataset home and model workspace | D1, D4 | met | Travis chose option A on 2026-12-12: `~/dev/aurora-asm-data/` on the Mac, outside Git. Manifests and hashes are committed; shards and checkpoints are not |
| TR-11 | Evaluation harness with predeclared baselines and G3 thresholds | ASM-007, G3 | met | `tools/asm_eval_harness.py`: no_change, empirical_frequency and persistence baselines fitted on train only; metric version `asm-eval-metrics/0.1.1`; G3 thresholds predeclared; baseline report `asm_002a/baseline_report.json` |
| TR-12 | Run-1 package: deterministic serializer, training config, provenance receipt template, compute host and cost estimate | ASM-008 prep | met | `ASM_RUN1_GO_REQUEST__2026-12-12.md`; `catalog/asm_run1_config.json`; `tools/asm_run1_features.py`, `tools/asm_run1_train.py` (authorization guard tested); Mac CPU, $0, under 30 s |
| TR-13 | Explicit owner go for run 1 | owner gate | owner (per run) | Run-1 go given 2026-12-12 (RULING-2026-12-12-ASM-RUN1-GO, issue #211). Run 1 ran once; G3 failed: `asm_run1/ASM_RUN1_RESULT__2026-12-12.md`. Each further run needs a new go. |

## 3. Ranked plan to close the open gates

| Rank | Gates | Work | Why first | Effort | Needs from Travis |
| --- | --- | --- | --- | --- | --- |
| 1 | TR-05, TR-06, TR-07 | **Done 2026-12-12** (G1 passed, G1.5 failed on diversity). ASM-001 generator: full 12-episode grid, v2 manifest, replay receipt, validation report, G1.5 report | Every later gate reads this output. It also measures how far the teacher is from sufficient | Medium | Nothing |
| 2 | TR-04 | **Done 2026-12-12.** Root semantic validator for episodes and traces (f4 checks), with stable rejection codes. CanonRec adoption follows | The generator and the sealed dataset need it. It is pure consistency checking and adds no canon | Small | Nothing |
| 3 | TR-08 | **Done 2026-12-12** (4 effective families). ASM-002A scenario-family compiler: a versioned numeric mapping from selected L2 seed cards (`catalog/l2_scenario_seed_catalog.json`) to GUMAS state and intervention parameters, giving at least two effective families | G2 and G1.5 diversity both depend on it. It is the largest item | Large | Nothing. The mapping is a labeled generator choice, not canon |
| 4 | TR-11 | **Done 2026-12-12.** Evaluation harness: no-change and empirical-frequency baselines, predeclared metrics and G3 thresholds | Must exist before data is seen at scale, so thresholds can't drift toward the result | Small–medium | Nothing |
| 5 | TR-07, TR-09 | **Done 2026-12-12** (G1.5 passed; G2 passed and manifest frozen after the owner confirmed the disclosure review). Regenerate on the multi-family grid, re-run G1.5 (must pass), then seal the dataset: grouped split, hashes, classification `internal_simulation`, disclosure note | Gate required before training (G2) | Small, once 1–3 are done | Confirm the disclosure and license review |
| 6 | TR-10 | Choose the data and checkpoint home: **done 2026-12-12**, local on the Mac | Data cannot go in the public repos | — | — |
| 7 | TR-12, TR-13 | **TR-12 done 2026-12-12; go requested.** Run-1 package and the go request | The first run is a small structured sequence baseline with one-step evaluation (implementation plan Phase 4) | Small | The go itself |

Ranks 1, 2 and 4 are independent and can run in parallel. Rank 3 starts once
rank 1 shows where diversity falls short.

## 4. Data and checkpoint home (rank 6, decided 2026-12-12: option A)

| Option | What it means | Cost |
| --- | --- | --- |
| A. Local on the Mac (recommended for run 1) | Episodes, manifest shards and checkpoints under a non-Git folder on the Mac; manifests and hashes committed | $0 |
| B. Private Vercel Blob store | Same layout, in the private Blob that already holds Aurora's loop memory | Free tier limits apply |
| C. New private model repository | Git LFS for shards and checkpoints | Free for small sizes |

Run 1 is small: about 240 turn records per 12-episode grid, times the family
count. A CPU on the Mac is enough, so the expected compute cost is $0. The
estimate is confirmed in TR-12 before the go request.

## 5. Not on the critical path

| Item | Why it does not block run 1 |
| --- | --- |
| QSFE tier saturation (`aurora-llm-asm-g15-tier-saturation`) | Probability targets are conditional (`training_contract.conditional_targets`). Run 1 trains on the minimum targets: `state_delta`, `event_labels` and `belief_delta_summary`. The fix stays open for Phase 5 |
| T1 eval harness (`gh-orioncore-90`) | Concerns provider model routing, not the ASM |
| RiverCycle Phase 1 (`gh-cloudbank-1467`) | Telemetry. ASM-INV-009 bars telemetry from being a training signal |
| ASM-004 QGIA simulation namespace | Needed before real-world calibration claims, not for explicitly synthetic episodes (implementation plan section 6). ASM-INV-002 still applies: nothing is written to a QGIA ledger |
| Aurora's live loop observations (Vercel `aurora-home`) | They are telemetry (ASM-INV-012) and have no teacher transition, so they are not ASM episodes. They can feed evaluation and the T1 harness, never training targets |

## 6. Rules that still hold

- Training is offline and reads only a frozen, sealed manifest (ASM-INV-010).
- Learner output carries `simulation` authority and is never canon (ASM-INV-011).
- Picard_Delta_3 ethics constraints and the human review gate apply before any run (ASM-INV-013).
- `first_slice.model_training_authorized` stays `false` until a linked, owner-approved training issue exists (charter section 7).
