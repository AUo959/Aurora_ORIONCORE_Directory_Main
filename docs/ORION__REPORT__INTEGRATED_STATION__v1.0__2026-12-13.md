# Orion 7A | Integrated reference state

Design review • base 986a63b6d35c13e90a0a8192a113a5a3edb535f3 • [State](../catalog/ORION__REFERENCE__INTEGRATED_STATION__v1.0__2026-12-13.json) • [Physical decisions](ORION__REGISTER__PHYSICAL_DESIGN__v1.2__2026-12-13.md) • [Operating constraints](ORION__REGISTER__WHAT_MUST_BE_TRUE__v1.2__2026-12-13.md)

**Keep Observatory relief separate from Core freight.** The watch team comes from the habitat through a rotating transfer to a lobby at the staffed Observatory. Equipment travels from docking along a separate service spine to the adjacent Core. Both destinations sit on the stationary axis. A replacement can occupy the service path without blocking handover. The room envelope and certified routes remain open. This selects a working layout for developing canon. No operational or canon writes.

![Two functional sections](ORION__DIAGRAM__INTEGRATED_STATION__v1.0__2026-12-13.svg)

## Why this section

The paired closure test closes the intermediate node on the equipment route. In A that node is also the lobby. In B only maintenance access is interrupted. A transfer failure still blocks relief in both layouts. Both share a Core dependency and the same modeled power, heat and data paths. The new route adds unpriced space, structure and isolation hardware. The comparison measures connectivity only. It establishes no shorter distance, sound isolation, capacity or emergency egress. The off-watch path from quarters to commons crosses neither route. Test that arrangement with actual dimensions before attributing acoustic benefits.

Use 2 RPM and 0.3 g at the walking surface for a first working radius of 67.07 m. The readout supplies both values together. This implies 30 s per revolution and 14.05 m/s floor speed relative to the axis. A transfer must accommodate the change of motion. Keep the 0.9 g record open. The 120 m Observatory sphere would occupy 904,779 m³, exceeding the 18,500 m³ habitable reference by nearly 49 times. Do not draw it as a fully occupied chamber within that volume. The ring lounge remains distinct in function from the staffed Observatory. No second dome, holographic permission or invented chamber size follows.

[Phase 2](ORION__REPORT__ORBITAL_GEOGRAPHY__v1.0__2026-12-12.md) supplies Earth ranges for five possible Lagrange regions. The same section applies to all five for this access comparison. No flight ephemeris, uninterrupted Earth view or site is selected. Earth–Moon L2 has an occultation concern. Do not combine passenger and cargo flight times across sites as though one trajectory were proven.

## Can the watch operate?

The [technical readout](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/reference_sources/orion_station_full_technical_readout.md#L17-L36) allocates 18 MW across seven lines, including 4.1 MW for computing and AI. No metered GUMAS share is available. The 18 MW reference has zero spare nominal reactor output with all loads concurrent. A 10% supply loss leaves a 1.8 MW deficit. An additional 1 MW workload leaves a 1 MW deficit before any rescheduling. No firm credit for peak output, solar availability or storage. The separate 1.2 GW record remains unresolved under PD-006.

Using the Wayfarer heat balance as a sensitivity, 18 MW dissipated locally requires approximately 53,994 m² of emitting surface at 300 K, 26,246 at 350 K or 14,676 at 400 K. Assumptions are emissivity 0.9 and absorbed flux 80 W/m². This excludes plant conversion losses and power exported from the station. A higher sink temperature requires suitable equipment and may require additional power. These are sizing cases, not measured cooling capability or installed panel footprints. Heat rejection remains an open gate even with clear access.

The [powered watch scenario](../catalog/powered_watch_scenario.json) schedules four ticks with one base and up to four engine turns per hour subject to service completions. These counters do not supply an energy law. No L2 turns, narrative outcomes, dispatches or mesh posts were triggered. The 6D-7 panel gate still withholds release even when its fixture has a clear path and 30 places. Peak station occupancy is a separate demand. No verified shelter capacity or dose is credited.

## First service boundary

The 16 cases cross two layouts, clear or blocked service access, zero or eight paired seats, and an empty or preloaded recovery bank. Six hours into a 24-hour crew-life fixture, 19 of 48 synthetic residents are on shift, 16 sleeping and 13 awake off shift. These counts precede any visitors. They do not establish qualified coverage. The four synthetic shift sizes are 19, 16, 7 and 6. Export only counts. Crew-life meal and water counters are excluded from manifest accounting. No participation or private conversation was modeled.

The 4B schedule assigns 24 core posts to twelve-window tours and 24 rotating posts to four-window tours with staggered phases. Eight exchanges fall due. Reconciliation keeps all 15 fleet accounting entries, including support entries, and credits zero verified Earth service seats. The no-seat case carries eight overdue exchanges. The eight-seat case tests a hypothetical through service. It grants no right to fly. Pioneer freight and passenger commitments require separate time reservations.

| First 180-day planning window | No seats | Eight paired places |
|---|---:|---:|
| Peak aboard | 48 | 56 |
| Person-days | 8,640 | 8,664 |
| Earth t, empty recovery bank | 45.6170 | 45.6434 |
| Earth t, prior returns | 33.8818 | 33.9082 |
| Earth t, high demand alternative | 234.7440 | 234.7704 |

The 6D-13 first renewal window uses seed 42. The prior case draws on 11.9005 t of category-specific returns from a separately funded earlier window, seed 10042. Only matching demand can consume that stock. Extra goods and crew time remain unpriced. The 6D-12 high case replaces the renewal allowance. Do not sum both. With eight people overlapping three days, the earlier four-person fixture understates demand by 12 person-days, 7.44 kg food and 5.76 L makeup water. Oxygen throughput is separate from Earth imports.

## 7B entry conditions

Hand off the split layout, conditional spin geometry, synthetic posts, explicit overdue queue, both inventory starts and both demand hypotheses. The original P4 calendar in evidence uses four visitors. Recalculate the daily draw for actual arrivals in 7B. Test receipt days 163, 223 and 340 separately, keeping the 180-day horizon fixed and recording outstanding cargo. Reconcile duty qualifications, thermal telemetry, stock by item, booking authority and both clocks before treating an outcome as operational. The 22.1-hour record remains separate from the 24-hour study clock. No claim of successful 180-day operation is made.

Reproduce with Python 3.12, NumPy and SciPy. Set CANONREC and CLOUDBANK to the checkouts at the hashes in evidence.pins. The inherited directory pin describes earlier sources. The review base is above. Run from repository root.

```sh
python tools/ORION__ANALYSIS__INTEGRATED_STATION__v1.0__2026-12-13.py
python tests/ORION__TEST__INTEGRATED_STATION__v1.0__2026-12-13.py
```
