# Wayfarer • Earth–Orion passenger service and a leave exchange

Phase 6D supplement for review. Wayfarer is a working name for an original passenger carrier. No registry number, operator, new installation, character history or travel authorization is created. Recommend direct docking as the first interface to investigate. The schedule works conditionally. Dispatch remains unproven.

## The vessel

Imagine three long rounded pressure cabins around a short central transfer hall, with a docking nose ahead and a service truss behind. Each cabin normally houses eight passengers and two operating crew. A passenger sees a window at the common end, a clear path along the aisle and a curtained sleeping berth with a reading light, stowage and a restraint for a tablet. The central hall provides shared meals and a place to talk. The three cabins remain useful if the hall closes.

Allow 11 m of clear cabin length at 3.6 m internal diameter per cabin, about 112 cubic metres gross each before fittings. A preliminary 36 m overall envelope and roughly 10 m body width exclude radiators and solar wings. No existing berth clearance is assumed. Each cabin has a forward and aft exit to physically separated cross-passages and its own external rescue interface. The cabins are also the life rafts.

| Fleet precedent | Proposed use |
|---|---|
| [Pioneer](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/fleet/ORS-04_PIONEER.json) | Candidate standard 1.2 m collar, replaceable cabin fittings, independently backed electrical sections |
| [Constancy](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/fleet/ORF-01_CONSTANCY.json) | Separate propulsion, living and power zones, independent thrust channels and a shielded retreat |
| [Lacewing](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/fleet/ORS-05_LACEWING.json) | A local connection option subject to availability. Earth's atmospheric leg stays with a separate recovery service |

No fleet design performance is copied. The proposed through vehicle stays in space. An external operator would own ascent and recovery agreements, dispatch, refueling and protection of the return booking. Crew proposals include two flight officers, two systems engineers, a medical officer and a cabin and transfer specialist. Duty limits, cross-qualification and incapacitation coverage need review.

### Service concept

Twenty-four passenger places plus six operating crew. In an ordinary rotation allocate eight pairs to Orion, six to partner traffic, two to leave, two protected and six uncommitted. Tobias uses one leave pair. His replacement travels out as he travels home and they swap on the next visit. The cover must be qualified and willing. No existing person is assigned. Protected seats do not establish medical evacuation capacity. Check litter clearance and reduce passenger count when treatment equipment displaces seats.

Use two scheduled rotation opportunities per 360-day year and test a follow-up visit 42 days after each. One service hull can fit the nominal 12-day circuit and 14 days for servicing on this calendar. A substitute hull, relief crews and a separately available rescue service are additional requirements. A rescue asset committed to a backup sailing cannot be counted twice. The 42-day visit is a special return slot, not an assumption of eight more rotations. The model uses Phase 6D timing templates, with no bookings made for the remaining places.

A leave return visit brings Tobias back. It does not necessarily coincide with the next visitor's leave. Four annual circuits would consume about 1,979 t of transfer propellant under the refueled screen below, excluding reserve missions and delivery of fuel. This is an additional industrial load outside Phase 6B's station upkeep. Recompute it before adopting this timetable.

### Propulsion and supporting infrastructure

Use the [Phase 6D](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/220) Earth–Moon L1 candidate and four-day cruise. Screen 4.3 km/s per leg against its approximately 3.87 km/s ideal path. For an assumed 150 t retained craft including passengers, refuges and hardware, at 450 s effective specific impulse the ideal one-leg departure is 397.4 t with 247.4 t of propellant. Carrying both legs' fuel from Earth raises departure to 1,053 t even before enlarging tanks. The first case requires roughly 247 t of replacement propellant at Orion every circuit. Neither supplier nor tankage is confirmed.

Propose two isolated propulsion sections, independent navigation and docking controls, segmented solar electricity with storage and isolated coolant loops. A surviving section needs enough control to reach a separately calculated contingency trajectory. No single-engine return credit. Peak thrust, tank volume, heat rejection and finite burns need a mass and trajectory design. The 150 t allowance is a test point, not an achieved dry mass. Keep fusion performance open until a coherent power, thrust and exhaust budget exists.

## The life raft

Use three normally attached, independently habitable sections rated for 15 each in emergency occupancy. Losing one leaves 30 places for 30 people **if everyone can reach them**. Five extra restraint positions in each surviving cabin are required. A sudden loss with people inside, blocked cross-passages, fire common to several sections or two lost cabins invalidates the full-capacity claim.

Default to remaining attached for power, shielding and a single rescue target when safe. Separation is a last option for a continuing host hazard. Each section needs independent pressure containment, oxygen, carbon dioxide removal, water, waste storage, communications, location beacon, attitude control, thermal rejection, docking and limited separation maneuvering. No independent Earth entry or cislunar return. A damaged host must not be the only source of power, cooling, navigation or commands. Prove independent release and clearance with damaged structure before taking credit for separation.

| Per module at 15 occupants for 168 hours | Planning quantity |
|---|---:|
| Dry food | 65.1 kg |
| Oxygen throughput | 88.2 kg |
| Carbon dioxide to remove | 105 kg |
| Drinking water at 4 L per person-day | 420 kg |
| Usable stored electricity at 5 kW average | 840 kWh |
| Heat rejection | Requires an independent thermal balance |

