# Wayfarer 6D-4 • Capture margin, refuge mass and the cost of an escort

**Maintain the dispatch hold.** Carry a higher initial Earth capture orbit into the next design iteration. Four independent braking banks and a full-time escort make the four-circuit service exceed the illustrated lunar propellant plant even before delivery. No existing hull, installation, power system or return commitment has changed.

## Earth arrival

Phase 6D-3 found a transfer gap near arrival. A separate rescue vehicle cannot reliably take over the last burn. Test whether the arriving ship can complete it independently. All distances here are radii from Earth's center. The Phase 6D parking radius is 6,678 km.

| Constant deceleration | Final radius using the old approach | Revised incoming periapsis for 6,678 km capture | Revised burn km/s |
|---:|---:|---:|---:|
| 2 m/s² | 5,812 km, intersects Earth | 7,251 km | 3.282 |
| 4 m/s² | 6,521 km | 6,824 km | 3.143 |
| 8 m/s² | 6,641 km | 6,715 km | 3.104 |

Integrate backward on an incoming Earth two-body ellipse with the prior L1 radius as apogee. Fit ignition time and integrated retrograde thrust for circular arrival. Then free the incoming periapsis and require the target radius too. A numerical solution below the surface is a rejection. Retargeting changes the preceding transfer. No launch window or flight guidance has been solved.

At 4 m/s² compare the lower target with a 7,400 km capture from a 7,507 km incoming periapsis. Interrupt thrust, coast, then resume for the remaining commanded duration without guidance updates. Sample at ignition, halfway and 90% through. Table shows the **lowest resulting osculating periapsis** across those three trials, km.

| Interruption | Lower target | Higher target |
|---|---:|---:|
| None | 6,678 | 7,400 |
| 5 seconds | 6,653 | 7,376 |
| 30 seconds | 6,528 | 7,255 |
| 120 seconds | 6,100 | 6,840 |

The higher nominal insertion costs 2.958 km/s. Two ideal impulses to the original parking radius add 0.386 km/s and about 49 minutes of transfer coast. Carry 3.4 km/s for this combined arrival and 1 km/s for upstream maneuvers. The 0.056 km/s difference is thin. These trim numbers apply only to nominal circular capture. An interrupted burn requires replanning. No atmosphere, oblateness, collision assessment, thrust slew, actual mass flow limits or Earth descent is modeled. The extra transfer and rendezvous wait must be priced into Tobias Qin's itinerary before confirming day 42. Do not shorten leave by assumption.

## Fleet power audit

