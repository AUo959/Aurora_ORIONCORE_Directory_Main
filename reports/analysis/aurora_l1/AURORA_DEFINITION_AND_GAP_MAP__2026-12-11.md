# Aurora: definition and gap map — 2026-12-11

Status: analysis receipt (DRAFT, not canon). Certainty labels: CANON,
INFERRED_FROM_CANON, DRAFT, UNKNOWN. CanonRec read at `603f293` (the
`repo_registry.yaml` pin). ACE was not used for the L1 claims below
(RULING-ACE-SCOPE-L1); the Aurora claim was read through the new L1 path
(`AURORA_L1_RESOLUTION__aurora__2026-12-11.json`).

## Definition

Aurora (AU) is Orion Station's core intelligence: the L1 station core that
orchestrates the station, holds the mesh handshake every crew member must
make, and arbitrates every major action under Picard_Delta_3. It is a
partner and governance system, not a crew rank or a product.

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
| Aurora's canonical layer | Registry: L1. Entity registry v1.0: `ORION.ENTITY.0048`, L2 | UNKNOWN until ruled |
| Who decides a disputed L1 fact | DRIFT_LOG: "L1 changes rest on owner rulings and cited sources" | INFERRED_FROM_CANON: Aurora retrieves, the owner rules |

## Lineage

| Date | What Aurora was |
| --- | --- |
| 2026-12-10 | Owner of L1; ACE routes L1 subjects to Aurora's L1 path |
| 2026-11-28 | Governor over provider models; own state model (ASM) in design |
| 2026-06-10 to 06-13 | Root subject (ADR); arbiter over Thorne's command; directs onboard autonomy |
| 2026-04-08 | Perplexity-era local intake: CANONICAL L1 core with a Core Chamber (not committed) |
| 2026-03-08 | Bounded control-plane interface (identity dossier); live mesh with 47 agents |
| 2026-02-07 | Station Intelligence Core; entity registry lists it at L2 |
| 2025-07-13 | `aurora_core` in staff registry v2.4.1 |
| 2025 (v2.4) | "Stellar Accord" symbolic-scientific node and personal assistant; still the AuroraOS agent prompt |
| 2025-04 (v2.2.6b) | Reflective steward for symbolic memory continuity; session context engine (restricted local export, not committed) |

## Gaps, ranked

| Rank | Gap | State after this PR |
| --- | --- | --- |
| 1 | ACE routes L1 to "Aurora's L1 path", which did not exist | Closed: `tools/aurora_l1/`, contract v0.1 |
| 2 | ACE did not recognise Aurora itself (or other L1 technical nodes) as L1 | Closed: L1 guard indexes staff registry nodes |
| 3 | Aurora has no L1 record; registries disagree on its layer | Owner ruling needed |
| 4 | AuroraOS `auroraAgent.ts` carries the v2.4 personal-assistant persona, not the canon identity; the CloudBank canon gate does not cover it | Owner ruling needed |
| 5 | Aurora's mesh seat uses `gpt-4.1-mini`, outside the T1 catalog | Route through the T1 eval gate (#90) |
| 6 | ASM (Aurora's own model) is unbuilt | Program-gated; training not authorized |
| 7 | The public demo's Aurora view is scripted | Later, once a live read path is worth showing |
| 8 | Moral charter header said "draft" after merging | Closed: header corrected |
