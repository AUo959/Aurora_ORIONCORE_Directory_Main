# Orion 7E supplement | Shuttle complex

Review study • 13 December 2026 • ORIONCORE 58bfb7cb2eae5b08892ad0fd75322235737d8202

[Drawing](ORION__DIAGRAM__SHUTTLE_COMPLEX__v1.0__2026-12-13.svg) · [Numbers](../catalog/ORION__RESULTS__SHUTTLE_COMPLEX__v1.0__2026-12-13.json) · [Physical register](ORION__REGISTER__PHYSICAL_DESIGN__v1.8__2026-12-13.md) · [Operating register](ORION__REGISTER__WHAT_MUST_BE_TRUE__v1.8__2026-12-13.md)

**Carry a shared maintenance hangar into the next layout.** Let the crew reach a sheltered shop, bring components inside through a lock and work on large hulls in a normally evacuated enclosure. Reserve the option of enclosing a complete shuttle. The records justify protecting space for a hangar. They leave its doors, atmosphere and size open.

## What the records change

The [Archimedes archive](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/docs/archive/fleet/ORS-03_ARCHIMEDES_TECHNICAL.md#L627) places a full-crew dedication in the station hangar on 22 October 2024. That makes a human gathering an important design test. The text does not specify whose full crew attended, the atmosphere, or whether the entire ship was inside. [Delta Scout](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/fleet/ORD_SERIES.json#L692-L696) has a separate hangar standby record. Preserve both uses. [Constancy's own dorsal hangar](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/docs/archive/fleet/ORF-01_CONSTANCY_TECHNICAL.md#L33) is shipboard.

[Station references](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/physical_space/DATA__OrionStationPhysicalSpace__v1.0__2026-02-15.md#L14-L16) describe four primary and eight auxiliary interfaces with examples of Logistics Alpha at Bay 2 and Helios at Bay 4. The following are design records and historical examples. They do not establish current occupancy.

| Shuttle | Hull L × B × H in metres | Record and proposed handling |
|---|---|---|
| [Helios](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/fleet/ORS-01_HELIOS.json) | 18.4 × 12.6 × 5.8 | Keep a standard collar available for crew transfer. Bay 4 usage could alternate with Pioneer. |
| [Liora](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/fleet/ORS-02_LIORA.json) | 41.7 × 14.3 × 8.2 | Standard collar for attended access. Reserve protected instrument handling before transfer to research. |
| [Archimedes](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/fleet/ORS-03_ARCHIMEDES.json) | 44.2 × 16.5 × 9.8 | Heavy cargo at [Bay 3, Engineering Ring](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/docs/archive/fleet/ORS-03_ARCHIMEDES_TECHNICAL.md#L56). Candidate shared work face. |
| [Pioneer](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/fleet/ORS-04_PIONEER.json) | 48.9 × 18.4 × 11.2 | Bay 4 heavy cargo. Keep pressure cargo and vacuum loads separate. Sets the common work envelope. |
| [Lacewing](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/fleet/ORS-05_LACEWING.json) | 39.6 × 13.8 × 9.4 | [Bay 7 is called its home berth](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/docs/archive/fleet/ORS-05_LACEWING_TECHNICAL.md#L394). Preserve that association pending a numbering crosswalk. |

All five list a standard Orion 1.2 m collar. The 7E link bore of 2.6 m cannot establish the size of a transfer opening. Check the limiting hatch and heavy interface separately. Study Engineering Ring as a stationary service structure at x = −40 m. The name alone cannot establish rotation, diameter or assignment to the residential wheel. Bay 7 gives no basis to count seven primary bays.

![Aft sector screen and shuttle rectangles](ORION__DIAGRAM__SHUTTLE_COMPLEX__v1.0__2026-12-13.svg)

## Exterior and enclosed space

Keep 7E's four primary faces at 90° intervals. Test uncrewed parking cradles midway between two opposite pairs. These require new structures, power isolation, restraints, inspection access and a proven means of moving an empty hull. No pressure link or crew occupancy is credited at a cradle. The sketch leaves eight auxiliary positions unresolved. It illustrates the largest envelope at all six positions for comparison.

Orient the length radially from radius 22 m, beam along the station axis and height tangentially. Add 2 m on each face. The largest box leaves 24.8 m to the wheel plane and 43.8 m to the thermal bank edge. At the inner corner, the 45° sector test leaves only 0.684 m of tangential room to its boundary. Increasing clearance to 3 m crosses that boundary by 0.730 m. This fails the conservative sector test. A different orientation or larger stand-off could change the result. The test excludes structure, trajectories, visitors, plumes, extended equipment and door motion.

| Option | Clear envelope at 2 m allowance | Decision |
|---|---:|---|
| Open collars and parking only | No whole-hull enclosure | Lowest added enclosure burden. Leaves the historical hangar unexplained unless a separate smaller hangar exists. |
| Shared whole-shuttle work cell | 52.9 × 22.4 × 15.2 m, or 18,011 m³ | Preferred reservation. Use one primary face. Hull work there competes with docking. |
| Five individual enclosed cells | 55,894 m³ aggregate | Defer. Even at 1 m working space the sum is 40,874 m³. At 3 m it reaches 73,896 m³. |

These are clear rectangular volumes before equipment and walls. A pressure-rated common cell would enclose almost as much geometric volume as the 18,500 m³ station habitation figure. A void in vacuum is accounted separately. Full pressurization would require pressure shell and door loads, gas storage and recovery, cycling time, heat, fire isolation and crew exits to be budgeted. No pressure cycle is credited. For a ceremony, test a clean, isolated gathering area beside the cell with a view into it. Keep normal dock access and egress clear. Assembly capacity remains unresolved.

**Five home craft and one visitor** require every candidate position if all five return together. Three shuttles can use primary faces and two can park empty. One primary outage leaves one craft without a place. A ship waiting for the work cell, a visiting passenger carrier or Constancy requires explicit scheduling. The arithmetic assumes interchangeability and cannot establish that an arriving craft can unload before parking. Retain the [7E fleet checks](ORION__REPORT__PHYSICAL_STATION__v1.0__2026-12-13.md) for probes and support craft. Do not count them as available overflow capacity.

## Work, quarantine and circulation

| Arrival | Proposed first destination | Boundary |
|---|---|---|
| People | Reception, then medical or crew transfer | Independent of work cell and freight. Keep emergency egress clear. |
| Freight and removable equipment | Vacuum staging or cargo lock, then workshop | Inspect and secure the item before onward movement. |
| Research data | Designated research intake | Distinguish measurements from executable packages. Keep personal material outside general intake records. |
| External software or tools | MCP admission facility | Manifest, isolate and inspect. Hold for authorized review before any execution. No automatic release from a dock event. |

The [MCP recovery](ORION__RECOVERY__MCP_SHUTTLE_BAY__v1.0__2026-12-13.md) supports an adjacency near primary shuttle access. An integrated intake room saves connector length but could depend on the cargo closure. Prefer an isolated annex with its own vestibule off a crew-side branch. Keep the refuge crossover independent. No room coordinates, approval power, Liora duties or shuttle dispatch follow from this recommendation.

Place a removable tool store and bench in the shop with an external service platform beside the work cell. Reserve a separate 6 × 5 × 3 m unpressurized drone cell as a Delta Scout test envelope. Its [2.4 × 1.8 × 0.7 m body](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/fleet/ORD_SERIES.json#L209-L214) fits stowed. Check deployed boom clearance separately. Wisp requires its own communications access. Preserve Shadowfax's existing remit. [Gamma charging](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/fleet/ORD_SERIES.json#L160) lists six pads on each of Archimedes and Pioneer. With both away, those twelve pads are unavailable locally. No station pad count is assumed.

Under the [parallel tug proposal](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/blob/bad6377e0b740b21eb80f8b263ec4d3b437c609e/docs/ORION__DESIGN__TUGBOAT_BERTHING_AND_SERVICE__v0.1__2026-12-13.md), sharing the cargo handler at A risks blocking the heavy face. Keep B at −62.5 m as the alternate rack study with a separate external rail. Neither gets a shuttle cradle by default. Require a disabled-berth return path and a survey of the rail against parked ships.

## Budget and limits

Try 5 × 5 × 3 m for admission, 6 × 5 × 3 m for the shop and two 3 × 2 × 3 m vestibules. Together these consume 201 m³ of 284.47 m³ unassigned, leaving **83.47 m³** before extra corridors or assembly space. Moving the 90 m³ drone cell inside that budget would exceed it by 6.53 m³. No spare volume is claimed for a full crew gathering. Structural mass, utility plant and thermal routing are unpriced.

For sensitivity only, one staffed intake position at 5 kW for 24 h, three shop workers at 30 kW total for four hours and four handling workers at 100 kW total for two hours give 44 person-hours and 440 kWh on that example day. If simultaneous they require eight staffed positions and 135 kW. These are assumed loads, not engineering estimates or hires. Check overlap with the Observatory watch, existing operations budget and cooling before increasing headcount or counting power twice. Ship shore power, charging, pressure plant and staffing relief remain additional unknowns.

## Reproduction

Run python tools/ORION__ANALYSIS__SHUTTLE_COMPLEX__v1.0__2026-12-13.py and python tests/ORION__TEST__SHUTTLE_COMPLEX__v1.0__2026-12-13.py from ORIONCORE with CLOUDBANK pointing at 2b0a7a2dfac44d4bcb33328d814efdaea6488e08. Reuses 7E plan and fleet inputs. Static comparisons only. No independent actors, flight clearance, canonical facility binding, runtime change or deployment. Next resolve the bay numbering and loaded docking transforms with fleet maintainers, then test the work cell door, cradles and auxiliary positions together in three dimensions.
