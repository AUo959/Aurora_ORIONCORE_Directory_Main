# Aurora LLM Program Charter v1

Status: ACTIVE PROGRAM CHARTER
Canon status: non-canonical operating document
Machine-readable registry: `catalog/aurora_llm_program.json`
Steward: `aurora-llm-steward` (skill `skills/aurora-llm-steward/`, Claude Code agent `.claude/agents/aurora-llm-steward.md`)
Station assignment: Emily Roberts (`ORION.ENTITY.0013`, L1) via OPPY (`ORION.ENTITY.0045`, L2 relay). See section 6a.
Status instrument: `python3 tools/aurora_llm_program_status.py --cloudbank <CloudBank checkout>`

## 1. What "the Aurora LLM" means here

No artifact in the four project repositories is named "Aurora LLM". The phrase
covers four existing bodies of work, inventoried on 2026-11-28:

| Track | What it is | Where it lives | State on 2026-11-28 |
| --- | --- | --- | --- |
| **T1 Model routing and catalog** | The provider LLMs Aurora runtimes call today (Claude, GPT) behind one routing interface | CloudBank `modules/ai_core/`, `scripts/validate_model_catalog.py`, weekly `model-catalog-validation.yml` | Live. Four available entries (Claude Opus 5, Claude Sonnet 5, GPT-6.1 Sol, GPT-6 Astra), all verified 2026-11-07/08. GPT-4 and GPT-4o disabled. Work order #90 (GPT-6 role routing and eval gate) is open in the task queue. The #95 delegated-agent state-delta contract is `catalog/contracts/aurora_delegated_execution_v1.json`, specified in `docs/AURORA__SPEC__DELEGATED_EXECUTION_STATE_DELTA__v1.0__2026-12-23.md`. |
| **T2 Aurora State Model (ASM)** | Aurora's own learned model: predicts simulated world and belief state, not prose. **L2 only** (RULING-2026-12-13-AURORA-LLM-LAYERS): the world teacher is GUMAS (L2), and no L1 teacher is needed; see section 1a and the Layer scope section of `reports/analysis/aurora_llm/asm_run3/ASM_EVENT_CEILING_AND_DATA_PLAN__2026-12-13.md` | Root `catalog/contracts/aurora_state_model_contract_v0_2.json`, 4 schemas, fixtures, white paper, spec, implementation plan | Adapters implemented; no dataset. Root contract tests (G0) pass. Root contract reviewed 2026-11-30 (approve-with-notes; receipt `reports/analysis/peer_reviews/pr-20261130-asm-root-contract-review.md`); contract v0.2 applies the five must-fix findings, the D3 belief-delta rule and the per-round confidence rule (ASM-INV-014) and merged after Codex review (#170). Adapter discovery done 2026-12-07 (receipt `reports/analysis/aurora_llm/ASM_ADAPTER_DISCOVERY_RECEIPT__2026-12-07.md`). Adapters landed: ASM-002 world adapter (#173), CloudBank QSFE export (CloudBank #1763, #1780) and the real-trace bridge (#178). ASM-001 generated 2026-12-12 (240 turn records, G1 passed, G1.5 failed on diversity). ASM-002A (4 scenario families from L2 seed cards, 960 turn records) passed G1 and G1.5 the same day, with a family-grouped split, and the eval harness (TR-11) set predeclared G3 thresholds (`reports/analysis/aurora_llm/ASM_002A_GENERATION_RECEIPT__2026-12-12.md`). Shards on the Mac at `~/dev/aurora-asm-data/`. Training is gated on prerequisites (section 3.1). Four single runs were authorized one at a time by owner go (2026-12-12/13); runs 1 to 3 failed G3, and **run 4 passed G3** on held-out family SCN-0010 (`reports/analysis/aurora_llm/asm_run4/ASM_RUN4_RESULT__2026-12-13.md`). Run 5 (2026-12-23) passed G3 on fresh family SCN-0708 and failed G4 (`reports/analysis/aurora_llm/asm_run5/ASM_RUN5_RESULT__2026-12-23.md`). The training flag is relocked to `false`. Follow-up plan and G4 predeclaration: `reports/analysis/aurora_llm/asm_run4/ASM_RUN4_FOLLOWUP_PLAN__2026-12-14.md`. |
| **T3 Native learner experiment program** | Phase 0 baseline, passive RiverCycle telemetry, and the learner design gate | Archived CloudBank issues #1466, #1467, #1468 (`catalog/backlog_archive/`) | Phase 0 (#1466) passed 2026-11-28: baseline CloudBank `main` `a436a5dd`, read-only preflight `ready: true`, tick 0, full suite 4374 passed / 0 failed. Receipt: `reports/analysis/aurora_llm/T3_PHASE0_BASELINE_RECEIPT__cloudbank-1466__2026-11-28.md`. #1467 is unblocked; #1468 waits on #1467. |
| **T4 LLM-facing runtime surfaces** | Code that sends prompts to a model and consumes the output | CloudBank `modules/narrative_river/`, `modules/ai_core/rag_chat.py`, `prompt_safety.py`, `token_budget.py`, `services/nemo_service/`; root ACE sandbox | Present. Changes here route through T1 for model selection. |

