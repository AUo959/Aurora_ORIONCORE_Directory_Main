# Orion 7G | Structural development

[Offline model v1.1](ORION__MODEL__STATION_3D__v1.1__2026-12-13.html) · [Mass ledger](../catalog/ORION__RESULTS__STRUCTURAL_BUDGET__v1.0__2026-12-13.json) · [Physical register](ORION__REGISTER__PHYSICAL_DESIGN__v2.1__2026-12-13.md) · [Operating conditions](ORION__REGISTER__WHAT_MUST_BE_TRUE__v2.1__2026-12-13.md)

13 December 2026 · Base b5b69562bd78e4e3794269cb474fdc4e66a1e820

**Keep the Observatory on the fixed backbone. Widen the bearing bore and reserve a longer vacuum work cell. Retain the 16 m shield as a failing reference case.** The geometry provides testable interfaces. Loads below are engineering screens, with no strength, fatigue, thermal or radiation qualification.

Download the HTML and open locally. The [7F controls](ORION__REPORT__STATION_3D__v1.0__2026-12-13.md) still work. Choose Bearing and set the rotor bore to 7 m, then 8.5 m. Try Spine and move the shield from 16 to 17 m. In Docks, orbit away from the axial view and toggle the doors. Frame and Utilities are independent layers. Line thickness is illustrative. Select components through Inspect. Reset restores the reference including its failed shield check.

## Load paths and pressure

