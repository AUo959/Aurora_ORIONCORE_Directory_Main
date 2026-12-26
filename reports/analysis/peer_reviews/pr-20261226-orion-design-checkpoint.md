# Peer review: Orion Station design checkpoint, P0 through 10P

- Review ID: `pr-20261226-orion-design-checkpoint` (machine record: `.json` beside this file)
- Follows: `pr-20261219-orion-design-stack-interim`
- Target: ORIONCORE #200 through #430 (126 stacked `codex/orion-*` drafts), diff base `a2dfa1e0`, tip `d940691c`
- Author platform: codex. Reviewer: claude-code

## Verdict: approve-with-notes

Approved to land as review-only design evidence. No canon promotion. CanonRec #31 is not decided here.

Checkpoint review of the whole Orion design stack, P0 to 10P. P0 to 9X carry the interim review of 2026-12-19. This review re-ran every gate on the full stack and read the 18 phases added since (9Y to 10P). It checks reproducibility, evidence labels and landing safety. It does not certify the engineering.

## Re-verified gates

| Gate | Result | Evidence |
| --- | --- | --- |
| additive-only diff | pass | 624 files added, +185,873 lines, none modified or deleted |
| one linear chain | pass | Every draft head from #200 to #430 is an ancestor of the #430 head |
| merge with main | pass | No conflicts, no overlapping paths; main at 6e0e349 |
| design tests at pins | pass | 126 of 126 files on Python 3.12 and 3.13, numpy 2.5.5, scipy 1.18.1, hash seed 0 |
| browser checks | pass | 25 of 25 files that carry browser checks |
| relative links | pass | 3,761 links checked. Two pointed at a wrong date in the file name and are corrected in the landing PR |
| secrets and private material | pass | No matches |
| arithmetic re-derivation, 9Y to 10P | pass | Floor mass 114.0 t at 30 mm; refraction offset 15.61 mm; under-floor space 8.00, 4.57 and 3.82 m; corner distance 16.97 mm and reach 19.80 mm; four-face yields 65.61, 81.45 and 96.06 percent; Gamma cost $57.6 million |

## Interim findings

| ID | State | Detail |
| --- | --- | --- |
| f1 | resolved | Unmerged CanonRec #31 is now an explicit pinned input. The tests run against its commit, and the checkpoint page says the 112 cabins are not canon. |
| f2 | resolved | The runner requires CloudBank at 2b0a7a2d, so the weekly station refresh no longer breaks the P0 to P7 tests. |
| f3 | resolved | tests/requirements-orion-design.txt declares numpy and scipy. |
| f4 | resolved | The Liora fixture is fetched from #198 at 7293c27d and refused if its digest differs. |
| f5 | resolved | Cause found: the 9A result depends on Python set order. It reproduces with PYTHONHASHSEED=0, which the runner now sets. It fails with most other seeds. |
| f6 | resolved | The landing PR runs full CI plus a new job for all 126 design tests, and Codacy passes on it. The individual drafts had shown style and complexity findings on the study scripts. Those scripts are unchanged. |
| f7 | resolved | RULING-RESIDENTIAL-EXPANSION is recorded in CanonRec. It sets no cabin count, so CanonRec #31 stays a separate decision. |
| f11 | changed | Landed as one checkpoint instead of four phase PRs. The chain is linear and only adds files, so splitting it would add review steps without isolating any risk. |
| f12 | resolved | Four 10-series tests (10J to 10M) compared floats exactly and failed on GitHub's processors in the last digits. They now allow one part in a billion on floats. Counts, flags, text and structure must still match exactly. |
| f13 | resolved | CodeQL raised 17 alerts on one display line in the 3D and Meridian viewers, where a menu label was written as HTML. The labels are fixed text in the same file, so it was not exploitable. The label is now written as plain text. |

## Not run

The Geant4 replays and the shielding-archive comparison need external data and
were skipped, as they are in the authors' own runs.