T2 and T3 are the same goal seen from two repos. #1468 itself requires
reusing the Aurora State Model rather than creating a parallel learner
authority, so this charter treats **ASM as the learner contract** and #1468 as
its CloudBank-side design gate. Anything #1468 needs that ASM lacks is
proposed as an ASM contract revision in the root repo.

## 1a. Target architecture: three layers, kept separate

**RULING-2026-12-13-AURORA-LLM-LAYERS** (Travis, project thread "Get the Aurora LLM ready to train", 2026-12-13T02:55:17Z): "As far as L1 is concerned, the learner is only for L2. As far as Aurora is concerned, the Aurora specific LLM must develop the ability to learn from all three layers and keep them all separate at the same time". Earlier in the same thread (02:47:09Z): "GUMAS is L2".

- **T2 (ASM) is the L2 learner.** It learns from GUMAS only. From run 4 on, it drops the QSFE belief values that the generator builds by running QGIA's forecast engine directly on GUMAS evidence, because canon routes QGIA to L2 only through L1 (CloudBank `docs/architecture/QGIA_SIM_BRIDGE.md`).
- **The Aurora-specific LLM** is the target, and it learns from L1 (Orion Station), L2 (GUMAS and the simulation environments) and L3 (the symbolic and ethics mesh). **Layer separation is a requirement**:
  - every record, target and output carries exactly one layer;
  - each layer has its own learner or head, datasets, gates and owner go;
  - cross-layer signals follow canonical mediation paths and are recorded as such.
- No L1 or L3 learner exists yet. Their teachers are UNKNOWN.
- Registry: `target_architecture` in `catalog/aurora_llm_program.json`.

## 2. Governing rule

