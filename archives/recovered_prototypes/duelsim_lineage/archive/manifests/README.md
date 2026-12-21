# Manifest Format Guide

## Files
- `move_manifest__*.tsv` — item-level move records.
- `duplicates__2026-03-04.tsv` — known duplicate hash evidence.

## `move_manifest` Columns
- `category`: logical classification (`bundle`, `legacy_dir`, `research_doc`, etc.).
- `item_type`: `file` or `dir`.
- `source_path`: original absolute path.
- `dest_path`: archived absolute path.
- `size_bytes`: file size when applicable.
- `sha256`: checksum for file rows.

## Usage
- Audit provenance for any archived item.
- Reconstruct historical layout if needed.
- Validate archive integrity over time.
