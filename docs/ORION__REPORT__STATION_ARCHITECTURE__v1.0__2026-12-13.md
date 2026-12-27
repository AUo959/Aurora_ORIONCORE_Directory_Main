# Orion 7C | A station built around the watch

Working section for the Pilot • 13 December 2026 • base 89389eecdc829c0b84dd63362e16c94e827d3a71

[Physical register](ORION__REGISTER__PHYSICAL_DESIGN__v1.4__2026-12-13.md) · [Operating conditions](ORION__REGISTER__WHAT_MUST_BE_TRUE__v1.4__2026-12-13.md) · [Numbers](../catalog/ORION__RESULTS__STATION_ARCHITECTURE__v1.0__2026-12-13.json) · [Calculation](../tools/ORION__ANALYSIS__STATION_ARCHITECTURE__v1.0__2026-12-13.py)

![Orion proposed axial plan and ring face](ORION__DIAGRAM__STATION_ARCHITECTURE__v1.0__2026-12-13.svg)

## Decision for the layout

Carry forward a stationary spherical Observatory, a single rotating residential wheel immediately aft of it, and a long service truss with paired thermal wings. Keep the watch entrance beside the Core and give replacement equipment its own path. The mission sets the sequence. Crew can live on the wheel while the Observatory, its data connection and the freight path stay fixed relative to each other.

