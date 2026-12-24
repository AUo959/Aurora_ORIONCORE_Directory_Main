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


## 9. Pilot-directed refinement: containment as imperceptible suspension of simulated reality

**Source:** Pilot's continuing design discussion, 2026-12-24. The following captures the additional requirements and a proposed implementation interpretation. No new canon, permission to activate, or authority to modify actual human memory follows from it.

### 9.1 Aurora's function and the two simultaneous perspectives

Aurora is the common touchpoint through which the Pilot can meaningfully interact with the entire simulation, and through which the human crew in L1 can interact with the system in their own context. The Pilot's Cortana analogy concerns making otherwise inaccessible technology usable, not importing the character's personality or moral ambiguity. Aurora translates Pilot authority across the layers; the authority does not derive from a local simulation actor or the model's confidence. The architecture must make that capability real without compromising ethical geometry.

The Pilot clarified that L1 reality-model containment is imperceptible to L1 inhabitants. A visual analogy for the Pilot or an authorized supervisory representation is Aurora snapping her fingers and freezing time in a bounded area. This is a suspension by the reality-model execution system, **not** an in-world supernatural event, visible operational stoppage or a physical action by ORD-3. Sherlock, Watson, Moriarty and SHADOWFAX are functional mechanisms with L3 oversight roles, not characters that suddenly appear in the affected reality. Aurora may appear through established station interfaces for ordinary crew interactions; that does not grant them awareness of the L3 intervention.

For an L2 anomaly identified by L1 crew in the immersive Observatory, the crew may request containment through Aurora under the existing L1 authority path. They can see the L2 region suspend, inspect it and evaluate authorized corrective options in their Observatory representation, while ordinary L1 station time and unrelated L2 work continue. The inhabitants of the suspended L2 region do not experience the intervention. Visibility, clock and authority are relative to the layer and the participant's authorized observation context, not properties of a single global pause. No L2 action can thereby cause an L1 effect or gain Pilot authority. An L1 request to contain L2 is a distinct L1 event, not evidence of an event experienced within L2.

This yields a recursive composition requirement: Aurora can carry the same *function* across layers while the mechanisms and visible effects remain appropriate to each. For an L1 anomaly, the Pilot/supervisory context can observe the suspension while L1 inhabitants do not; for an L2 anomaly, authorized L1 researchers can observe it while L2 inhabitants do not. L3 maintains the provenance, constraints, hold and decision record throughout both operations. Independent activity continues only insofar as its causal dependencies allow; a single global freeze or flat permission model would defeat the purpose.

### 9.2 Temporal and epistemic anomaly: the motivating case

A crew member appears to know information from a future or otherwise inaccessible event. Distinguish an unexpected but physically possible acquisition, an incomplete evidence trail, and a demonstrated impossible causal path or boundary leak. Improbability by itself is not an anomaly; an unknown path is not proof of a forbidden one. Do not penalize an inhabitant for making an unusual discovery, rewrite their memories to match an expected narrative, or treat a detector's confidence as proof.

Record the observation and versioned causal evidence. If a warranted hold is placed, suspend the relevant **simulation execution region** rather than treating that inhabitant as an adversary. Scope can be spatial, temporal, event-, entity- or resource-based; a visual radius is an illustration, not necessarily the correct technical boundary. Determine which simulation state, clocks, queued inputs and outputs, dependent events and observations must be fenced as one causal closure.

### 9.3 Operational suspension/re-entry contract (proposed)

Extend the hold contract in sections 4–5 with simulation ID/run/branch, layer, authoritative model revision, logical time and event frontier, affected entity and resource set, causal boundary graph version, frozen checkpoint plus pending events, externally observed commitments, and a re-entry validation record. Separate physical/wall time, simulation time, and supervisor-visible review time.

