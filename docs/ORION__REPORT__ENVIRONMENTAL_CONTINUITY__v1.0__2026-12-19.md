# Orion 9P | Thirty days with a facility offline

[9O baseline #312](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/312) at 2ce0831a06e49fb4e3c7b778086c8de21a1b8d0f · [Interactive trial](ORION__MODEL__ENVIRONMENTAL_CONTINUITY__v1.0__2026-12-19.html) · [Analysis](../tools/ORION__ANALYSIS__ENVIRONMENTAL_CONTINUITY__v1.0__2026-12-19.py) · [Data](../catalog/ORION__RESULTS__ENVIRONMENTAL_CONTINUITY__v1.0__2026-12-19.json) · [Tests](../tests/ORION__TEST__ENVIRONMENTAL_CONTINUITY__v1.0__2026-12-19.py)

**Reserve two independently maintainable environmental rooms on each side of the bearing.** Design around peak local occupancy. A 102-person station with 60 on the wheel and 42 fixed meets the limited processing and water checks through any one room loss at a net rating of 60 per room. Moving twelve people onto the wheel breaks that result. No installed room, automatic relocation or qualified endurance is inferred.

## Section drawing instructions

| Proposed location | Service territory and maintenance access | Fault boundary |
|---|---|---|
| W0 and W4 | Opposite wheel sectors beside transfer areas. Reserve a service recess off each circumferential passage. Withdraw cartridges into the recess without blocking the spoke or taking refuge space. | Feed each sector from either direction with sectional valves. Isolate the damaged branch on both sides. Keep fan and cleanup equipment on the rotor. |
| Aft | Adjacent to Engineering, with a separate service entrance and local product buffer facing the Medical side. | Keep contaminated withdrawal out of clean Medical circulation. Preserve the independent escape path sought in 9L. |
| Forward | Beside forward services, clear of the Core threshold, Observatory collar and refuge. Provide a second service approach. | Give the Observatory dedicated local fans and isolatable water and processing branches. No air return through the refuge. |

In each room reserve dirty intake, isolated treatment and quarantine, clean product storage and separate gas equipment. Give oxygen generation an isolated hydrogen outlet. Keep spent scrubber and wastewater maintenance apart from clean access. Provide local power disconnects, bypass valves, leak collection, sample points and space to lift the largest replaceable unit. Room envelopes, removal paths, wheel balance and pressure penetrations require drawing checks. These are adjacency requests only.

Retain the [9M pressure boundaries](ORION__REPORT__PRESSURE_ARCHITECTURE__v1.0__2026-12-18.md). Use local air recirculation within each pressure sector. A second processing room needs isolated service paths to reach the same endpoints. The trial assumes those paths work within each side. It does not credit a shared air plenum, continuous water swivel or passenger transfer across the bearing. Reserve separately routed power and heat transfer interfaces at the hub. A common rotor utility loss is explicitly tested. Independent evacuation, electrical transfer and heat rejection across the moving joint remain open.

## Model and decision rule

Reuse [9O](ORION__REPORT__WATER_AND_FOOD__v1.0__2026-12-19.md) drinking, hygiene, recovery, stock and dry food terms, [9N](ORION__REPORT__ATMOSPHERE_BUDGET__v1.0__2026-12-18.md) daily gas demand and gross electrolysis feed, and the [7Z](ORION__REPORT__STATION_SYNTHESIS__v1.0__2026-12-15.md) reference watch with its 7Q thermal envelope.

A facility rated for 60 represents simultaneous daily throughput of 1,440 L wastewater, 49.2 kg oxygen production and 62.4 kg CO₂ removal. At 98% recovery this returns 1,411.2 L. The 48 rating tests 20% derating. The 72 rating tests enlargement. These are proposed **net available** outputs after regeneration. They are not measurements. Each side has two identical rooms. Demand is fixed for 30 days beginning with full working stores. There are no arrivals, repairs or cross-bearing deliveries.

For each side take the lesser of local population and available output expressed in people. Credit recovery and gas processing only for that amount. The remainder adds untreated volume and gas deficits each day. All occupants draw water and food. The optional full-feed debit is applied only to oxygen actually produced. The default leaves feed outside working water and requires a separately demonstrated source or return. Unprocessed quantities are unmet service requirements, never estimates of how long people could continue.

A combined pass requires no processing deficit, clean draw within each 1,000 L local working allocation and a passing watch power and cooling case. Both working stores must remain reachable independently of any failed room. No emergency water is drawn. Food is a required quantity without a verified local inventory. Heat, air and electrical distribution inside each area, hardware startup, fire, isolation delays, peak exercise, contamination, consumables and repair staffing are outside this result.

## Where the design breaks

| Thirty-day trial | Result |
|---|---|
| 60 wheel / 42 fixed, any single room out, rating 60 | 864 L wheel and 604.8 L fixed makeup. 1,897.2 kg dry food needed. The wheel has zero processing margin after a wheel loss. |
| Same with gross electrolysis feed charged | 4,291.65 L total working draw. Short 2,291.65 L even with ideal distribution. |
| 72 wheel / 30 fixed, W4 out, rating 60 | Wheel lacks 295.2 kg oxygen production and 374.4 kg CO₂ removal. Untreated backlog reaches 8,640 L on paper. |
| Same, rating 72 | Processing fits. Wheel needs 1,036.8 L, leaving a 36.8 L local gap despite 531.2 L aggregate surplus. |
| 60 wheel / 42 fixed, power A or cooling B lost | A single loss leaves one room on each side. Losing both disables all four under the trial dependencies. |
| Common wheel utility trunk lost with 60 on wheel | Both wheel rooms unavailable. 43,200 L untreated demand over the interval. Fixed equipment cannot substitute. |

The power A fault disables W0 and Aft. Cooling B disables W4 and Forward. They are illustrative dependencies, not a recovered wiring schedule. Rerouting either utility requires proving transfer capacity and isolation. A 30-day successful run starting with full stores does not override 9O's 180-day shortfall.

## Observatory decision

The 6,000-view, 15 W/m² comparison uses 17.9356 MW including 3.2 MW for life support. Only net additional bus load is swept. At two radiator pairs the budget has 64.4 kW allocation margin, 284.9 kW cold margin and 7.78 MW hot margin. At +50 kW it passes with 14.4 kW allocation remaining. At +100 kW the allocation fails even with a third pair. One pair cannot carry the baseline watch. Facility loss gives no automatic power savings. Actual auxiliary draw is unknown. Keep full research operation conditional on both local services and station utilities.

## Next verification

Section the two hub utility paths against the rotating lock. Trace the power source and heat sink for every pump and fan. Test transfer under load with a room physically isolated and maintenance access occupied. For a 72-person local peak with 20% derating, evaluate 90 nominal person-equivalents per surviving room. This is a sizing target without physical or electrical credit. Check food, process water and consumables by side before claiming thirty days.

Run `python tools/ORION__ANALYSIS__ENVIRONMENTAL_CONTINUITY__v1.0__2026-12-19.py` and `python tests/ORION__TEST__ENVIRONMENTAL_CONTINUITY__v1.0__2026-12-19.py`. The 324 service cases combine with 12 independent watch cases. No live station changes, actor decisions or canon promotion.