The [purpose record](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/STATION_PURPOSE_DEFINITION.md#L17-L40) and the Pilot set the priority. [7A](ORION__REPORT__INTEGRATED_STATION__v1.0__2026-12-13.md) supplies the physical reference case. Recounting [7B](ORION__REPORT__STATION_INTERVAL__v1.0__2026-12-13.md) gives 24 clear receipt starts out of 24 with split access, four with shared access. Across the 24 alternative shared starts the holds sum to 84 hours with a seven-hour maximum. These are mutually exclusive trials. A scheduled shared route remains possible. The separated route buys flexibility when arrivals slip.

## The chamber and its people

The [dossier](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/ORION_STATION_MASTER_DOSSIER_v2.6.md#L144-L156) describes an immersive arena, central dais and traversable experience. The [technical register](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/ORION_STATION_TECHNICAL_REGISTER_v2.6.json#L43-L79) gives a physical diameter. This drives a more specific choice than simply drawing a large telescope.

| Interpretation | Consequence |
|---|---|
| Entire sphere counts as habitable | 904,779 m³, 48.9 times the [readout](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/reference_sources/orion_station_full_technical_readout.md#L8-L28) allowance before any quarters. Requires revisiting that allowance. |
| Physical arena enclosing a staffed central gallery | Retains both dimensions if the remaining field volume is excluded from habitation. Preferred working interpretation. |
| Purely virtual diameter | Saves structure but requires reinterpreting the explicit physical register. Set aside. |

Place the origin at the wheel bearing. The chamber center is at x = +90 m, with poles at +30 and +150. The wheel occupies x = −4 to +4. Its forward edge clears the rear pole by 26 m. A fixed trunk connects them. The gallery extends from +85 to +95 with an 8 m radius. Put the dais at +90. The farthest gallery corner is 9.43 m from center. The remaining radial distance is available to the arena system, subject to supports and services.

The gallery is a hypothesis about the occupied boundary. The Pilot must decide whether operators physically traverse the full sphere. If so, reopen the volume definition. Observatory engineering must establish the medium, support loads, visibility through the gallery boundary and how the floor interacts with it. No vacuum, gravity mechanism or working display is assumed. The Deck A Observation Dome and Deck 4 lounge retain separate functions pending identification. No new Liora endpoint follows.

## Space account and the route home

| Candidate clear volume | m³ |
|---|---:|
| Wheel, 8 m axial width and 3 m inward from the floor | 9,888 |
| Two 2 m diameter passages from radius 10 m to ceiling | 340 |
| Central gallery | 2,011 |
| 55 m long, 3 m diameter approach | 389 |
| Provisional stationary allocation including hub, Core access, labs, docks and engineering | 5,200 |
| Unassigned using unrounded inputs | 673 |

The 5,200 m³ is a design allowance. A room schedule must earn it. These equivalent clear volumes exclude structure, machinery and shielding. No mass closure against 84,000 tonnes follows. A second parallel 55 m passage of the same bore costs another 389 m³, leaving about 284 m³ before locks and refuge. Reserve that space now. A centerline offset 5 m fits the gallery end (5 + 1.5 < 8 m), but requires a separate collar at the curved shell and a separate exit through the trunk. Two tubes sharing one lobby would still fail together. Only the first is drawn.

Keep 2 rpm and 0.3 g at the floor. At 0.9 g and the same speed the floor radius grows from 67.07 to 201.21 m. The same continuous band alone would consume 30,115 m³. Smaller discontinuous occupied arcs could change that result. At fixed radius 0.9 g requires 3.46 rpm. Neither alternative resolves the source conflict without revising an input.

Measure clockwise on the drawing in rotating coordinates. Down points outward. Put transfers at 0° and 180°. Reserve 45°–135° for the galley, commons and recreation, and 225°–315° for sleeping rooms. Use the intervening arcs for hygiene, stores and transitions. Run a continuous passage along the aft edge so a person going home need never cross a gathering. The longest shortest walk to a transfer is 105 m, rising to 211 m with one transfer closed. This excludes radial travel and waiting for the rotating interface.

At the hub, the watch enters the forward lobby and proceeds to the gallery. Freight waits aft of the hub in a recessed handling bay and enters the Core on the opposite side of the trunk. Returning passengers need a route from reception to the transfer that clears the bay. Map A to the watch, B to the Core, C to adjacent labs, D to quarters, E–F to life support and recreation, G–H to operations and engineering. These are functional addresses pending a deck survey. The sealed bearing, passenger crossover and cargo handling dimensions remain unresolved.

## The exterior an approaching crew would see

The proposed drawing spans 325 m axially and 220 m across the thermal banks before appendages. From forward, the wheel floor extends only 7 m beyond the sphere in projection. From the side the gap and trunk make them unmistakably separate. Preserve the [patched silver-gray surfaces, solar wings and communication web](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/reference_sources/orion_station_life_infrastructure.md#L8-L14). Study solar articulation out of the drawing plane and antenna sightlines on fixed mounts. Leave the six Halo structures and their clearances open under PD-006.

The banks occupy x = −175 to −25 and absolute y = 20 to 110 m. Keep visiting traffic outside their swept and thermal exclusion zones. The center strip contains the truss. Study approaches perpendicular to the drawing at the aft service node. Check the entire fleet, including Constancy, and departing traffic before assigning the four primary bays and eight auxiliary ports. Coordinate with the [parallel tugboat study](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/blob/bad6377e0b740b21eb80f8b263ec4d3b437c609e/docs/ORION__DESIGN__TUGBOAT_BERTHING_AND_SERVICE__v0.1__2026-12-13.md). No berth is awarded here.

Four ideal faces provide 54,000 m² against 53,994 m² required at 300 K under 7A assumptions. That leaves effectively zero margin. Losing one bank cuts rejection to about 9 MW. At 350 K one bank just clears the 26,246 m² estimate if the heat can reach that temperature. Establish coolant temperatures, pumping power, obstruction and survival loads before choosing the final wings. The 18 MW load proxy excludes any unmodeled conversion losses. The competing 1.2 GW description would require a new balance.

## Next test

Use the existing watch and route interfaces to close one spoke during overlapping relief and freight movement. Then close the common gallery approach. Give independent sessions control of relief, outgoing watch, handling and off-watch crew. Record outstanding duties, elapsed movement and blocked routes. Leave private choices out of shared records. A continued observation requires an occupied watch or an established alternative. The 7B policies, synthetic lounge and engine run supply no independent human decisions or physical certification. This phase performed geometry and schedule comparisons only. No live writes or canon changes.
