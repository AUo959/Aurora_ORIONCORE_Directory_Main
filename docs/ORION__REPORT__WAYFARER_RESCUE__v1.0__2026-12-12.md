# Wayfarer 6D-3 • Rescue coverage and passenger fleet

**Review decision — hold dispatch.** Study a paired crossing with a rescue escort, independent arrival braking aboard each ship and protected refuges. The numerical cruise test supports further engineering. There is no demonstrated recovery for every phase of a crossing. In particular, an escort cannot substitute for the last braking maneuver.

[Passenger service and leave model](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/221) supplies a 24-passenger, six-crew ship, three refuges and a 42-day follow-up visit. [Phase 6D](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/220) supplies the 93.93-hour arc. These are proposals around a candidate Earth–Moon L1 site. No installation, roster, fleet number or supplier is established here.

## Vessel pair

Wayfarer carries the passengers. A second, normally empty rescue cabin travels alongside on a separately powered hull. The escort proposal has six operators and **30 survivor places** including restraint positions for assisted transfer. Put two independent rescue access routes on opposite sides, keep a clear litter path and allow direct capture of an intact refuge. The run assumes one coherent disabled ship with an accessible interface. Recovering scattered modules requires new trajectories.

The escort must house 36 after pickup. Copying three 15-place modules would leave six people without places after another module loss. Require three 18-place refuges on the escort or an equivalent independent solution. Two functioning modules must accommodate everyone. During rescue, a subsequent escort failure cannot be covered by assuming Wayfarer remains usable. No third rescue response is credited.

Propose pressure isolation between normally occupied volumes, protected forward and aft paths and separate power, heat rejection, pressure control, navigation and communications for each refuge. Keep modules attached if possible. A continuing fire or structural hazard may require separation, with clearance and control yet to be demonstrated. Loss of a cabin can kill occupants before seats elsewhere are usable. No survival claim follows from place counts.

## Propulsion, energy and heat

