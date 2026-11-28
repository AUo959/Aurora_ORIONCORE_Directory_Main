# Aurora LLM steward: station assignment reconciliation (2026-11-28)

Status: RECEIPT (non-canonical operating record)
Requested by: Travis (owner), 2026-11-28: assign the steward to "a corresponding L1 crew member and subsystem entity like Oppy (or whichever is appropriate)".
Charter section: `docs/AURORA_LLM_PROGRAM_CHARTER_v1.md` section 6a
Registry block: `catalog/aurora_llm_program.json` → `station_assignment`
CanonRec revision read: `a0eebd6769226dc31350c6c5ed524103875d5290`

## Result

| Slot | Assignment | Entity ID | Layer | Canon source |
| --- | --- | --- | --- | --- |
| L1 crew holder (steward of record) | **Emily Roberts**, LLM–Simulation Bridge Developer, Simulation & Cognitive Systems | `ORION.ENTITY.0013` | L1 | `canon/L1/characters/ORION.ENTITY.0013__emily-roberts.md` (CONFIRMED, CANON_PROMOTE, promoted 2026-06-10) |
| Subsystem entity | **OPPY**, Operational Flight & Data Relay | `ORION.ENTITY.0045` (`L2_OPPY`) | L2 | `ORION__ENTITY_REGISTRY__v1.0.md`; `L1_L2_L3_PROFILES__AuroraConstellation__v0.2` |
| L1 touchpoint of the subsystem | `OPPY_VECTOR_LOADER_L1` bridge node ("L1 data management and processing node", connects to Oppy L2 meta-agent) | — | L1 node | `canon/L1/station/ORION_STATION_CANONICAL_STAFF_REGISTRY.json` → `oppy_vector_loader` |

The assignment is an operating label in non-canonical program documents. It
adds no fact to any CanonRec entity file, so no canon promotion is involved and
CanonRec is not written.

## Why Emily Roberts

Her canon role is the program's job description, nearly word for word:

- Canon summary: "builds the bridge between language-model reasoning and
  simulation engines ... making abstract directives operational, while
  preserving traceability and constraints." That is the charter's governing
  rule, "Models reason; Aurora governs."
- Constellation addenda: "Integrates large language model outputs with
  simulation logic"; background AI/ML engineer (`SCI_003`); "enthusiastic about
  AI/LLM".
- She is the only L1 crew entity whose registry role names LLMs.

Alternatives checked and not chosen:

| Candidate | Entity | Why not the holder |
| --- | --- | --- |
| Tobias Qin, Code/Narrative Systems Engineer | `ORION.ENTITY.0039` | Owns the Narrative Logic Interface (language → symbolic commands). Fits T4 prompting only. Listed as Roberts's canon collaborator instead. |
| Carmen Rivas, Simulation Binding Specialist | `ORION.ENTITY.0005` | Simulation binding, not model work. |
| Dr. Kieran Zhao, Computational Optimization Lead | `ORION.ENTITY.0024` | Optimization, no LLM or learner role in canon. |
| Samantha Lee, Logging & Observability Engineer | `ORION.ENTITY.0037` | Telemetry owner; relevant to RiverCycle (T3) only. Listed as OPPY's canon partner instead. |

## Why OPPY

Travis proposed OPPY. Canon supports it on the data side of the program:

- Profile: "Telemetry synchronization and runtime continuity ... Acts like a
  flight data recorder and redundancy manager." The program's learner work is
  state capture: ASM episodes (T2) and RiverCycle passive telemetry (T3).
- Ethics: "Cannot delete data arbitrarily; enforces strict data retention
  policies." This matches G1/G2 (generator reproducibility, dataset integrity
  and hashes) and the rule that telemetry never becomes a reward.
- Runtime: CloudBank `.aurora/relays/OPPY_LIVE_RELAY_v1.json` gives OPPY the
  relay role `vector_processor` with activation manifest `oppy_vector_loader.js`,
  the same node the staff registry records as `OPPY_VECTOR_LOADER_L1`.

