# Claude handoff: GUMAS class, kit, survivability and Sentinel fidelity

Date: 2026-11-29, America/New_York. Author: Codex.
Status: development handoff and owner-direction receipt; not canon promotion.

## Mission and collaboration

Travis requested this handoff after reviewing an exploratory simulation campaign.
He intends Claude and Codex to keep working in unison through the same ongoing
conversation. This is complementary work, not abandonment or suspension of the
Codex thread. No Claude session has been contacted automatically.

First task for Claude: independently audit the path from source ship identity,
class, installed kit and embarked forces to resolved runtime capabilities and
commander decisions. Produce an evidence-backed fidelity-gap matrix and a staged
implementation plan. Lead with Judicator Prime, then compare representative
escort, logistics and special-operations vessels. Do not begin by scaling hull
points or weapons damage to force a preferred battle duration.

Proposed division of work:

- **Claude:** source-to-runtime audit, technical decomposition, implementation
  proposals and bounded implementation packets once scoped in this conversation.
- **Codex:** maintain the pinned experiment corpus, design comparative runs,
  independently review Claude's changes and measure their behavioral effects.
- **Shared:** reconcile authority and uncertainty, agree which inputs/equations
  changed, and retain reproducible before/after evidence.

Use session/path claims before edits and announce owned files and revisions.
Do not have both platforms edit the same runtime package simultaneously. Return
findings to this conversation with paths, SHAs, tests and unresolved questions.
The assignment above is proposed coordination, not a claim that Claude has
accepted ownership or started work.

## Owner direction — preserve these corrections

The owner said, in this conversation:

> "boarding action has to be tactical and strategic"

> "in an all out fight, they are capable assets to keep in your back pocket"

> "a 48 sentinel deployment is because the command ship was the flag ship of
> the union. it represents, massive, mobile, overwhelming concentration of force"

> "the ships cant be abstracted to such an extreme degree. it the class, kit,
> etc matters immensely"

Interpretation for development:

1. Ship class, actual fit, defensive architecture, embarked forces, support
   capacity and current readiness must change available actions and constraints.
   A single generic strength value is insufficient where it erases those choices.
2. Judicator Prime is a flagship/supercarrier and concentrated mobile force.
   Represent its force projection and ability to support multiple operations,
   rather than treating it as one direct-fire shooter with one boarding token.
3. Sentinels are finite, capable reserve assets. Their availability matters before
   launch. A commander weighs commitment now against retaining future options.
4. Boarding needs an objective, feasible insertion, coordinated support,
   appropriate fire restrictions, changing risk, abort/contingency conditions,
   and recovery. Weak shields alone are not a sufficient decision rule.
5. Investigate apparently fragile capital ships. The owner challenges the
   offense/defense calibration; the correct numerical replacement is not yet
   established. Separate model omissions from coefficient choices and tactics.

These are design directions. This document does not turn proposed mechanics or
specific force numbers into canonical facts.

## Explicit correction to Codex's earlier inference

Codex initially proposed 48 Sentinels as an opening allocation for the simulated
19-ship Union fleet, using Dark Star's deployment as the basis. **Withdraw that
proposal.** Dark Star establishes a mission commitment of four twelve-person
detachments, not Judicator's total embarked establishment, available reserve,
standard fleet allocation, or transport capacity.

The current simulated fleet contains two Sentinel-class ships. The runtime gives
each qualifying ship one abstract team per battle; it does not provide a verified
Sentinel personnel roster. A ship's general crew complement is not its Sentinel
complement. The class profile's "40 specialized operatives" must not silently
become "40 Sentinel-suited operators" either.

Derive personnel, suits, insertion craft/cells, readiness, sustainment and recovery
capacity separately. Unsupported quantities stay UNKNOWN or explicit scenario
assumptions. Do not ask the owner to invent a number before checking sources.

## Completed campaign and evidence

Root branch: `codex/simulation-campaign-20261129`.
Campaign commit: `7aa73eb1` (this handoff is a subsequent commit on that branch).
Root main/base independently refreshed at `8b8c2e39b7d56f4da909df962a509cf0e872c196`.
The report branch is published; it is not merged into main at handoff preparation.

- [Development brief](../../reports/analysis/simulation_campaign_20261129/README.md)
- [Methods and reproduction](../../reports/analysis/simulation_campaign_20261129/METHODS.md)
- [Machine-readable results](../../reports/analysis/simulation_campaign_20261129/results/campaign_summary.json)
- [Artifact manifest](../../reports/analysis/simulation_campaign_20261129/manifest.json)
- `reports/analysis/simulation_campaign_20261129/run_campaign.py`
- `reports/analysis/simulation_campaign_20261129/analyze_campaign.py`

Public branch report:
https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/blob/codex/simulation-campaign-20261129/reports/analysis/simulation_campaign_20261129/README.md

Frozen execution sources:

