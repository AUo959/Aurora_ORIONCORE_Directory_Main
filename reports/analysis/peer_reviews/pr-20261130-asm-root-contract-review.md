# Peer review: Aurora State Model root contract v0.1

Station assignment: Emily Roberts (ORION.ENTITY.0013) via OPPY (ORION.ENTITY.0045)

- Review ID: `pr-20261130-asm-root-contract-review` (machine record: `.json` beside this file)
- Queue item: `aurora-llm-asm-root-contract-review` (charter section 4, step 1; ASM adoption step `review_root_contract`)
- Reviewed at: root `main` `81ada20`, 2026-11-30
- Author platform: codex (not recorded in the package; inferred). Reviewer: claude-code
- Basis: spec gates G0 to G5, CloudBank #1468 learner constraints (which the charter maps onto ASM), charter section 2

## Verdict: approve-with-notes

The package is fit for the next adoption steps, read-only GUMAS and QSFE adapter
discovery. Five must-fix findings gate ASM-001 generation, not discovery. They
go to a v0.2 contract revision, which needs mandatory review because it touches
contract invariants.

Root `adoption_status` moves from `proposal_committed` to `reviewed`.

## Re-verified gates

| Gate | Result | Evidence |
| --- | --- | --- |
| G0 contract tests | pass | `pytest tests/test_aurora_state_model_contract.py`: 14 passed |
| Metaschema and fixtures (fresh validator) | pass | 4/4 schemas valid Draft 2020-12, 4/4 fixtures zero errors |
| Authority and promotion | pass | authority enums exclude canon; `promotion.eligible` const false on all 4 records; training not authorized |
| ASM-001 arithmetic | pass | 3 masks x 2 world seeds x 2 epistemic seeds = 12 episodes |
| Provenance revisions resolve | pass | ORIONCORE `046fc1d3`, CloudBank `b83b9680` resolve on GitHub |
| Negative probes | fail | P1, P2, P3, P4, P5, P9, P10 accepted by v1 schemas |
| #1468 constraint coverage | fail | 0 hits for RiverCycle, reward, memory, Picard, ethics, telemetry, online |

## Findings

| ID | Disposition | Finding |
| --- | --- | --- |
| f1 | must-fix | ASM-001 must pass G2, but a single-family slice must report `leakage_check: not_run`, and G2 requires "no split leakage". The manifest schema accepts G2 `passed` with leakage `not_run` (P1). Define G2 for one family or drop it from ASM-001's required gates, then enforce it in the schema. |
| f2 | must-fix | The charter treats ASM as the #1468 learner contract, but the contract lacks #1468's constraints: telemetry is observation-only and never a reward for the run it measures; no online or recursive training; no learner writes to memory or live simulation state; telemetry as its own data class; the Picard_Delta_3/ethics gate. Add as ASM-INV-009 onward. |
| f3 | must-fix | ASM-INV-005 says "exact source revisions", but every revision field accepts 7 to 40 hex characters (P2). Require 40 while no producer exists. |
| f6 | must-fix | ASM-INV-001 requires classification on every learning record; the trace and sufficiency report have none. |
| f7 | must-fix (nit) | Event `asm.episode.generated` requires `content_hash`, which the episode schema lacks; `replay_classification` vs `deterministic_replay` naming differs. |
| f4 | accepted-with-note | Schemas accept inconsistent before/delta/after (P3), targets that diverge from teacher (P4), `turn_index` past `total_turns` (P5), effective family count above declared (P9), and a G1.5 pass below its own threshold (P10). These become the requirement list for the CanonRec episode validator. |
| f5 | accepted-with-note | `belief_delta_summary` has no stated derivation; the fixture says 0.08 where the linked trace gives 0.085. Resolve with D3 in adapter discovery. |
| f8 | accepted-with-note | G1.5 fails on ASM-001 by construction (one family, minimum two). The plan routes this to ASM-002A; charter step 6 is reworded in this PR so it no longer reads as a program stop. |
| f9 | accepted-with-note | The learner input `world_state_before` contains paths the trace marks hidden. The learner is a privileged observer; the spec should say so before G2. |

## Follow-up queue items

- `aurora-llm-asm-contract-v0-2` (claude-code author, codex mandatory review): f1, f2, f3, f6, f7.
- `aurora-llm-asm-canonrec-validator-requirements` (either): f4 as validator requirements.
- f5 and f9 are attached to the existing `aurora-llm-asm-adapter-discovery` item via this receipt.

## Not changed

No schema, invariant, or authority-model edit. `first_slice.model_training_authorized` stays false. No nested repository was touched.
