# Deduplication & Conflict-Settle Report (v1)

**Scope:** local project artifacts currently present in this workspace (17 files).  
**Goal:** identify exact duplicates, near-duplicates (version drift), and formatting/corruption issues — then nominate *one* canonical file per “family”.

## 1) What’s actually redundant

### Exact duplicates (byte-for-byte)
- `gumas_origin_thread_synthesis_staging_dossier_v_0.md`  
  Duplicates: `gumas_origin_thread_synthesis_staging_dossier_v_0 (1).md`, `gumas_origin_thread_synthesis_staging_dossier_v_0 (2).md`

### Version drift / partial copies
- **Origin staging dossier**
  - **Canonical staging:** v0.5 (keep)  
  - **Legacy:** v0.3 (archive)  
  - **Trimmed copy:** v0.5 missing sections (archive)

- **L2 machine-readable reference packet**
  - One file has a corrupted tail (`...machine_readable.md`)  
  - Two variants contain complementary improvements (header cleanliness vs. PR ledger + relationship table)  
  - **Resolution:** merged into a cleaned, deduplicated compile (v0.3.1).

## 2) Canon picks (per family)

- **GUMAS Origin Thread Synthesis — Staging Dossier**
  - Keep: `gumas_origin_thread_synthesis_staging_dossier_v_0.md` (content is v0.5)
  - New canonical copy created with a clearer name:
    - `gumas_origin_thread_synthesis_staging_dossier_v0.5_canonical.md`  
    - HTML companion: `gumas_origin_thread_synthesis_staging_dossier_v0.5_canonical.html`

- **L2 Dossier — GUMAS Reference Packet (Machine‑Readable)**
  - New deduplicated canonical created:
    - `l_2_dossier_gumas_reference_packet_machine_readable_v0.3.1_dedup.md`  
    - HTML companion: `l_2_dossier_gumas_reference_packet_machine_readable_v0.3.1_dedup.html`

## 3) File-by-file recommendations

| file | recommended_status | recommended_canonical_name | notes |
| --- | --- | --- | --- |
| Gumas Origin Thread Synthesis Update — Staging Dossier (v0.pdf | ARCHIVE (LEGACY EXPORT) |  | PDF export of staging dossier v0.3. |
| gumas_origin_thread_synthesis_staging_dossier_v_0 copy.md | ARCHIVE (LEGACY v0.3) |  | Older staging dossier (v0.3). |
| l_2_dossier_gumas_reference_packet_machine_readable (1).md | ARCHIVE (SOURCE VARIANT) | l_2_dossier_gumas_reference_packet_machine_readable_v0.3.1_dedup.md | Cleaner header/body; merged into v0.3.1 dedup. |
| l_2_dossier_gumas_reference_packet_machine_readable (2).md | ARCHIVE (SOURCE VARIANT) | l_2_dossier_gumas_reference_packet_machine_readable_v0.3.1_dedup.md | Adds PR ledger + relationship table; contains minor formatting artifacts ($1, escaped underscores). Merged into v0.3.1 dedup. |
| gumas_origin_thread_synthesis_staging_dossier_v_0 (1) copy.md | ARCHIVE (TRIMMED COPY) |  | v0.5 but missing some sections (map excerpt tables, ship registry headings). |
| gumas_origin_thread_synthesis_staging_dossier_v_0 (1).md | DUPLICATE |  | Exact duplicate of v0.5 canonical content. |
| gumas_origin_thread_synthesis_staging_dossier_v_0 (2).md | DUPLICATE |  | Exact duplicate of v0.5 canonical content. |
| GUMAS_L2_World_Bible.md | KEEP |  |  |
| GUMAS_NAMING_PROTOCOL_v0.1.md | KEEP |  |  |
| GUMAS_Physical_Galaxy_Packet_v0.1.md | KEEP |  |  |
| L2_GUMAS_SHIP_REGISTRY_v1.0.md | KEEP |  |  |
| PR_L2_GUMAS_ARCHITECTURAL_ENHANCEMENTS.md | KEEP |  |  |
| aurora_gumas_conversation_export.html | KEEP |  |  |
| gumas_l_2_galactic_map_source_of_truth.md | KEEP |  |  |
| l_2_physical_locations_index_deduplicated_draft_v_1.md | KEEP |  |  |
| gumas_origin_thread_synthesis_staging_dossier_v_0.md | KEEP (CANONICAL STAGING) | gumas_origin_thread_synthesis_staging_dossier_v0.5_canonical.md |  |
| l_2_dossier_gumas_reference_packet_machine_readable.md | REPLACE (CORRUPT TAIL) | l_2_dossier_gumas_reference_packet_machine_readable_v0.3.1_dedup.md | Ends with stray characters; superseded by v0.3.1 dedup. |

## 4) Recommended next “conflict settle” pass (fast, high value)

1) Decide which **staging dossier line** is the one you want to keep alive going forward (I recommend v0.5 as the active staging line; v0.3 stays as legacy reference).  
2) Promote the machine-readable packet v0.3.1 as the *only* one referenced by tooling (the others become “source variants / archive”).  
3) Optional but powerful: create a single `CANON_INDEX` document that declares *primacy* (what wins in a conflict):
   - Map source-of-truth > location index / registries > runtime machine-readable packet > world bible / PR docs (design notes).

That last step prevents “silent drift” because every future merge has an explicit tie-break rule.

— Built for consistency, clarity, and care.
