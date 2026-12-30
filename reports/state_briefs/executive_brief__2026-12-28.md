# Aurora / ORIONCORE Executive Decision Brief

- **Generated:** 2026-12-28 UTC.
- **Scope:** ORIONCORE public `main` at `e99ea84`, live GitHub records for the six project repos, and read-only checks in a disposable root checkout. The canonical nested workspace was not available to these checks. The Codex review results come from `34f6d6d`, which landed the same day while this brief was in review.
- **Gap:** 72 commits since the last committed brief (December 21). [Issue #471](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/issues/471) raised the alert.
- **Posture:** Read-only evidence collection. This brief does not change queue or canon state, credentials, or L1 authority.

## Decision Snapshot

The week closed all four risks in the last brief: the Orion design stack landed, the AWS key item closed as not ours, the overdue queue was triaged, and the state model passed its rollout gate on two fresh families, the second by a thin margin. On December 27 the owner paused its training in favor of forecasting GUMAS with its own engine. Eight ready Codex-lane PRs were reviewed on December 28 (#474): five can land and three need changes.

| Dimension | State | Read |
| --- | --- | --- |
| Root CI | Green at `e99ea84` | Aurora CI, Secret Scan and Warrant Lens passed on that commit. |
| Project mains | 4 of 6 fully green | CloudBank is red only on the SonarCloud quality gate. quantum-en is red only on a Dependabot job with no allowed fix version. |
| Workspace verifier | 0 blocking, 9 warnings | Down from 2 blocking. Several warnings come from the missing nested workspace in this checkout. |
| Internal queue | 45 items, 3 review dates reached | 22 were due on December 21. Owners: 29 either, 10 Codex, 3 Claude Code, 3 owner. |
| Mission Control | 12 inbox entries, 0 blocking; 4 ready and 2 blocked build lanes | No P0 entry. The last brief had two. |
| Publication debt | None | `publication_debt.py scan` returned an empty list in this checkout. It cannot see the owner's Mac. |
| Cross-platform layer | No change | `orion_vpc_registry.json` and `project_focus_announcements.json` match December 20. Focus is still "workable public demos". |

**One-line:** The project is healthy and moving quickly; the next step is to land the five reviewed Codex PRs and fix the other three.

## Top Risks

| # | Risk | Severity | Evidence and trajectory |
| --- | --- | --- | --- |
| 1 | Station research custody has holes | Medium | **New.** The review of #466 and CloudBank #1954 requested changes to both. In #466, a blank study identity passes the handoff check, and so does a person who never held the study. The two PRs also do not fit together for reviewed studies. |
| 2 | Two lanes are building station research records | Medium | **New.** Claude draft #470 already uses the field names in CloudBank #1954, so changes made there after review would reach #470. |
| 3 | Landed Orion design depends on unlanded canon | Medium | **Open.** CanonRec draft #31 (112 cabins) conflicts with CanonRec main. The expansion is authorized, but no ruling sets the cabin count. |
| 4 | A red SonarCloud gate can hide a real finding | Low | **Open.** The gate fails on the security rating for new code. A review found 22 warnings behind it and no real fault; marking them needs a SonarCloud admin. |

## Risks carried from December 21

| December 21 risk | Now | Evidence |
| --- | --- | --- |
| ASM generalization not yet shown | **Closed for the gate, with a thin margin** | Run 5 failed G4 (#379) and run 6 failed one of 15 checks (#426). Run 7 passed all 22 checks under metric 0.5.0 on SCN-0108 (#432) and SCN-0107 (#439). On SCN-0107 it captured 0.123 of the possible event gain against a 0.10 bar, down from 0.404. |
| Unreviewed Codex design stack keeps growing | **Closed** | P0 through 10P landed as one checkpoint (#438). New studies 10Q, 10R and 10S are separate drafts against `main` (#442, #444, #447). |
| Credential verification remains owner-side | **Closed** | `0.1-aws-key` was GitHub's own signing ID, not a project credential (#433). The older SonarCloud tokens are a separate item, `gh-cloudbank-1477`, still waiting on the owner. |
| Queue review dates lapse in bulk | **Closed** | `review-item` now records a review, and all overdue items were triaged (#446). |

## Closures recorded this brief

| Item | December 21 posture | Verified now |
| --- | --- | --- |
| ASM run-5 go | Waiting on owner | Run and relocked (#379). Runs 6 and 7 followed. |
| Workbench protocol review (#321) | Recommended | Review receipt landed with changes requested (#374). The draft is still open, so rollout issue #323 stays blocked. |
| Canon Ops vertical slice (#50) and delegated execution contract (#95) | Open | Merged in #378 and #381. |
| Lost-intent tier B | In progress | Every item has a record; the queue item is complete (#464). |
| GUMAS fidelity packets P3 to P6 | Measurement with Codex | Measured on multiple seeds (#423); packet item closed (#436). |
| P7 pneumatic latency divergence | Queued | Canonical model chosen from evidence (#464). |

## Operational Signals

- **Forecasting (T2, L2 only).** The owner paused state-model training on December 27. GUMAS forecasting with its own engine passed 52 of 52 predeclared marks (#460), and 92 of 92 on the version with the June 2026 mechanics (#465). It knows the engine's rules, so this shows how well GUMAS forecasts itself, not an unknown world. With every faction hidden it is about level with the lookup tables.
- **Aurora's awareness.** Finished and published GUMAS runs now leave records that Aurora can read (#456, #458, #461; CloudBank #1940, #1950).
- **Station institutions.** CanonRec recorded the HR department and registered its people (#46). CloudBank runs it (#1939), along with the mesh and Personal Access Terminals (#1937, #1942).
- **Security.** State-changing CloudBank routes and reads of stored or live data now require a real login (#1928, #1935, #1936, #1941).
- **Entry and claims.** The universal entry protocol and shared Git leases landed (#415, #417), and CI now blocks when session state names a commit unknown to `main` (#434).
- **Evidence hygiene.** QGIA's 84.7% accuracy figure has no known source. The claims were corrected and the value recorded as unsourced (#467, #469).
- **Model comparison (T1).** The paid run waits. Drafts #472 and CloudBank #1960 make Claude scorable, and the steward recommends adding newer models to the catalog before any spend.

## Recommended Actions

| Priority | Action | Owner |
| --- | --- | --- |
| 1 | Fix the review findings on #406, #466 and CloudBank #1954. Settle the record format in #1954 before #470 merges. | Codex |
| 2 | Land the five reviewed PRs: #412, #413, CloudBank #1920 and #1921, and CanonRec #45. Keep the #1921 branch, because six drafts stack on it. | Owner approves; either platform lands |
| 3 | Decide the merge of #472 and CloudBank #1960. #472 also closes the finished tool-forwarding item. | Owner |
| 4 | Resolve the CanonRec #31 conflict and take the cabin count through ACE with a receipt. | Codex |
| 5 | Mark the reviewed SonarCloud warnings as false positives so the gate is meaningful again. | Owner |
| 6 | Decide on the nightly GUMAS battery. The steward recommends leaving it uninstalled while training is paused. | Owner |
| 7 | Re-prove CloudBank #1634 on the current OpenAI SDK, or keep it as a draft with a stated next step. | Codex |

## Evidence Appendix

| Claim | Evidence |
| --- | --- |
| 72-commit gap; previous brief | `python3 tools/brief_scaffold.py --check` at `e99ea84`; [previous brief](executive_brief__2026-12-21.md) |
| Verifier, Mission Control and publication debt | `python3 tools/workspace_verify.py`, `python3 tools/aurora_mission_control.py --summary` and `python3 tools/publication_debt.py scan --json`, all at that root SHA |
| Queue counts | [task ledger](../../catalog/session_state.json) at `e99ea84` |
| Root CI | [Aurora CI](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/actions/runs/52184946867), [Secret Scan](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/actions/runs/52184946894), [Warrant Lens](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/actions/runs/52184946886) |
| ASM run 7 | [Result](../analysis/aurora_llm/asm_run7/ASM_RUN7_RESULT__2026-12-26.md); [confirmation](../analysis/aurora_llm/asm_run7/ASM_RUN7_CONFIRMATION_RESULT__2026-12-27.md) |
| Engine forecasts | [Plain engine](../analysis/aurora_llm/engine_forecast/ENGINE_FORECAST_RESULT__2026-12-27.md); [June 2026 mechanics](../analysis/aurora_llm/governed_forecast/GOVERNED_FORECAST_RESULT__2026-12-27.md) |
| Orion design landing | [Design checkpoint](../../docs/ORION__CHECKPOINT__STATION_DESIGN__v1.0__2026-12-26.md) |
| Cross-platform layer unchanged | `git diff fa859b9 e99ea84 -- catalog/orion_vpc_registry.json catalog/project_focus_announcements.json` is empty |
| Codex PR reviews | [Role designs](../analysis/peer_reviews/pr-20261228-aurora-role-designs.md); [crew studies](../analysis/peer_reviews/pr-20261228-crew-cognition-studies.md); [research authority and records](../analysis/peer_reviews/pr-20261228-research-authority-and-records.md) |
| PR, review and check states | GitHub REST records for the six repos, read 2026-12-28 |
