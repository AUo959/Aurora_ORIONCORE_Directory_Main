# Orion 7E | How much station is inside 18,500 m³?

13 December 2026 • Review on 7d3047f62a24e6863b83974e92235f2876121e6d

[Room ledger](../catalog/ORION__RESULTS__VOLUME_BUDGET__v1.0__2026-12-13.json) · [Physical decisions](ORION__REGISTER__PHYSICAL_DESIGN__v1.9__2026-12-13.md) · [Operating conditions](ORION__REGISTER__WHAT_MUST_BE_TRUE__v1.9__2026-12-13.md) · [Calculation](../tools/ORION__ANALYSIS__VOLUME_BUDGET__v1.0__2026-12-13.py)

**Carry 19,041 m³ of planned rooms and routes into the first 56-person layout.** For an initial packing trial, draw approximately 23,801 m³ of gross pressure-shell interior if 20% is reserved for fit-out and inaccessible services. Keep this fraction adjustable. Show the 120 m Observatory and the shared hangar as separate geometric objects. The pressure state of each drives a different life-support problem.

## What the early specification establishes

The [18 November 2025 technical readout](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/reference_sources/orion_station_full_technical_readout.md#L6-L18) gives 18,500 m³ as habitable volume alongside 84,000 tonnes and 150 capacity. It gives no compartment list or definition of usable space. The [February physical study](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/physical_space/DATA__OrionStationPhysicalSpace__v1.0__2026-02-15.md#L184-L190) carries it forward from the readout. Neither supports a specific original allocation to residences, labs, hangars or the Observatory.

The Pilot authorized treating the sizing figures as early specifications. Retain the old figures for comparison. This does not establish a construction date, a historic as-built configuration or a revised reactor rating. Preserve the fixed Observatory and crew access as the organizing requirements.

The [personnel table](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/reference_sources/orion_station_full_technical_readout.md#L205-L233) puts 48 aboard and lists 78 active. Its location rows sum to 118 if treated as disjoint. Keep the discrepancy open. Eight relief arrivals give 56 in the existing overlap exercise. No roster reconciliation or permanent duty assignment is implied.

## Reconstruct the allocation

| Geometric planning item | m³ |
|---|---:|
| Rotating ring including quarters, commons, circulation and local reserves | 9,887.64 |
| Two spokes | 339.73 |
| Central staffed gallery and both access passages | 2,788.16 |
| Two stationary strips including Core, bridge, research, reception and service lanes | 4,500.00 |
| Four primary links | 361.03 |
| Locks and connections, provisional | 338.97 |
| MCP intake, maintenance shop and two vestibules | 201.00 |
| **Prior 7E subtotal** | **18,416.53** |
| Independent passage from transfer at x = 0 to refuge at +20, 2 × 3 m section | 120.00 |
| Two 3 × 3 × 3 m isolation lobbies at its ends | 54.00 |
| Sheltered assembly room overlooking the work cell, 12 × 10 × 3 m | 360.00 |
| Indoor drone service cell, 6 × 5 × 3 m | 90.00 |
| **Revised working program** | **19,040.53** |

The [7E section](ORION__REPORT__PHYSICAL_STATION__v1.0__2026-12-13.md) allocated 5,200 m³ to axial functions. Subtracting 4,500 and 361.03 left 338.97. Replace this residual with measured locks first. The 83.47 m³ left after [shuttle work](ORION__REPORT__SHUTTLE_COMPLEX__v1.0__2026-12-13.md) was a difference against an early target. It was never a located, empty compartment.

The four additions are proposals. The route must bypass both the watch lobby and freight lane. It requires separate pressure boundaries and independent endpoints before any relief credit. The assembly space gives the crew a place to gather without cycling the whole hangar. Test sightlines, occupancy and egress later. Move the proposed drone cell indoors for routine work, replacing the external cell in this case. Keeping it outside drops the program to 18,950.53 m³. Even the passage and lobbies alone push the prior subtotal to 18,590.53 m³.

Auxiliary ports have no verified individual passage geometry. With shared access the ledger adds zero dedicated links. Four or eight dedicated 17 m links of 1.8 m clear diameter give 19,214 or 19,387 m³ respectively. These alternatives keep the 7E collar data separate from the passage bore.

## Translating the program into solids

The current dimensions mix clear space and planning pitches. The following estimates bracket a packing exercise. For an unavailable fraction f of gross interior, divide the program by (1 − f). Apply only to fit-out and services absent from the ledger. Replace each allowance when individual parts are drawn.

| Fraction unavailable | Gross pressure-shell trial |
|---|---:|
| 10% | 21,156 m³ |
| 20% | 23,801 m³ |
| 30% | 27,201 m³ |

These fractions are illustrative. Gas inventory requires actual free air volume by pressure zone, including air-filled service voids and excluding equipment displacement. A gas charge, shell mass or thermal rating cannot be inferred from this table.

The [7C sphere](ORION__REPORT__STATION_ARCHITECTURE__v1.0__2026-12-13.md) encloses 904,779 m³ geometrically. Its staffed gallery and nearly all of both tubes are already inside it. In the alternative where the entire sphere is counted, the union with the room program is approximately **921,031–921,034 m³** before fit-out. The bound subtracts both full tubes then allows up to 2.39 m³ back for the curved entry at 3 m offset and 1.5 m tube radius. It assumes all other programmed rooms lie outside the sphere. This is an overlap check, not a recommendation to pressurize the arena.

The hangar's 18,011 m³ work box is normally evacuated in the proposed layout. If cycled, size a separate pressure system accounting for vehicle displacement. Do not add the same cell again as a parked vessel envelope. Track the plant, shielding, exposed platforms, service ring structure and truss by their own solids and mass. Radiator emitting area and spacecraft clearance zones do not count as rooms. Overall enclosed volume remains unresolved.

## A growth path that preserves the watch

Duplicate complete 8 m axial habitat bands symmetrically about x = 0 while holding floor radius and angular speed fixed. Each repeats 56 cabin bays and communal space. This deliberately coarse comparison keeps spoke count and all fixed rooms constant. It measures geometric consequences only.

| Demand case | Wheel width | Cabin bays | Room program | Axial gap to sphere | Gap to expanded Pioneer box |
|---|---:|---:|---:|---:|---:|
| 48 aboard or 56 overlapping | 8 m | 56 | 19,041 m³ | 26 m | 24.8 m |
| 78 resident or 86 overlapping, hypothetical | 16 m | 112 | 28,928 m³ | 22 m | 20.8 m |
| 150 long-term occupants, hypothetical | 24 m | 168 | 38,816 m³ | 18 m | 16.8 m |

Keep the first band for the working watch. Reserve room for expansion before assigning appendages. The larger cases need new checks for bearing and spoke capacity, inter-band movement, shelter access, balance, provisions, cooling, waste and staffing. A partial second band or temporary quarters could use less volume. None of the positive axial gaps proves flight clearance.

## Verification

Run python tools/ORION__ANALYSIS__VOLUME_BUDGET__v1.0__2026-12-13.py and python tests/ORION__TEST__VOLUME_BUDGET__v1.0__2026-12-13.py with CLOUDBANK set to the 7E checkout at 2b0a7a2dfac44d4bcb33328d814efdaea6488e08. Reuses the shuttle study and physical station plan. The comparator test changes the early target without changing demand. All cases use geometry and planning fixtures. No actor simulation, deployment or canon write.
