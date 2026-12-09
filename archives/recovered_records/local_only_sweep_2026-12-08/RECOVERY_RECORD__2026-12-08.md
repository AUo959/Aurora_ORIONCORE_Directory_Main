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

Everything the 2026-11-28 record lists as never-commit stays local. Batch 2 below covers the remaining sweep candidates N5–N10.

## Batch 2 (N5–N10), same day

Owner decision (2026-12-08): "proceed with the next batch". Same method as above: blob-hash dedup (against local histories and GitHub `main`), then secrets, email, phone and personal-content scans. Keyword hits were all technical or historical-fencing uses ("students" of fencing masters, "custody" as a scenario variable). Every original path is in [PATH_MAP__batch2.tsv](PATH_MAP__batch2.tsv).

| Item | Original path (under the local `Aurora_ORIONCORE_Directory_Main/`) | Archive path | Landed | Converted from docx | Excluded (zip/pdf) |
|---|---|---|---|---|---|
| N5 | root of the local ORIONCORE clone (`QGIA_*.md`, `# QGIA Operational Axiom v3.xml`) | `archives/recovered_records/qgia_runtime_docs_2026-06/` | 3 | 0 | 0 |
| N6 | `_staging/orion_ord_review_fix/` | `archives/recovered_prototypes/orion_ord_promotion_workbench_v0.5.0_reviewfix/` | 38 | 0 | 0 |
| N7 | `GUMAS_SIM_2.5/Aurora_Sim_Architecture/` (loose files) | `archives/recovered_prototypes/aurora_sim_architecture_2025/` | 37 | 11 | 5 |
| N8 | `GUMAS_SIM_2.5/DuelSim/` (except the `DuelSim_v2.0` repo) | `archives/recovered_prototypes/duelsim_lineage/` | 129 | 1 | 20 |
| N9 | `GUMAS_SIM_2.5/AGENT_CAPSULE_PROTO__v0.1.0__2026-02-16__STRUCTURED 2/` | `archives/recovered_prototypes/agent_capsule_proto_v0.1.0/` | 14 | 0 | 0 |
| N10 | `GUMAS_SIM_2.5/` loose zips, PDFs, docx and HTML | `archives/recovered_records/gumas_sim_2_5_reports_2026-02/` | 3 | 2 | 25 |

Files already in history were dropped before this table: 10 in N6, 2 in N7, 1 in N10 (`ORION_SCENARIO_CATALOG_v0_2_15.html`).

**Conversions.** `.docx` files were converted with `pandoc -f docx -t gfm --wrap=none`; embedded images are not carried over. The originals stay local. Original SHA-256 of each:

| Converted file | Original `.docx` SHA-256 |
|---|---|
| `archives/recovered_prototypes/aurora_sim_architecture_2025/Sim Architecture V3_doc1.md` | `7e9fa41b6a52d87f0dc90aa9c3bad2017826717da6d51e497ac05a3a293b96bb` |
| `archives/recovered_prototypes/aurora_sim_architecture_2025/Sim Architecture V3_doc8.md` | `08ca01e53565ac8f9b6be5ce3493055c3d62e8a4726a630cd94d4ca9bd31fbd5` |
| `archives/recovered_prototypes/aurora_sim_architecture_2025/Sim Architecture V3_doc5.md` | `dcb303e360df1cf7e8649cfe0642b9911f4fbef905ae695a171de7c7ddc49b0b` |
| `archives/recovered_prototypes/aurora_sim_architecture_2025/Document (12).md` | `3d76b4c704cc4a9c3b7c98bd888378b9cd606a070fc4d8bcbcce34cbb071c7b0` |
| `archives/recovered_prototypes/aurora_sim_architecture_2025/Sim Architecture V3_doc9.md` | `2c517288f79b98e5f8f9eae85f57f8dd4f6831059608b7182aaa89fabb048d5c` |
| `archives/recovered_prototypes/aurora_sim_architecture_2025/GUMAS_Team_Department_Breakdown.md` | `337ee1779ae2af2e8271356066fd5cc43cb98e768f4c5815eae7fea67631a92f` |
| `archives/recovered_prototypes/aurora_sim_architecture_2025/Sim Architecture V3_doc3.md` | `daf2b8cbcc671e7fd127e2363f63c40c935d13cbbdad4174626f67d01f33328e` |
| `archives/recovered_prototypes/aurora_sim_architecture_2025/Sim Architecture V3_doc6.md` | `be33bd598ecd3925134e1a6cc776c7bf086b9c6a3ad6186f8a4ab1f415ae10a9` |
| `archives/recovered_prototypes/aurora_sim_architecture_2025/Sim Architecture V3_doc4.md` | `678568fcf5db1abb3bceb2427470730fea4e475481fe9c9bba50a760276ece95` |
| `archives/recovered_prototypes/aurora_sim_architecture_2025/Sim Architecture V3_doc7.md` | `f333a7631071da0d1faa78b13895cf7bff8d8703b2cab82bd9b96ed40587133d` |
| `archives/recovered_prototypes/aurora_sim_architecture_2025/Sim Architecture V3_doc2.md` | `8bdfaa5a39963e38ba5b8e9bb75470ab367983b19e3ef063b868c4dd873c0eec` |
| `archives/recovered_prototypes/duelsim_lineage/archive/research_docs/Duel Sim v1.0.1 Review.md` | `9cecf17870973eae9f8a5a7738caa04c2ba91a77dca8a33ea1129e059a514607` |
| `archives/recovered_records/gumas_sim_2_5_reports_2026-02/ENGINEERING_REVIEW_ANALYSIS.md` | `a090650596ae5c71d13efdf5b2188f064ae6433f5a728c48da27467dfaf96d41` |
| `archives/recovered_records/gumas_sim_2_5_reports_2026-02/META_ANALYSIS_GUMAS_SIM_2.5__v1.0__2026-02-19.md` | `889d3067631b6b335488ebe94a89ae7f69c735db3556b44dfa5558b538c5be47` |