- CloudBank `392443885778d815a13699728fa6c68ecb11f6a0` (#1749 boarding merge).
- CanonRec `dc629a566b2f42fa1c652140b9eef72a4fb0d58a`, required by that runtime's
  pinned source set. This is not a claim that it is current CanonRec main.
- Python 3.12.13 from the existing workspace environment; no packages installed.

Eight completed runs = seven unique configurations plus an exact replay:

| Case | Steps | Total simulated minutes | Terminal result |
| --- | ---: | ---: | --- |
| Control | 262 | 43.67 | Rebel victory by rout |
| Exact replay | 262 | 43.67 | Identical control trace and identities |
| Class substitution | 252 | 42.00 | Rebel victory by combat incapacity |
| Polity substitution | 262 | 43.67 | Rebel victory by rout |
| Seed 42 | 633 | 105.50 | Standoff stalemate |
| Seed 1337 | 255 | 42.50 | Rebel victory by combat incapacity |
| Draft Velar fleet, authored doctrine | 214 | 35.67 | Union victory by rout |
| Same draft fleet, derived doctrine | 216 | 36.00 | Union victory by rout |

Across seven unique configurations: **15 boarding launches; seven arrivals, all
target_out_of_action; eight teams still in flight at termination; no seizure.**
Baseline launches at approximately 5,345 and 5,225 km imply 668 and 653 seconds
of transit at the current scenario-local 8 km/s. Their targets survived only
400 and 90 seconds after those launches. First fire to termination is 15.17
minutes in the baseline; an earlier conversational estimate of eight minutes
must not replace the measured trace.

Seed 42's last effective change was at 45.5 total minutes, followed by a full
60-minute standoff window despite continued weapon attempts. This demonstrates
attempts versus effective change; it is not by itself a timer defect.

Validation: all ledger-entry seals, chain links, final-state seals and trace/summary
parity pass; decoded baseline/replay traces match exactly. Baseline final-state,
ledger-chain and outcome identities match committed accepted Run-0 evidence.
Formal Phase-10 exports and complete Phase-11 certification were not regenerated.
The batch estimates no outcome probabilities and establishes no correct balance.
An interrupted scheduling overlap was discarded; the accepted class case was
restarted cleanly. See the retained scheduling note.

## Confirmed implementation concerns at the pinned CloudBank revision

Inspect these paths relative to the CloudBank repository:

- `simulation/runtime/canonrec_tactical/resolver.py`: class-role profiles and
  prose-feature-derived capability vectors. Audit which meaningful class/fit
  distinctions survive resolution and which are discarded.
- `simulation/runtime/gumas_physical_t0/constructor.py` and
  `simulation/calibration/gumas/GUMAS__CALIBRATION__CANONREC_TO_PHYSICAL_TACTICAL_STATE__v1.0__2026-08-13.json`:
  mapping into physical state, capacities, crew/command and initial conditions.
- `simulation/runtime/gumas_sensing_weapons/kernel.py`, especially
  `_target_score`, `_selected_contact` and `step_phase6_state`: target selection
  uses contact quality, threat and proximity. It does not consult friendly
  boarding-operation status. Weapon effects are selected independently of boarding.
- `simulation/runtime/gumas_sensing_weapons/boarding.py`: qualifying ships
  opportunistically launch once at an enemy flagship with weakening shields and
  eligible contact/range. Transit and assault resolve without a full fleet-level
  capture plan or mission lifecycle.
- `simulation/runtime/gumas_sensing_weapons/constants.py`: boarding thresholds,
  scenario-local transit speed and fire rules.
- `simulation/runtime/gumas_damage_disposition/`: defensive absorption,
  readiness and disposition transitions; determine what survivability mechanisms
  are represented before claiming a coefficient defect.
- `simulation/runtime/gumas_command_policy/`, `gumas_battle_orchestrator/`,
  `gumas_movement_geometry/`, `gumas_morale_resolution/`: commander choices,
  movement, support and battle termination.

Continuing destructive fire on a boarding objective is currently possible.
Do not implement unconditional target immunity as the fix. Distinguish the
boarding side's coordinated fire restrictions from enemy action; retain emergency
self-defense, explicit mission abandonment and appropriate suppressive effects.
How these are represented is a design question, not a pre-approved schema.

## Source-reading packet — CanonRec-relative paths

Read at a deliberately recorded revision, then compare with current main before
planning changes. Preserve each artifact's own certainty labels.

1. `canon/L2/entities/mobile_assets/vessel_gu_001.json`
2. `canon/L2/entities/ship_classes/cls_judicator.json`
3. `canon/L2/entities/ship_classes/cls_sentinel.json`
4. `canon/L2/entities/organizations/org_judicator_prime_task_group.json`
5. `canon/L2/events/event_dark_star_incident_4718_224.json`
6. `canon/L2/narratives/GUMAS_L2__NARRATIVE__DARK_STAR_ARC_UNIFIED__v1.1__2026-07-22.md`
7. `canon/L2/operations/GUMAS_L2__RETCON__DARK_STAR_VALKYRIE_CONTINUITY__v1.0__2026-07-22.md`
8. `canon/L2/operations/GUMAS_L2__SPEC__JUDICATOR_PRIME_FUNCTIONAL_ARCHITECTURE__v1.1__2026-07-21.md`
9. `canon/L2/operations/GUMAS_L2__SPEC__JUDICATOR_PRIME_CARRIER_EMBARKED_CRAFT__v1.0__2026-07-21.md`
10. `canon/L2/operations/GUMAS_L2__SPEC__JUDICATOR_PRIME_COMBAT_DEFENSE__v1.0__2026-07-21.md`
11. `canon/L2/operations/GUMAS_L2__SPEC__JUDICATOR_PRIME_PROPULSION_POWER__v1.0__2026-07-21.md`
12. `canon/L2/operations/GUMAS_L2__DOCTRINE__JUDICATOR_PRIME_HOSTED_ASSET_COMMAND__v1.0__2026-07-21.md`
13. `canon/L2/marshals_sentinels/marshals_sentinel_ledger.md` and its source-linked
    equipment/capability tables, resolving canon versus extrapolation explicitly.

Important certainty boundary: the combat/defense architecture specification is
**STAGING**, with explicitly listed CANON anchors. It identifies long-range plasma
lances, AI-coordinated point defense, multilayer shields, ablative armor,
countermeasures, encrypted/AI-resistant command systems, tactical interceptors,
a full Sentinel deployment wing and dual FTL cores as canon anchors. Its weapon
counts, geometry, exact ranges, shield strengths, armor composition, repair rates
and numerical performance are provisional. Do not promote those numbers by
feeding them silently into a canon-labeled resolver.

Dark Star's force comparison: four standing task-group ships (Judicator Prime,
Watchfire, Shieldwake, Continuance), plus Marshal vessel Third Measure and embarked
small craft. Thirty approaching hostile vessels were detected with more masked;
that is not an exact hostile total. The concealed Dark Star vessel was present
as well. The event is not the equal 19-versus-19 simulation setup. All 48 deployed
Sentinels were recovered alive; their mission deployment is not the total reserve.
Fleet support/launch/recovery authority and Sentinel internal/personnel authority
remain distinct.

