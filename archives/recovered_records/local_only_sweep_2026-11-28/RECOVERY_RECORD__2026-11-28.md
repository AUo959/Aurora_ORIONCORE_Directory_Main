# Recovery Record: remaining local-only archive batches

**Date:** 2026-11-28
**Owner decision (2026-11-28):** land the remaining batches of the `~/dev` local-only sweep (B6, B11–B18), keeping sensitive items out.
**Executed by:** Claude Code, owner-directed (project thread "Find important files not on GitHub"). Earlier landings from the same sweep: ORIONCORE #140, CanonRec #13 and #14, superloop-workshop #12.

## Status

Archive only. Nothing here is canon, active station state or runtime input, and no code in this repository imports it. Simulation outputs are historical evidence and were not rerun.

## Where each batch went

| Batch | Original path (under the local `Aurora_ORIONCORE_Directory_Main`) | Archive path | Landed | Already in history | Excluded |
|---|---|---|---|---|---|
| B6 | `projects/GUMAS_SIM_2.0/` | `archives/recovered_prototypes/gumas_sim_2_0/` | 158 | 82 | 1 |
| B11 | `intake/Threadcore Library/`, `projects/Aurora_New_9_22/{threadcore_opt,THREADCORE_v3.6_macrodrift_plus}/` | `archives/recovered_prototypes/threadcore_library/` | 69 | 0 | — |
| B12 | `projects/Aurora_Project_Cloudhub_Deploy/` | `archives/recovered_prototypes/cloudhub_deploy/` | 64 | 1 | 1 |
| B13 | `projects/GUI_Cloudhub/T1_Symbolic_Continuum_Export_20250409_FULLSCAN_LOCKED/`, `index.html`, `security_suite_v2.json` | `archives/recovered_prototypes/gui_cloudhub_2025-04/` | 10 | 0 | 2 |
| B14 | `projects/Auora2.5_DEV/` | `archives/recovered_prototypes/aurora_2_5_dev/` | 8 | 1 | 3 |
| B15 | `projects/Perplexity_Research/GUMAS-Staff-Rosters.md` | `archives/recovered_records/gumas_staff_rosters_perplexity/` | 1 | 0 | — |
| B17 | `recovery/` (documents, landing kit, lineage, manifests) | `archives/recovered_records/gumas_recovery_2026-08/` | 29 | 19 | — |
| B18 | `GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/archive/run_seed42_turn201_20260320/`, `hourly_retrospectives/archive/2026-03/` | `archives/historical_simulation_outputs/run_seed42_turn201_20260320/` | 329 | 0 | 1 |

[PATH_MAP.tsv](PATH_MAP.tsv) lists every file with its original path, archive path and status (`landed`, `already_in_history` or `excluded`).

B16 (`.codex_skill_edits/`, 38 files) was diffed against `skills/` instead of archived. Nothing needed merging:

- 19 files are already in repository history.
- The other 19 are snapshots dated 2026-03-06. That is before the 2026-05-30 consolidation of skills into `skills/` (`906311fb`). Every file has been changed in `skills/` since then (last commits 2026-05-30 to 2026-11-14).
- Line differences are mostly the old iCloud and `/Users/...` paths, which the repository has since replaced with `~/dev` and `~/.codex` paths.
- The only content found in the snapshots and not in `skills/` is in the skill-finder catalogs (`session_skill_catalog.json` and `general_utility_skill_catalog.json`). That is a `mesh-router` entry for a skill that does not exist in `skills/`, plus two `imagegen` scoring weights. Adding an entry for a skill that doesn't exist would be wrong, so nothing was merged.

The local `.codex_skill_edits/` folder can be deleted.

## Method

1. Copied from the owner's Mac into a sandbox with the file types below filtered out.
2. **Dedup.** Each file's git blob hash was checked against every object in the histories of all four project repositories (ORIONCORE, aurora-cloudbank-symbolic, CanonRec, superloop-workshop). Only files found in none of them were landed.
3. **Secrets and PII.** A regex scan covered API keys, tokens, private keys, AWS credentials, emails and phone numbers. A keyword scan for personal, legal, medical and family content followed. Each hit was read, and the results are below.

## Left out

- **Never collected:** zips, PDFs, `.docx`, git bundles, `.gz`, `.url` share links, `__pycache__`, `.DS_Store`, `_to_delete/`, `06_ARCHIVES/_REDUNDANT_FILES_ARCHIVED/`, `Orion_Links/`, and `recovery/GUMAS_RESTORATION_BRANCH_ARCHIVE__2026-08-18/` (its branch still exists on GitHub).
- **Excluded for privacy:**
  - Both `Aurora_Master_Knowledge_Core_v2.2.6b*.md` files (B13, 7 MB each). They are raw conversation dumps with personal content.
  - `comprehensive-context-index.md` (B12), which is personal and unrelated to Aurora.
  - Two personal notes and a support-planning CSV (B14).
- **Over the 1 MB CI limit, kept local:** `GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/archive/run_seed42_turn201_20260320/advanced_event_ledger.ndjson` (5.4 MB) and `projects/GUMAS_SIM_2.0/02_DEVELOPMENT/Project_Main/Project_Files_GUMAS2_0/Arch_Infographic.png` (6.2 MB). `ci.yml` rejects any tracked file over 1 MB.
- **Not touched:** recovery codes, API-key-bearing exports, student records and the raw session archives. None of them were in the batches.

## Redactions

| File | Change | Original SHA-256 |
|---|---|---|
| `archives/recovered_prototypes/gumas_sim_2_0/02_DEVELOPMENT/Engine/Integration_Latest_v1.3/Engine Room/Convergence Regulator Build Prep.md` | 8 pre-signed S3 URLs (x-amz-security-token) replaced | `45ae349996744320f16ac45e197823849b5754cbcaea35c60875bae37b34f8cc` |
| `archives/recovered_records/gumas_recovery_2026-08/GUMAS_LANDING_KIT__2026-08-18/0001-docs-gumas-land-forensic-lineage-dedup-re-audit-and-.patch` | author email in patch header replaced | `2a9496946b777f6cd089fee140c87cf0e2fa41810776506954ef87d450759a3f` |
| `archives/recovered_records/gumas_recovery_2026-08/GUMAS_LANDING_KIT__2026-08-18/0001-docs-gumas-land-forensic-lineage-dedup-re-audit-remo.patch` | author email in patch header replaced | `2dc3b8a081db1a0ee35781c0345ccb3b5a805d7137fed9d049a886292f7b7a50` |

Manifests record the committed bytes.

## Remaining scan hits (reviewed, kept)

- Absolute `/Users/travisstreets/...` paths in run metadata and indices. This repository already contains the same prefix in tracked files.
- Placeholder credentials such as `your-api-key-here`, `<github-webhook-secret>` and empty `ENV ..._SECRET=""`.

## Integrity

Each archive directory has its own `MANIFEST_SHA256.txt` and a `.gitattributes` with `* -text`, so line endings are not normalized. Finder-duplicate names `X 2.ext` are stored as `X__copy2.ext`, because the root `.gitignore` ignores `* 2.*`. `PATH_MAP.tsv` gives the original name.
