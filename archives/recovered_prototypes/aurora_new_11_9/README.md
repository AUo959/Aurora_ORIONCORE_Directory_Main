# aurora_new_11_9

**Status:** archived local-only material. Not canon, not active runtime input, and not imported by any code in this repository.
**Inventory item:** B2 of the 2026-11-28 local-only sweep, landed 2026-12-08. Provenance, conversions and redactions: [RECOVERY_RECORD__2026-12-08.md](../../recovered_records/local_only_sweep_2026-12-08/RECOVERY_RECORD__2026-12-08.md); per-file original paths: [PATH_MAP__aurora_new_11_9.tsv](../../recovered_records/local_only_sweep_2026-12-08/PATH_MAP__aurora_new_11_9.tsv).

The November 2025 Aurora restructure workspace (`projects/Aurora_New_11_9/` in the owner's local clone), in its original numbered layout:

- `02_DOCUMENTATION/`: Aurora core reference, automation integration guide, the MCP Shuttle Bay proposal and technical spec, the Opus 4.5 integration analysis, a "Precision Hour" station vignette, and the current-system summary (converted from `.docx`).
- `03_SPECIFICATIONS/`: canon protocol bootstrap, PDP v1/v2 specifications and their CSV tables, pneumatic validation metrics. The PDP v2 MVP code itself landed in superloop-workshop #12.
- `04_DEVELOPMENT/`: Oppy v2.1 JavaScript system, the L2 meta-agent API, staging notes and patch.
- `05_INTEGRATION/Advanced_HR/`: HR module v3.0 "Helios" (2025-11-11): module, config, deployment guide, executive summary. **This is the predecessor of aurora-cloudbank-symbolic `modules/hr/`**, which carries a later `aurora_hr_module_advanced_v3.py`; keep this copy as lineage, not as a second implementation.
- `06_ARCHIVES/`, `07_INDICES/`: the reorganization plans, file classification, validation report, lessons learned and the CloudBank code review of that time.

41 files; SHA-256 and byte counts are in [MANIFEST_SHA256.txt](MANIFEST_SHA256.txt). Only files whose content was in no repository history were landed (38 were already committed). Zips, PDFs, compiled `.pyc` files and a 1.3 MB PNG stay local. The automation guide's SMTP and API credentials are placeholders.