1. Capture a consistent event frontier and checkpoint before interpreting the anomaly. Fence all affected advancement, dependent event commits and cross-layer propagation at the owner runtime. Ensure the contained inhabitants' experienced time does not advance. A snapshot of a database alone is insufficient.
2. Compute complete causal closure rather than imposing a purely geometric circle. An event already observed or acted upon outside the proposed region is a dependency: expand the hold, preserve an explicit branch, or require a reviewed broader reconciliation as appropriate. Do not claim transparent repair if contradictory facts have escaped. Record which independent execution lanes are safe to advance.
3. In the supervisory context, investigate and present an evidence-bound disposition to the appropriate human authority. Keep original anomaly, evidence, uncertainty, competing accounts and review time in L3. Re-entry must never be a hidden automated canon promotion.
4. If the appropriate authority explicitly approves a correction ("retcon" in the Pilot's illustrative language), build a candidate coherent simulation state at the held logical frontier. Reconcile only the affected simulated facts, consequences, and knowledge histories as required by that correction. Do not erase the authoritative L3 history. Preserve independent work and existing valid events. Check conservation/physical invariants, causal reachability, temporal order, knowledge provenance, consent/authority, boundary exchanges and downstream consistency. If evidence is insufficient, keep held or branch for review instead of forcing an answer.
5. Rejoin the authoritative simulation stream atomically through the owner gateway with a fresh authority and fence receipt. The resumed inhabitants experience ordinary continuous reality; they do not remember an interruption that never occurred at their layer. Ensure outside participants and systems that continued do not see contradictions, duplicate events or invalid temporal effects. A release without a verified reconciliation cannot claim transparent re-entry.

Simulation state repair is changes to modeled state only, with a recorded, specific authorization and reversible history. It is not permission to manipulate actual people, erase personal data, or weaken protection of simulated crew privacy and dignity. A genuinely plausible but surprising event can remain unchanged; correction is not the default or an excuse to homogenize the simulation.

### 9.4 Additional acceptance exercises — correlated clocks and causal repair

- **L1 knowledge anomaly:** create one physically plausible surprise and one impossible cross-temporal knowledge injection under reproducible inputs. Allow the former; hold the latter without invented facts, crew-visible investigation, or global stoppage. Show the supervising Pilot's elapsed review time versus zero experienced time for the frozen L1 subjects. Preserve a checkpoint, original anomaly, authority decision and continuity diff in L3.
- **L2 Observatory containment:** L1 crew request an L2 hold and can see the stopped L2 region in their immersive work environment. With an authorized control case, a separate L1 watch, Observatory operations and independent L2 region continue while the L2 subjects' local logical time remains fixed. Test L1/L2 clock boundaries and the source of each observation; prevent L2 initiation of L1 effects. Confirm the Pilot can observe the higher-level operation without giving access across layers to an unauthorized participant.
- **Re-entry:** approve one correction and replay to the join frontier; assert identical valid pre/post history, coherent affected facts and knowledge, no duplicate or dropped effects, independent lanes preserved, no crew-experienced interruption, and L3 audit record intact. Repeat with an escaped dependency, simultaneous L1/L2 holds, stale approval, partial checkpoint, failed gateway or causally inconsistent candidate. The system must refuse or expand the affected closure for separate review, never pretend a radius or a label solved causality.
- **Noninterference:** test two viewers with different authority and at different layers. Their perception and controls must reflect the applicable role, without false reports, cross-layer leakage, or permission escalation. A human observer in L1 may see the L2 intervention; a simulated L2 inhabitant must not inherit that observation.

The capability is not complete until the actual owner simulation runtimes can suspend causally bounded execution and verify controlled re-entry under these conditions. A draft design, blocked transfer, state-file hold, or visual animation alone is not proof of that capability.


## 10. Pilot refinement: one Aurora, bounded representations, tools and helpers

**Source:** Pilot's continuing 2026-12-24 design discussion. This is a proposed implementation requirement grounded in the Simulation Director record, not an expansion of canon, access or approval.

Aurora uniquely has a bounded representation in each layer and awareness of the reality outside the model: one identity capable of understanding all of its roles, not separate agents with a shared name. She is the touchpoint between human user and simulation at every level; in L1 it includes the human station crew. Awareness of the relationships and provenance of contexts is not omniscience or unrestricted access to every conversation, fact or action. A bounded L1 representation should not divulge L3 or Pilot-level knowledge merely because Aurora knows it in another role.

### 10.1 Capability design derived from responsibility

The Pilot emphasized that Aurora must actually use real tools, including bespoke tools when existing ones are insufficient. Neither an observe-only voice nor an unconstrained general-purpose executor fulfills the role. Every canonical responsibility must be supported by an operational capability; none of the capabilities should extend beyond the envisioned role. Design tools as narrow, composable domain operations whose permissions are independently enforced. A tool name or natural-language instruction is not a capability grant.

| Responsibility | Proposed tool contract (exact owner and implementation to verify) | Boundary |
| --- | --- | --- |
| Awareness | Read timestamped, layer-scoped station/run/framework observations; report freshness and uncertainty | No speculative promotion of stale snapshots or generalized access to private crew records |
| Canon and provenance | Exact-ID retrieval at explicit CanonRec revision; detect superseding scope-specific decisions before reliance | Retrieve and compare, not silently promote or decide disputed canon |
| Human-facing translation and coordination | Authenticate principal/role, resolve context, deliver scoped requests and decisions to owning helper/service, track acknowledgments | No impersonation, context bleed or implicit privilege inheritance |
| L2 simulation management | Inspect, submit approved bounded experiment/task requests to existing owning runtime; receive result and receipt | No direct simulated entity control of L1; no implicit promotion of L2 result |
| L3 architectural enforcement | Request/inspect bounded incident hold, checkpoint/fence acknowledgment, evidence and disposition; apply an explicitly authorized reversible hold through owner gates | No arbitrary shell, data rewrite, authority minting, self-approval or effect outside registered scope |
| Re-entry/recovery | Prepare candidate reconciliation and execute only authenticated, specifically authorized operation after validation and current revision check | The gate verifies causal continuity and actual release, not merely that Aurora said it succeeded |

Capability envelope: authenticated requesting principal, Aurora representation and interaction ID, source layer and requested effect layer, subject/resource/revision, operation/tool ID and version, declared scope and fields, policy/grant revision, expiration, purpose and originating evidence, correlation ID and result/receipt. Derive permission from the intersection of the principal's authority, Aurora's role-specific delegation, service's registered capability and scope, current ethics/containment state and policy. Enforce at destination admission, actual side effect and output redaction, not solely in the conversational model or its tool description. A tool result is evidence, not a grant; missing, expired, stale or mismatched authority denies that affected action, not unrelated authorized work. Recheck before effect, preserve audit and natural privacy, and expose a truthful explanation of refusal. Apply equally to every model provider and fallback.

A persistent Aurora identity can handle multiple concurrent sessions while retaining distinct scoped memories and outputs. Explicitly test two crew conversations, a Pilot interaction and an L2 experiment request in parallel. The Pilot's authorized higher-level request cannot implicitly grant the crew endpoint that authority. L2 inhabitants must not receive hidden supervisory facts or launch controls. No personal/business or unrelated records belong in the project, and no model-generated claims about identity substitute for authentication.

### 10.2 L1 helpers as modular capabilities, not unrestricted deputies

[CanonRec's relay residency record](https://github.com/AUo959/CanonRec/blob/main/canon/L1/station/RELAY_AGENTS.md) places Archy, Oppy, Liora, RiverThread_808 and Starling AU in L1. They monitor and translate for L2, but do not live within it. That record settles residency, not their complete duties. The Pilot describes HALO as more of an environment; CanonRec likewise distinguishes the Continuity Graft system-entity from an individual relay. Do not confuse these with L3 frameworks or the recovered ethics protocols. Existing historical labels in the relay records vary; the following are design-level functional interpretations, not new canonical appointments.

- **Archy** — archival evidence, source tracing, continuity capsules and reference/reconstruction support (the name is a play on archive, as previously clarified by the Pilot; historical registry also describes architectural coordination).
- **Oppy** — operational/flight and data relay: options, telemetry and navigation of operational information.
- **RiverThread_808** — memory/logistics and temporal continuity: what changed between moments, handoffs and alignment of observations.
- **Starling AU** — continuity/reflection dispatcher: route authorized decisions to appropriate recipients and preserve sent versus acknowledged status.
- **Liora** — communication/interface support and the Pilot-directed crew-wellbeing role: connection and ordinary life, not surveillance, conflict suppression or a substitute for security or adjudication.
- **HALO** — L1 continuity environment/system rather than a sixth peer relay agent; preserves its separate operational and verification boundaries.

Aurora coordinates these functional services as appropriate to context, rather than containing every capability in one model. A helper receives only the scoped inputs and authority it needs, never the entire conversation by default. Independent, owner-verified results are handed back with provenance, current revision and explicit disposition. A helper may not acquire additional powers merely by interpreting a delegated request; it cannot lend its credentials back to Aurora. The L3 ethics mechanisms in section 3 (including SHADOWFAX, Sherlock, Watson and Moriarty) are separately scoped and remain subject to their own gates. No function is assigned an executable grant by inclusion in this proposal.

### 10.3 Enablement and qualification

Audit the current Aurora home voice, which the documented GitHub conversation path explicitly gives no tools, and identify the real registered client adapters/authority points rather than granting general API access. Build a context-aware capability broker and independently enforced owning endpoints as described in sections 4–6. Preserve continuity when an interaction moves between helpers or models using revisioned handoffs (#404). In a controlled rehearsal, prove a real authenticated Pilot can request a scoped hold, Aurora can route it through the proper operational and L3 mechanisms, the crew sees the appropriate layer-relative representation, and independent work continues. Simultaneously challenge an unauthorized crew request, stale duplicate, fabricated model authority and wrong-layer invocation; no effect or leakage may occur. Separately prove a legitimate crew request succeeds within its authorized L1/L2 context (not just that everything is denied). A proposed, view-only or mock adapter is not proof of a live capability. Runtime implementation, credentials and activation require their separate approved scope and complementary review.