1. **Aft spine.** From x = −244 to −45, four chords at y,z = ±4 m form an 8 m square. Twenty 9.95 m bays use four diagonals per bay and 21 perimeter frames. Their combined ideal member length is 2,489.38 m. Use replaceable joints at plant and bank stations. Opposing docking and plant loads pass into the fixed trunk. Local frame bending, torsion, joint stiffness, bank-root loads, maneuver acceleration and impact transients remain to be solved. The square frames require moment resistance or additional triangulation. Model lines do not establish a stable pin-jointed assembly.
2. **Observatory.** Four flared stays connect the trunk at x = +24 to the rear 45° latitude ring. Twelve half-meridians form six hoops. These keep the proposed shell load off the crew tubes. Trial the gallery as an independently pressurized 16 m diameter cylinder with its own support cradle and two sealed collars. The internal gallery mount, collar loads and floor mechanism remain unmodeled. At the [early 101.3 kPa pressure](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/reference_sources/orion_station_full_technical_readout.md#L29-L44), separating force across a 120 m sphere's great circle would be pπr² = 1,146 MN. The arena shell receives no pressure credit. Growing the sphere can invalidate stay clearance.
3. **Wheel.** The outer wheel skin and paired axial faces carry pressure to the sector frames. Use the 7E sector boundaries as locations to study isolation bulkheads. The displayed room blocks and transparent trunk mark planning envelopes. Flat walls need independent stiffening. With 1,912 t of proxy wheel packages uniformly distributed at mean radius 65.57 m and 2 rpm, the thin free-ring estimate Mω²R/(2π) is 0.875 MN of circumferential tension. This excludes pressure, asymmetric loading and spokes. A balanced wheel does not apply its entire distributed centripetal demand to the bearing as one net force.
4. **Bearing and transfer.** The proposed refuge bypass reaches radius √(7² + 3²) = 7.616 m where it crosses the forward bearing face. It intersects the old 7 m rotor bore even before adding a sleeve. With 0.50 m radial allocation for sleeve and gap, the old margin is −1.116 m. At 8.5 m it becomes +0.384 m. The outer radius remains 10 m, leaving 1.5 m for the rotating assembly. The graphic shows two fixed annuli and 80 mm illustrative radial gap. No evidence establishes that gap, radial capacity or seal fit. Study independently sealed transfer cabins that match the rotating side before handoff and return to stationary alignment before opening. No permanent open walkway across moving surfaces is assumed. A common bearing loss still interrupts relief.

## Engineering Ring and utilities

The [early fleet readout](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/reference_sources/orion_station_full_technical_readout.md#L121-L125) gives Archimedes 52.6 m. The [structured fleet record](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/fleet/ORS-03_ARCHIMEDES.json) gives 44.2 m. Preserve the shorter recorded hull box and size the work allocation against the longer case. This supersedes 7F's 52.9 m cell length for comparison. At 2 m margin the new box is 56.6 × 22.4 × 15.2 m, or 19,271 m³. Two panels retract sideways along the station axis at the outer radial end. At full pressure differential their shared aperture carries 34.49 MN. Keep hull work in vacuum and isolate staffed spaces with smaller locks. Open panels double the axial span across the door plane. The 15-pair test covers the work allocation and five hulls, excluding door travel and cradle supports. Confirm the actual rail sweep, actuator spaces and closing loads separately.

Three bank roots transfer load to the spine. The model traces paired coolant trunks and three branches. Stationary joints must allow thermal movement. The lines illustrate routing only. A shared pump or a severed shared header could defeat 7D redundancy. Require separate feeds, isolatable branches, validated bypasses and an independent essential heat path before taking one-bank-loss credit.

The plant occupies the aft 30 m. For an assumed 10 m source radius at the aft face, project the outermost straight line to the nearest wheel edge onto the forward plane 31 m away. The required radius is 10 + (67.069 − 10) × 31 / (275 − 4) = 16.528 m. The 16 m disk misses by 0.528 m. A 17 m trial clears by 0.472 m and adds 51.84 t at the middle mass assumption. The modeled reactor envelope is a conservative geometric source trial. Radiation type, angular distribution, transport, penetrations, scattering and actual occupied positions are unresolved. No inference about crew exposure follows.

A 4.2 MW solar reference at an assumed delivered 300 W/m² gives 14,000 m². Two 100 × 70 m wing envelopes sit at x = −82. Their aft axial gap to the bank ends is 12.75 m and forward gap to the expanded shuttle boxes is 30.55 m. Moving the plant to 260 m aft makes the first gap negative. A negative axial margin calls for a three-dimensional review. The web antenna is at x = −63. Review the proposed tug rack at −62.5 m with it. Sun angle, array tracking, cable runs, deployed Halo geometry and communications sightlines remain open.

## Preliminary material ledger

Treat the [titanium-aluminum hull and Whipple description](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/reference_sources/orion_station_full_technical_readout.md#L29-L46) as a candidate material family. The following are deliberately adjustable sensitivity assumptions in the source calculation, not supplier data or derived structural gauges. They include material plus the stated package. Values are kg/m² except the lattice in kg/m.

| Package | Basis | Low / middle / high | Middle t |
|---|---:|---:|---:|
| Pressure boundaries and local protection | 14,760 m² | 70 / 120 / 220 | 1,771 |
| Arena skin and ribs | 45,239 m² | 20 / 65 / 160 | 2,941 |
| Lattice members | 2,489 m | 25 / 55 / 125 | 137 |
| Heat panels | 47,250 m² planform | 8 / 22 / 50 | 1,040 |
| Solar panels | 14,000 m² | 3 / 8 / 18 | 112 |
| Shield disk | 804 m² | 100 / 500 / 1,500 | 402 |
| Hangar enclosure including door area | 4,937 m² | 15 / 45 / 100 | 222 |
| Wheel services and fit-out | 3,296 m² | 100 / 250 / 500 | 824 |

Pressure area combines the annular band, two radial passages, two gallery tubes, four port links, capped gallery and 75 × 10 × 6 m equivalent trunk. The ledger omits opening deductions, the bypass protrusion, bulkheads and lock details. Panels use physical planform once even though both thermal faces emit. The low, middle and high simultaneous cases give **2,904 / 7,448 / 16,759 t**. They are partial subtotals, without probability weights. Even the high case cannot establish an upper bound for the station.

Keep 84,000 t as an early comparator. The roughly 76,552 t difference at the middle case is unaccounted, not spare payload. Major omissions include fusion machinery, Orion Core, arena instrument and field hardware, primary bearings, support joints, shielding beyond these proxies, distribution, coolant inventory, laboratory plant, stores, air and water, service-ring equipment and growth provisions. Visiting ships require a separate docked mass and inertia ledger.

## Assembly and review

Start with a surveyed backbone and utility connections. Add independently supported thermal banks, solar wings and a tested power source. Attach and pressure-test the fixed trunk and gallery with the arena open. Assemble hoop segments symmetrically around the gallery. Commission the bearing and balance opposite habitat sectors in pairs before spin-up. Install service modules with the door travel volume clear. This sequence is a design hypothesis. Temporary assembly support, delivery manifests and commissioning power remain unverified.

Run python tests/ORION__TEST__STATION_3D__v1.1__2026-12-13.py with Node on PATH. Set ORION_7G_BROWSER to a Chromium executable with Python Playwright installed for the browser test. The tests compare the model's structure function with the saved ledger, check the reference 7F docking cases and exercise controls. Static geometry and load estimates only. No crew sessions, formal canon change or deployment.
