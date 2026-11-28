# aurora_2_5_dev

**Status:** archived local-only material. Not canon, not active runtime input, and not imported by any code in this repository.
**Inventory item:** B14 of the 2026-11-28 local-only sweep. Full provenance, exclusions and redactions: [RECOVERY_RECORD__2026-11-28.md](../../recovered_records/local_only_sweep_2026-11-28/RECOVERY_RECORD__2026-11-28.md).

Aurora 2.5 ethics layer, boundary-hardening runbook and Aurora_SelectiveIntegrationProtocol_v2.5.json, the spec the aurora-selective-integration skill cites. Personal notes and a support-planning CSV were left out.

- 8 files. Each one's SHA-256 and byte count is in [MANIFEST_SHA256.txt](MANIFEST_SHA256.txt).
- Only files whose content was in no repository history were landed. Files already committed somewhere were left out.
- Files are byte-identical to the local originals except where the recovery record lists a redaction. `.gitattributes` turns off line-ending normalization so the bytes stay as recorded.
- Finder-duplicate names of the form `X 2.ext` are stored as `X__copy2.ext`, because this repository ignores `* 2.*`.
