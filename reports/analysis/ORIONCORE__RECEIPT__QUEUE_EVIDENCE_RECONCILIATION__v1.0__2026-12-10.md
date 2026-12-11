# Queue evidence reconciliation — advisory implementation receipt

Base c126cd5d30518cc340b3adab1c7e7cbc5b4eba2d. Follow-on to #191 and #192; independent branch. This is an advisory classifier, not a task-state writer, live GitHub collector, or replacement for session_queue_health.

## Contract

Provide committed schema-v3 session state and a schema-v1 snapshot: {"schema_version":1,"observations":[{"url":"https://github.com/OWNER/REPO/pull/123","state":"pr_merged","observed_at":"2026-12-11T04:03:37Z"}]}. Accepted states: issue_open, issue_closed, pr_open, pr_draft, pr_merged, pr_closed_unmerged, unavailable. Collect each from exact GitHub lookup, not search-list absence. References must be exact issue or PR URLs in evidence_refs/evidence; no title, bare number or prose inference. 30-minute provisional recency window; missing, stale and future evidence stays uncertain.

Run: python3 tools/queue_evidence_reconciliation.py --state catalog/session_state.json --evidence /path/to/snapshot.json --protect gh-cloudbank-1526 --protect gumas-class-kit-fidelity-packets

Optional --receipt after #192 is available: independently inspect its digest and freshness, add repository-level observations; never attribute aggregate claims to a task or alter recommendations based on them. No automatic collection, writes, network calls, completion or authorization. Protected and active tasks remain protected; waiting/owner/decision gates remain unchanged.

## Live read-only exercise

At 04:03 UTC Dec 11 (23:03 Dec 10 New York), exact GitHub metadata fetched for all 28 unique explicit links in the 65-item committed queue. 24 issues closed; four PRs merged (CloudBank #1689, #1690, #1693, #1741). No lookup unavailable. This verifies publication metadata only, not acceptance.

| Recommendation | Count |
|---|---:|
| No explicit GitHub reference | 32 |
| Preserve existing gate or state | 7 |
| Protected in flight | 2 |
| Review closed reference, not completion | 22 |
| Review landed scope against acceptance | 2 |

Landed-scope candidates: roadmap-1.1 and gh-cloudbank-1711-provenance. No queue row was edited or closed. Protected: gh-cloudbank-1526 (root #176) and gumas-class-kit-fidelity-packets (root #149 and Claude assignment). The closed archived issues are expected to retain unresolved internal work, not evidence of 22 completed tasks.

## Validation and limits

Seven focused tests pass; Python compilation passes. Actual #192 receipt integration smoke test preserved task recommendations and did not establish task mapping. Live exercise used connector observations and an in-memory projection of relevant queue fields. Checked ten open root PR filename lists; no overlapping new files. Local claim store and canonical worktrees unavailable; no clearance asserted. Full suite, local integration, independent review and automated snapshot collection remain pending. Queue reconciliation PR #176 continues independently; this tool does not take it over.