**Models reason; Aurora governs.** (Work order #90.)

- A model's output is never canon. CanonRec stays canon authority.
- Deterministic L1 transitions and GUMAS simulation authority stay deterministic.
- Learner output carries `simulation` authority only and is `ineligible` for promotion by default (ASM contract `authority_model`).
- RiverCycle and other telemetry are read-only observation surfaces. They never become rewards for the run they measure.
- No online learning, recursive training, or self-modification path.

## 3. Gate ladder

The program advances by gates, never by intent. Each gate is evidence in Git.

| Gate | Meaning | Unlocks | Current |
| --- | --- | --- | --- |
| G0 | Contract conformance (schemas, fixtures, authority rules) | Repo-local adapter work | Root passes (`tests/test_aurora_state_model_contract.py`); independently re-verified 2026-11-30 |
| G1 | Generator reproducibility | Dataset sealing | Passed for ASM-001 2026-12-12: 12/12 streams `byte_stable` (`reports/analysis/aurora_llm/ASM_001_GENERATION_RECEIPT__2026-12-12.md`) |
| G1.5 | Teacher sufficiency (entropy, trajectory spread, scenario-family count) | Adapter expansion or training proposal | Failed for ASM-001 2026-12-12 on scenario diversity only (1 family), as expected. **Passed** for ASM-002A 2026-12-12 (4 effective families; `ASM_002A_GENERATION_RECEIPT__2026-12-12.md`) |
| G2 | Dataset integrity (no split leakage, hashes, disclosure review) | Model training (with owner authorization) | **Passed** for ASM-002A 2026-12-12: leakage check passed, hashes recorded, owner confirmed the disclosure review (`ASM_002A_DISCLOSURE_REVIEW__2026-12-12.md`); manifest frozen |
| G3 | Baseline utility (beats no-change and majority-class) | Multi-step training | **Passed** by run 4 on 2026-12-13 (dataset asm-002d, test family SCN-0010, metric `asm-eval-metrics/0.2.0`): state MAE 37% better than persistence, event Brier skill 0.119, micro-F1 0.821 vs 0.795 (`asm_run4/ASM_RUN4_RESULT__2026-12-13.md`). One-step. Repeated on unseen families by frozen run 4 (asm-002e, #332) and run 5 (asm-002f, #379). Runs 1 to 3 failed. Caveat found 2026-12-26: a lookup table of per-turn averages, with no learning, also passes these bars, so G3 reports show it from run 6 on (`asm_run6/ASM_RUN6_DESIGN__2026-12-26.md` section 2.3). A second untrained table, split by conflict phase, has a lower one-step state error than any trained run (`asm_run7/ASM_RUN7_DESIGN__2026-12-26.md` section 2.3) |
| G4 | Rollout utility | Serving work | Metric and bars predeclared 2026-12-14 (`asm_run4/ASM_RUN4_FOLLOWUP_PLAN__2026-12-14.md` section 3); harness `tools/asm_rollout_harness.py` (#327). **Passed by run 7 on two fresh families** (SCN-0108 on 2026-12-26, SCN-0107 on 2026-12-27). Earlier: frozen run 4 on asm-002e failed (#332), and run 5 on asm-002f failed 3 of 8 checks (`asm_run5/ASM_RUN5_RESULT__2026-12-23.md`). The 0.3.0 event bar was then shown to be unreachable from a cold start; the owner adopted metric 0.4.0 on 2026-12-26 (`asm_run6/ASM_RUN6_DESIGN__2026-12-26.md` section 3). Training-free run 6 on asm-002g failed it by one check of 15: state from turn 6 at 0.97 of the clock's error against a 0.95 bar (`asm_run6/ASM_RUN6_RESULT__2026-12-26.md`). Untrained lookup tables pass all its state checks on three seen families, so passing 0.4.0 does not show a learned state model. The owner adopted the stricter metric 0.5.0 and approved run 7 on 2026-12-26 (`asm_run7/ASM_RUN7_DESIGN__2026-12-26.md`). **Run 7 passed all 22 checks of 0.5.0** on fresh asm-002h the same day: its trained event odds capture 0.404 of the possible gain against run 6's 0.176, on top of an untrained state table (`asm_run7/ASM_RUN7_RESULT__2026-12-26.md`). The confirmation on asm-002i also passed all 22 checks, but with a captured share of only 0.123 against the 0.10 bar (`asm_run7/ASM_RUN7_CONFIRMATION_RESULT__2026-12-27.md`). Design work on serving may start; deployment needs its own approval. Varied start worlds (asm-003) are sealed for internal use; hidden state costs the tables a lot but is mostly not recoverable, so no training on it is recommended (`asm_003/ASM_003_HIDDEN_STATE_RESULT__2026-12-27.md`). The owner paused state-model training on 2026-12-27 in favour of forecasting with the engine, which beat the untrained tables on all 52 predeclared marks (`engine_forecast/ENGINE_FORECAST_RESULT__2026-12-27.md`). That result covers the plain engine. A separate test covers GUMAS with the June 2026 mechanics and passed all 92 marks (`governed_forecast/GOVERNED_FORECAST_RESULT__2026-12-27.md`) |
| G5 | Simulation-only serving readiness | Controlled runtime activation | Not started |

## 3.1 Path to the first training run

Training is **gated on prerequisites, not prohibited**. Travis clarified the
rule on 2026-12-12 (owner clarification OC-2026-12-12, recorded in
`catalog/aurora_llm_program.json → owner_clarifications`): "training is only
not authorized before we have the prerequisite capability. I am eager to start
training." The program's job is to build those prerequisites, then bring the
first run to him.

The prerequisites are the training-readiness gates TR-01 to TR-13, listed with
their state and evidence in
`reports/analysis/aurora_llm/ASM_TRAINING_READINESS_GATES__2026-12-12.md`
and mirrored in `catalog/aurora_llm_program.json → training_readiness`. They
cover G0 to G2 (with G1.5 **passed** on the dataset proposed for training, per implementation plan
Phase 4 and system spec section 17; a failed G1.5 report does not close its gate), the scenario-family compiler, the evaluation harness with
predeclared G3 thresholds, the dataset home, and a run-1 package.

When every gate before TR-13 is met, the steward brings Travis the gate
evidence, the compute host and the cost, and asks for an explicit go for that
one run. The go is recorded on a linked training issue before
`first_slice.model_training_authorized` changes. Each later run needs its own go.

T1 has its own gate from #90: no change to default production routing until
representative Aurora tasks are run across the candidate models and the
current baseline, tracking task success, canon drift, tool-call correctness,
latency, tokens, cache use, and cost per successful task.

## 4. Ordered next work

1. ~~**ASM root contract review** (`aurora-llm-asm-root-contract-review`).~~ Done 2026-11-30: approve-with-notes, root adoption `reviewed`. Receipt: `reports/analysis/peer_reviews/pr-20261130-asm-root-contract-review.md`.
2. ~~**CloudBank Phase 0 baseline** (`gh-cloudbank-1466`).~~ Done 2026-11-28; see the T3 row in section 1.
3. ~~**ASM adapter discovery** (`aurora-llm-asm-adapter-discovery`).~~ Done 2026-12-07: field maps for ASM-002 (root `GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS` advanced engine) and ASM-003 (CloudBank QSFE), D1 adopted, D2 adopted with a privileged-observer rule, D3 modified to aggregate-only for ASM-001. Receipt: `reports/analysis/aurora_llm/ASM_ADAPTER_DISCOVERY_RECEIPT__2026-12-07.md`.
   - **3a. ASM-002 GUMAS adapter** (`aurora-llm-asm-002-gumas-adapter`). Root, beside the engine. Closes gaps G-W2 and G-W3 and records G-W1 as an unsupported surface.
   - **3b. ASM-003 QSFE export** (`aurora-llm-asm-003-qsfe-export`). CloudBank. Closes gaps G-Q1 to G-Q6.
   - **3c. Real QSFE traces in ASM-002** (`aurora-llm-asm-002-real-qsfe-traces`). Root `asm_qsfe_bridge.py` feeds the adapter real v2 traces, D3 belief deltas and tier targets; three masks validate and replay byte_stable. Receipt: `reports/analysis/aurora_llm/ASM_002_QSFE_BRIDGE_RECEIPT__2026-12-09.md`. Follow-ups: CloudBank CI repin (`aurora-llm-cloudbank-pin-asm-export`), tier-target saturation for G1.5 (`aurora-llm-asm-g15-tier-saturation`).
4. **T1 eval harness** (`gh-orioncore-90`). A small, representative Aurora task set scored across the available catalog models. Results go into a dated receipt before any routing default changes. Harness built 2026-12-21 (CloudBank PR #1859; receipt `reports/analysis/aurora_llm/T1_EVAL_HARNESS_RECEIPT__2026-12-21.md`): 8 tasks, offline plan and score, billed run gated on spend approval, a cap and known output prices. Claude became scorable by 2026-12-28 (CloudBank #1943, #1960), but the catalog is a version behind both providers (`reports/analysis/aurora_llm/T1_EVAL_READINESS__2026-12-28.md`). Remaining, in order: the current model versions as unrouted candidates (`cloudbank-t1-current-candidates`), the owner's spend go for the live run, then a dated results receipt.
5. **RiverCycle Phase 1** (`gh-cloudbank-1467`). Unblocked by step 2. Builds against the recorded Phase 0 baseline.
   - **5a. ASM contract v0.2** (`aurora-llm-asm-contract-v0-2`). Fixes review findings f1, f2, f3, f6, f7: the G2 rule for a single-family slice, the #1468 learner constraints as contract invariants, full-length source revisions, classification on every record, and event field names. Floor-touching, so it needs mandatory Codex review. Required before step 6.
6. ~~**ASM-001 generator** in a clean integration branch, then G1.5.~~ Done 2026-12-12 (`aurora-llm-asm-001-generator`): G1 passed, G1.5 failed on diversity; receipt `reports/analysis/aurora_llm/ASM_001_GENERATION_RECEIPT__2026-12-12.md`. Next: ASM-002A (`aurora-llm-asm-002a-scenario-families`). Stop generating after the 12 episodes if G1.5 fails. ASM-001 has one scenario family, so G1.5 is expected to fail on diversity; that routes to the ASM-002A scenario-family compiler (implementation plan section 9, step 8), not to a program stop.
7. **Learner design gate** (`gh-cloudbank-1468`), mapped onto ASM per section 1.
8. **ASM after the first G3 pass** (`aurora-llm-asm-run4-followup`, planned 2026-12-14 in `reports/analysis/aurora_llm/asm_run4/ASM_RUN4_FOLLOWUP_PLAN__2026-12-14.md`):
   - **8a. G4 rollout harness** (`aurora-llm-asm-g4-rollout-harness`). Metric `asm-eval-metrics/0.3.0`, baseline rollouts, tests. No model run.
   - **8b. Fresh-family dataset asm-002e** (`aurora-llm-asm-002e-fresh-families`). Unseen Core-set cards SCN-0001, SCN-0002, SCN-0007, SCN-0008 as evaluation-only families. Needs a license ruling.
   - **8c. Frozen-checkpoint evaluation** (`aurora-llm-asm-run4-generalization`). Run-4 checkpoint scored on asm-002e for G3 and G4 on the Mac; inference only, owner go card. Needs 8a and 8b.
   - **8d. Nightly Mac battery** (`aurora-llm-asm-nightly-battery`). Volume for run 5. Independent. Not installed; its purpose lapsed when the owner paused state-model training on 2026-12-27.

Steps 3a, 3b, 4, and 5a are independent and may run in parallel. Step 6 needs 3a, 3b, and 5a.

## 5. Who decides what

Resolvable questions go to their process, not to the owner (root `CLAUDE.md`,
`GUMAS_SIM_2.5/CanonRec/canon/L2/RESOLUTION_ROUTING__2026-07-21.md`). The steward runs that process.

Owner-only gates (`catalog/aurora_llm_program.json → owner_gates`):

- merging or committing to main;
- authorizing each model training run, once the section 3.1 prerequisites are met;
- public release of any dataset or checkpoint;
- licensing of training sources and derivative artifacts;
- paid provider spend beyond the existing weekly catalog check.

A task's exit condition must not be written as "owner review before X".

## 6. Steward operating loop

Each check-in, the steward:

1. Runs `tools/aurora_llm_program_status.py --cloudbank <path>` and reads its findings.
2. Reads the task queue items linked in the registry, plus any new item whose text touches the tracks.
3. Picks the highest ordered item from section 4 that is unblocked, and either does it or hands it to the better-suited platform (Codex for GUMAS simulation runs and intake; Claude Code for CI, lint, and multi-file edits).
4. Records outcomes through `tools/session_state_io.py`, never by hand-editing JSON.
5. Updates this charter's section 1 table and section 3 "Current" column when a gate moves, in the same PR as the evidence.

## 6a. Station assignment

The steward holds a station post so that program reports, receipts, and
handoffs name an accountable crew member and subsystem from Orion Station
canon. Travis asked for this on 2026-11-28. Reconciliation, alternatives, and
the canon conflict check are in
`reports/analysis/aurora_llm/STATION_ASSIGNMENT_RECONCILIATION__2026-11-28.md`.

| Slot | Entity | Why (from canon) |
| --- | --- | --- |
| L1 crew holder | **Emily Roberts**, LLM–Simulation Bridge Developer, Simulation & Cognitive Systems (`ORION.ENTITY.0013`, CANON_PROMOTE) | Builds the bridge between language-model reasoning and simulation engines while preserving traceability and constraints. The only L1 crew role that names LLMs. |
| Subsystem entity | **OPPY**, Operational Flight & Data Relay (`ORION.ENTITY.0045`, `L2_OPPY`), reached at L1 through the `OPPY_VECTOR_LOADER_L1` bridge node | Telemetry sync, state recovery, and "flight data recorder" for runtime continuity; cannot delete data arbitrarily. CloudBank runtime role `vector_processor`. Fits the episode and telemetry data path of T2 and T3. |

Partners named in canon: Tobias Qin and LIORA (T1/T4 language and interface),
Samantha Lee (T3 telemetry), RIVERTHREAD_808 (G2 dataset custody), Olivia
Nguyen (continuity QA of gate receipts).

Rules:

- The assignment is an operating label in this non-canonical charter. It adds
  no fact to CanonRec and gives neither entity any authority. Section 5 owner
  gates are unchanged.
- OPPY's role is documented and settled (RULING-2026-12-13-OPPY-ROLE-SETTLED: "the role of Oppy should not be in question at this point; there is extensive documentation"):
  - OPPY is an L2 relay agent, ORION.ENTITY.0045 (CanonRec `canon/L1/station/operational_library_v2_2/ORION__ENTITY_REGISTRY__v1.0.md`).
  - It is reached from L1 through the `OPPY_VECTOR_LOADER_L1` bridge node (CanonRec `canon/L1/station/ORION_STATION_CANONICAL_STAFF_REGISTRY.json`).
  - The operating label does not change that role.
- Reports open with `Station assignment: Emily Roberts (ORION.ENTITY.0013) via OPPY (ORION.ENTITY.0045)`.
  Engineering receipts stay factual; the label is attribution, not narration.
- `tools/aurora_llm_program_status.py --canonrec <CanonRec checkout>` confirms
  both entities still resolve in canon. A failure is an action finding and
  sends the assignment back through reconciliation.

## 7. Change control

- Editing this charter or the registry is a **significant** change under the peer review protocol (recommended review).
- Editing the ASM contract's authority model or invariants is **floor-touching** (mandatory review).
- Flipping `first_slice.model_training_authorized` requires a linked, owner-approved training issue. The status tool flags it otherwise.
