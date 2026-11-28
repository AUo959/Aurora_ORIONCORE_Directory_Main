# run_seed42_turn201_20260320

**Status:** archived local-only material. Not canon, not active runtime input, and not imported by any code in this repository.
**Inventory item:** B18 of the 2026-11-28 local-only sweep. Full provenance, exclusions and redactions: [RECOVERY_RECORD__2026-11-28.md](../../recovered_records/local_only_sweep_2026-11-28/RECOVERY_RECORD__2026-11-28.md).

Event ledgers, outputs and hourly retrospectives for the 201-turn seed-42 run of 2026-03-20. Not covered by ../manifest.json, which lists only the hour_aboard directories; this directory has its own MANIFEST_SHA256.txt.

- 329 files. Each one's SHA-256 and byte count is in [MANIFEST_SHA256.txt](MANIFEST_SHA256.txt).
- Only files whose content was in no repository history were landed. Files already committed somewhere were left out.
- Files are byte-identical to the local originals except where the recovery record lists a redaction. `.gitattributes` turns off line-ending normalization so the bytes stay as recorded.
- Finder-duplicate names of the form `X 2.ext` are stored as `X__copy2.ext`, because this repository ignores `* 2.*`.

`run/advanced_event_ledger.ndjson` (over 5 MB) is not committed because CI rejects tracked files over 1 MB. It remains in the owner's local workspace; see the recovery record.
