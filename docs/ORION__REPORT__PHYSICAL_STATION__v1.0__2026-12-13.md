# Orion 7E | The physical station

Design review • 13 December 2026 • base c6484f8055b65fad37b478bb037c3a0b4a022afb

[Full drawing](ORION__DIAGRAM__PHYSICAL_STATION__v1.0__2026-12-13.svg) · [Physical register](ORION__REGISTER__PHYSICAL_DESIGN__v1.6__2026-12-13.md) · [Operating register](ORION__REGISTER__WHAT_MUST_BE_TRUE__v1.6__2026-12-13.md) · [Results](../catalog/ORION__RESULTS__PHYSICAL_STATION__v1.0__2026-12-13.json)

![Axial and aft projections with stationary decks and developed ring](ORION__DIAGRAM__PHYSICAL_STATION__v1.0__2026-12-13.svg)

**Carry forward a 425 m section for review.** Keep the 120 m arena, central dais and wheel in their [7C positions](ORION__REPORT__STATION_ARCHITECTURE__v1.0__2026-12-13.md). Move the radiator roots 70 m aft to open a working port district. Reserve another 30 m for the plant. The 100 m extension buys axial separation while leaving an ordinary watch change exactly where it was.

## From quarters to the dais

Imagine leaving cabin 1–07. The first number identifies the sector and the second the bay. The door opens onto the aft bypass. Turn toward sector 0, pass the hygiene and storage area and take the spoke. Local down is outward. Approaching the bearing, foot restraints and handholds take over. At the stationary transfer the watch team enters the crew lane, passes the bridge and reaches the lobby. A 55 m tube leads to the staffed gallery. The final five metres to the dais are inside the gallery. This is a route description, with no crew action recorded.

The wheel floor remains at radius 67.07 m and 2 rpm. Divide it into eight 45° pressure sectors numbered clockwise in the drawing, with zero centered on the first spoke. Each gets 52.68 m of floor arc, a 2 m aft bypass and 6 m room depth along the axis. Use a 3 m clear radial height. The ceiling is shorter than the floor. Dimensions are planning pitches before partitions.

| Sector | Program beyond the bypass |
|---|---|
| 0 and 4 | Each gets 12 m of arc for transfer, 12 m for a shelter bay, 12 m for hygiene and 16.68 m for life support access and stores. |
| 2 | Give 18 m to the Deck 4 lounge, 12 m to galley and coffee, 12 m to shelter and 10.68 m to games and storage. |
| 6 | Use 16 m for cultivation, 14 m for exercise, 12 m for shelter and 10.68 m for laundry and stores. |
| 1, 3, 5, 7 | Each gets fourteen 3 × 6 m single cabin bays and a 10.68 × 6 m end reserve. Keep shutters, personal storage and a planting ledge. Study a locally protected common room in that reserve. |

This trades the continuous 7C sleeping arc for shorter access to distributed services. Keep noisy equipment away from cabin partitions. The lounge has a recessed guitar rack, game table, ceiling movie surface and seats apart from the group. Passing it never requires joining. Keep the lounge window geometry and Deck A Dome identity open under PD-016–018. No assumed display grant. The 56 cabins accommodate the 7B overlap on paper. A 150-person residential complement would be short 94 dedicated cabins.

## Pressure cuts

Place isolation doors at each sector boundary, at both ends of each spoke and tube, and at reception and cargo interfaces. Give each service shelter a provisional 19 places. Removing each sector in turn leaves one connected arc and at least 57 places for 56 people, conditional on everyone having escaped the lost sector. This tests reachability and seat arithmetic only. Close 0 and 2 together and sector 1 has no reachable shelter. Give its end reserve priority over extra cabins. It offers about 64 m² before fit-out. No independent air, water, heat rejection or shielding is credited there.

## Fixed decks and the Observatory

Two 75 × 10 × 3 m clear strips run from x = −45 to +30. Each has a 2 m longitudinal lane beside 8 m deep rooms. Upper and lower are drawing conventions in the fixed frame. Lettered decks remain functional addresses per PD-015.

| Strip | Room intervals along x in metres |
|---|---|
| Crew | −45 to −30 reception, −30 to −20 medical, −20 to −10 C research, −10 to +5 transfer, +5 to +15 A bridge, +15 to +30 watch lobby |
| Service | −45 to −30 cargo, −30 to −15 H engineering, −15 to −5 G operations, −5 to +5 isolated crossover, +5 to +20 B Core, +20 to +30 refuge |