[Pioneer's design](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/fleet/ORS-04_PIONEER.json#L58-L72) gives 420 kN, 9,200 s specific impulse and an 18 MW reactor. Simultaneous thrust and exhaust speed would imply about 18.95 GW of directed kinetic power at half thrust times exhaust speed. An independently powered fusion exhaust or different ratings could explain this. The reactor figure alone cannot supply that jet. Ask fleet engineering for duty cycles, energy paths and rejected heat before assigning those numbers to a passenger hull.

Retain the prior 450 s reference for a propulsion system whose exhaust carries away most reaction energy. Separate the propulsion energy source from the solar and battery service bus. At 4.3 km/s per leg with endpoint replenishment, 150 t retained passenger mass and 165 t retained escort mass give 397.4 and 437.2 t departure masses. The latter must include allowance for rescued people, supplies and the larger shelters. No detailed mass closure exists. Four paired circuits per 360 days require about 4,157 t of transfer propellant across both ends, roughly 2,078 t at each. This competes with industrial demand. Phase 6B lunar production cannot be counted again without delivery, chemistry, storage and allocation checks.

Propose independent main propulsion sections and an independently controlled braking capability on each ship. Test loss of a section through full finite-duration burns with actual thrust, pointing, ullage and mass distribution. This study treats endpoint impulses as instantaneous. The peak continuous correction in the sampled cruise cases is about 0.0241 m/s², or 10.6 kN at 437.2 t. That is separate from the much larger endpoint requirement.

### Refuge endurance

Retain seven days isolated. The original 840 usable kWh lasts 168 hours at 5 kW or 120 hours at 7 kW. At 80% usable capacity a 7 kW design requires 1.47 MWh installed per module, 4.41 MWh per three-module ship. Cells, packaging, aging, fire containment and conversion losses need an explicit allocation. At a hypothetical installed 200 Wh/kg that is 22.05 t per hull before any separate service batteries. Do not assume that the larger escort refuge can operate at 7 kW without testing.

Using the prior per-person planning rates, one 18-person module needs 78.12 kg food solids, 105.84 kg oxygen throughput, 126 kg carbon dioxide removal and 504 kg drinking water for seven days. Add independent sanitation, medical stores and leakage margin. Provide a shielded central retreat with water and stores surrounding occupied positions. Actual radiation protection remains unverified, especially after separation.

Use a steady radiating surface at 300 K, emissivity 0.9 and absorbed environmental flux 80 W/m². Net radiation is about 333 W/m². A 15-person module at 7 kW electric dissipation plus 100 W per occupant needs 25.5 m² emitting area. An 18-person refuge needs 26.4 m². A 100 kW service heat load alone needs about 300 m². These separate cases exclude engine losses. Give each module its own loop and exposed panels. Require heat rejection after any single panel train loss, including when docked or shadowed. No deployment geometry is verified. [NASA thermal systems background](https://www.nasa.gov/wp-content/uploads/2025/02/7-soa-thermal-2024.pdf) and [crewed deep-space requirements](https://ntrs.nasa.gov/citations/20250003143) provide engineering context only.

## Cruise experiment

At elapsed hours 0, 6, 24, 48, 72, 82, 86 and 92 after injection in each direction, disable all translation on Wayfarer. Sweep twelve solar orientations. The escort starts 10 km normal to the reference plane with matched velocity. It maintains the offset until the failure. Integrate the casualty under Earth gravity and differential lunar and solar gravity. Close in one hour, coast together for six hours of transfer, then return the escort to the scheduled reference path over four hours. Cubic offsets match both position and velocity at joins. Integrate required thrust acceleration and include both endpoint impulses.

| Elapsed hours | Worst outbound km/s | Worst homebound km/s |
|---:|---:|---:|
| 0 | 3.883 | 3.980 |
| 6 | 3.895 | 3.966 |
| 24 | 3.899 | 3.916 |
| 48 | 3.908 | 3.893 |
| 72 | 3.939 | 3.885 |
| 82 | 3.970 | 3.883 |
| 86 or 92 | Insufficient time | Insufficient time |

Of 192 sampled combinations, 144 fit the 4.3 km/s screen. The other 48 lack time to execute the prescribed sequence. These are evenly chosen cases, not odds. Drift at the end of transfer reaches about 451 km in one case. The run assumes immediate detection, no debris, negligible docking separation, attitude compatibility, no communication delays, no rescue crew injury and successful transfer. There is no continuous close-approach clearance test, separation after transfer simulation or casualty disposal trajectory. The escort takes survivors to the scheduled orbital endpoint. A receiving berth and eventual Earth recovery remain separate requirements.

### Terminal gap

The default sequence needs 11 hours. Reducing transfer to two hours brings hour 86 inside the time and velocity envelope in both directions but still misses hour 92. Moving 30 people in two hours implies four minutes per person through one passage with no setup overhead. A preconnected passage removes the closing step. Six hours of transfer alone still exceeds the final 1.93 hours. The attached time check assumes a functioning lock, emergency separation and braking. A failed approach burn is a different accident.

**Both ships attached, Wayfarer engines disabled.** Assume both followed the same worst Phase 6D nominal cost in that direction, fuel aboard the disabled ship remains mass, and their tanks started at the same mass ratio. Immediately before the final burn the following ideal velocity changes are available.

| Destination | Required km/s | Escort tanks only | Both tanks accessible |
|---|---:|---:|---:|
| Orion vicinity | 0.649 | 0.531 | 1.077 |
| Earth parking orbit | 3.090 | 1.498 | 3.518 |

Crossfeed passes this arithmetic only. It requires compatible propellants, working transfer hardware, sound structure and sufficient thrust through the combined center of mass. Leaks, contamination and common damage can defeat it. Do not make crossfeed the sole fallback. No simulated Earth entry, missed-braking recovery or guaranteed free return is claimed.

## Fleet and institution

Propose a civilian operator contracted by the participating institutions. Flight operations reserves an independently crewed escort on every passenger leg. Engineering signs off vehicle configuration and resource budgets. The receiving port confirms space for both ships, emergency unloading and propellant. The sponsor guarantees substitute staffing and onward recovery. A designated safety authority can hold either departure. No operator or authority is appointed here.

The calendar uses starts on days 0, 42, 180 and 222 plus the next year's first two to check rollover. Each pair occupies 12 days in service plus 14 days of servicing. Assume every hull can be configured for either duty before dispatch, with distinct crews and no double booking.

| Simultaneous requirement | Minimum modeled hulls |
|---|---:|
| One scheduled pair | 2 |
| One pair with one hull out of service | 3 |
| 20 extra days of servicing, overlapping pairs | 4 |
| Overlap and one hull unavailable | 5 |

A universal hull would need the larger rescue configuration and a revised mass ledger. For dedicated hulls, one passenger ship, one escort and one dual-qualified spare cover a single outage on the nominal calendar. Sustained overlap requires two of each active role. The spare is a schedule reserve, not a third in-flight rescuer. Independent crews, docking and fuel availability are assumed. After a real emergency, stop subsequent bookings until the pair and alternate coverage are restored.

Tobias Qin's day-42 return remains possible on the nominal calendar. With 20 extra days of service a single pair becomes available on day 46. Preserve the return obligation and arrange alternative relief. No action is taken on a personnel record.

## Replay

From ORIONCORE with CANONREC at 8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36 and CLOUDBANK at 2b0a7a2dfac44d4bcb33328d814efdaea6488e08, NumPy and SciPy installed, run

    python tools/ORION__ANALYSIS__WAYFARER_RESCUE__v1.0__2026-12-12.py
    python tests/ORION__TEST__WAYFARER_RESCUE__v1.0__2026-12-12.py

Output uses false for outbound, true for homebound, elapsed hours, count within budget, maximum velocity cost, peak continuous acceleration and maximum drift. NaN means the prescribed maneuver cannot finish. Tests include endpoint geometry, integration refinement at selected faults, adverse margins and calendar outages. All experiments are offline numerical fixtures. The Pilot retains operator, vessel and installation decisions.
