# DuelSim Archive

This directory preserves non-canonical workspace material moved out of the active project.

## Structure
- `bundles/`: root-level zip bundles.
- `legacy_dirs/`: extracted historical project directories.
- `legacy_code/`: legacy Python engine/preset files no longer in active scope.
- `research_docs/`: root-level markdown/docx research and notes.
- `data_exports/`: generated snapshots and large simulation outputs.
- `reference_assets/`: reserved for curated static reference assets.
- `manifests/`: traceability records (source -> destination, checksums, duplicate evidence).

## Recovery Procedure
1. Identify the desired item in `manifests/move_manifest__*.tsv`.
2. Confirm checksum integrity against the archived file.
3. Copy (do not move) archived material back into a working location as needed.
4. Keep `DuelSim_v2.0/` as the canonical active project unless intentionally re-canonizing.