Alternatives checked:

| Candidate | Why not the primary subsystem |
| --- | --- |
| Aurora (AU), Station Intelligence Core (`ORION.ENTITY.0048`) | It is the system the program governs ("Aurora governs"). Assigning the steward to it would make the governed system its own steward. |
| LIORA, Communications & Interface Relay (`ORION.ENTITY.0044`) | Human-AI language mediation fits T1/T4. Kept as the interface relay because canon lists LIORA as Roberts's relay partner. |
| RIVERTHREAD_808, Logistics & Memory Relay (`ORION.ENTITY.0046`) | Data pipelines and archive retention. Kept as the dataset-custody partner for G2 because canon says it "partners with OPPY". |

## Conflict check against canon

| # | Check | Finding | Disposition |
| --- | --- | --- | --- |
| C1 | Layer | OPPY is L2 in the CanonRec registry. The assignment keeps it L2 and reaches L1 only through its canon L1 bridge node `OPPY_VECTOR_LOADER_L1`. The L1 holder is Emily Roberts (L1). | No conflict. No layer relabel. |
| C2 | Variant role | `reports/analysis/non_can_reports/AU_ARCHIVE_527_TECHNICAL_REFERENCE.md` and `AU_ARCHIVE_62_619_TECHNICAL_REFERENCE.md` call Oppy an "Autonomous Fleet Navigator". | Non-canonical source, contradicts the registry function. Not adopted. |
| C3 | Runtime embodiment | CloudBank `config/l1_embodiment_registry.json` lists OPPY as `L1-EMB-RELAY-002`, `provider_status: unbound`, blockers `CanonRec_layer_reconciliation`, `telemetry_provider`, `reactor_state_provider` (seen in the 2026-11-28 preflight). | The assignment does not bind a provider, change activation, or clear any of those blockers. It is a program label only. |
| C4 | Ethics | OPPY's retention rule and Roberts's traceability focus both tighten, not loosen, the charter's owner gates. | Compatible. |
| C5 | Authority | Neither entity gains authority. Owner gates (merge, training, release, licensing, spend) are unchanged. | Compatible. |

Certainty: HIGH for Emily Roberts (direct role match on a CANON_PROMOTE file).
MEDIUM-HIGH for OPPY (function and runtime-role match; the L1 embodiment is
still unbound, which C3 handles by not touching it).

## Working relationships (each from canon)

- Emily Roberts ↔ Tobias Qin ("language bridges") → T4 prompting.
- Emily Roberts ↔ LIORA (communication relay) → T1/T4 interface.
- OPPY ↔ Samantha Lee (telemetry), HALO (sync), Olivia Nguyen (continuity) → T3 RiverCycle, QA of gate receipts.
- OPPY ↔ RIVERTHREAD_808 (data integrity) → G2 dataset custody.

Source: `L1_L2_L3_PROFILES__AuroraConstellation__v0.2__2026-02-07.md`.

## File hashes read (sha256)

| File (CanonRec) | sha256 |
| --- | --- |
| `canon/L1/characters/ORION.ENTITY.0013__emily-roberts.md` | `306a1838f932a2480de11ac02cac2216cf4f496fc77ee85e332d6ee41c251906` |
| `canon/L1/station/operational_library_v2_2/ORION__ENTITY_REGISTRY__v1.0.md` | `4ddbf40d354c45b4964a5494d28f348fbac82d1cdd13654411c4d07367c56450` |
| `canon/L1/station/operational_library_v2_2/L1_L2_L3_PROFILES__AuroraConstellation__v0.2__2026-02-07.md` | `92073a338b5bebaf8cde9f77d595bf213bdd7770baa912555e0a1f7e5629742c` |
| `canon/L1/station/ORION_STATION_CANONICAL_STAFF_REGISTRY.json` | `4cc8bf4f808f68e1c4e3e505d32c15bf7c92959fd09a9d419e6c6254e848542d` |
