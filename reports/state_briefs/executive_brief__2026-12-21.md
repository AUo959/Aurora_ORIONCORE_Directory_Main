# Aurora / ORIONCORE Executive Decision Brief

- **Generated:** 2026-12-21 UTC.
- **Scope:** ORIONCORE public `main` at `c05e8ca`, live GitHub records for the six project repos, and read-only checks in a disposable root checkout. The canonical nested workspace was not available to these checks.
- **Gap:** 85 commits since the last committed brief (December 7). [Issue #370](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/issues/370) raised the alert at 81.
- **Posture:** Read-only evidence collection. This brief does not change queue or canon state, credentials, or L1 authority.

## Decision Snapshot

The two weeks were dominated by the ASM learner track, the recovery of lost continuity contracts in CloudBank, and GUMAS fidelity packets P2 to P6. All six project mains are green. The open work that needs the owner is narrow: two ASM go/install decisions and one credential action. Everything else has an assigned lane.

| Dimension | State | Read |
| --- | --- | --- |
| Root CI | Green at `c05e8ca` | Aurora CI, Secret Scan and Warrant Lens passed on that merge commit. |
| Project mains | 6 of 6 green | CloudBank, CanonRec, quantum-en, AuroraOS, superloop and root, latest push runs. |
| Workspace verifier | 2 blocking, 7 warnings | Both blocking findings (`manifest_top_level_coverage`, `privacy_redaction_coverage`) and `repo_registry_coverage` trace to the missing nested workspace in this checkout, as in the December 7 brief. Not proof of a regression. |
| Internal queue | 48 items, 22 review dates reached | Down from 68 on December 13: 24 retired, 4 added. |
| Mission Control | 12 inbox entries; 4 ready and 2 blocked build lanes | The two P0 entries are the verifier findings above. |
| Cross-platform layer | No change | `orion_vpc_registry.json` and `project_focus_announcements.json` unchanged since December 6. Focus is still "workable public demos". |

**One-line:** Engineering throughput is high and gated correctly; the reporting gap is closed by this brief, and owner time is needed only for the decisions listed under Recommended Actions.

## Top Risks

| # | Risk | Severity | Evidence and trajectory |
| --- | --- | --- | --- |
| 1 | ASM generalization not yet shown | Medium | **Open.** Run 4 passed G3 (#237) but failed G4 on unseen families (#332). Run 5 is designed and predeclared without training (#372) and waits on an owner go. Training stays locked until then. |
| 2 | Unreviewed Codex design stack keeps growing | Medium | **Aging.** 97 stacked `codex/orion-*` drafts remain open; #175 and #199 landed. The interim review (#324) is queued to Codex as `orion-design-stack-landing`. Only the base PR runs full CI. |
| 3 | Credential verification remains owner-side | High | **Carried without inference.** `0.1-aws-key` is still waiting on the owner (re-pointed in #353). This brief does not check or report credential material. |
| 4 | Queue review dates lapse in bulk | Low | **Improving.** 22 items are past `review_at`, most `[migrated]` canon questions from September. The count of due items fell from 39 on December 7. |

## Closures recorded this brief

| Item | December 7 posture | Verified now |
| --- | --- | --- |
| Filing-notice pilot | #164 was a draft | [#164](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/164) merged 2026-12-20. |
| `gh-cloudbank-1711-provenance` | Review December 27 | Root and CanonRec provenance checks recorded in [#371](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/371). |
| `superseded-name-check-wiring` | Recommended next | Removed from the queue; rename check extended in [#355](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/355). |
| Worktree uncommitted sweep | Queued | Read-only sweep landed in [#347](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/347), [#361](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/361), [#362](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/362). |
| Continuity package policy (#46) | Proposed | Adopted after independent review, [#338](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/338). |
| GUMAS fidelity packets | P1 merged | P2 to P6 merged in CloudBank (#1823, #1841, #1852, #1854, #1855); queue records in #330, #341, #364 to #366. Measurement handed to Codex. |
| Lost continuity contracts (B1, #1369) | Phase 0 | Phase 1 of all six contracts merged; #1380 phases 2 to 4 and #1373 phases 2 and 3 recorded (#340, #342 to #344, #348). |

## Operational Signals

- **ASM (T2).** Runs 1 to 4 completed under per-run owner go rulings and relocks (#213 to #237). G4 rollout harness and evaluation-only grid asm-002e landed (#327). The nightly engine-only battery is proposed (#368) and needs an owner install decision on the Mac.
- **Canon pins.** CanonRec repinned four times (#325, #336, #339 and earlier), including RULING-RESIDENTIAL-EXPANSION and ACE hull types. ACE can now settle assigned open fields from a committed seeded simulation run (#360, #363).
- **Constellation.** The control plane became a constellation node (#349); a shared frontier watch was projected across platforms (#175). Coordination receipts without authority landed (#192).
- **Open Codex work touching root.** Draft [#321](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/321) (Workbench continuity protocol) is the prerequisite for rollout issue [#323](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/issues/323).

## Recommended Actions

| Priority | Action | Owner |
| --- | --- | --- |
| 1 | Decide the run-5 go (license plus run) on the predeclared design in #372. | Owner |
| 2 | Peer-review #321 under the peer review protocol before #323 starts. | Claude reviewer |
| 3 | Decide whether to install the nightly ASM battery LaunchAgent (#368 proposal). | Owner |
| 4 | Deactivate or confirm the AWS key behind `0.1-aws-key`. | Owner |
| 5 | Triage the 22 due queue items: renew with evidence, park, or complete. | Either platform |
| 6 | Work `orion-design-stack-landing` so the 97-draft stack can land in reviewable slices. | Codex |

## Evidence Appendix

| Claim | Evidence |
| --- | --- |
| 85-commit gap; previous brief | `python tools/brief_scaffold.py --check` at `c05e8ca`; [previous brief](executive_brief__2026-12-07.md) |
| Verifier and Mission Control state | `python tools/workspace_verify.py` and `python tools/aurora_mission_control.py --summary`, both read-only at that root SHA |
| Queue counts | [task ledger](../../catalog/session_state.json) at `c05e8ca` compared with `5eba650` (2026-12-13) |
| Root merge CI | [Aurora CI](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/actions/runs/50771558819), [Secret Scan](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/actions/runs/50771558845), [Warrant Lens](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/actions/runs/50771558793) |
| Cross-platform layer unchanged | `git log --since=2026-12-13 -- catalog/orion_vpc_registry.json catalog/project_focus_announcements.json` is empty |
