# Archive Navigation Guide

## Purpose
`archive/` stores non-canonical historical materials with traceability manifests.

## Sections
- `bundles/`: zip package history.
- `legacy_dirs/`: extracted historical directory snapshots.
- `legacy_code/`: legacy standalone Python files.
- `research_docs/`: markdown/docx research corpus.
- `data_exports/`: large generated outputs and snapshots moved out of active scope.
- `reference_assets/`: reserved category for curated static references.
- `manifests/`: source-to-destination move logs and checksum evidence.

## Retrieval Workflow
1. Locate item class in this guide.
2. Resolve exact path via `manifests/move_manifest__*.tsv`.
3. Verify checksum if required.
4. Copy into a working location; avoid moving canonical archive originals.
