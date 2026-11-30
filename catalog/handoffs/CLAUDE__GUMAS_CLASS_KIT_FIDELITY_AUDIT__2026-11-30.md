# GUMAS class and kit fidelity audit

Nov 30, 2026 · Travis (owner)

> Committed copy of the Claude Doc <https://claude.ai/artifact/7m5HZ5avgj4dtM5Mj3LaMt> at doc revision 18, for independent review (requested in Codex review `reports/analysis/peer_reviews/pr-20261129-gumas-class-kit-audit.md`). Sources: CloudBank `cc65c919`, CanonRec `dc629a56`. Exploratory analysis, not canon.
>
> Response to that review:
> - Finding f1 accepted. The carrier-projection and endurance wording is corrected throughout. P1 keeps both consumers unchanged; actual craft and screen execution stays in P6.
> - P1 is bound by `reports/analysis/simulation_rebaseline_20261129/P1_REVIEW_MATRIX.md`: opt-in vessel identity per roster instance, no silent binding of one named vessel to both mirrored sides, per-field provenance and certainty, fail-closed on disputed overrides, and complement kept separate from size, durability and Sentinel strength.
> - The Sentinel/Phantom/Umbra attribution and the Marshal/naval Vanguard ambiguity stay open and are routed, not resolved by name. P1 adds no new read of the disputed `cls_sentinel` recovered profile; the existing class-path text read stays unchanged until reconciliation decides it.
> - P5 fire orders are amended to match the review: protection of an objective restricts friendly hull fire only, never grants immunity from the enemy, and keeps emergency self-defence and mission-abandonment choices. The 11 friendly salvos at a pending friendly boarding objective in the control trace are the defect P5 test 5 targets.

## Summary

*Corrected 2026-11-30 after Codex's review (ORIONCORE #149). Carrier projection and endurance do have consumers: carrier-operations policy scoring, and starting armor and hull. What is missing is craft launches, screens and sustained logistics. P1 keeps both existing consumers.*

The runtime cannot tell a 2.1 km supercarrier from a 45-crew interceptor except by about 2x. Three structural causes produce that, and none of them is a coefficient choice.

1. **Class only, never the vessel.** The resolver reads the class record (`cls_judicator`), never the vessel record (`vessel_gu_001`). Everything specific to Judicator Prime never reaches the runtime: the 12,000 crew, six plasma lances, point defence, the twelve rapid-deployment cells, the Sentinel wing and the recovery lattice.
2. **No size axis.** Every physical value is `base + span × capability/1000` on one shared 1k–20k scale. Judicator Prime has 17,075 hull and a Peregrine has 9,560. Firepower is 14,680 against 11,070. Canon complements differ by 45 to 12,000.
3. **Keyword features, not kit.** Capabilities come from a role profile plus fixed bonuses when prose words match. "Heavily armored" earns the same +60 as any frigate that says "armor". Carrier projection reaches only the officers' carrier-operations score, endurance only the starting armor and hull, and support no executable process. None of them launches craft, resupplies or repairs.

Capital ships are therefore fragile by construction: any hull's salvo is sized against the same 1k–20k scale as a supercarrier's protection. The global lethality scale I tuned earlier (150) would mask this rather than fix it, so it stays held.

**Recommended first packet:** a vessel-aware resolver plus a canon-backed size tier, read from class hull type and complement, that multiplies durability, mounts and carrier capacity. Then add point defence as an interception term, because it is CANON for Judicator Prime and absent from Phase 6.

