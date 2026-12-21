# Peer review (interim): Orion Station design stack, P0 through 9X

> **This review lands in the middle of the work.** The Orion design stack is
> still being written. This review covers the stack as of 9X (#322, head
> `8406744`) and does not judge phases that are unfinished or not yet written.
> Carry the findings forward into new phases. A final review happens on the
> landing PRs.

- Review ID: `pr-20261219-orion-design-stack-interim` (machine record: `.json` beside this file)
- Queue item: `orion-design-stack-landing` (added to `catalog/session_state.json` in the same PR)
- Target: ORIONCORE #200 through #322 (108 stacked `codex/orion-*` drafts), diff base `a2dfa1e` (#197), tip `8406744`; CanonRec #31 as a dependency
- Reviewed against: root `main` `f1b06f73`, 2026-12-19
- Author platform: codex. Reviewer: claude-code (protocol §5: canon and L1 design route to Claude)

## Verdict: approve-with-notes (direction), not ready to land

The method is sound and the canon discipline is good. The work should continue.
Before any of it lands on `main`, findings f1 to f4, f6 and f7 must be resolved.

## Re-verified gates

| Gate | Result | Evidence |
| --- | --- | --- |
| Stack tests against current CanonRec and CloudBank `main` | fail | 30 of 108 test files pass; causes are f1, f2 and f3 |
| Stack tests at the documented pins | 107 of 108 pass | CanonRec `786b12c` (#31), CloudBank `2b0a7a2d`, `LIORA_PORT` from #198, scipy and numpy installed, Python 3.13.18; f5 is the exception |
| Additive-only diff | pass | `git diff --shortstat a2dfa1e 8406744`: 542 files, +166,336, 0 deletions |
| Canon conformance spot check | pass | Wheel radius 67.07 m, 2 rpm, about 0.30 g agrees with CanonRec `physical_space` and the technical readout |
| Arithmetic re-derivation | pass | Ten published figures re-derived by hand (f9) |
| Codacy | fail | 857 new issues of at least minor severity across 108 PRs; the gate allows 0 |

## Findings

| ID | Disposition | Finding |
| --- | --- | --- |
| f1 | must-fix | **The stack depends on unmerged canon.** 40 test files fail with `FileNotFoundError` for `canon/L1/station/ORION__PLAN__RESIDENTIAL_FACILITIES__v1.0__2026-12-15.json`, which exists only in CanonRec draft #31. Land #31 and repin CanonRec before any phase that loads it, or make the loader degrade when the file is absent. |
| f2 | must-fix | **Pinned sources are read from the working tree.** 16 test files in the P0 to P7 family raise `source drift state`. The register pins CloudBank `.aurora/SIMULATION_STATE.json` by SHA-256. That digest matches CloudBank `2b0a7a2d` (#1790), but the weekly station refresh (#1793) rewrote the file in #1795 on 2026-12-12. All 16 pass against a worktree at `2b0a7a2d`. Read pinned sources with `git show <sha>:<path>`, as `CONSTELLATION_ARCHAEOLOGY` already does. Otherwise every Monday refresh breaks these tests again. |
| f3 | must-fix | **Dependencies are undeclared.** `scipy` is imported by `ORION__ANALYSIS__ORBITAL_GEOGRAPHY`, which most 8x and 9x tests load transitively. There are 6 scipy and 11 numpy imports, and ORIONCORE declares neither. |
| f4 | must-fix | **A fixture lives in another draft.** `LIORA_PORT` is `tools/crew_life.py` from #198 at `7293c27` (sha256 `3ccaa698…`). It is required to regenerate STATION_WEEK, OFF_WATCH and LIVING_RESEARCH_STATION. Land #198 first, or vendor the digest-checked fixture under `tests/fixtures/`. |
| f5 | note | **One snapshot does not reproduce.** `ORION__TEST__LIVING_RESEARCH_STATION` (9A) fails at the documented pins, both at the tip and at its own commit `f3baff2`. The snapshot has 900.0 and 882.0 L where the rerun gives 901.5 and 883.47 L water. State the Python version used, or regenerate the snapshot. |
| f6 | must-fix | **CI does not cover the stack.** Only #200, which is based on `main`, runs Tests & Workspace Verification, and it is green. The other 107 PRs run only Codacy and secret scans. Codacy reports 857 new issues across the stack (#200: 3, #322: 15). Landing PRs must run full CI and clear or scope the Codacy findings. |
| f7 | must-fix (owner) | **The canon authority in CanonRec #31 is unrecorded.** #31 sets `certainty: CANON` with `registry_authority: owner_delegated_design`, citing a Pilot authorization on 2026-12-15. No RULING-* record or source for that authorization exists. The Pilot confirms it, and it is then recorded as a ruling with its source. The 11 m engineering trial in the canon file is already superseded in the stack (9R and 9X carry a 12 m rim with 14 m terminal sections). Keep the dimensions explicitly provisional, or move them out of the canon record. |
| f8 | note | **The stack is invisible to the queue.** `session_state.json` on `main` had no task, review debt or handoff for the stack. This PR adds `orion-design-stack-landing`. |
| f9 | note (positive) | **Re-derived figures match.** 67.07 m at 2 rpm gives 0.300 g. 60 m at 0.9 g gives 3.6625 rpm and 23.0 m/s. 48 m at 2 rpm gives 0.215 g. 20 m at 2 rpm adds 0.0895 g, for a resultant of 0.9044 g and a 0.99 m paraboloid rise. A ±5° belt is 2.59 times the 44 m disk. 0.9 g over 54 m is 477 J/kg. The 9X break-even flux is 159.3 W/m². The 9X entry interval is 7.93 m. #31 gives 52.68 m of arc and an 11,372.88 m³ annulus. |
| f10 | note (positive) | **Canon discipline holds.** No existing file is modified. Every report is labeled offline and review-only, and the viewer marks each item Established, Proposed or Unresolved. Crew additions are sourced; Elian Marr comes from the archived GUMAS 2.0 HR state and is marked pre-arrival and provisional. The 0.9 g Observatory field is carried as unresolved. |
| f11 | note | **Landing shape.** The work is 108 linear stacked PRs, plus side drafts #198, #199 and #235 and CanonRec #29 and #31. Land it as four squashed phase PRs (P0–P6, 7A–7Z, 8A–8Z, 9A onward) once f1 to f4 and f6 are fixed, with a final review on each. |

## Reproduce

```bash
# from a checkout of codex/orion-integrated-p9x
pip install scipy numpy
git -C <CanonRec> worktree add /tmp/canon31 786b12c5ac0a00ceb06e621bdd43c6840d999290
git -C <CloudBank> worktree add /tmp/cb1790 2b0a7a2dfac44d4bcb33328d814efdaea6488e08
git show 7293c27d14fe97f2c1518e27d49e5d9125eedc7f:tools/crew_life.py > /tmp/liora/crew_life.py
export CANONREC=/tmp/canon31 CLOUDBANK=/tmp/cb1790 LIORA_PORT=/tmp/liora/crew_life.py
for t in tests/ORION__TEST__*.py; do python3 "$t" || echo "FAIL $t"; done
```

## Not changed

This PR adds this receipt and one queue item. No stack branch, canon record or
nested repository was touched.