**Redactions and transforms.**

| File | Change | Original SHA-256 |
|---|---|---|
| `archives/recovered_prototypes/orion_ord_promotion_workbench_v0.5.0_reviewfix/zipwiz_fixed.json` | home path rewritten to ~ | `b33e21d5041c654530c8f4a7b6ec22ac02a71c6f8a765c03604b9891174c6fc9` |
| `archives/recovered_prototypes/orion_ord_promotion_workbench_v0.5.0_reviewfix/zipwiz_fixed.md` | home path rewritten to ~ | `4d969de0a9905be59b90f4b16cafa62257a4896f9043325512a22aad2b7b1279` |
| `archives/recovered_prototypes/duelsim_lineage/archive/manifests/duplicates__2026-03-04.tsv` | home path rewritten to ~ | `3c37afd01f9a6c8799e440248713da2a323a6ca1311d345f214178bd6a6bcdf5` |
| `archives/recovered_prototypes/duelsim_lineage/archive/manifests/move_manifest__2026-03-04T151046.tsv` | home path rewritten to ~ | `4e8287cb2d0c2b5219a269f72c73af125f764e311f3ec145cc2d5d48da89617d` |
| `archives/recovered_prototypes/duelsim_lineage/archive/manifests/move_manifest__2026-03-04T151301__repo_artifacts.tsv` | home path rewritten to ~ | `b365ca747cdc8a4e0e737a764c22bd0c636ba25eff1a1384dd6aa5dbc4799b90` |
| `archives/recovered_prototypes/duelsim_lineage/archive/research_docs/Duel Simulator Analysis.md` | pre-signed S3 links replaced | `8804ffd920441a84eacd6a52ea50a1c0704e4c9938310be0954b63d804e92f4f` |
| `archives/recovered_prototypes/duelsim_lineage/archive/data_exports/duel_scenario3_results.json.gz` | gzipped (`gzip -9 -n`), original 13,369,078 bytes | `508865c5fcb69220790ed5db1dc78d33bccf06391e9d399fdaafcaf70639c896` |
| `archives/recovered_prototypes/duelsim_lineage/archive/research_docs/For a sub project, I am researching historical fen.md.gz` | gzipped (`gzip -9 -n`), original 1,420,899 bytes | `51a61098a106f80c2546d154c131b8222e111d2582cb928d56acc181e0d1e2cd` |
| `archives/recovered_prototypes/duelsim_lineage/archive/data_exports/test_exports_snapshot__2026-03-04/ganryujima_1612.json.gz` | gzipped (`gzip -9 -n`), original 2,038,651 bytes | `4fd09133b6e95d3f9bdb62a4b71d6e1d86043e2a9a8c7613a0f9db383176f08a` |
| `archives/recovered_prototypes/duelsim_lineage/archive/data_exports/test_exports_snapshot__2026-03-04/jean_louis_vs_nadi.json.gz` | gzipped (`gzip -9 -n`), original 2,307,653 bytes | `cd0e1b372374f3673110fe9379efe96acbac080b8274c51fee9d58391473b736` |
| `archives/recovered_prototypes/duelsim_lineage/archive/data_exports/test_exports_snapshot__2026-03-04/rt_jean_louis_vs_nadi.json.gz` | gzipped (`gzip -9 -n`), original 1,173,259 bytes | `5ebcdfb6325c96139f94b539fa3f6ec369de9c64921bc115c832d8dc177cf1f6` |
| `archives/recovered_prototypes/duelsim_lineage/archive/data_exports/test_exports_snapshot__2026-03-04/rt_ganryujima_1612.json.gz` | gzipped (`gzip -9 -n`), original 1,034,108 bytes | `8052533ec85f7d95e4d0c9efa93152495b055f646682f1676de7492a9a43f954` |
| `archives/recovered_prototypes/duelsim_lineage/archive/data_exports/test_exports_snapshot__2026-03-04/large_export.json.gz` | gzipped (`gzip -9 -n`), original 3,923,324 bytes | `1d1487ae6ebf0752cfa7b9f8127a8b45e1e1b5d8da4cb31834b851883d910cef` |
| `archives/recovered_prototypes/duelsim_lineage/archive/data_exports/test_exports_snapshot__2026-03-04/val_test.json.gz` | gzipped (`gzip -9 -n`), original 1,457,474 bytes | `9395a596416af85bb873de1f78c33444d22ca25b1044778a416f50276b88a44d` |
| `aurora_sim_architecture_2025/capsule_linter.py`, `hdeplusplus.py` | leading space removed from the file name | — |
| `aurora_sim_architecture_2025/Project Manifest - Aurora Reflective Symbolic System.txt` | colon in the file name replaced | — |
| `qgia_runtime_docs_2026-06/QGIA Operational Axiom v3.xml` | leading `# ` removed from the file name | — |
| `duelsim_lineage/README__original_2026-03-05.md` | renamed from `README.md` so the archive README can sit beside it | — |