[CloudBank fleet designs](https://github.com/AUo959/aurora-cloudbank-symbolic/tree/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/fleet) checked through Phase 4B's receipt. Calculate ideal directed jet power as half thrust times effective exhaust velocity, assuming simultaneous ratings. Compare only with the stated primary source.

| Record | Ideal jet MW | Primary MW |
|---|---:|---:|
| Helios | 20,908 | 8.5 |
| Liora | 17,515 | 12.5 |
| Archimedes | 12,082 | 15 |
| Pioneer | 18,946 | 18 |
| Lacewing | 13,808 | 14 |
| Alpha Surveyor | 13.984 | 0.0042 |
| Beta Array | 7.532 | 0.0068 |
| Delta Scout | 1.417 | 0.0018 |

For Beta use the listed thrust once, without multiplying by the engine count. For Alpha use initial generation. Confirm units, cluster aggregation, peak duration, direct exhaust power and energy storage with fleet engineering. Especially check newtons versus millinewtons on the probes. No automatic unit correction. Constancy, Gamma Swarm, Shadowfax, Wisp and the three support assignments lack a comparable pair in this audit. This is a shortfall for a continuous primary-electric interpretation. A separately energized jet could draw on another source.

For Wayfarer, screen chemical propulsion at 450 s effective specific impulse. Keep engine energy separate from the battery bus. For the larger escort the higher-orbit case requires about 963 kN per surviving bank at arrival ignition, or roughly 2.13 GW of ideal jet power per bank. The model prescribes constant acceleration and therefore throttling. It assumes four independently isolated chambers, tank groups, feeds and control paths. After one fails the other three must still provide the requested acceleration. No fleet reactor or propulsion hardware receives this rating.

## Mass that has to travel

The pressure hull, people, cabin stores other than drinking water, propulsion equipment, service power and ordinary hardware receive a provisional combined allowance of 100 t for the passenger ship and 110 t for the escort. This is an unresolved engineering budget. Add the following before sizing tanks.

- Three independent refuge zones per ship. Place segmented sealed water cells around the occupied retreat, with the electrical packs separately isolated and coolant panels on independent loops. Assign 40 m² per passenger refuge or 48 m² per escort refuge at 100 kg/m² fixed inventory. The resulting 12 or 14.4 t stays in place after emergency drinking stocks are exhausted. These are partial retreat areas. Seams, openings and penetrations require ray tracing.
- Add 1.26 or 1.512 t of drinking water as a removable outer layer. The integrated case counts that water once. The comparison adds an equal amount of permanent material to preserve the initial column after drinking. It buys more end-of-mission shielding. No dose equivalence is asserted. [NASA's Artemis II guide](https://www.nasa.gov/wp-content/uploads/2026/01/a2-reference-guide-012825.pdf) provides a precedent for positioning onboard stores during solar events. Particle transport, secondary radiation, galactic cosmic rays, directional coverage and combined damage remain unverified.
- Three 7 kW refuge systems for 168 hours at 80% usable storage and an illustrative 200 Wh/kg installed yield 22.05 t per ship. Heat load includes 100 W per person. Each refuge carries two full panel trains using Phase 6D-3's 300 K surface and 80 W/m² absorbed flux. At 6 kg/m² the passenger hull carries 0.918 t of emergency panels. Pumps, supports, deployment and normal propulsion heat rejection remain unverified.

Let the available fraction after losing one of four equally filled banks be 0.75. The required fuel fraction at ignition is (1 − exp(−arrival Δv / exhaust velocity)) divided by 0.75. Retain the failed bank's fuel as dead mass. Apply the upstream burn before this reserve. Size tanks at 8% of maximum loaded propellant, solving the dry mass feedback algebraically. Reject inaccessible fuel fractions of one or more or divergent tank mass. Reserve applies at arrival only. A failure before departure or during upstream transit requires a separate abort model.

| Higher orbit, tonnes | Passenger ship | Escort |
|---|---:|---:|
| Retained mass including tanks | 187.6 | 205.0 |
| Tankage included above | 51.3 | 56.1 |
| Earth departure | 532.2 | 581.7 |
| Orion departure | 829.1 | 906.3 |
| Normal Earth refill | 226.3 | 247.3 |
| Normal Orion refill | 628.3 | 686.8 |

Nominal trips burn only the scheduled velocity change. Leftover reserve returns to the next leg. This explains the asymmetric refills. The prior 36 m envelope has no verified volume for these tanks. Reopen hull and propellant packaging before approving it.

## Compare four annual circuits

| Configuration | Earth refill t/year | Orion refill t/year |
|---|---:|---:|
| Paired, lower orbit, no bank-loss reserve | 2,167 | 2,167 |
| Paired, lower orbit, four banks | 1,916 | 4,819 |
| Paired, lower orbit, three banks | 1,304 | 9,200 |
| Paired, higher orbit, four banks | 1,894 | 5,260 |
| Higher orbit, four banks, 12% tank factor | 2,334 | 6,481 |
| Passenger only, higher orbit, four banks | 905 | 2,513 |

Passenger-only operation leaves the cruise rescue gap open. Endpoint standby avoids escort transit fuel in uneventful years but lacks a demonstrated intercept. Attached rescue retains the common-damage and crossfeed issues from [6D-3](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/222). Keep a paired architecture for development without treating the 144 prior numerical passes as validation of these heavier ships.

At the lower target doubling the fixed column raises paired annual refill from 6,735 to 7,359 t. Decreasing battery density to 150 Wh/kg raises it to 7,082 t. Keeping a separate permanent replacement for the drinking layer raises it to 6,800 t. These are material costs. An annual propellant bill for the higher paired case is 1,894 times the delivered Earth-orbit price per tonne plus 5,260 times the Orion price. Include crew, maintenance, capital, reserve dispatch and boil-off separately. No price series supports a currency estimate.

[Phase 6B](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/218) assumed 5,000 t/year of lunar production capacity. Even perfect delivery and complete diversion would leave about 260 t/year missing at Orion. Three paired circuits would draw about 3,945 t there, before delivery costs. Removing a visit can break leave service and is not an approved remedy.

## Review and replay

Prioritize an independent arrival system test with realistic tank volume, interrupted-burn guidance, two-body results checked against the full transfer, and a funded propellant allocation. Require shield and thermal coverage after separation, vehicle loss and interrupted recovery. Engineering owns validation, flight operations owns alternate return and rescue, logistics owns supply, and the Pilot retains canon decisions.

Use CANONREC at 8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36 and CLOUDBANK at 2b0a7a2dfac44d4bcb33328d814efdaea6488e08. Run from ORIONCORE with NumPy and SciPy. The raw audit prints kW. The interruption arrays follow the three fault positions in order. All results are numerical fixtures.

    python tools/ORION__ANALYSIS__WAYFARER_ENERGY__v1.0__2026-12-12.py
    python tests/ORION__TEST__WAYFARER_ENERGY__v1.0__2026-12-12.py
