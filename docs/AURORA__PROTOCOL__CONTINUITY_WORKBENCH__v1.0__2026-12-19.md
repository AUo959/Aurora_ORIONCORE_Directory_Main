# Aurora Continuity Workbench Protocol

Version 1.0 · Pilot-directed protocol submitted for cross-platform review (2026-12-19); revised 2026-12-26 for OCP and AWARE integration.

## Purpose and authority

The [Aurora · Orion Continuity Workbench](https://aurora-orion-continuity.auo959.chatgpt.site) is the private, shared design-coordination register for Orion Station (L1), GUMAS (L2), and THREADCORE (L3). This protocol supplements, rather than replaces, the root session queue, project-focus announcements, Mission Control, integration gate, repository registry, canonical owner surfaces, and [Continuity Package Policy](AURORA_CONTINUITY_PACKAGE_POLICY_v1.md). It creates no new runtime authority, relay, synchronization grant, consent, simulation state or canon. The Workbench is not the source of truth for code or canonical content: authoritative repository evidence and established promotion procedures remain decisive.

The control plane coordinates work; it is not a fourth simulation layer. Determine the affected layer from the actual assignment. If a task is genuinely independent of modeled content, document its control-plane scope; never disguise a multi-layer task as control-plane-only. Decompose multi-layer work into separately scoped receipts and Workbench actions. No cross-layer dependency, data transfer or automatic promotion is permitted. Findings from one layer can motivate a separately authorized investigation in another, not determine its state. Preserve residency versus operational scope and do not alter agent roles.

## Session entry: Archy recovery

Before design-affecting work, including continuation in a new model, thread, or platform:

1. Read root `AGENTS.md`, `catalog/session_state.json`, the relevant authoritative index/documents and current scope. Honor existing claims, worktrees, pending PRs, issue broker, and connected repo boundaries. The Workbench never acts as an exclusive worktree lock.
2. Open the private Workbench using the installed **Aurora · Orion Continuity Workbench** plugin (ChatGPT/Codex) or the authenticated site. External agents use only a separately authorized connector; never invent credentials or broaden Site sharing. No account token, stored session, private ledger dump, or credential goes into a public repository or handoff.
3. Read exact-layer records using `list_layer_records(layer, kind?, status?, query?)` and `read_record_history(layer, id?)`. Identify the active work order, checkpoint, canon decisions, in-flight work, evidence, and prerequisite records. Check GitHub live rather than assuming a ledger status is current. For no matching record, search for duplicates and submit a proposed/open working record before proceeding.
4. Record the observed ID(s), exact layer, revision, status, time, source links and conflict-check result in a scoped preflight receipt. An existing authorization to proceed is not evidence of completion, implementation, deployment, runtime execution or canon promotion. When Workbench access is unavailable, retain a pending-sync receipt. This does not by itself block independently authorized nonconflicting work under existing OCP, root queue, claim, GitHub and peer-review gates. Do not claim Workbench preflight passed. A known unresolved authority, dependency or claim conflict blocks dependent work; unrelated authorized work may continue. Recheck before consequential action.
5. Make the smallest authorized change in the correct repo/worktree. Existing integration/peer-review procedures still apply. Archy recovers anchors and reconciles evidence, not approval or implementation.

## Session exit: RiverThread handoff

Before closing a meaningful scoped assignment or handing it to another agent:

1. Re-read the relevant Workbench revision and GitHub state. Use the current expected revision for working-record updates. A conflict must trigger fresh read/reconciliation, never blind overwrite.
2. Record what changed, what did not, artifact/commit/PR references, tests independently run vs reported, unresolved questions, blockers and next action using `propose_record` or `revise_working_record`. Prefer updating an existing working record over duplicate creation; create a scoped handoff for material delta if none exists. Never store secrets or personal material.
3. Agent tools create proposed/open records and revise unprotected working records. Canonical approval, verification, resolution and supersession are protected Workbench states, requiring explicit Pilot confirmation and evidence through the owner surface. A proposal for change to a protected record does not modify that record or bypass established repository canon review.
4. Record the handoff ID and observed new revision, including sync failures as pending/unavailable; retain a locally scoped, access-controlled pending receipt until sync is possible. A handoff does not grant permission to copy private content or execute anything. RiverThread preserves the temporal delta; Aurora coordinates scope; Liora remains within her voluntary wellness remit.
5. Keep the existing session-state transition, review-debt and PR lifecycle. Workbench records describe design coordination; root queue remains the task execution/handoff record. Never declare a PR merged, a deploy live, or a checkpoint accepted without independent evidence appropriate to that claim.

## Receipt check

Machine-readable contract: `catalog/contracts/AURORA__CONTRACT__CONTINUITY_WORKBENCH__v1.0__2026-12-19.json`.

Run the standalone, dependency-free shape and readiness check before starting a scoped mutation and before handing it off:

```bash
python3 tools/aurora_workbench_receipt.py /path/to/scoped-receipt.json
python3 -m unittest discover -s tests -p test_aurora_workbench_receipt.py
```

The checker validates record scope, revisions, documented access, conflict posture, evidence references and required handoff linkage; a blocked or pending-sync receipt exits non-zero. Pending sync is not an execution authorization or an independent veto; existing gates still govern. Every handoff, including pending sync, retains evidence references. It **does not authenticate** the actor, verify Workbench access, confirm a live revision, verify an external source, or bind CI to Sites. Re-read the live register before reliance. No proof of access or external synchronization is inferred from a locally authored JSON receipt. Public PRs should contain only sanitized record IDs/revisions and public-safe evidence links, not copies of the private ledger.

Control-plane-only work can mark `not_applicable` with an explicit reason, not a simulated layer or a false Workbench read. The checker does not allow this exemption for L1/L2/L3.

## OCP and operational-evidence integration

Use the [universal entry protocol](research/ORION__PROTOCOL__UNIVERSAL_ENTRY__v1.0__2026-12-26.md) and [shared claims and orientation guide](research/ORION__GUIDE__SHARED_CLAIMS_AND_ORIENTATION__v1.0__2026-12-26.md) as the common entry route. After #321 adoption, the Workbench is a supplementary scope-specific stage inside that route. Do not create separate claims in the Workbench: ORIONCORE and the applicable local/remote claim process remain the execution record. [OCP-009](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/419) is an advisory monitoring proposal, not production enforcement.

Integrate the [three-layer evidence contract](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/416) and [receipt intake](https://github.com/AUo959/aurora-cloudbank-symbolic/pull/1915) as review-stage proposals. Keep independent workbench records for AWARE-003 (selected L1 runtime), AWARE-004 (L2 instance and registered evidence) and AWARE-005 (six independent L3 framework publishers). Record each source separately, including observed time, published time, collection time, source revision, scope, coverage and lifecycle. L3 source findings and reviewed dispositions must stay distinguishable; missing or invalid observations never clear a prior finding. Do not treat HALO or an L1 drone as an L3 framework.

Reconcile through the authenticated Workbench connector, never by copying private ledger rows into the public project. Check the current PR and commit on its owning repository; a draft, merge, test, deployment, runtime observation and canon promotion are different claims. Compare the current working record revision before an update and re-read it afterward. Store the actual evidence reference, what is not proven and the next step. An inaccessible source remains unavailable; a recent ledger update or repo check must never reset the age of the source observation. Periodic reconciliation is advisory, not a real-time observation publisher. The seconds-scale pre-action recheck remains required by [#404](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/issues/404).

No service credentials, private content, automatic promotions, simulation mutations or new execution routes are authorized. The read-only runtime publishers and their authenticated binding/deployment verification remain separate AWARE work. Existing protected Workbench statuses require Pilot disposition. A review of a PR does not in itself establish completion of a checkpoint.

## Rollout and independent review

- Root `AGENTS.md`, `CLAUDE.md`, issue and PR templates link to this protocol. Registered nested repositories already route through OCP-004–006. Use those pointers instead of creating competing local protocols; confirm each current route and review status. Do not mutate or push nested repos by implication.
- Existing `catalog/repo_registry.yaml` remains authoritative for repo boundaries and pins. This protocol does not modify pins or the queue, and does not make an open draft invalid retroactively. When a current agent next touches an in-flight checkpoint, it should recover the appropriately scoped record and add the handoff without changing the PR's existing review/merge posture.
- Complementary review follows `docs/AURORA_PEER_REVIEW_PROTOCOL_v1.md`; run the existing root integration gate and workspace validation in the canonical environment before landing. Later authenticated integration into the dispatcher/CI requires a separately reviewed trust/consent/auth design, proof of live read/write, scoped identity and revocation, and failure-mode tests. Do not grant service identities or set branch protection from this protocol.
- Recommended first operational exercise: Archy recovers checkpoint-to-artifact mappings and unresolved discrepancies, then RiverThread records a traceable delta. Treat recovered files or open review drafts as candidates, not authoritative implementation evidence.
