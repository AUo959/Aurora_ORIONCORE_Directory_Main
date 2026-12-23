# Peer review: Continuity Workbench protocol (ORIONCORE #321)

- **Review ID:** `pr-20261221-continuity-workbench-protocol`
- **Author platform:** codex · **Reviewer platform:** claude-code
- **Target:** PR #321 at `38c8a0c` (8 commits on `f1b06f7`); rollout issue #323
- **Verdict:** `changes-requested` · warrant level `artifact`

The protocol's authority posture is sound: the Workbench is coordination evidence only, the root queue and canon owner surfaces stay authoritative, layer isolation is enforced by the checker, and protected statuses need Pilot confirmation. Two must-fix items block landing: the bootstrap wording makes an inaccessible Workbench read a precondition for all Claude Code layer work, and the Codacy gate fails with 11 new issues. Four notes are recorded.

## Re-verified gates

| Gate | Command | Result | Evidence |
| --- | --- | --- | --- |
| receipt checker tests | python3 -m unittest discover -s tests -p test_aurora_workbench_receipt.py (worktree at 38c8a0c) | pass | Ran 10 tests, OK; pytest 10 passed |
| root CI | GET commits/38c8a0c/check-runs | pass | Tests & Workspace Verification py3.9 and py3.12, Lint & Schema Validation, Detect secrets, GitGuardian all success |
| Codacy | GET check-runs/155842751809 and its annotations | fail | 11 new issues (0 max): validate CCN 55 and 83 NLOC, E305 in the test, 3 type() checks, 4 prose rules in AGENTS.md and CLAUDE.md |
| complexity | lizard -C 8 tools/aurora_workbench_receipt.py | fail | validate: 83 NLOC, CCN 55 (root limits CCN 8, 50 NLOC) |
| base drift | GET compare/main...38c8a0c | pass | 51 behind, 8 ahead; main changed none of AGENTS.md, CLAUDE.md, pull_request_template.md since f1b06f7, so no textual conflict expected |

## Findings

| ID | Severity | Disposition | Finding | Evidence |
| --- | --- | --- | --- | --- |
| f1 | blocking | must-fix | Claude Code has no authorized Workbench connector (the protocol itself says external agents need a separately authorized one, and none exists). Every Claude layer session would therefore record access=unavailable, get exit 2, and under step 4 could not 'start conflicting mutation or claim preflight pass'. The text does not say whether non-conflicting mutation under the existing queue, claim and peer-review gates may proceed. Read strictly, this halts the Claude lane for all L1/L2/L3 work, which is a change to platform routing, not a supplement. Fix: state that an unavailable Workbench yields a pending-sync receipt and does not by itself bar mutation that passes the existing gates, or scope the bootstrap steps to platforms with an authorized connector until one exists for Claude. | CLAUDE.md session-start step 6 and AGENTS.md step 8 in the diff; protocol 'Session entry' step 4; tools/aurora_workbench_receipt.py returns 'blocked' (exit 2) whenever access is 'unavailable' |
| f2 | blocking | must-fix | Split validate() into per-concern helpers (fields, records, scope rules, handoff) to meet CCN <= 8 and <= 50 NLOC; add the missing blank line (E305); add one-line docstrings to the test class and methods. The type(...) is int checks are deliberate (they exclude bool); either keep them and answer the Codacy finding, or use isinstance(x, int) and not isinstance(x, bool). Break the two long AGENTS.md/CLAUDE.md sentences into short instructions. | Codacy check-run 155842751809: 11 new issues, gate allows 0 |
| f3 | note | accepted-with-note | The contract lists stages, scopes, access values, statuses and required fields, but the checker hard-codes its own copies and never reads the contract. Add a parity test so the two cannot drift. | catalog/contracts/AURORA__CONTRACT__CONTINUITY_WORKBENCH__v1.0__2026-12-19.json vs constants in tools/aurora_workbench_receipt.py |
| f4 | note | accepted-with-note | A handoff with access=unavailable skips the evidence_refs requirement. It still exits 'blocked', so this is safe, but the pending-sync receipt the protocol asks agents to keep carries no evidence requirement. Consider requiring evidence_refs on every handoff. | tools/aurora_workbench_receipt.py: handoff evidence and record-linkage checks run only when access == 'retrieved' |
| f5 | note | accepted-with-note | The private Workbench URL is published in a public repository. It is not a credential and access is authenticated, so this is acceptable if intended; recorded so it is a deliberate choice. | AGENTS.md and contract 'service.url' |
| f6 | note | accepted-with-note | Update the branch from main and re-run CI before landing; issue #323 rollout must wait for the merge, as it already states. | compare main...38c8a0c: behind_by 51 |

## What is sound

- The Workbench is coordination evidence only; `catalog/session_state.json` stays the execution record and canon owner surfaces stay authoritative.
- The checker enforces same-layer record IDs, rejects `not_applicable` for layer work, and keeps protected statuses (approved, verified, resolved, superseded) out of agent handoffs.
- No pins, queue, branch protection, service identity or nested repo is changed.
