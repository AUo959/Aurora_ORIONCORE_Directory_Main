# gumas_recovery_2026-08

**Status:** archived local-only material. Not canon, not active runtime input, and not imported by any code in this repository.
**Inventory item:** B17 of the 2026-11-28 local-only sweep. Full provenance, exclusions and redactions: [RECOVERY_RECORD__2026-11-28.md](../local_only_sweep_2026-11-28/RECOVERY_RECORD__2026-11-28.md).

August 2026 GUMAS recovery documents: addenda A, C, D, E, F and G, the landing kit, engine-lineage sources, dedup manifests and the unrecoverable-zip-members manifest. Zips, git bundles and _to_delete/ were left out; GUMAS_RESTORATION_BRANCH_ARCHIVE stays local (its branch still exists on GitHub).

- 29 files. Each one's SHA-256 and byte count is in [MANIFEST_SHA256.txt](MANIFEST_SHA256.txt).
- Only files whose content was in no repository history were landed. Files already committed somewhere were left out.
- Files are byte-identical to the local originals except where the recovery record lists a redaction. `.gitattributes` turns off line-ending normalization so the bytes stay as recorded.
- Finder-duplicate names of the form `X 2.ext` are stored as `X__copy2.ext`, because this repository ignores `* 2.*`.