Still local after batch 2: all zips and PDFs above, the 11-28 carried-forward items (B2 `projects/Aurora_New_11_9/`, B9 intake remainder, B10 `intake/text_*`), and the never-commit list.

## Batch 3: Aurora_New_11_9 (11-28 item B2), 2026-12-09

Owner decision (2026-12-09): "Start here" on the Aurora_New_11_9 docs and specs. Same method as above.

Source: `projects/Aurora_New_11_9/` in the local ORIONCORE clone → `archives/recovered_prototypes/aurora_new_11_9/`. Landed 39, converted from docx 2, already in history 38, excluded 18 (zips including a 2026-02-15 backup zip, PDFs, `.pyc`, one oversize PNG). Per-file map: [PATH_MAP__aurora_new_11_9.tsv](PATH_MAP__aurora_new_11_9.tsv).

Advanced_HR v3.0 here is the predecessor of aurora-cloudbank-symbolic `modules/hr/`, which already holds a later `aurora_hr_module_advanced_v3.py`.

| File (under `archives/recovered_prototypes/aurora_new_11_9/`) | Change | Original SHA-256 |
|---|---|---|
| `06_ARCHIVES/Legacy_Versions/Aurora_Reorganization_Implementation_Plan.md` | converted from `.docx` with pandoc (`-t gfm`) | `377f92b30ab957345a3d6d8a204d8937c542a0b986cba5d73fc644830e4eec86` |
| `02_DOCUMENTATION/Aurora_Core/Current System Summary (Layered Architecture & Key Constraints).md` | converted from `.docx` with pandoc (`-t gfm`) | `d06b751474b59f9103749a2d63f4d1e2c5456363497fe28c769ba55e1c074ba6` |
| `02_DOCUMENTATION/Aurora_Core/AURORA_COMPREHENSIVE_REFERENCE.md` | home path rewritten to ~ | `a219af4d1243f442fc4725e1930a58e5112e0ae2cec725ad62a8d8df3a2e6a3d` |
| `workflow_output/skill_finder/skill_map_20260305T075738Z.md` | home path rewritten to ~ | `960437097ba28c9d48b3a0aa997b96c07b6d3c31fa2c677d976304bf97eca1c6` |
| `workflow_output/skill_finder/skill_map_20260305T075738Z.json` | home path rewritten to ~ | `61289164f53f57bbfe64f38acb132843785a2e3fa0bc7a2efa41f69d5efd20d9` |
| `06_ARCHIVES/Legacy_Versions/FINAL_FILE_REORGANIZATION_MAP.md` | name of a personal file replaced with [personal file omitted] | `9f59549bd45bd4ae7e3dbcd454fd6c5b1cca93a6ed5440cb982f1fc8c63bf20a` |
| `06_ARCHIVES/Legacy_Versions/FINAL_REORGANIZATION_PLAN_VERIFIED.md` | name of a personal file replaced with [personal file omitted] | `10f1a5a6bab7835ebecc0e468ccfbbf12c57d9822883c7077a2c292bd61e22db` |
| `07_INDICES/Getting_Started/FINAL_COMPLETE_REORGANIZATION_PLAN.md` | name of a personal file replaced with [personal file omitted] | `c7856a05099a1a0d7016720522ffbc1e02abb5cd0c22e915b4b98f90cd0f6762` |
| `07_INDICES/Getting_Started/REORGANIZATION_EXECUTION_SUMMARY.md` | name of a personal file replaced with [personal file omitted] | `17712c642b8ecadc9d8000ce0f8668a9d3a9b83fcafb9d52a7f81a4e98e0072c` |

The automation guide's SMTP password and API key are placeholders (`your-…`, `YOUR_…`) and were left as written.
