# Orion fusion-era shielding study, 2026-12-12 (recovered)

Status: candidate design evidence. Not canon, not a radiation design, not an approval to occupy anything.

`ORION_L1_FUSION_SHIELDING_CODEX_ARCHIVE_2026-12-12.zip` is the original archive, byte for byte. It was only on the owner's Mac until 2026-12-27.
`extracted/` holds its readable documents, unchanged. Links there to the model, inputs, results and provenance
resolve inside the zip. Start at `extracted/CODEX_HANDOFF.md`.

SHA-256 of the zip: `860d2b55a5279a5c34fdbf590b92fbcd303c781e9f03d45020b176b062603c1f`

## Why it matters

Three studies on main pin this exact file as their control input:

- `docs/ORION__REPORT__INTEGRATED_DEVELOPMENT__v1.0__2026-12-12.md` (6D-6)
- `docs/ORION__REPORT__HABITATION_SHIELDING__v1.0__2026-12-12.md` (6D-7)
- `docs/ORION__REPORT__RADIATION_RESILIENCE__v1.0__2026-12-12.md` (6D-8)

Without the file, eight of their tests were skipped and nobody else could reproduce the results. The path and digest
are now in `catalog/orion_design_pins.json`, and `tools/orion_design_tests.py` uses the file by default.

## Checked on 2026-12-27

- All 15 entries in the archive's `SHA256SUMS` match.
- The model reproduces its four result files byte for byte, and its 17 tests pass.
- With the archive set, the eight skipped tests in the three studies pass. One Geant4 test stays optional.

## What is still open

The handoff has five steps. The studies above cover step 1 (reproduce) and start on step 2 (real geometry and
transport). Steps 3 to 5 were not checked one by one against the later Orion studies.
