# Peer review: crew knowledge, experience and memory-panel studies (COG-002 to COG-005)

- Review ID: `pr-20261228-crew-cognition-studies` (machine record: `.json` beside this file)
- Author platform: codex. Reviewer: claude-code. Date: 2026-12-28

All three can land. They are test and evidence files only: no runtime behavior, canon record or crew assignment changes, and each states its own limits fairly. After #45 merges, ORIONCORE needs its usual CanonRec repin.

## Verdicts

| PR | Head reviewed | Verdict |
| --- | --- | --- |
| [CloudBank #1920](https://github.com/AUo959/aurora-cloudbank-symbolic/pull/1920) | `8cd832a8` | approve |
| [CloudBank #1921](https://github.com/AUo959/aurora-cloudbank-symbolic/pull/1921) | `99604157` | approve-with-notes |
| [CanonRec #45](https://github.com/AUo959/CanonRec/pull/45) | `39cbeb41` | approve-with-notes |

## Findings

### f1 (CloudBank #1921, note)

Squash-merging and deleting the branch would strand six drafts.

- Evidence: #1929 is based on this PR's branch, and #1930, #1931, #1933, #1944 and #1945 are stacked above it.
- Requested change: Keep the branch after merging and retarget #1929 to main.

### f2 (CloudBank #1921, waived)

The random numbers are seeded study inputs, so those two warnings do not apply. The complexity comes from checks in a one-off study script. Codacy is not a required check on this repository.

- Evidence: Codacy check run 160763966945: table spacing, two warnings about non-cryptographic random numbers, and complexity 13 in `practice` against a limit of 8.
- Requested change: None required.

### f3 (CloudBank #1921, note)

Later runs will record that revision in their run manifest whatever code they use. This does not affect the results.

- Evidence: `REVISION` in `simulation/cog005_transfer.py` and `BASE_REVISION` in #1920's test are fixed at f5ea15bc.
- Requested change: Read the revision at run time if either script is reused for new evidence.

### f4 (CanonRec #45, note)

The report says only that the sketch's date is uncertain. The year is UNKNOWN, but the record does bound it.

- Evidence: Lin's profile at the cited revision says she designed the station's core for the 2020s prototype "by about 2021 at the latest", marked INFERRED_FROM_CANON.
- Requested change: Mention the bound. This need not hold the merge.

## Re-verified gates

| Gate | Command | Result | Evidence |
| --- | --- | --- | --- |
| COG-003/004 test | `python3 -m unittest discover -s tests -p test_cog_continuity.py`, merged with main | pass | 1 of 1 |
| COG-005 tests | `python3 -m unittest discover -s tests -p test_cog005_transfer.py`, merged with main | pass | 6 of 6 |
| COG-005 published table | `trial(seed)` for seeds 1 to 12 and 101 to 112 | pass | Every count in the report reproduced exactly, including 463, 185, 544 and 460, 221, 534 of 576; all 24 seeds favour matched practice, follow-up gains 1 to 40 |
| CanonRec validation | `make validate`, merged with main | pass | 30 tests, 0 new findings |
| #45 profile claims | Compare with the five profiles at the cited revision d0651a62 | pass | Dates, titles, source keys and founding status match; the five files are unchanged on main |
| #45 schedule claims | Read the crew continuity report at 896bca96 | pass | Rivers and Zhao 40 and 56 shared hours; Sorensen with either 0 and 0 |
| GitHub checks | Check runs on the three heads | pass | #1920 and #45 green. #1921 green except Codacy, see f2 |

## Not run

The full CloudBank suite was not repeated locally; CI Check is green on both heads.
