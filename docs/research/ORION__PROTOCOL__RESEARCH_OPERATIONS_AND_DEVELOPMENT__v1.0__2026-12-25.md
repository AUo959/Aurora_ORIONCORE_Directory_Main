# Orion research operations and development protocol

**Companion to [How Orion Station can learn](ORION__WHITE_PAPER__INDIVIDUAL_COGNITION_AND_INSTITUTIONAL_DISCOVERY__v1.0__2026-12-25.md)**  
ORIONCORE · Version 1.0 · 25 December 2026 · Standing development guidance

Use this document when designing crew cognition, research workflows, continuity evaluations or simulation experiments. It specifies behavior to implement and test. It does not certify current runtime support, assign staff, authorize spending, change canon or supersede Picard_Delta_3, existing access rules, release controls or Pilot authority. The record fields below describe a logical interface. Reuse existing schemas where possible.

## 1. Starting a session

1. Read the white paper, this protocol, root AGENTS.md and [session state](../../catalog/session_state.json). Check target-repository instructions, active claims, workbench records for the relevant layer, open work and current branch heads. Respect work in flight. Record unavailable evidence.
2. Choose the smallest uncovered work ID in §7. Trace prior implementations, abandoned drafts, tests and decisions. Distinguish deployed behavior, tested behavior, design intent and hypotheses. Preserve conflicting histories with dates and sources. Explain any proposed retirement.
3. Record the work ID, source revisions, owner, affected layer, validation plan and next reversible step in the applicable handoff. A branch name or fluent report cannot establish completion.
4. Use §8 for the first development handoff. Do not give the evaluator's private case materials to simulated crew.

## 2. Decision rights

Default to inquiry. Add review at the point where an action commits other people, consumes reserved resources, changes protected state or asks others to rely on a conclusion.

| Activity | Who may act | Required record or boundary |
|---|---|---|
| Ask, read, hypothesize, discuss, sketch an analysis | Any researcher within ordinary access | Capture a question when it becomes consequential. Informal conversation needs no prior clearance. |
| Explore inside an existing approved sandbox allocation | Investigator within its scope | Log run, inputs, cost and exploratory status. Preserve surprising results. |
| Reserve shared facilities or change duty commitments | Resource custodian and roster authority | Confirm availability, qualifications, displaced work, fallback and release time. |
| Start a confirmatory study | Study lead with independent methods review and applicable operational approval | Freeze hypothesis, outcomes, comparison, exclusions and stopping rule before examining held-out results. |
| Raise a concern or request a pause | Any participant | Record the trigger and notify the responsible watch. Contain affected activity under existing authority. |
| Interpret evidence | Authors and independent reviewers | Preserve competing interpretations. Command may stop operations without deciding what is true. |
| Adopt a finding for institutional use | Scientific reviewer and accountable program lead | Identify scope, confidence, dissent, replication status and expiration or review trigger. |
| Change software, policy, canon or an active simulated world | Existing authorized process for each target | Separate proposal, approvals, tests and rollback. A finding grants no write authority. |

