# DRIFT_LOG — GitHub Snapshot Intake (2026-02-06)

## Observed Drift Vectors
- **Placeholder/empty artifacts:** Some files are empty (sha256 of empty content), including `.aurora/ORION_STATION_CREW_MANIFEST.md` (likely a stub).
- **Version coexistence drift:** “v1” and “v2” documents for the same subsystem coexist (e.g., GUMAS status module). Without an explicit pointer, downstream agents may diverge.
- **Authority-pointer drift:** L1 roster claims an authority JSON registry that is missing in this snapshot.

## Containment Actions (recommended)
- Establish a single “authority pointer” file (or update roster references) so L1 canon has an unambiguous source-of-truth.
- Add a repo policy for version supersession (e.g., `README_v2.md` supersedes `README.md`).
- Confirm whether `aurora_venv/` is intentionally vendorized; if not, quarantine it from promotion workflows.

*Built for consistency, clarity, and care.*
