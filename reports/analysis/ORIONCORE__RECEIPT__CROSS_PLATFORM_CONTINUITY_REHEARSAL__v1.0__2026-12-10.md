# Cross-platform continuity rehearsal — causal acceptance receipt

Pilot local date 2026-12-10. Synthetic two-process experiment, not actual Claude/Codex sessions or separate machines. Independent working directories and processes on one host; only projected receipt JSON passes through stdin from producer to consumer. No canonical workspace, network, runtime, or live claim store contacted. Fixture claims are explicitly synthetic.

## Pinned inputs

PR #191 3ac1d138492e9102bf551e2f12da9de3a4192ff7; #192 9839af4b4be7a8de719c5868b301b729c8915002; #193 afd0916c9f6afd66b62c43df85257e7c896da6ed; initial #194 ae91cef69621e84270d1e22f8460218bc8178c44. All four local source files compared byte-for-byte with fetched draft sources. Mission Control native helpers from main c126cd5d30518cc340b3adab1c7e7cbc5b4eba2d executed directly via AST extraction, not full collectors.

## Initial causal test — partial failure

Producer observes a clean linked temporary worktree, then introduces one tracked change and one untracked file without committing. Consumer receives clean and dirty receipts, independently holds a synthetic queue and publication snapshot. The dirty receipt reports one dirty/temporary/zero-unique worktree; remote-only repo remains unknown. Queue recommendations and authority boundaries remain intact. However both Mission Control inboxes were identical: the generic local context advisory did not distinguish dirty from clean. The observation propagated to reconciliation but not the operator-visible outcome.

## Narrow correction and rerun

Only our own PR #194 draft was amended (no changes to shared main, #191–#193, queue or runtime). Add explicit original receipt input; reverify through #192 at projection time rather than trusting frozen aggregate context. Fresh fragile counts yield one nonblocking P2 preservation advisory; stale/future receipt yields refresh advisory, and unverified context remains generic. Counts can overlap; no worktree-to-task mapping, authorization or lease inferred.

| Check | Clean | Dirty |
|---|---|---|
| Dirty worktrees | 0 | 1 |
| Temporary dirty / dirty zero-unique | 0 / 0 | 1 / 1 |
| Remote-only repository | unknown | unknown |
| Fragile-work advisory in Mission Control | absent | present |
| In-flight task | protected | protected |
| Merged-reference task | review acceptance | review acceptance |
| Authorization / ownership | not granted / not established | not granted / not established |

Additional checks: receipt tampering rejected; 31-minute replay identifies stale evidence and refresh advice rather than fresh fragile warning; synthetic queue unchanged; producer Git status unchanged by observations; receipt redacts private paths, branch and claim IDs. Existing report schema validates. 27 focused tests pass across composed draft components (Mission Control unrelated collectors stubbed in focused runner only), compilation passes. The rehearsal script imported the #191 auditor, which closed on 2026-12-21 when its checks moved into `tools/worktree_sweep.py`, so the script is no longer in this PR; it remains at #194 commit 57851d3c06ebcb68531b8d11202ae5df17604b0d. The corrected behavior it demonstrated is covered by `test_fresh_fragile_receipt_changes_inbox_without_authority` and `test_stale_receipt_suppresses_fragile_advice`.

## Limits and next action

This is a passing synthetic causal demonstration after the correction, not independent peer review, an actual multi-machine exchange, or production deployment. Local claim store unavailable; no clearance asserted. The Codacy findings on #193 and #194 were resolved on 2026-12-21 by behavior-preserving refactors, checked against the previous modules with differential runs. Next: independent review and concrete Codacy annotation triage, compose and validate full root suite in the canonical workspace, then claim and register integration through existing ORIONCORE workflow. No automatic receipt publication enabled.