Each of three modules carries its own allocation. Food, drinking water and oxygen alone total about 1.72 t across the ship if oxygen is carried directly. The 2.52 MWh total electrical allowance excludes degradation and conversion losses. These are Phase 4 planning proxies and proposed energy limits. Leakage, medical loads, hygiene, thermal extremes, shielding and actual battery mass remain open. Emergency occupancy gives only about 7.5 cubic metres gross per person. Test access to an incapacitated traveler with all positions occupied. NASA's [deep-space human rating requirements](https://ntrs.nasa.gov/citations/20250003143) inform the survival and transfer questions. No certification is claimed.

### Contingency decisions

| Event | Proposed response and release condition |
|---|---|
| Missing relief, recovery contract, port, return slot or rescue coverage | Hold departure. Preserve the existing assignment and seek consent for a new plan. |
| Propulsion or steering degraded | Stop the planned approach. Flight operations selects a verified diversion or rescue intercept from the actual state vector. |
| Smoke, pressure loss or contamination | Account for occupants, isolate the affected section and verify reachable independent volume. Use a healthy attached refuge when possible. |
| Solar event | Prefer the best shielded attached volume. Stored water around berths may contribute. No protective dose or safe duration is assumed. |
| Medical incapacity | Require escort, restraints, access, accepting care and a compatible recovery vehicle. Do not count a free seat as medical capability. |
| Missed descent | Retain an orbital berth, power and supplies. Mark Earth arrival only on recovery. The two-day alternate is a fixture. |
| Leave return canceled | Keep duty coverage explicitly unresolved pending consent and rebooking. Do not infer either a resignation or an involuntary extension. |

A proposed acceptance test reserves 24 hours after dispatch, interception and transfer. At 12 hours dispatch and six hours transfer, the maximum intercept is **126 hours**. A hypothetical 96-hour intercept leaves 54 hours. At 7 kW the same battery lasts 120 hours and leaves six hours, failing the reserve. A 132-hour intercept also fails. An unknown intercept receives no credit. The modeled timing includes reaching every occupied module and completing transfer. A normal 24-passenger carrier lacks six rescue places for all 30 travelers even before accounting for its own operating crew. Require a 30-survivor capability or multiple validated pickups. No rescue orbit has been demonstrated.

## Tobias Qin • a voluntary shore-leave fixture

[CanonRec ORION.ENTITY.0039](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/characters/ORION.ENTITY.0039__tobias-qin.md) confirms the spelling, Code/Narrative Systems Engineer role and Simulation & Cognitive Systems division. Use only that identity. Treat a permanent posting, consent, fitness, cover and the leave dates as scenario inputs. No inference about family, motives, health or destination. No character reconciliation or shared station memory write.

**Before day zero.** Reserve both directions, the cover's return, credential scope and orbital hold capacity. Prepare a handover of active code changes, decision provenance, unreviewed narrative requirements and rollback ownership. Require the incoming engineer to demonstrate a reproducible build and identify unresolved approvals. Leave carries no expectation of remote duty.

| Day from relief launch | Direct-docking case |
|---:|---|
| 0–4.5 | Cover launches, transfers in Earth orbit and arrives aboard Orion. Tobias remains on duty. |
| 4.5–7.5 | Three-day handover. The cover accepts responsibility before Tobias leaves. |
| 7.5–12 | Tobias travels to Earth orbit, descends and receives a recovery receipt. |
| 12–42 | 30 days on Earth, including ground travel and launch preparation. No personal itinerary is modeled. |
| 42–46.5 | Tobias launches, reaches parking orbit and docks at Orion. |
| 46.5–49.5 | Review intervening changes, reconcile approvals and confirm readiness. Tobias resumes duty only after handback. |
| 49.5–54 | The temporary engineer leaves and reaches Earth recovery. |

Tobias spends 39 days physically away and 42 days relieved of duty. With the terminal and two local shuttles he reaches Earth on day 17, has 25 days there, resumes on day 52 and the cover returns on day 59. Pioneer alone cannot handle the eight routine exchanges plus Tobias within the assumed local window. A 180-day service interval gives 168 Earth days in the direct case. A missed descent with a two-day alternate leaves 28. A day-49 substitute launch moves resumption to day 56.5. Without a substitute booking he remains on Earth. Arrival without handback readiness leaves him aboard with the cover still responsible.

### Replay and decision

Run from ORIONCORE with CanonRec at 8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36 and CloudBank at 2b0a7a2dfac44d4bcb33328d814efdaea6488e08 via CANONREC and CLOUDBANK.

    python tools/ORION__ANALYSIS__PASSENGER_SERVICE__v1.0__2026-12-12.py
    python tests/ORION__TEST__PASSENGER_SERVICE__v1.0__2026-12-12.py

The operational sequence and contingency checks are deterministic fixtures. No independent crew session consent was obtained or represented as real. Positive readiness flags illustrate scheduling only. The separate refuge screen defaults to unverified interception. Engineering must close dry mass, thrust, radiation, power and evacuation paths. Flight operations must demonstrate rescue from every phase, including failed arrival braking. Personnel must verify qualified relief and alternate coverage. The Pilot owns names, operators, leave policy and installations. No live changes.
