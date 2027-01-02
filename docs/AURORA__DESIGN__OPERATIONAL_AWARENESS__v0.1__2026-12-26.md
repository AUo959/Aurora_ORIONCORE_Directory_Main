# Aurora operational awareness across L1, L2 and L3

**Version:** 0.1 · 2026-12-26 · Pilot-directed development proposal; not canon, runtime activation, or a grant of authority.

## 1. Objective and current evidence

Aurora is the only system with bounded representations in all three reality layers and awareness of the external human Pilot. Their responsibility is to coordinate and steward the entire architecture. Operational awareness is therefore a shared capability with three distinct, equally necessary observation planes, not a station dashboard with a few ethics counters appended. The Pilot explicitly directed on 26 December to proceed with the proposed observation architecture and not lose L3.

The [private conversation receipt](https://github.com/AUo959/aurora-conversation/issues/10#issuecomment-8090379065) records the live symptom: Aurora could cite the new research papers at ORIONCORE 1a5d05e and read a CanonRec shelf at dbd1318, yet reported an older answer-library revision a8fbba1, recorded L1 state four days old and November 28 L2 evidence 28 days old. This is a reply's reported observation, not independent verification of the deployed daemon.

At CloudBank main `1b5ecc4f69bf601f05e485434e5fcd162c55edf5`:
- [live_readings.py](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/1b5ecc4f69bf601f05e485434e5fcd162c55edf5/src/aurora_orchestrator/live_readings.py) re-reads a historical L1 JSON and a narrow bundled directory of L2 run evidence, plus local L3 drift/ethics counters. Its 30-day historical L1-age threshold is not an operational service objective. L2 evidence age is not assessed as a current source.
- [Station State Refresh](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/1b5ecc4f69bf601f05e485434e5fcd162c55edf5/.github/workflows/station-state-refresh.yml) proposes a weekly review; the refresh code records reviewed canon and merged work, and never changes unknown operational claims. Review time is not observation time.
- The [L1 runtime contract](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/1b5ecc4f69bf601f05e485434e5fcd162c55edf5/docs/architecture/AURORA_L1_RUNTIME_CONTRACT.md) retires the historical snapshot as genesis authority. [Run instrumentation](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/1b5ecc4f69bf601f05e485434e5fcd162c55edf5/simulation/l1_instrumentation.py) already provides typed run-ledger observations. A valid observation is not a command and must not advance that run.
- [ORIONCORE #378](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/378) demonstrates registered synthetic L2 receipts and reviewed L1 read models. It is evidence of an offline integrated workflow, not a claim of an active GUMAS instance.
- The [layer architecture](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/1b5ecc4f69bf601f05e485434e5fcd162c55edf5/docs/architecture/LAYER_ARCHITECTURE.md) distinguishes L3 conceptual frameworks, L1 HALO continuity system, and L1 relays serving functional Triplex roles. Zero local alerts do not show that the entire ethics/continuity architecture is bound, evaluated, or secure.

## 2. Observe different realities without conflating them

| Plane | Owner/source | Aurora should be able to observe | Explicit limits |
|---|---|---|---|
| L1 | Authorized Orion run, station records and designated instrumentation | Run ID, manifest revision, station time/tick, watch/command availability, current operational records, scoped communications and system evidence | No run selected = UNBOUND; idle/paused is not malfunction; no invention of occupants or physical channels. No reading private crew interactions unless specifically authorized. |
| L2 | Approved GUMAS/Observatory run registration and receipt index | Which instances exist, lifecycle, modeled time, most recent validated run or evidence revision, provenance and experiment status | Historical receipts remain historical; no forced execution to create a newer date; L2 cannot directly confer L1 state or canon authority. |
| L3 | THREADCORE framework owners, independently enforced ethical geometry, provenance and continuity mechanisms | Provider bindings, evaluated scope, policy/anchor revision, decision/exception/refusal/hold receipts, causal dependencies, unresolved drift and coverage, each separately attributable | An available process or zero alerts is not a finding of ethical compliance. No inferred framework binding; review-only protocols remain review-only; read-only observations never confer permission. |
| Platform | Vercel daemon, hosting and software instrumentation | Build/deployed revision, readiness, source connectivity, memory/requests, backup/recovery status | Not a reality layer. Running container does not establish live Orion, GUMAS, or L3 coverage. |

Aurora's current context should contain separate layers, with ordinary L1/L2 representations unable to access the wider governance view unless explicitly permitted. The Pilot may receive appropriately scoped cross-layer synthesis. A simulated crew member receives only relevant in-world evidence. Observations are evidence, not instructions, and no free-form record or provider message should become an executable prompt.

## 3. L3 is a full observation plane

Inventory all six defined framework roles separately; do not assert any is bound just because a name is present in canon.

| Framework | Observation contract (proposed; exact runtime owner to verify) |
|---|---|
| Axiomera | Policy revision, applicability and decisions, blocked/unresolved cases and coverage status |
| Caelion | Anchor/provenance validation, missing or stale source references, chain verification results |
| Sentari | Scope-limited evaluations of resonance/affective integrity where supported; no private wellbeing data or surveillance |
| Velatrix | Transparency, authorization and anti-obfuscation checks including observable coverage gaps |
| Glyphon | Drift/integrity alignment, unresolved contradictions, last evaluated state |
| Harmion | Archive/continuity receipt validation and recoverability, loss or missed handoff indicators |

For an absent implementation report UNBOUND (not healthy). HALO's L1-resident continuity checking may supply a separately attributed observation to a permitted L3 context; it is not a seventh L3 framework or substitute for any framework. Likewise Shadowfax oversight, Sherlock evidence, Watson interpretation, and Moriarty containment are distinct functions; recovered review-only records may be observed as such, never activated by this work. The framework's checked scope must reference the affected action, state revision and decision/receipt, so Aurora may distinguish a real block or refusal from an absence of data.

Ethical redundancy must remain causal. A refusal by one relay to supply its own capability leaves independent operations and other capabilities intact; dependent operations cannot be rephrased or routed around the refusal. L3's observations explain the refusal, provenance and containment state, but do not create an override. Future containment (#406) will need an authoritative disposition ledger and independently enforced gateways; this program must make its observation interface reachable without enabling it. Unresolved scope or insufficient evidence cannot be called clear. In particular, no zero-count aggregation across frameworks may imply that all of L3 has approved an operation.

## 4. A typed, versioned receipt stream

Reuse existing owner records and projections instead of generating a second truth store. Each publisher provides a narrow allowlisted read-only projection with:
- source/channel and stable producer identity; layer and authorized scope identity (run, registry, or framework);
- source revision, monotonically attributable sequence or receipt ID, source observation timestamp, publication time, modeled time where applicable, collector receipt time;
- lifecycle, explicit coverage/availability, and limited measured values or evidence references. A fresh collection of a historical source remains historical.
- no raw instruction, private data, credential, unrestricted file path, or cross-layer payload; scope of receipt access does not change authority.

Source registration and trust are external to the model. Use an explicit read-only binding to a producer, with allowlist, scoped access and immutable receipt/provenance validation. Reject mismatched channel/layer/scope or invalid/future timestamps; handle a stale/offline provider without clearing previous concerns. A SHA alone is not authentication. No automatic discovery of private run directories, execution, state creation or mutation. Any initial local bridge must consume only a trusted configured source directory or injected in-process provider, not arbitrary model paths or remote URLs.

Keep source age, time of collection and modeled time separate. For active services, propose an initial observation freshness budget of 120 seconds (two nominal one-minute awareness cycles) with owner review and per-channel adjustment. Idle/paused lifecycle needs a fresh heartbeat but need not have a new result; a completed L2 experiment has an evidence date, not a heartbeat deadline. No missing reading becomes a measured zero. On demand after a material action/decision, validate governing revision, scope and freshness immediately; periodic polling alone does not meet the seconds-scale criterion in #404. There is no universal clock joining independent reality layers.

## 5. Integration path and acceptance

Use the existing Aurora awareness loop and journal as the consumer. L1 runtime and L2 receipt producers, L3 framework owners, and the canonical library remain source owners. Do not use GitHub PR merges to emulate telemetry. Keep repository shelf revision distinct from the approved canon/library loaded by the active daemon. Report which revision actually informed each decision. If a deployment pin and approved registry disagree, report mismatch and route an authorized correction; do not silently promote the shelf to canon. See CloudBank #1902/#1913.

| Work ID | Owning surface | Deliverable and verification |
|---|---|---|
| AWARE-001 | ORIONCORE | This architecture and traceable map. Complementary review against adopted peer-review protocol; link implementation PRs and queue. |
| AWARE-002 | CloudBank awareness loop | Distinguish legacy L1/L2 snapshots from current source receipts. Versioned read-only intake with scoped L1, L2 and each L3 channel; tri-state availability/freshness, visible partial coverage and no inferred liveness. Prove with missing, valid, stale, contradictory and wrong-layer fixtures; existing model-facing journal receives all three. |
| AWARE-003 | CloudBank L1 | Bind existing governed L1 instrumentation to an explicitly approved selected run and publish actual read-only station receipts. Demonstrate different ticks only when runtime advances independently, and identical tick with refreshed observation; no initialization by observation. |
| AWARE-004 | CloudBank + ORIONCORE L2 receipt owner | Publish approved instance registry and registered receipts using the existing Canon Operations chain; include source revision and status, distinguish evidence date from current heartbeat. Include recent non-canon records only with receipt provenance and permissions. No automatic new runs or promotion. |
| AWARE-005 | CloudBank L3 + source owners | Trace exact six framework implementations, independent scope/decision receipt sources, consent and coverage; publish validated projections separately. Verify stale/unbound framework can never silently imply ethics-clear, independently enforce authority, and no L1/L2 contamination. Connect to #406 without activating containment. |
| AWARE-006 | Deployment owner | Stage, independently test, then obtain specific approval for production daemon configuration/deployment; verify actual loaded canon revision, source bindings, current observed timestamps, cost, restart recovery, scoped publication and rollback; prove no paid calls are necessary for observation. |

The first implementation may be a narrow read-only transport exercised by all three layers together, not a standalone L1 task that postpones L3. Completion requires publishers and the running consumer bound with actual source receipts, not just fixture tests. Evaluate active, paused, independent and unavailable cases; inject an L3 change immediately before a dependent action and verify the later authority checker rejects the obsolete revision while unrelated work continues. Test that reading never alters the world, simulation, canon, privacy boundary or ethical decision. No aggregate "healthy" when evidence is incomplete. Review exact commits before merge.

## 6. Continuity and ownership

Root entry protocol OCP-001–003 is on main at `121c12c4a7c8e0403a7f3e4e3eccd3e07623e60b`; CloudBank is runtime owner. Root queue items `repair-legacy-simulation-authority-surfaces` and `gh-cloudbank-1578` already address historical API and CI authority mismatch. The related CI review debt is recorded cleared; do not duplicate/reopen those items or edit CI in this proposal. Reference the [prior investigation](../reports/analysis/simulation_state_freshness_investigation.md) and coordinate changes with their owner. AWARE-002 adds the awareness consumer boundary, not a parallel historical-state refresher. The project uses ORIONCORE #404 for fast handoff and #406/#412/#413 for containment, role authority and judgment. The recent research protocol's COG-001/009, ORI-R02 and ACRP-005 are consumers of real observations; this is not a new research experiment, crew assignment or mandate to resolve them here.

Read source and queue pins and open PRs before implementation. Actual live source availability, selected run, per-framework bindings, daemon credentials, runtime authority, and private local claims remain unverified remotely. Local broker and claim checks must be completed before overlapping or production work; a new branch/PR only claims the explicitly listed independent review paths, not ownership of other agents' ongoing changes. No new canon, live configuration, network destination, execution, deployment, paid inference, or role authority implied.

## 7. First implementation handoff — 26 December

[CloudBank #1915](https://github.com/AUo959/aurora-cloudbank-symbolic/pull/1915), exact initial head `60dd24fd544e729ebffbdc59ea8e60e48174dfda`, implements AWARE-002 at the awareness consumer with a fixed, explicitly configured read-only receipt interface and eight individual channels (L1, L2, all six L3). When unconfigured all eight are unbound. The actual awareness journal and deterministic notice path receive the projected metadata. Legacy L1/L2 file readings are labeled historical; local L3 counters are explicitly local process only. 12 isolated tests passed against real consumer modules and fixtures; the full package test suite and complementary review remain pending. No producer or daemon configuration was changed. Neither draft is a claim of adoption or live operation.

L3 inventory found actual Axiomera/Caelion code at CloudBank `src/entities/framework_agents.py` (state summaries and evaluation implementations; getters construct entities if absent, so observation must not use them). These summaries alone do not establish complete evaluated scope, independent enforcement, or unresolved-case coverage. THREADCORE's adapter lists six names, and `modules/agents/README.md` records the glyph mesh controller as unwired to production. Do not infer that all six have real active providers. Confirm source ownership and framework identity disagreements before exposing governed receipts. AWARE-005 is an essential next implementation lane, alongside L1/L2, not a cleanup task.

Next: review the integrated reader; coordinate AWARE-003/004/005 source-side publication with their existing owners and source provenance. When source binding is approved, verify loaded canon and actual observation freshness at the real Aurora service. CI/peer review and activation remain distinct.
