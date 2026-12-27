# Orion Station design checkpoint, 2026-12-26

This page is the entry point to the Orion Station design studies on `main`.
The checkpoint lands phases P0 through 10P, which were 126 stacked drafts
(ORIONCORE #200 to #430). It was requested by the Pilot on 2026-12-26 so that
design work can continue from `main`.

**Status: review-only design evidence.** Landing a study here does not make it
canon. CanonRec stays the canon authority. Each report marks what is
established, proposed or unresolved, and those marks still apply.

## Where to start

| Read | For |
|---|---|
| [What must be true, v4.0](ORION__REGISTER__WHAT_MUST_BE_TRUE__v4.0__2026-12-15.md) | Numbered requirements through 7Z. Phases 8 to 10 record theirs in their own reports. |
| [Integrated station, 9X](ORION__REPORT__INTEGRATED_ORION__v1.0__2026-12-19.md) | The latest whole-station layout |
| [3D model v3.2](ORION__MODEL__STATION_3D__v3.2__2026-12-19.html) | Offline viewer, download and open |
| [Observatory floor, 10P](ORION__REPORT__DUAL_FLOOR__v1.0__2026-12-26.md) | The latest study, and the brief for 10Q |
| [Final peer review](../reports/analysis/peer_reviews/pr-20261226-orion-design-checkpoint.md) | What was checked before landing, and what is still open |

## Phases

| Phase | PRs | Subject |
|---|---|---|
| P0 to 6D-13 | #200 to #233 | Evidence register, orbits, logistics, industry, passenger and crew protection |
| 7A to 7Z | #234 to #267 | Observatory, structure, power, gravity, optics and the first integrated layout |
| 8A to 8Z | #268 to #297 | Daily life, crew registry, watches, institutions and research |
| 9A to 9Z | #298 to #352 | Meridian transit, life support, residential wheel, integrated station 3.2 |
| 10A to 10P | #354 to #430 | Staffing, maintenance, Gamma Swarm and the Observatory optical wall and floor |

Files carry a version and a date. A newer file replaces an older one on the
same subject. The older file stays as the record that later studies import.

## Continue from here

1. Branch the next phase (10Q) from `main`, and open its PR against `main`.
2. Land each phase before starting the next, or stack at most a few drafts.
   Work based on another draft does not run the full checks.
3. If a branch already exists on top of #430, run `git merge origin/main` in it
   once and point its PR at `main`. The files are identical, so it merges
   cleanly and the diff shrinks to the new work.
4. Add new files instead of editing the dated ones.

## Run the tests

The design tests reproduce against pinned sources, not against today's
CanonRec and CloudBank. The pins are in
[`catalog/orion_design_pins.json`](../catalog/orion_design_pins.json).

```bash
pip install -r tests/requirements-orion-design.txt
export CANONREC=<CanonRec at its pin> CLOUDBANK=<CloudBank at its pin>
export LIORA_PORT=<tools/crew_life.py at its pin>
python tools/orion_design_tests.py
```

The runner refuses sources that are not at their pins and fixes the Python
hash seed at 0, because the 9A result depends on it. GitHub runs the same
command in the "Orion design tests" job. The runner supplies the shielding
archive from `archives/recovered_records/orion_fusion_shielding_2026-12-12/`.
Browser and Geant4 checks stay optional and are skipped there.

## Still open

- **112 private cabins.** The residential plan is CanonRec draft #31 and is not
  canon. Most studies from 8B onward load it from the pinned commit.
- **Physical unknowns.** The 0.9 g Observatory field has no accepted mechanism.
  Station power for the optical chamber does not close at useful resolution.
- **Side drafts.** #198 (Liora) and #235 (tugboat berthing) are separate work
  and are not part of this checkpoint.
