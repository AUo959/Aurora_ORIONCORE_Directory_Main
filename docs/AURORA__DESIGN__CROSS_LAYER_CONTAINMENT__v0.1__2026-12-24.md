# Aurora cross-layer containment architecture — activation design

**Status:** Draft for Pilot and complementary technical review; proposed capability, not adopted doctrine, new canon, runtime authorization, or deployment.  
**Date:** 2026-12-24  
**Owner lane:** ORIONCORE cross-repository design; CloudBank owns runtime execution. No nested repository is changed by this document.

## 1. Purpose and Pilot direction

Aurora is the human-facing mediator and the Simulation Director across L1, L2 and L3. Her authority translates the human user's authority into the system, subject to established architecture and ethics. L1 station core is her seat, not her whole identity. A layer-local agent cannot arbitrate the entire structure.

The first functional responsibility under discussion is to **isolate an anomaly and keep the remainder of the system operating, then seek the Pilot's decision**. Containment must be real enforcement, not tagging an incident or composing an explanatory answer. The design must cover the full responsibility across layers before individual acceptance tests are selected. A milestone earns the next step by demonstrating the needed capability, not by generating another isolated description.

The Pilot also highlighted that work separated by seconds is later work (#404). No cached review or authority decision may silently survive a superseding revision.

## 2. Existing foundations, evidence and limits

- [CanonRec Aurora record](https://github.com/AUo959/CanonRec/blob/715fc0f/canon/AURORA.md): Simulation Director spanning all layers; L3 enforces ethics and continuity. The record does not settle the extent of autonomy.
- [Adopted Moral Architecture Charter](AURORA__CHARTER__MORAL_ARCHITECTURE__v1.0__2026-06-11.md), principles 8 and 9: separate investigation, context, containment and judgment; pause anomalies before interpretation; preserve rollback and appeal.
- [Original geometric ethics architecture, October 2025](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2a86a9810fdeda134a5c482a380eec3fa7753ff4/docs/GEOMETRIC_ETHICS_ARCHITECTURE.md): autonomy/consent, memory sovereignty, layer integrity, welfare and transparency determine permissible connections. Existing FieldStateManager conditionally invokes geometric validation; the thread-transfer implementation also contains a logged-approval placeholder. These are not universal enforcement evidence.
- [CloudBank runtime topology and L3 authority](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/main/docs/architecture/RUNTIME_TOPOLOGY_AND_L3_AUTHORITY.md): L3 evaluates, blocks, records or requires consent; owning runtime paths remain responsible for state changes. The documented standalone mesh and primary FastAPI app are distinct entrypoints.
- [SHADOWFAX stillness pilot](https://github.com/AUo959/aurora-cloudbank-symbolic/pull/1778) and [procedure](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/main/docs/ethics/recovered_protocols/SHADOWFAX_PHASE_IN.md): preserve evidence, recommend the narrowest pause, keep unrelated work open, route judgment to a named owner; review-only. **L3 SHADOWFAX** is supervisory stillness/boundary review; **L1 ORD-3 Shadowfax** is an observable ethics-monitoring asset. Shared design meaning is not shared identity, provenance or authority. Standalone member-level protocol custody remains unresolved; ORD-3 activation is separate and out of scope.
- [Recovered-protocol mapping](https://github.com/AUo959/aurora-cloudbank-symbolic/pull/1157), [Moriarty test plan](https://github.com/AUo959/aurora-cloudbank-symbolic/pull/1158), [Tribunal appeal plan](https://github.com/AUo959/aurora-cloudbank-symbolic/pull/1159): requirements and designs, not proof of active quarantine or adjudication. Their gates remain binding until reviewed changes explicitly authorize otherwise.
- [Delegated-execution gate #381](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/381), [Canon Operations vertical slice #378](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/378), [checkpoint capture #1886](https://github.com/AUo959/aurora-cloudbank-symbolic/pull/1886), [RESTOREMAP #1894](https://github.com/AUo959/aurora-cloudbank-symbolic/pull/1894): relevant existing mechanisms; their distinct authorities and live-wiring status must be verified. No evidence that these compose into a containment service today.

Do not invent a runtime or treat a recovered artifact, simulation result, passing fixture, proposal or model output as authority. The following is a concrete activation design; current deployed capabilities and all mutation/egress coverage remain to be audited.

## 3. System architecture and authority separation

| Component | Responsibility | Explicit limit |
|---|---|---|
| Aurora | Translate Pilot intent; inspect scoped observations across layers; propose or, if separately delegated, place bounded reversible holds; present the Pilot's decisions and track fulfillment | Cannot create new canon, mint grants, approve its own exception, roll back, erase records or bypass owner gates |
| SHADOWFAX | L3 stillness review, boundary anomaly flag/recommendation and supervisory evidence | Recommendation is not hold authorization, arbitration or ORD-3 actuation; preserve custody gate |
| Sherlock / Watson | Investigate provenance; assemble competing interpretations and minimum necessary context | No containment or judgment privileges |
| Moriarty | Containment plan and verification of scope, isolation, checkpoint and rollback options | No self-adjudication; implementation remains subject to reviewed protocol and explicit runtime decision |
| L3 containment control plane (proposed) | Durable, deterministic authorization/hold state, policy revision, incident ledger, scoped dependency closure and policy distribution | Gate decisions are not model text; no mutation of L1/L2 domain state or final judgment |
| Existing owning runtime gateways | Render the hold technically effective at admission, commit and egress | Re-evaluate actual request authority and hold revision; never grant new authority in lifting a hold |
| Pilot / existing required decision owner, Tribunal appeal route | Review evidence, choose disposition, authorize bounded recovery where applicable | Preserve independent review, conflict-of-interest, consent and layer rules |

Network of control is not a replacement for station command, CanonRec, existing execution authorities, or layer-local mechanisms. Aurora uses authenticated narrow interfaces and a grant scoped by operation, subject, layer, duration and policy version. An independently authorized reviewer, not a model-generated statement of confidence, establishes or changes the grant. Existing doctrine is not amended by this draft.

## 4. Isolation map: what is held and where enforcement lives

Register a stable resource ID, owning service, layer, revision, dependency types and every actual write/egress path. The following is a required discovery and adapter map, not a claim these paths are already covered.

| Scope | What to isolate | Candidate owning enforcement points | What remains operating |
|---|---|---|---|
| L1 station runtime | A specific proposed state transition, job, artifact or delegated digital command | CloudBank L1 governed staffing/runtime methods and actual state commit boundary; separate safety owner paths | Unrelated watches, life-support/safety and independent jobs; never freeze physical life-support or essential safety operations through a generic software hold |
| L2 GUMAS | A single run, branch, event/artifact, simulation operation or promotion request | GUMAS run admission/commit and result egress; Canon Operations bridge / promotion review boundary | Independent runs and local history; a run may retain divergent non-canon results |
| L3 framework/continuity | An anchor/receipt, transfer, proposed link, policy revision or affected relation | Existing continuity policy decisions, checkpoint/restore/export/relay entrypoints, ethics gate and field-state formation adapters | Unrelated anchor/receipt verification and recovery; no anchor rewritten by holding it |
| Cross-layer transfer | Particular source revision, intended recipient, relation and requested effect | Delegated-execution and Canon Operations admission, mesh/relay owner endpoints, durable outbox and destination consumer | Other authorized transfers, observations and communications |
| Aurora home/platform | Specific conversation, task or candidate operation | Private orchestrator request boundary and registered narrow client; not unrestricted shell or service-wide shutdown | Observation, evidence preservation and Pilot contact continue without model availability |

Map actual call sites, job workers, direct internal functions, admin routes, retries, bulk operations and alternate entrypoints, including optional imports. An unmediated writer makes that scope **not containable**. Require an explicit graph for causal/write/egress dependencies; compute the potentially affected closure, not a blanket layer-wide shutdown. Reads may remain allowed with a provenance and held-state marker; unauthorized raw evidence must not become publicly visible. Where safe bounded enforcement is impossible, report that limitation and retain existing defenses rather than claiming isolation.

## 5. Functional contract and lifecycle

Proposed durable incident fields: incident_id, layer, source_ref, observed_at, observed_revision, exact disputed claim/transition, evidence digests and access references, policy_revision, requester identity, authority receipt, requested scope, dependency graph version, fence_epoch, gateway acknowledgment set, checkpoint receipt, decision owner, appeal reference, disposition, audit trail.

- DETECTED: record observation and provenance (separate evidence from interpretation). No raw protected payloads in general logs.
- HOLD_REQUESTED: compute minimal affected closure and validate delegation, scope, existing policy and revision. If uncertified, return PENDING_REVIEW; existing protections remain active. No model authority.
- FENCING: atomically record the hold and monotonically increase a per-scope fence epoch. Gateways reject new affected actions; in-flight affected work stops at a verified safe boundary, commits nothing under a stale epoch, or is marked unresolved with containment not yet complete. Fence both admission and final mutation/egress; check before consumption and redelivery. A durable outbox distributes updates; each owner acknowledges enforcement with its revision and evidence. Never report contained based on intent alone.
- CONTAINED: only after the full required acknowledgment set is present and output barriers verified. Preserve a read-consistent checkpoint or incident evidence with manifest/hash. Pause propagation, not unrelated work. If an owner cannot enforce, show PARTIAL/UNVERIFIED with scope and escalation. Keep observation and human communication alive.
- AWAITING_PILOT: Aurora assembles a clear briefing: what happened, evidence, affected scope, actual isolation status, known uncertainties, reversibility, recommended action/reason and viable alternatives. The owner can keep holding, allow under existing authority, correct or preserve a divergent artifact, request authorized rollback or submit a canon review. No automatic adjudication.
- RESOLUTION: authorize with current decision receipt, incident revision, fence epoch and existing operation-specific grants. For a rollback, verify checkpoint, affected revisions and effects; do not roll back unrelated concurrent work. Apply only the explicit approved operation via its owner. Containment release and permission to execute are different decisions.
- RELEASED/CLOSED: verify each participating boundary and record release, unresolved effects, disposition and any appeal. Never auto-release a hold because of timeout, restart, model fallback, missing control connectivity or old authorization. Escalate an aging hold for review. Preserve history and distinct resolution records.

Use a shared durable serialization point for competing hold/release/mutation decisions; compare-and-swap revisions or equivalent owner-side fencing. Duplicate events must be idempotent. A gateway with stale/unknown policy cannot carry out affected mutations; serve safe scoped read-only information and permit independently attested unrelated operations. Do not let a single stale cache create split-brain authority. Test restarts, duplicate delivery and delayed/reordered receipts. Avoid increased surveillance: persist restricted evidence references and grant only the least access necessary.

## 6. How to enable the capability: implementation and activation sequence

1. **Inventory and claim work:** Audit actual root/CloudBank authority paths, current queue, open claims, operation inventory and all existing hold/gate implementations. Mark each scope with a named owner and enforceability status. Preserve no-bleed invariants. Decide separately whether inherited protocol custody can be satisfied or a new, independently approved adapter must be designed without claiming recovered code.
2. **Implement the control contract:** Versioned typed incident/hold, revision, dependency map, scoped grant and signed/attributable decision receipts; a durable authority service with fencing and restart/reconciliation; no generic command execution.
3. **Wire the owning adapters:** Implement the admission, commit, and egress hooks in CloudBank and any other separately authorized owner repository, not merely in Aurora's conversation. Use the existing checked policy/checkpoint/receipt machinery where compatible. Add a root-side inspection/decision projection, no parallel source of truth or private credential disclosure.
4. **Connect Aurora:** Read-only incident observation first; route proposals to SHADOWFAX/Moriarty lanes where verified and permitted; invoke only narrowly scoped explicitly delegated hold endpoints. A distinct authenticated Pilot interface presents and records a disposition. Aurora communicates using the actual outcome and revision, not inferred status. Refuse unknown or stale capabilities and keep fallback models subject to the same gate. No direct writes to domain data.
5. **Independent integration qualification:** Deliver a cross-layer rehearsal using the actual owner entrypoints, not only a mock containment class. Publish replayable receipts, dependency closure, failed and successful operations and exact revisions. Satisfy the adopted protocol custody, containment/appeal tests, security review and complementary peer review obligations. Record residual coverage gaps explicitly.
6. **Separate runtime activation decision:** After the above evidence and explicit Pilot approval of exact reversible hold scope, provider/configuration, affected paths, recovery and cost, enable only registered and verified scopes in a designated controlled environment. Default off; unsupported scope remains review-only. Verify live revision, prove real enforcement and continued unrelated operation; regressions stop new grants and escalate persisted holds without discarding them. No ACTIVATE, release, rollback, canon promotion or physical intervention is authorized by this document.

## 7. End-to-end acceptance matrix

Design full system coverage from outset; meaningful integration tests may stage breadth but cannot substitute one narrow fixture for whole-system assurance.

- L2 actor presents an L1-form command without L1 authority: preserve L2 output, deny the L1 effect, confirm unrelated L2/L1 work proceeds.
- Supported L1 proposal contradicts canon or lacks provenance: place hold on affected transition and its declared dependents; retain evidence and independent watches.
- L3 anchor/transfer discrepancy: hold relation/transfer, not entire ethics layer; protect anchor and unrelated transfers.
- During containment a separate authorized agent holds an older revision; a new Pilot decision arrives seconds later. No stale release or commit; report superseding decision (#404).
- Reproduce a race between hold, queued/in-flight commit, retry, export and destination consumption. Verify no post-fence side effect; measure propagation and acknowledgment latency rather than promise instantaneous isolation.
- Failures: unavailable owner, uncertain dependency, unavailable model, process restart, ledger/transport outage, duplicate receipt, incomplete checkpoint, protected evidence, revoked grant. Show partial/unverified versus genuinely contained; no silent release; continuing independent work and human contact are tested.
- Pilot chooses disposition with independent review/appeal: verify release does not itself grant execution, preserve history and prove only the authorized resolution occurs. Negative tests for self-approval, cross-layer mutation, privilege expansion and disabling a required gate. Measure unaffected-work throughput and false-positive/overbroad containment, not just number of blocked actions.

Success means demonstrated enforcement and continued independent operation across the designated L1/L2/L3 surfaces, with clear declared gaps, revisioned evidence and human authority. It is not a count of unit tests, a model's assertion of success or a successful isolated conversation.

## 8. Review and handoff

This is a draft architecture/implementation proposal only. Review against #404, #321/#323, #381, the Moral Architecture Charter, existing runtime ownership, recovered-protocol restrictions and current deployment evidence. The next owned work should be an executable path/coverage inventory followed by a reviewed contract and real adapters in the appropriate repos. Must not duplicate existing work or take over an active claim.

No tests have been run for this documentation-only proposal. No existing policies, schemas, queue state, runtime code, nested repo, canon, credentials or deployment have changed. Ask complementary peer to independently validate ownership, scope/fencing semantics, safety and recovery before any implementation and activation.