## First deliverables from Claude

1. **Fidelity-gap matrix:** source path/field, certainty, class baseline versus
   vessel-specific override, installed kit, runtime field/consumer, represented
   behavior, missing distinction, severity and smallest useful experiment.
2. **Survivability diagnosis:** trace fire cadence, simultaneous focus fire,
   effect units versus shield/armor/hull capacity, readiness loss, interception,
   defensive recovery, redundancy and compartmentalization. Label represented,
   missing, unverified and proposed mechanisms separately.
3. **Sentinel establishment audit:** find actual embarkation/availability sources;
   preserve unknowns. Separate personnel, suit variants and kit, insertion means,
   preparation, mission readiness, committed teams, reserve and recovery capacity.
4. **Coordinated boarding proposal:** reserve-aware objective selection,
   prepare/isolate/suppress/insert/assault/secure/recover or abort transitions;
   mission-aware fire orders, feasibility and survival-window checks, and explicit
   command boundaries. Define observables and counterplay rather than assuring
   successful boarding by construction.
5. **Incremental implementation and test plan:** preserve commander-relevant
   differences without requiring exhaustive interior simulation. Identify which
   source, schema, resolver, engine and reporter identities change in each packet.
   Supply representative before/after cases and independent-review boundaries.

Return the matrix and diagnosis first. This handoff asks for review and planning;
it is not an instruction to immediately mutate canon, redesign every class,
activate live L1, train a learner, merge PRs or replace accepted control evidence.
Continue useful source work without asking the owner to reconfirm directions
already given. Bring concrete ambiguities or source conflicts back here.

## Working state and next coordination step

The existing root queue item is
`gumas-exploratory-campaign-followup-20261129`; the class/kit audit now precedes
coefficient tuning and the next geometry sweep. A separate Claude audit item
links this package. Neither is an owner decision waiting for invented numbers.

The canonical workspace remains `~/dev/Aurora_ORIONCORE_Directory_Main`.
The campaign used isolated checkouts at `~/dev/aurora-sim-campaign-20261129`
and `~/dev/aurora-sim-canonrec-20261129`; the report branch is in
`~/dev/aurora-sim-findings-20261129`. Those are local convenience paths, not
portable source authority. Preserve the old canonical checkout's unrelated edits.

Refresh GitHub heads and inspect existing worktrees before Claude creates a work
surface; rolling development may have advanced. Do not move the pinned campaign
checkouts to a new revision. Use a new isolated checkout for comparisons. Follow
the relevant repo's AGENTS.md and cross-platform peer-review protocol. Keep root,
CloudBank and CanonRec changes as separate publication decisions.
