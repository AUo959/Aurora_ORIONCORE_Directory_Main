# Recovery Record: local-only sweep #2 (N2–N4)

**Date:** 2026-12-08
**Owner decision (2026-12-08):** land N1 (CanonRec) and N2–N4 (this repository) from the second `~/dev` local-only sweep.
**Executed by:** Claude Code, owner-directed (project thread "Find overlooked local-only work"). The first sweep's record is [RECOVERY_RECORD__2026-11-28.md](../local_only_sweep_2026-11-28/RECOVERY_RECORD__2026-11-28.md). N1 (the 2026-11-30 Velar ACE re-run) landed separately in CanonRec under `reports/ace_runs/velar_remnant__2026-11-30/`.

## Status

Archive only. Nothing here is canon, active station state or runtime input, and no code in this repository imports it.

## Where each item went

Paths on the left are relative to the owner's local `~/dev/`.

| Item | Original path | Archive path | Landed | Excluded |
|---|---|---|---|---|
| N2 | `Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/*.md`, `PROJECT_KNOWLEDGE/`, `SIM_HARVEST_26/` | `archives/recovered_records/gumas_sim_2_5_design_2026-02/` | 23 | `OPAL2_TREASURE_MAP.md` (already in history), `SIM_HARVEST_26/THREAD_Meta_Narrative_Canvas_ConstellationForge.pdf` (PDF, not scanned) |
| N3 | `Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS_SEED99/`, uncovered files of `SIM_ENGINE_OUTPUTS/` | `archives/historical_simulation_outputs/gumas_sim_2_5_outputs_2026-03/` | 58 | zips and the 5 MB seed-42 ledger already held back on 2026-11-28 |
| N4 | `aurora_exhibit_site/` | `archives/recovered_records/aurora_exhibit_site_2026-07/` | 11 | `.vercel/` project link, `.gitignore` |

Each archive directory has its own `README.md`, `MANIFEST_SHA256.txt` and a `.gitattributes` with `* -text`.

## Why these were missed on 2026-11-28

The first sweep reported `PROJECT_KNOWLEDGE/`, `SIM_HARVEST_26/`, `SIM_ENGINE_OUTPUTS_SEED99/` and `aurora_exhibit_site/` as having no unique files, and did not list the loose `GUMAS_SIM_2.5/*.md` design documents. A rerun on 2026-12-08 hashed each file (`git hash-object --no-filters`) against every blob in nine local object databases plus GitHub `main`, and found all of them absent.

## Method

1. Packed on the owner's Mac into `~/dev/_claude_transfer_20261208/` and copied into a sandbox.
2. **Dedup** by git blob hash, as above. Only files found in no history were landed.
3. **Secrets and PII:** regex scan for API keys, tokens, private keys, AWS keys, Google keys, Slack tokens, pre-signed S3 tokens, emails and phone numbers; then a keyword scan for personal, legal, medical, family and student content. Every keyword hit was read: all were technical or fictional uses ("diagnostics", "court" as an evidence metaphor, a hypothetical classroom study).

## Redactions and transforms

| File | Change | Original SHA-256 |
|---|---|---|
| `gumas_sim_2_5_design_2026-02/QGIA Geopolitical Knowledge Library.md` | 9 expired pre-signed S3 links (Perplexity file uploads carrying `x-amz-security-token`) replaced with `https://redacted.invalid/presigned-s3-url-removed` | `cdbb850ac11a99833c56329cd38dca840660928a25a5229fc79d2b3dfb30f4c1` |
| `gumas_sim_2_5_design_2026-02/PLAN__Geometric_Heuristic_Engine.md` | renamed from `PLAN:Geometric_Heuristic_Engine.md`; bytes unchanged | — |
| `gumas_sim_2_5_outputs_2026-03/SIM_ENGINE_OUTPUTS_SEED99/advanced_event_ledger.ndjson.gz` | gzipped (`gzip -9 -n`) to stay under the CI 1 MB limit | `93c1ea695edd1c38cbd22f21d2435f3fcbdb107328816168deb65f9cefed8195` (4,044,393 bytes) |

Manifests record the committed bytes.

## Not touched

Everything the 2026-11-28 record lists as never-commit stays local. The remaining sweep candidates (Aurora_Sim_Architecture 2025 files, the ORION_ORD workbench review-fix package, QGIA one-pagers, DuelSim lineage, the agent capsule prototype, and the open 11-28 items) are in the owner's inventory and were not part of this landing.
