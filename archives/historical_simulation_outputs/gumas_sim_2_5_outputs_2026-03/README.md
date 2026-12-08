# gumas_sim_2_5_outputs_2026-03

**Status:** archived local-only material. Historical simulation evidence; not canon, not active runtime input, not rerun.
**Inventory item:** N3 of the 2026-12-08 local-only sweep. Provenance: [RECOVERY_RECORD__2026-12-08.md](../../recovered_records/local_only_sweep_2026-12-08/RECOVERY_RECORD__2026-12-08.md).

- `SIM_ENGINE_OUTPUTS_SEED99/`: the seed-99 GUMAS 2.5 run of 2026-03-17 (turns 1–153): per-checkpoint summaries and evidence, hourly retrospectives, skill output and the event ledger.
- `SIM_ENGINE_OUTPUTS/`: files from the local seed-42 output folder that were not covered by `../run_seed42_turn201_20260320/` (2026-11-28, B18): the folder README and validation checklist, the engine validation report, the latest L2 crisis assessment, the turn 122–123 retrospectives of 2026-05-21, the latest ledger and skill output (2026-07-21), and `recovered_reference/memory_system__recovered_2025.py` (reference only, not imported).

58 files; SHA-256 and byte counts are in [MANIFEST_SHA256.txt](MANIFEST_SHA256.txt). `SIM_ENGINE_OUTPUTS_SEED99/advanced_event_ledger.ndjson` is stored gzipped (`gzip -9 -n`), because CI rejects tracked files over 1 MB. The original is 4,044,393 bytes with SHA-256 `93c1ea695edd1c38cbd22f21d2435f3fcbdb107328816168deb65f9cefed8195`; `gunzip` restores it exactly.
