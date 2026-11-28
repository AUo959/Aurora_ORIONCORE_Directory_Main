# Provenance — ORION Proprietary Project Format Bundle (BAY02_1012)

## Source
Derived from:
- `ZIPWIZ.ORION.PROPRIETARY_FORMAT_ONLY.2026-02-08.BAY02_1012__STRUCTURED_ARCHIVE.zip`

## Normalization performed (no semantic deletions)
1. Repacked files into a slottable bundle directory with stable entrypoint + manifests.
2. Normalized filenames so the bundle’s paired-bundle sets share the same base name.
3. Added paired-bundle `.data.json` + `.schema.json` companions for:
   - Whitepaper
   - Doc Consumption Architecture
   - Engine Implementation Notes
4. Preserved original Markdown content; any changes are limited to build-tag normalization.

## Notes
- This bundle is **STAGING**: promote to canon only after review and acceptance into the primary repository.
- The engine should ingest **only** the `.data.json` files, validated against the schemas.

---
Built for consistency, clarity, and care.
