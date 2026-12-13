# Orion 7D | Architectural survivability

Review proposal on a40ac55b10c64d02a26627280d0e372dbb015475 · 13 December 2026

[7C section](ORION__REPORT__STATION_ARCHITECTURE__v1.0__2026-12-13.md) · [Physical register](ORION__REGISTER__PHYSICAL_DESIGN__v1.5__2026-12-13.md) · [Operating register](ORION__REGISTER__WHAT_MUST_BE_TRUE__v1.5__2026-12-13.md) · [Results](../catalog/ORION__RESULTS__STATION_SURVIVABILITY__v1.0__2026-12-13.json)

**Keep the fixed Observatory and wheel. Reopen the aft thermal envelope and gallery entrance.** People can be isolated while the Core retains power, data and freight access. Compute continuity alone cannot establish watch continuity.

## 1. Wheel access

One spoke closure doubles the worst shortest walk from 105.35 to 210.70 m. At an illustrative 1 m/s this adds 105 seconds before radial travel or queues. Closing both spokes or the common transfer cuts off relief. Preserve the circumferential bypass and local shelter on each side of the rotating interface. No throughput or travel speed was measured.

## 2. Gallery isolation

| Closure | 7C relief | Two tubes into one lobby | Separate refuge entrance |
|---|---|---|---|
| First tube | Blocked | Open | Open |
| Watch lobby | Blocked | Blocked | Open |
| One spoke plus lobby | Blocked | Blocked | Open |
| Transfer | Blocked | Blocked | Blocked |
| Gallery itself | Blocked | Blocked | Blocked |

With the transfer shut, the third option still connects the gallery to local refuge. Freight remains possible during a first-tube closure. Leave relief outstanding while blocked. Incumbent endurance is unknown.

~~~mermaid
flowchart TD
 R[Residential wheel] --> N[North spoke]
 R --> S[South spoke]
 N --> T[Common transfer]
 S --> T
 T --> L[Watch lobby]
 T --> F[Proposed refuge]
 L --> A[First tube]
 F --> B[Second tube]
 A --> G[Central gallery]
 B --> G
~~~

Arrows show relief direction. Passages are assumed reversible. Require separate collars, isolation boundaries and independent utilities. A second tube consumes 389 of 673 m³ unassigned in 7C. The remaining 284 m³ must cover other unallocated needs too. Revisit the 5,200 m³ axial allowance before claiming refuge fit.

## 3. One radiator bank offline

Under 7C ideal 300 K conditions one bank rejects 9.001 MW against the 18 MW proxy. Six hours of unchanged load would accumulate 54 MWh of heat (194 GJ). No buffer or time to failure is established. Removing manufacturing (2.4 MW) and labs (2.8 MW) still leaves 3.799 MW excess. Their removal is illustrative.

| Installed banks | Surviving after one loss | Assumed effective fraction | Rejection |
|---|---|---:|---:|
| Two 150 × 90 m | One | 100% | 9.00 MW |
| Three 150 × 90 m | Two | 90% | 16.20 MW |
| Three 150 × 105 m | Two | 90% | 18.90 MW |

The last case scales the bank rating by 105/90, two survivors and 0.9. It requires 94,500 m² installed emitting area, 75% above 7C. Study three radial banks 120° apart with separate feeds. The 10% reduction is a sensitivity assumption. Mutual heating, fluid routing, actual plant losses and common pumps could erase the margin. Compare a reduced-power occupied watch before fixing the silhouette.

## 4. Passenger arrival during maintenance

The 7A split paths leave reception unspecified. Test a one-hour reception slot against exclusive maintenance beginning at hour zero. Sweep integer starts from one hour before closure through reopening. For a four-hour closure the waits are 0, 4, 3, 2, 1 and 0 hours. Two- and eight-hour closures give maximum delays of two and eight hours. Separate reception clears the simultaneous four-hour fixture immediately if berth, staff and utilities remain available.

Branch upstream of the handling bay. A shared outer port closure defeats this arrangement. Until flight operations verifies hold endurance and clearances, a wait remains an unresolved arrival. No flight or tug assignment occurred.

## 5. Prolonged shelter or departure

Freeze the [7B](ORION__REPORT__STATION_INTERVAL__v1.0__2026-12-13.md) 48 posts and eight arrivals for seven days to represent interrupted departure. At 392 person-days the prior rates give 243.04 kg of food solids and 188.16 L of makeup water with recovery or 9,408 L at unchanged consumption without recovery. This includes hygiene. Neither figure sizes a complete refuge. Results include three and fourteen days.

| Population | Places per equal zone if any two of three must suffice | Left after one hypothetical 24-passenger departure |
|---:|---:|---:|
| 48 | 24 | 24 |
| 56 | 28 | 32 |
| 150 design case | 75 | 126 |

The equal-zone bound assumes everyone can reach both survivors. A failed bearing invalidates that assumption. Map occupancy on wheel, trunk and gallery before distributing stores. The [Wayfarer proposal](ORION__REPORT__WAYFARER_RESCUE__v1.0__2026-12-12.md) supplies a seat-count sensitivity. Operators have separate places. No ship, escort, simultaneous fleet availability or return time is credited.

## Reproduction and review

Run python tools/ORION__ANALYSIS__STATION_SURVIVABILITY__v1.0__2026-12-13.py from the repository root with CANONREC and CLOUDBANK pointing to the 7B evidence checkouts. Run python tests/ORION__TEST__STATION_SURVIVABILITY__v1.0__2026-12-13.py for regression checks. This calls 7A routes and screen, 7B inputs and provision rates, and 7C section. Paths, maintenance windows, derating and shelter distributions are analytical fixtures. No independent crew sessions, live writes, canon changes or deployment.

Station engineering should draw pressure compartments and independent utilities. Observatory operations must define minimum staffed load and occupancy. Flight operations owns reception and hold limits. Test an isolated transfer during overlap with independent watch, reception and maintenance actors before relying on coordination.
