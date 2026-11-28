# gumas_sim_2_0

**Status:** archived local-only material. Not canon, not active runtime input, and not imported by any code in this repository.
**Inventory item:** B6 of the 2026-11-28 local-only sweep. Full provenance, exclusions and redactions: [RECOVERY_RECORD__2026-11-28.md](../../recovered_records/local_only_sweep_2026-11-28/RECOVERY_RECORD__2026-11-28.md).

GUMAS 2.0 development tree (projects/GUMAS_SIM_2.0/), which preceded the 2.5 and CloudBank engine. 06_ARCHIVES/_REDUNDANT_FILES_ARCHIVED was left out.

- 158 files. Each one's SHA-256 and byte count is in [MANIFEST_SHA256.txt](MANIFEST_SHA256.txt).
- Only files whose content was in no repository history were landed. Files already committed somewhere were left out.
- Files are byte-identical to the local originals except where the recovery record lists a redaction. `.gitattributes` turns off line-ending normalization so the bytes stay as recorded.
- Finder-duplicate names of the form `X 2.ext` are stored as `X__copy2.ext`, because this repository ignores `* 2.*`.

`02_DEVELOPMENT/Project_Main/Project_Files_GUMAS2_0/Arch_Infographic.png` (over 5 MB) is not committed because CI rejects tracked files over 1 MB. It remains in the owner's local workspace; see the recovery record.