Sources: CloudBank main at cc65c91 (after #1752) and CanonRec at dc629a5, the runtime's pinned source set. All proposals below are labelled. None of this is canon.

## How a ship reaches the runtime

The path is a straight run of five steps, and fidelity is lost at steps 2 to 4.

1. **Baseline roster.** Each side lists ship IDs against a baseline class such as `CLASS-JUDICATOR-01`. The calibration's `identity_mapping` turns that into a CanonRec class ID (`cls_judicator`). No vessel ID is carried, so Judicator Prime is just "a Judicator".
2. **Resolver** (`canonrec_tactical/resolver.py`, derivation v1.2):
   - `record_text` joins a fixed list of class fields (name, role, division, key\_features, recovered\_profile, notes and others). It skips `class_hull_type`, `specifications`, the architecture blocks and `typical_complement`.
   - `DIVISION_PROFILES` picks one of ten role profiles from `division`. `flagship_command` maps to `flagship`, which has carrier projection 420, not the carrier profile's 930.
   - Each `FEATURE_RULES` keyword then adds a fixed delta once, whatever the scale or count.
3. **Physical T0** (`gumas_physical_t0/constructor.py` with the v1.0 calibration):
   - Firepower and shield are each `1000 + 19000 × capability/1000`.
   - Armor uses a 70/30 blend of defense and endurance, and hull, acceleration and ranges follow the same pattern.
   - Every ship starts with identical resources and readiness at 1000.
4. **Direct fields.** Carrier projection, support, boarding, command, EW, stealth and endurance are copied as q1000 values. Phase 6 reads boarding, and EW and stealth feed sensing. Phase 8 reads command role. **Carrier projection feeds carrier-operations policy scoring, endurance feeds starting armor and hull, and support drives no executable process.**
5. **Phases 4 to 9** see only the T0 vessel record. They have no mounts, no embarked craft, no personnel and no size.

## Fidelity-gap matrix: Judicator Prime

Three of the twelve rows are partly represented, and nine are missing. Paths are CanonRec-relative. In the Level column, C is class and V is vessel (`vessel_gu_001`).

| Source field | Certainty | Level | Runtime field and consumer | Represented now | Missing distinction | Severity | Smallest experiment |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `class_hull_type: supercarrier` | CANON | C+V | none; profile comes from `division: flagship_command` | flagship profile, carrier projection 420 | supercarrier size and carrier role | high | read hull type into the profile choice and size tier |
| `crew_approx: 12000` (RULING-JUDICATOR-CREW-COUNT) | CANON, APPROX | V | none | nothing | size, damage-control depth and redundancy | high | size tier from complement; compare TTK |
| Six plasma lances (two axial, four arc) | CANON count; performance STAGING | V | `firepower_milliunits` 14,680 | one blended salvo per step | several mounts, arcs, and split or massed fire | high | N mounts with independent targets |
| AI-coordinated point defence | CANON | V | none; Phase 6 hit chance has no interception term | nothing | PD against small craft, suits and missiles | high | interception term in hit chance |
| Multi-layered shields | CANON; 3 layers and 12 sectors STAGING | V | `shield_capacity` 16,580, one pool; regen since #1752 | single pool | layers, sectors and facing | medium | none yet; layers are STAGING |
| Ablative armor, "heavily armored" | CANON | C+V | armor 16,780 (+60 defense keyword) | single pool at 85% | scale and ablative behaviour | medium | follows from the size tier |
| Dual FTL cores with emergency jump | CANON | C+V | none | nothing | emergency extraction as a commander option | medium | Phase 8 withdrawal option, later |
| Tactical interceptors; staged 96 fighters and 48 strike craft | CANON presence; counts STAGING | V | `carrier_projection` 420, used only in carrier-operations policy scoring | nothing | embarked strike and screen | high | an abstract air-group effect on screen and PD |
| Full Sentinel deployment wing | CANON presence; strength UNKNOWN | V | `boarding_q1000` 440, below the 800 launch threshold | Judicator never boards | finite reserve, mission commitment | high | see the Sentinel and boarding sections |
| Twelve hardened rapid-deployment cells | CANON | V | none | nothing | launch throughput, not one team per ship | medium | cells cap simultaneous launches |
| Short-range recovery lattice | CANON | V | none | nothing | recovery of suits and teams, and of disabled suits | medium | recovery step in the boarding lifecycle |
| Command systems, CIC, Flag Ops, Sentinel Mission Control | CANON anchors; layout STAGING | V | `command_q1000` 1000; Phase 8 command node | command-node loss shock | hosted-asset authority boundaries | low | commander model #1750 |

The STAGING performance numbers (shield sectors, armor districts, weapon yields) stay out of the canon-labelled resolver. Where an experiment needs one, it enters as an explicit scenario assumption with its own provenance tag.

## Comparison across classes

The same gaps hold for every class. A Peregrine interceptor (45 crew) carries 56% of Judicator Prime's hull and 75% of its firepower.

The doc version has a chart of T0 hull, firepower and shield against crew complement for the representative classes (CloudBank cc65c91, CanonRec dc629a5). Judicator Prime class values: hull 17,075, firepower 14,680, shield 16,580; Peregrine: hull 9,560, firepower 11,070. Crew complement uses the class typical complement (APPROX); Judicator Prime uses its vessel figure, 12,000 (the class baseline 2,500 is SUPERSEDED for that vessel).

The handoff's representative ships, apart from Judicator Prime:

| Class | Canon kit that matters | Runtime gets | Missing distinction |
| --- | --- | --- | --- |
| Vanguard (frigate, escort) | "Reinforced hull for boarding", high-speed sublight, hybrid weapons | boarding 430, +85 mobility | boarding-capable hull and escort or screen role; the Marshal CSV conflict (Vanguard battleship) stays open |
| Reliant (logistics) | Fleet resupply, mobile command, battlefield medical, resource extraction | support 1000 (no executable consumer); endurance 1000 (feeds starting armor and hull only) | resupply, repair and casualty recovery; ammunition and energy never refill |
| Sentinel (special operations) | Covert ops, rapid Sentinel deployment; recovered profile lists 40 operatives, 2 micro-infiltration pods and 1 extraction drone | boarding 990, stealth 1000; one team per battle | finite teams, pods as launch capacity, extraction; that profile may belong to Umbra Stalker (open question) |
| Palisade (heavy carrier) | "Enormous hangar capacity", repair drones, defensive turrets | carrier projection 1000, policy scoring only | embarked strike and screen; repair |

Vanguard's boarding hull and Reliant's support role are the two cheapest gains after the Judicator. Both already resolve to capability values that no executable process uses.

## Survivability diagnosis

Capital fragility is mostly missing mechanisms, not coefficients. Each mechanism below carries one label:

- **Represented:** in code today.
- **Missing:** canon or physics calls for it, and the runtime has none.
- **Unverified:** in code, but not checked against a source.
- **Proposed:** a mechanism suggested in this audit.

The measurements come from the 2026-11-29 tempo probe on the control seed.

| Mechanism | Status | Evidence |
| --- | --- | --- |
| Fire cadence: one salvo per ship per 10 s step | Represented, now heat-limited (#1751) | MAX\_EFFECT fires about 62% of steps |
| Focus fire | Represented, measured light | at most 3 shooters on one target in any step; usually 1 or 2 |
| Effect units against capacity | Unverified | about 7.4k per hit against 16.6k shield, 16.8k armor and 17.1k hull on a supercarrier; one 1k–20k scale for every class |
| Shield, then armor at 85%, then hull | Represented | Phase 7 `_apply_target_damage` |
| Shield recovery | Represented since #1752 | 15/1000 per step when not hit |
| Readiness loss from hull damage | Represented, unverified weights | propulsion and weapons ×0.9; disabled at about 55% hull loss |
| Damage-control mitigation | Represented, partly | cuts readiness shock by up to 25%; never repairs |
| Size and displacement | Missing | no axis; see the chart above |
| Point defence and interception | Missing | CANON on Judicator Prime; the hit chance has only evasion |
| Target size in hit chance | Missing | a 2 km hull and an interceptor are equally hard to hit, apart from the mobility term |
| Redundancy and compartments | Missing | one readiness pool; dual FTL cores and four plants are STAGING |
| Multiple mounts | Missing | six lances act as one salvo |
| Embarked screen | Missing | carrier projection reaches policy scoring only; no craft launch |
| Mid-battle resupply and repair | Missing | Reliant support 1000 drives no executable process; resources only drain |

**Diagnosis.** A capital ship falls to roughly five hits because its protection sits on the same scale as an interceptor's firepower, and nothing intercepts or spreads incoming fire.

**Proposed fix order:**

1. A size tier from canon hull type and complement, multiplying durability, mount count and carrier capacity, not damage per hit.
2. Point defence, as interception driven by point-defence capability and the embarked screen.
3. Multiple mounts.

Only then should a global coefficient be revisited. My held lethality scale (150) is a fallback if these leave tempo short, not a fix.

## Sentinel establishment

No source gives a Sentinel headcount for any ship, so establishment stays UNKNOWN. What canon does fix is the unit of commitment (a 12-person detachment), the launch means, and recovery.

| Quantity | Value | Certainty | Source |
| --- | --- | --- | --- |
| Judicator Prime Sentinel wing exists | yes, "full Sentinel deployment wing / strike unit" | CANON | `vessel_gu_001` specifications; Functional Architecture v1.1 §8.2 |
| Wing strength, squads, variant mix | UNKNOWN; "must not be inferred from facility capacity" | explicit gap | Functional Architecture v1.1 §8.2 |
| Detachment size | 12 | CANON | Dark Star retcon §2 (Harrier, Anvil, Cinder, Talon) |
| Largest recorded commitment | 48 (4 × 12), the Union flagship against Crown Dark | CANON, mission commitment, not establishment | Dark Star retcon §2; owner note in the handoff |
| Losses at Dark Star | 0 killed, 6 major injuries; one point-defence hit disabled a suit, which was recovered | CANON | Dark Star retcon §2 and §3.2 |
| Launch means (Judicator) | 12 hardened rapid-deployment cells; cells are not available for every role at once | CANON count; throughput STAGING | Carrier spec §7.3 |
| Boarding and rescue cutters (Judicator) | 12 | STAGING | Functional Architecture §7 |
| Recovery | short-range recovery lattice (tractor, tether, drones, suit-beacon lock); suit stabilization cocoon and beacon | CANON | `vessel_gu_001`; Dark Star retcon §3.2 |
| Sentinels per boarded ship | 5–20, under 100 per battle | archive source, not promoted | SRC-0004 (raw archive 9c9ce296) |
| Sentinel-class ship operatives | "40 specialized operatives"; 2 micro-infiltration pods, 1 extraction drone | archive-reconciled class profile; attribution disputed | `cls_sentinel` recovered\_profile; may belong to Umbra Stalker |

**How to represent it (proposed):**

- Each ship gets an embarked-forces record whose fields stay distinct: personnel, ready detachments, launch means, and recovery means.
- Unknown counts carry an explicit scenario-assumption tag with its own provenance, never a CANON tag.
- Commitment happens in detachments of 12. A committed detachment ends recovered, injured, lost or still deployed, and is no longer simply spent.
- The 40 operatives stay unconverted until the attribution question is settled.

## Coordinated boarding mission design

This section is deliverable 4 and the design behind packet P5. Today a boarding is a single opportunistic shot at the enemy command ship. The design below makes it a mission that a commander decides to commit or hold, that the fleet fights for, and that can fail and come home. Every number below is a tunable runtime parameter, not a canon value, unless it is marked CANON.

### What the runtime does today

- Any ship with boarding capability of 800 or more launches its one team. The Judicator's 440 is below that, so it never launches today.
- The only possible target is the enemy ship whose role is `flagship_command`, and the only outcome is seizure.
- A team launches once the target's shields drop to half or below, closes at a fixed speed, and is repelled on arrival if the shields have come back up.
- There is no reserve, no detachment size, no abort, no recovery, and no fire restriction. Friendly ships keep firing on the ship being boarded.
- Shield regeneration (#1752) now restores 15/1000 of capacity per step, so a team that arrives late is repelled more often. That is the right pressure, but nothing reacts to it.

### Source basis

| Fact | Status | How the design uses it |
| --- | --- | --- |
| Judicator carries a full Sentinel wing | CANON; strength UNKNOWN | Wing size is a required scenario input with no default |
| 12 hardened rapid-deployment cells | CANON | Caps how many detachments can launch in one step, not how many exist |
| Recovery lattice | CANON | Enables the recover state; without it, recovery takes longer |
| Dark Star: 48 Sentinels in 4 × 12, all recovered, 6 major injuries | CANON operation record | Sets the 12-person detachment as the unit, and gives one calibration point for losses |
| 96 fighters, 48 strike craft, 12 cutters | STAGING | Usable only as a labelled scenario assumption, never by the resolver |
| Marshal boarding doctrine | Extrapolation | Lifecycle order and fire restriction follow it; labelled as extrapolation in the spec |

### Mission lifecycle

| State | Entered when | What happens | Leaves to |
| --- | --- | --- | --- |
| HELD | Scenario start | Detachments sit in reserve and count toward the reserve floor | PREPARE when the commit rule passes |
| PREPARE | Commit decision | Detachments are assigned and the objective is fixed; takes 1 step | SUPPRESS |
| SUPPRESS | Prepare done | Escorts concentrate fire on the objective's shields and point defence; the objective's hull is off limits | INSERT\_CRAFT once shields are at or below the launch threshold, or ABORT after a time limit |
| INSERT\_CRAFT | Shields down | Craft fly toward the objective; point defence attrits them each step (P3) | INSERT\_SUIT at suit range, or ABORT |
| INSERT\_SUIT | Craft at suit range | Suits cross the last gap; exposed to point defence, but much harder to hit | ASSAULT on contact, or ABORT if shields recover |
| ASSAULT | Contact | One deterministic draw per step: attackers' strength against the defenders' internal security, with damage and disruption adding to the attackers' side | SECURE, or ABORT when the attackers fall below a strength floor |
| SECURE | Assault won | The objective's outcome applies (seized, disabled, or a system destroyed) | RECOVER |
| ABORT | Any abort trigger | Detachments disengage; fire restrictions lift | RECOVER |
| RECOVER | Secure or abort | Craft return; the lattice shortens this state; losses are booked | HELD (survivors rejoin the reserve) |

### Commit or hold

The owner's direction is that Sentinels are capable assets to keep in the back pocket. The rule follows from that: a side commits only when the mission is worth more than keeping the reserve.

- **Objective value.** Seizing a command ship is the strategic objective. Disabling a drive, weapons or a shield generator are tactical objectives. A scenario can also add objectives such as capture for intelligence or recovering a crew.
- **Feasibility.** Expected craft losses on the way in, from transit time and the defender's point defence; and the survival window, meaning the steps until the objective's shields regenerate above the launch threshold. A mission whose insertion takes longer than its survival window is not feasible.
- **Reserve floor.** A commit is refused if it would leave fewer detachments in reserve than the doctrine floor. The floor is a per-side doctrine value, so Union and Velar can differ.
- **Who decides.** Until the commander model (#1750) lands, a fixed rule decides. After that, the commander model calls the same feasibility function and owns the decision. This packet supplies the mechanics, not the judgement.

### Fire orders

- From SUPPRESS until SECURE or ABORT, the boarding side does not fire on the objective's hull. Fire on the objective's shields and point defence is allowed in SUPPRESS and stops at INSERT\_CRAFT.
- Self-defence exception: a friendly ship that the objective fires on may return fire at the objective's weapons only, not its hull. Each use is logged.
- Restrictions apply to the objective only. Every other target is unaffected.
- The restriction binds only the boarding side. It never makes the objective immune to the enemy, and a commander can always abandon the mission, which lifts the restriction at once.
- If friendly fire destroys the objective while a mission is in flight, the mission aborts and the event is recorded as a violation. In a clean run, the count should be zero.

### Abort triggers

- The objective's shields regenerate above the launch threshold before the suits make contact.
- Craft losses pass the doctrine limit.
- The objective is destroyed, disabled by other means, or withdraws.
- The attackers' strength falls below the floor during the assault.
- The commander recalls the mission, for example because the reserve is needed elsewhere.

### What a run must record

- Detachments committed and held per side, over time.
- Each mission's state history, objective, and outcome (seized, disabled, aborted, or repelled).
- Detachments recovered, injured and lost, per mission.
- Craft lost per leg (craft or suit).
- Self-defence uses and fire-restriction violations.
- The feasibility estimate at commit time beside the actual outcome, so the estimate can be calibrated.

### Counterplay the defender gets

- Point defence attrits the craft leg (P3). This is why P5 benefits from P3.
- Shield regeneration closes the survival window.
- Internal security is the defender's boarding value (already used in the assault draw), which P1 makes vessel-specific.
- The defender can manoeuvre to open the range, which lengthens the insertion.
- A defender holding its own reserve could counter-board or reinforce. This is out of scope for P5 and noted as a follow-up.

### Tests for P5

1. A side with no stated Sentinel strength cannot commit a mission. The run records why.
2. A commit that would breach the reserve floor is refused.
3. A mission whose insertion time exceeds the survival window is not committed.
4. Missions move through the states in order. Every exit is to an allowed state.
5. No friendly hull fire lands on an objective during a mission, except logged self-defence fire at weapons.
6. Shields that regenerate above the threshold before contact cause an abort, not a repel.
7. The recovery lattice shortens RECOVER, compared with a run without it.
8. Survivors return to HELD and can be committed again.
9. The same seed and inputs produce the same mission records, byte for byte.
10. With boarding turned off, Run 0 and every control match the existing evidence.

## Proposed implementation packets

Six packets, each one CloudBank PR. Claude implements, and Codex measures before and after on its pinned corpus and reviews under the peer-review protocol. Each packet claims only the packages it names, so the two platforms never edit the same package at once.

| # | Packet | Packages claimed | Identities that change | Before/after case for Codex |
| --- | --- | --- | --- | --- |
| P1 | Vessel-aware resolver: carry `vessel_id` in the roster, read the vessel record over its class, add `class_hull_type` and complement | `canonrec_tactical`, calibration identity mapping | resolver v1.2 → 1.3, derivation v1.3, calibration v1.1, T0, Run 0 evidence | control seed with Judicator Prime as a generic class, then as itself |
| P2 | Size tier from hull type and complement, multiplying durability, mount count and carrier capacity, not damage per hit | `gumas_physical_t0`, calibration | calibration v1.2, T0, evidence | time to kill and survival by class, before and after |
| P3 | Point defence and target size in hit chance | `gumas_sensing_weapons` | Phase 6 v1.5, evidence | hits on capital ships and on small craft, before and after |
| P4 | Multiple mounts: N independent fire records per ship from mount count | `gumas_sensing_weapons` | Phase 6 v1.6, evidence | split against massed fire; flagship duels |
| P5 | Embarked forces and boarding missions: reserve-aware commitment; prepare → suppress → insert (craft leg, then suit leg) → assault → secure or abort → recover; fire restrictions on the objective with a self-defence exception | `gumas_sensing_weapons/boarding.py`, Phase 7, T0 | Phase 6/7 minor versions, evidence | launch, abort and seizure counts; recovered against lost detachments |
| P6 | Support and screen: Reliant resupply and repair, and the carrier screen feeding P3 | Phases 6 and 7 | minor versions, evidence | ammunition-exhaustion timing; screened against unscreened capital ships |

**Order and dependencies.**

- P1 comes first, because every later packet needs vessel-level kit.
- P2 and P3 together answer the fragility question.
- P5 needs P1 for embarked forces and benefits from P3, since point defence decides the craft leg.
- The commander model (#1750) then adds the commit-or-hold decision for the Sentinel reserve.

**Held until P3 lands:** the global lethality scale, plus any change to per-hit damage.

**Open questions, to settle from sources rather than ask the owner:**

1. Does the `cls_sentinel` recovered profile belong to Umbra Stalker (`vessel_gu_002`)?
2. The Marshal CSV calls Vanguard a battleship, while canon `cls_vanguard` is a frigate.
3. Can STAGING Judicator capacities (144 craft, 12 cutters) enter as explicit scenario assumptions for P5?
