# gui_cloudhub_2025-04

**Status:** archived local-only material. Not canon, not active runtime input, and not imported by any code in this repository.
**Inventory item:** B13 of the 2026-11-28 local-only sweep. Full provenance, exclusions and redactions: [RECOVERY_RECORD__2026-11-28.md](../../recovered_records/local_only_sweep_2026-11-28/RECOVERY_RECORD__2026-11-28.md).

April-2025 T1 Symbolic Continuum export (alias and command registries, knowledge index, staff registry bundle) plus index.html and security_suite_v2.json. The two 7 MB Aurora_Master_Knowledge_Core_v2.2.6b files were left out because they are raw conversation dumps containing personal content.

- 10 files. Each one's SHA-256 and byte count is in [MANIFEST_SHA256.txt](MANIFEST_SHA256.txt).
- Only files whose content was in no repository history were landed. Files already committed somewhere were left out.
- Files are byte-identical to the local originals except where the recovery record lists a redaction. `.gitattributes` turns off line-ending normalization so the bytes stay as recorded.
- Finder-duplicate names of the form `X 2.ext` are stored as `X__copy2.ext`, because this repository ignores `* 2.*`.