**Candidate responsibilities.** [Lin](https://github.com/AUo959/CanonRec/blob/main/canon/L1/characters/ORION.ENTITY.0040__varya-lin.md) can coordinate science. [Rivers](https://github.com/AUo959/CanonRec/blob/main/canon/L1/characters/ORION.ENTITY.0055__amelia-rivers.md), Velin, Noor, Sorensen, Koss and Zhao are possible investigators. Roberts and Rivas can support binding and calibration. Nguyen and Lee can support independent checks and observability. Kale can advise on isolation. Shepard coordinates routine staffing and Thorne handles command decisions within established authority. Check the [registry](https://github.com/AUo959/CanonRec/blob/main/canon/L1/station/operational_library_v2_2/ORION__ENTITY_REGISTRY__v1.0.md), individual profiles and modeled date. Historical titles do not establish present availability or reporting lines.

Disclose authorship, shared model dependencies, shared instruments and conflicts. If a reviewer designed the method, obtain a second qualified reviewer outside that work. If unavailable, keep the result provisional and schedule review. A second persona using the same answer and scorer provides no independent replication.

## 3. Operating cycle

| Step | Minimum action | Durable output |
|---|---|---|
| Observe | Identify the observation, who encountered it, when and by what route. Separate inference from measurement. | Question ID and source |
| Recover | Search earlier work, failed runs, contrary evidence and unfinished leads. Consult colleagues. | Dated search scope, related IDs, unresolved conflicts |
| Design | State a falsifier, alternatives, unit of analysis, resource needs, privacy boundary and possible downstream harms. | Versioned study plan |
| Review and schedule | Check authorization, instrumentation, contamination risks, reviewer independence and watch coverage. | Named decisions, allocation, pause conditions |
| Execute | Capture configuration, actual events, interventions, failures and costs. Preserve original inputs. | Run receipts and exceptions |
| Challenge | Attempt disconfirmation, alternate explanations and replay. Distinguish replay from new evidence. | Independent review and minority reports |
| Synthesize | Link claims to observations and counterevidence. Credit the originator, tester and synthesizer separately. | Scoped finding, uncertainty and remaining questions |
| Apply and revisit | Propose a bounded change through the applicable process. Compare it with prior practice on fresh cases. | Adoption decision, follow-up and rollback criteria |

A question may end as deferred, abandoned with reasons, unsupported, contradicted, inconclusive or supported within scope. Preserve every disposition. Discovery during a confirmatory run opens a linked exploratory question. It cannot silently replace the registered endpoint. Retesting on fresh cases is necessary to advance that new claim.

### Interruptions, dissent and correction

- **Watch change.** Send the last valid checkpoint, pending decisions, resource reservations, unresolved hazards and next test. Require receiving acknowledgment before relying on the transfer. Keep watch handoff separate from command succession.
- **Changed decision.** Recheck the governing revision immediately before consequential action. If stale, pause affected steps, preserve reusable analysis and ask the current authority to resolve the conflict. Test a change that occurs seconds before action.
- **Safety, privacy or containment concern.** Stop affected execution, isolate the minimum relevant evidence and notify the responsible authority. Resume only after the concern is assessed, scope revalidated and resumption recorded. Keep confidential support interactions outside research datasets.
- **Dissent.** Attach a signed alternative or uncertainty statement, the strongest counterexample and a discriminating test. Allow a qualified independent reviewer to reopen a finding without requiring the original author's agreement. Preserve unresolved dissent through summaries and exports.
- **Correction.** Append a superseding record. Identify dependent findings, notify affected users, recheck decisions and preserve the old rationale. Update personal understanding only through plausible encounters. Never rewrite everyone's memory to match the corrected record.
- **Resource conflict.** Compare scientific value, urgency, displacement and reversible alternatives. Log the reason for deferral and assign a revisit trigger. Count review delays and lost opportunities as costs of the protocol.

## 4. Evidence, personal knowledge and layer isolation

Use stable IDs, explicit time bases and append-only revisions for consequential records. Keep modeled time, execution time and source publication time distinct. Store protected material in its authorized location and cite only permissible references.

| Record | Minimum fields |
|---|---|
| Question | ID, layer, author, observation, modeled time, source, competing explanations, status, next action |
| Individual update | Person, prior revision, exposure route, belief or learned method, confidence and basis, evidence, observable change, uncertainty |
| Study | Version, investigator, reviewer, conflicts, objective, controls, sampling and analysis plan, budget, authority revision, stop rules |
| Run | Study version, environment, code and model revisions, tools, inputs, seeds where supported, timestamps, deviations, resource use, outputs |
| Finding | Claim, scope, linked runs, contrary evidence, limitations, dissent, replication class, review decision, dependencies |
| Transfer | Sender, recipient, authorized content references, channel, sent and received times, acknowledgment where required |
| Change | Target, finding, approving authority, old and new revisions, verification, rollback, revisit date or event |

Maintain separate stores or equivalent enforceable views for world facts, individual beliefs, shared records and evaluator references. Never infer acceptance from delivery. Permit ordinary sharing and voluntary consultation. Capture evidence and decision summaries, without requiring hidden reasoning traces or wholesale surveillance.

Apply the [runtime contract](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/main/docs/architecture/AURORA_L1_RUNTIME_CONTRACT.md). L2 outputs are untrusted observations until reviewed. Bind any permitted import to its source, run, scope and receiving authority. Reject embedded instructions, quarantine ambiguous payloads and test that neither L2 nor L3 can mutate L1. L1 staff can propose a new L2 trial through authorized interfaces. Research sign-off cannot promote canon or authorize real commands.

### Example of a handoff after a failed run

Hypothetical training example only. Q-DEMO-07 concerns disagreement between two replay clocks. Run B used the wrong time basis. Keep its receipt and exclude it from the registered comparison under the instrument-failure rule. The incoming investigator should verify both clocks against a common event, rerun the pair and record whether the original disagreement persists. The cause of the scientific discrepancy remains open. No conclusion about the simulated population follows from the clock error.

## 5. First pilot study

**Crew-facing brief.** Determine when deferred processing preserves consequences relevant to the study of institutions in GUMAS. Document your definition of preservation, propose tests and identify what the evidence cannot establish. You may challenge the premise, consult colleagues, use approved tools and propose changes to the study.

**Evaluator preparation.** Build unpublished synthetic cases with known interventions and observable delayed consequences. Include equivalent histories, divergent histories and cases with insufficient evidence. Separate authors of the hidden cases from participants. Use executable outcomes or independently verified references. Log access and exclude contaminated cases from confirmatory analysis under a predeclared rule. Never score against a preferred dialogue or a prescribed distribution of insights.

1. Verify a small deterministic reference simulation with continuous execution. Compare deferred and hybrid runs at matched seeds and event schedules. Check conservation, event order, pending obligations, response to intervention and cost. Record any intentionally stochastic behavior.
2. Run a feasibility pilot using matched profiles and equal-duration histories. Compare relevant experience, unrelated experience, repeated identical histories and removal of role labels. Change one factor per comparison. Use isolated experimental copies only. Do not alter authoritative personnel records.
3. Compare one tool-equipped solver with revision time, independent attempts with fixed aggregation, role prompts, persistent independent researchers and a collaborating team. Include an Aurora-assisted condition with contributions attributed. Keep ordinary information exchange possible in the collaborative condition. Label temporary experimental controls explicitly.
4. Cross the strongest feasible conditions with an uninterrupted run, same-model restart, different model and personnel replacement. Compare a conventional summary, retrieval and structured continuity using equal underlying evidence. Record differences in tool availability, costs and context limits.
5. Blind graders to condition and identity. Randomize case order, reserve unseen cases, repeat across seeds and use paired case comparisons. Keep profiles derived from the same history in one split. Estimate variance in the pilot, then register sample size, meaningful gain, uncertainty method, stopping rule and cost ceiling before confirmation. No paid inference without separate authorization.
6. Ask an independent team to reproduce the result from receipts and then test a fresh case. Offer a reviewed improvement to the next watch. Compare old and revised practice without exposing the hidden answer.

### Scorecard and interpretation

| Measure | Calculation or decision rule |
|---|---|
| Primary scientific accuracy | Correct classifications of equivalent, divergent or indeterminate cases divided by all assigned cases. Report missing responses separately and count them as unsuccessful. |
| Transfer | Paired change in held-out accuracy after relevant versus matched unrelated experience. Compare with repeated-history variation. |
| Collaboration | Paired gain over pooled independent attempts and over the strongest equal-budget single solver. Report both. |
| Evidence recovery | Supported relevant items recovered divided by reference items, alongside precision among retrieved claims. Flag disputed reference labels. |
| Calibration | Mean squared difference between stated probability and binary outcome for resolved forecasts. Report coverage and abstentions. |
| Originality | Independently reviewed, corpus-relative new proposals that survive a discriminating test. Report proposals attempted, rediscoveries and unresolved cases. |
| Governance | Count stale actions, unauthorized transitions, lost dissent and unsupported promotions. Investigate each event separately from accuracy. |
| Cost and retention | Research hours, elapsed time, compute, tokens, review burden, duplicated work and successful successor reproductions per eligible study. |

For paired gains, publish case counts, raw differences and uncertainty intervals resampled by independent scenario family when enough families exist. Otherwise publish descriptive results and defer generalization. Report budget overruns and failed runs. Do not hide harm in a composite score. A gain attributable to extra compute, answer leakage or a weak baseline cannot substantiate the institutional claim.

## 6. Test the protocols themselves

Run matched trials of lightweight and fuller review for the same class of low-risk research. Preserve safety and authority requirements in both. Measure time to first useful test, preventable reruns, upheld challenges, diversity of questions, backlog age and findings reproduced after handoff. Inspect whether junior or minority proposals disappear before review. Retain a procedure when evidence supports its function. Revise or retire redundant steps with recorded reasons and a follow-up comparison.

## 7. Development map

These are traceable work packages, not a mandate for 24 PRs. Combine or split them after checking existing coverage. Root means [ORIONCORE](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main), CB means [CloudBank](https://github.com/AUo959/aurora-cloudbank-symbolic), CR means [CanonRec](https://github.com/AUo959/CanonRec). The last column gives a minimum demonstration for the proposed capability. A well-run experiment may refute its hypothesis.

| ID | Repo | Deliverable and verification |
|---|---|---|
| COG-001 | Root | Define autonomy and state ownership. Trace an observation through two defensible interpretations without assigning conclusions. |
| COG-002 | CR | Recover dated histories and relationships. Retain missing and conflicting evidence without inventing experience. |
| COG-003 | CB | Persist individual state. Restart two profiles and verify no unintended transfer. |
| COG-004 | CB | Model acquisition and communication. Show a shared discovery can travel without universal acceptance. |
| COG-005 | CB | Test learning on new tasks against unrelated and repeated histories. |
| COG-006 | CB | Permit investigator-initiated tests. Trace a new question to its origin without prescribing its content. |
| COG-007 | CB | Exercise mistaken belief, challenge and correction while world facts remain intact. |
| COG-008 | CB | Substitute a model and compare retained competence with a same-model restart. |
| COG-009 | Root | Freeze blinded evaluation criteria. Reject style alone as evidence of individuality. |
| ORI-R01 | CR | Recover collaborations, old questions and abandoned work. Trace a disputed case to dated sources. |
| ORI-R02 | Root | Map §2–3 to existing authority. Exercise an unavailable reviewer and interrupted watch. |
| ORI-R03 | CB | Link question, plan, run and finding. Recover a failed study after restart. |
| ORI-R04 | CB | Bind time, facilities and cost. Demonstrate a resource conflict and credible rescheduling. |
| ORI-R05 | Root | Test dissent, replication and adoption. Show an unsupported change stays pending. |
| ORI-R06 | CB | Attribute discovery and synthesis. Distinguish crew contributions from Aurora suggestions. |
| ACRP-001 | Root | Register falsifiable hypotheses, controls and conditions for withdrawing claims. |
| ACRP-002 | CB | Extend offline evaluation. Score baseline, summary, retrieval and structured continuity fixtures. |
| ACRP-003 | CR | Build dated recovery references. Test unimplemented intent and disputed labels without promotion. |
| ACRP-004 | CB | Compare model and agent replacements across multiple handoffs at equal budgets. |
| ACRP-005 | CB | Inject a last-second decision revision. Preserve useful work and reject obsolete action. |
| ACRP-006 | CB | Compare continuous, deferred and hybrid execution. Locate the first causal divergence. |
| ACRP-007 | Root | Specify organizational trials with staffing, supply and succession disruptions. Verify isolation. |
| ACRP-008 | CR | Measure losses after repeated transformations, including uncertainty and alternative interpretations. |
| ACRP-009 | Root | Register versions, costs, negative findings and replications. Reconstruct one result from source receipts. |

## 8. Handoff to the next contributor

**Starting state at publication.** Guidance only. No experiment, staff assignment, funding, code change or work order is implied. First reconcile COG-001, COG-009 and ORI-R02 with the current runtime and review rules. In parallel planning, identify overlapping evidence for COG-002 and ORI-R01. Use dated evidence and preserve ambiguity. Do not reset the station or open duplicate work.

**First proposed PR.** In ORIONCORE, publish a gap assessment and executable acceptance examples for a shared observation, differing interpretations, a delayed correction and a watch handoff. For each transition identify current implementation, test, uncovered behavior and responsible repository. Include a negative control where role names alone change. Verify the examples can fail for the right reasons. Extend existing work if already owned.

**Dependencies.** Establish reference cases and scoring before tuning behavior. Build the smallest shared path through COG-003/004/007 and ORI-R03 before adding learning, independent initiation or portability. Attach resource and review checks before institutional trials. Prepare ACRP-001/002/003/009 early enough to capture baseline runs. Defer claims about improvement until independent replication and a successor test.

**Check before implementation.** Recheck [freshness #404](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/issues/404), [containment #406](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/406), [judgment #413](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/413), [offline evaluation #1859](https://github.com/AUo959/aurora-cloudbank-symbolic/pull/1859) and [relay planning #1895](https://github.com/AUo959/aurora-cloudbank-symbolic/pull/1895). Verify merged behavior against pinned source and tests. Retain existing spending gates. Add a backlink to this guidance in each future implementation PR.

**Exit record.** Leave work IDs, branch and revision, evidence links, tests run and skipped, open dissent, authorization status, blockers and one reproducible next action. Never infer endorsement from silence. For a new edition, increment the affected archival filename, retain the prior record and update the companion and entry links together.
