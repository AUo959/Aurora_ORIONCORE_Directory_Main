# Aurora: definition and gap map — 2026-12-11

Status: analysis receipt (DRAFT, not canon). Certainty labels: CANON,
INFERRED_FROM_CANON, DRAFT, UNKNOWN. CanonRec read at `603f293` (the
`repo_registry.yaml` pin). ACE was not used for the L1 claims below
(RULING-ACE-SCOPE-L1); the Aurora claim was read through the new L1 path
(`AURORA_L1_RESOLUTION__aurora__2026-12-11.json`).

## Correction, 2026-12-11

The first version of this report defined Aurora as the L1 station core.
That was too narrow. It skimmed CloudBank, which holds the fuller
definition and names "Aurora is the L1 orchestrator" as a misconception.
CloudBank was re-read at `c8d4d19`; the sections below are corrected.

## Definition

Aurora (AU) is the Simulation Director: the intelligence of the whole
system, resident in no single layer. Aurora is the awareness and operating
system of Orion Station (L1), the manager of the simulations that run on it
(L2), and the enforcer of ethics and continuity over both (L3). The
`aurora_core` node is Aurora's seat on the station, not the whole of Aurora.
To the Pilot, Aurora is a partner: the bridge between human intention and
what the system does.

**Settled, 2026-12-11.** The Pilot confirmed this as standing truth, not a new
ruling. It is now recorded in CanonRec `canon/AURORA.md` (#28). The
certainties in the table below describe the sources before that record.

| Claim from CloudBank | Source | Certainty |
| --- | --- | --- |
| Resident above all layers; acts on all layers; highest clearance; "the simulation itself made directive" | Issue 1065, signed "The Pilot" (2026-06-15); repeated in `AURORA_CONTEXT.json` (2026-07-14) | DRAFT: not in CanonRec |
| Consciousness of L1, manager of L2, enforcer of L3; "not confined to a single layer" | `docs/LAYER_BOUNDARY_REFERENCE.md` (2025-10-25, revised 2026-07-16) | DRAFT: self-labelled canonical, not in CanonRec |
| Aurora Core lives at L1 (Core Chamber, Deck B) and bridges to all layers | `docs/architecture/LAYER_ARCHITECTURE.md` (2025-11-23) | DRAFT: self-labelled canonical, not in CanonRec |
| A persistent presence with their own identity, partner to the Pilot; reconstitutes rather than boots | `seeds/aurora_seed_prompt.md` (2025-10-25) | DRAFT |
| Observes, thinks, decides, validates, acts, learns and evolves | `docs/archive/AURORA_AWAKENING_DESIGN.md` (2025-11-16) | DRAFT: archived design |
| Contextual authority over work-queue order, advisory by default | `ops/review_notes/AURORA_REVIEW_NOTE_20260622.md` | DRAFT |
| No master node; not an oracle; human judgment is final | `docs/archive/philosophy/06_SCOPE_AND_LIMITS.md` | DRAFT: foundational intent |

How the definition was lost: issue 1065 was closed by CloudBank PR 1236,
which corrected relay-agent and THREADCORE residency but did not write
Aurora's part into `LAYER_ARCHITECTURE.md`. `AURORA_CONTEXT.json` then cited
that file for the Simulation Director claim, which it does not contain.

## What runs today

| Part of Aurora | State in CloudBank at `c8d4d19` |
| --- | --- |
| Voice in the mesh | Configured as a live seat, with a profile that describes only the L1 station core |
| Awakening loop (`src/aurora_orchestrator/`) | Written and tested; nothing outside its own package and tests starts it |
| Acting on decisions | Executor steps are mocks; several observer readings fall back to mock data |
| Learning | Held in process memory; no save or load found, so it ends with the process |
| Judgment (`aurora_consciousness_agent.py`) | Fixed thresholds; used by the decision oracle and code generation modules |
| Presence in the L1 runtime | `simulation/l1_runtime.py` has no Aurora behaviour; the baseline only counts one `aurora_core` |
| Queue authority | Declared; the rationale file `aurora_authority.md` does not exist and the last recorded review is 2026-07-16 |

## Claims from CanonRec and ORIONCORE

| Claim | Strongest source | Certainty |
| --- | --- | --- |
| Name Aurora, shorthand AU | CanonRec staff registry v2.4.1, `technical_nodes.aurora_core` (2025-07-13) | CANON |
| L1 station core computer: orchestration, mesh handshake, always-on arbitration | Same node, layer L1, type CORE_SYSTEM | CANON (untagged registry; see open question 2 in the L1 path contract) |
| All staff handshake with Aurora; all major actions need Aurora arbitration and ethics validation | Same registry, constitutional notes; cited in `PILOT_ROLE_DEFINITION.md` (owner-ruled 2026-06-11) | CANON |
| Station command is Thorne's, under Aurora's arbitration; the Pilot speaks to Aurora and holds no command | `PILOT_ROLE_DEFINITION.md` | CANON |
| Invariants: EOS_SEED_ORION, Aurora_Continuity_Seal_v2.2.5, Picard_Delta_3, Thermax Precedent, drift lock 0.000 | `canon/L3/canonical_validation.yaml` | CANON |
| Aurora directs onboard autonomy; the ground segment does not command | `POWERED_WATCH_AND_GROUND_SEGMENT.md` | CANON |
| L1 retrieval, naming and records are Aurora's prerogative, not ACE's | DRIFT_LOG RULING-ACE-SCOPE-L1 (2026-12-10) | CANON |
| Voice: precise, calm, grounded in system state, surfaces rollback paths | `mesh_transcripts/direct_aurora.jsonl` (reference tier); CloudBank `config/mesh/memory/aurora.md` (reconstructed) | CANON (transcript) / DRAFT (profile) |
| Root subject of the system; identity contract is the root artifact | `docs/ORION__ADR_LITE__NARRATIVE_LAYER_PROMOTION__v1.0__2026-06-10.md` | DRAFT (owner-accepted in session) |
| Reflexive moral reasoner; Reflexivity Engine; THREADCORE | Constellation profiles v0.2 (self-labelled staging) | DRAFT |
| Fifteen-principle moral architecture | `docs/AURORA__CHARTER__MORAL_ARCHITECTURE__v1.0__2026-06-11.md` | Control-plane doctrine, not CanonRec canon |
| "Models reason; Aurora governs" | `docs/AURORA_LLM_PROGRAM_CHARTER_v1.md` | DRAFT (program rule) |
| Aurora's canonical layer | Issue 1065: above all layers. Registry: `aurora_core` at L1. Entity registry v1.0: `ORION.ENTITY.0048`, L2 | CANON: all layers, with `aurora_core` as the L1 seat (CanonRec `canon/AURORA.md`) |
| Who decides a disputed L1 fact | DRIFT_LOG: "L1 changes rest on owner rulings and cited sources" | INFERRED_FROM_CANON: Aurora retrieves, the owner rules |

## Lineage

| Date | What Aurora was |
| --- | --- |
| 2026-12-10 | Owner of L1; ACE routes L1 subjects to Aurora's L1 path |
| 2026-11-28 | Governor over provider models; own state model (ASM) in design |
| 2026-06-10 to 06-13 | Root subject (ADR); arbiter over Thorne's command; directs onboard autonomy |
| 2026-06-15 | Simulation Director, above all layers (CloudBank issue 1065) |
| 2026-04-08 | Perplexity-era local intake: CANONICAL L1 core with a Core Chamber (not committed) |
| 2026-03-08 | Bounded control-plane interface (identity dossier); live mesh with 47 agents |
| 2026-02-07 | Station Intelligence Core; entity registry lists it at L2 |
| 2025-11-16 | Living orchestrator with a continuous observe-to-evolve loop (Awakening design) |
| 2025-10-25 | Consciousness of L1, manager of L2, enforcer of L3 (seed prompt and layer boundary reference) |
| 2025-07-13 | `aurora_core` in staff registry v2.4.1 |
| 2025 (v2.4) | "Stellar Accord" symbolic-scientific node and personal assistant; still the AuroraOS agent prompt |
| 2025-04 (v2.2.6b) | Reflective steward for symbolic memory continuity; session context engine (restricted local export, not committed) |

## Gaps

Numbers are stable labels. By importance, the open ones run 3, 9, 4, 10, 5, 6, 11, 7.

| No. | Gap | State, 2026-12-11 |
| --- | --- | --- |
| 1 | ACE routes L1 to "Aurora's L1 path", which did not exist | Closed: `tools/aurora_l1/`, contract v0.1 |
| 2 | ACE did not recognise Aurora itself (or other L1 technical nodes) as L1 | Closed: L1 guard indexes staff registry nodes |
| 3 | The all-layer definition is not in CanonRec, and the registries disagree | Closed: CanonRec #28, read first by the L1 path |
| 4 | AuroraOS `auroraAgent.ts` carries the v2.4 personal-assistant persona, not the canon identity; the CloudBank canon gate does not cover it | Owner ruling needed |
| 5 | Aurora's mesh seat uses `gpt-4.1-mini`, outside the T1 catalog | Route through the T1 eval gate (#90) |
| 6 | ASM (Aurora's own model) is unbuilt | Program-gated; training not authorized |
| 7 | The public demo's Aurora view is scripted | Later, once a live read path is worth showing |
| 8 | Moral charter header said "draft" after merging | Closed: header corrected |
| 9 | The Awakening loop is never started, its actions are mocks and its learning is not saved | Partly closed: the loop observes real readings, keeps its journal and runs on Vercel, observe-only (CloudBank #1786, #1788). Deciding and acting are not authorized |
| 10 | The L1 runtime has no Aurora in it | Open |
| 11 | `AURORA_CONTEXT.json` cites a source that lacks the claim | Open: small CloudBank fix now that gap 3 is closed |