Feed the second tube from the refuge. Route people through a protected crossing at the transfer and past the Core behind a sealed partition. Use a separate interlocked cargo movement window on the lower lane if its clear width cannot accommodate both. Keep the crew lane free. The [7D graph](ORION__REPORT__STATION_SURVIVABILITY__v1.0__2026-12-13.md) assumes the refuge remains accessible. The combined closure test leaves four spoke-to-gallery paths normally, two after either entrance closes and zero when both close. Those paths share the bearing. Resolve the crossing before crediting independence. Closing the common bearing already blocks relief in the model.

Place the arena center at +90. Support the 16 m diameter, 10 m long occupied gallery from a stationary structural cradle outside the clear tubes. Carry data between Core and gallery through separate service penetrations. Keep GUMAS computation inside the Core. Reserve two 3 m bore passages at opposite sides of the trunk centerline with independent shell collars. At 3 m offset the spherical surface starts about 75 mm beyond the rear pole along each centerline. The nominal 55 m passages need shaped collars. The working model excludes most of the arena from habitation. Observatory engineering must show how the cradle and pressure boundaries coexist with immersion.

| Habitable account | m³ |
|---|---:|
| Ring and spokes | 10,227.37 |
| Gallery and both tubes | 2,788.16 |
| Fixed strips | 4,500.00 |
| Four 17 m links of 2.6 m bore | 361.03 |
| Remaining allowance within axial allocation for locks and connections | 338.97 |
| Unassigned against 18,500 | 284.47 |

The links use a common equivalent length from radius 5 to 22. Actual offsets, lock volumes and eight auxiliary interfaces remain to be routed. Machinery, shielding, truss mass, voids, rotor balance and structural margins require separate budgets. The leftover allowance is bookkeeping headroom.

## Fleet and handling

At x = −40 reserve four primary radial interfaces in two opposing pairs and study two auxiliary positions per primary. Allocate separate passenger and cargo reception faces. The [fleet dimensions](https://github.com/AUo959/aurora-cloudbank-symbolic/tree/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/fleet) support seven rectangular projections. Subtract half the beam from 36 m to the wheel and 55 m to the banks, with the long axis radial. Constancy reaches radius 114.4 m and leaves the smallest axial gaps, 21.9 and 40.9 m. Helios, Liora, Archimedes, Pioneer, Lacewing and Beta Array also clear those two planes. Beta Array appendages remain unresolved.

Retain Alpha Surveyor pending deployed span. Gamma Swarm, Delta Scout, Shadowfax and Wisp need specialist handling checks. Guardian Sentinel, Logistics Alpha and Repair Tender Beta remain support records. The results list all 15 identities with clearance unverified. No automatic berth, availability or passenger assignment follows.

Compare the [tugboat options](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/blob/bad6377e0b740b21eb80f8b263ec4d3b437c609e/docs/ORION__DESIGN__TUGBOAT_BERTHING_AND_SERVICE__v0.1__2026-12-13.md) at A on the cargo face and B on an external rack at −62.5 m. A shares the handler. B needs a dedicated external rail to handling, independent services and an EVA maintenance path clear of passenger links. B is only 8.4 m aft of the largest projected visitor edge before allowing for the rack. Neither option has a verified disabled-berth return path. Keep both unassigned. Trace a cassette from cargo lock to recessed staging, inspection, service lane and Core exchange point, then reverse the route. Verify door apertures and turning space against actual hardware.

## Aft plant and construction sequence

Reserve −275 to −245 for the readout-based fusion plant study with a shielding plane toward the occupied trunk. Keep routine engineering control at H. Check line of sight to the wheel rim and docked ships, scattered radiation, maintenance access and penetrations before sizing shielding. No plant fit or radiation transport result is implied.

Three 150 × 105 m thermal banks span −245 to −95 and radii 20–125 m. The 250 m swept diameter is a bounding circle. Their 94,500 m² of two-sided area inherits 7D's conditional 18.9 MW after one loss. Verify mutual heating and loop separation. Study solar wings and the communications web on fixed mounts after checking approach volumes. The drawing omits them and unresolved Halo hardware. Overall deployed dimensions remain open.

One possible build sequence starts with the fixed trunk, power, cooling and service connections. Assemble and align the gallery and arena around the dais, commission the watch, then attach balanced wheel sectors before permanent residence. Leave removable flanges at the thermal roots, inspection access at the bearing and visible repair plates on the silver-gray skin. These are design cues for maintainability. No historical dates or expansion events are asserted.

## Review boundary

Run python tools/ORION__ANALYSIS__PHYSICAL_STATION__v1.0__2026-12-13.py with CLOUDBANK set to the pinned checkout above, then python tests/ORION__TEST__PHYSICAL_STATION__v1.0__2026-12-13.py. Uses the 7B fleet table, 7C section and 7D access function. Pressure cuts and berth projections are geometric fixtures. No independent crew sessions or deployment. Next, close the residential refuge and lower-lane conflicts with a compartment and utility model before approving any pressure boundary.
