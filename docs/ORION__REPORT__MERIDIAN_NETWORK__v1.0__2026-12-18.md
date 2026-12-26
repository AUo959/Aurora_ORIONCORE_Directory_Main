# Meridian 9K · Where should the network stop?

[Interactive comparison](ORION__MODEL__MERIDIAN_NETWORK__v1.0__2026-12-18.html) · [Model](../tools/ORION__ANALYSIS__MERIDIAN_NETWORK__v1.0__2026-12-18.py) · [Results](../catalog/ORION__RESULTS__MERIDIAN_NETWORK__v1.0__2026-12-18.json) · [Tests](../tests/ORION__TEST__MERIDIAN_NETWORK__v1.0__2026-12-18.py)

Review on [#307](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/307) at 6ce0191e906f6240d513f01f9a66900eb81886e5. Retain two residential transfer sectors and one fixed hub. Study two additional interchanges at passenger reception and the exterior Observatory landing. Keep a medical berth reservation and a segregated freight option. No new pressure penetration is approved.

## Reach from the fixed hub

The [9C graph](ORION__REPORT__STATION_CIRCULATION__v1.0__2026-12-17.md) provides conditional paths. The [crew-strip plan](ORION__REPORT__PHYSICAL_STATION__v1.0__2026-12-13.md) adds the laboratory midpoint at x = −15 m. The [9J handoff trial](ORION__REPORT__MODULAR_MERIDIAN__v1.0__2026-12-18.md) allocates 20 s to capture and 30 s to reception. With just one such handoff even zero line-haul time costs 50 s. This is a screening assumption for a seated through passenger. New boarding costs more.

| Destination | Seconds | Implication |
|---|---:|---|
| Station command | 10 | Walk from hub |
| Research labs | 15 | Use crew strip, provide equipment carts |
| Medical | 25 | Walk ordinarily, reserve level stretcher reception for accessibility |
| Operations | 28 | Use existing crossover |
| Core threshold | 31 | Keep passengers outside controlled perimeter |
| Engineering | 41 | Study tool staging separately from passenger travel |
| Observatory command deck | 95 | Keep both approaches. Reserve route takes 113 s |
| MCP crew lock | 98 | Study one reception interchange for arrivals and baggage |
| Walking floor | 205 | Includes proposed arc lift. Reserve approach takes 223 s |

The last three require trial grants. From any residential sector centre the waiting-car trip to the fixed hub takes 293 s. From either transfer it takes 240 s. The conditional floor path therefore takes 445 s from a transfer. A through capsule reaches exterior reception in 308 s. Its remaining connection, extra queue and alignment must take under 137 s to improve on the former trip. That margin is not a demonstrated saving.

## Space to protect

Keep the 2 m pedestrian lanes and 3 m passages free of the 3.2 m hull. The exterior line needs a surveyed crossing near the four structural stays at x=24 m and a revised forward lobby. Preserve pressure isolation at the bearing, station-side berth, reception lock and both Observatory entrances. The 9C service closure cuts both Engineering and Core threshold routes. Do not close it for freight while it is the only credited access. The MCP route ends before the hangar. No assumption of pressurized hangar access, cleared stays or a second wheel.

## Cargo trial

Use a removable secured insert on one dedicated 9D spoke car. Assume balanced access, two healthy cars and the second car held for people. No passengers share the freight cabin. A positive fixture represents load approval. Before actual release require mass and centre-of-gravity limits, restraint verification, compatibility, destination acceptance and return inspection. No certified payload exists. Reject unknown loads. Use separate clean liners for provisions and tools. Keep hazardous loads outside this trial.

| Load | Combined handling | Two 240 s legs plus 60 s reset | Last batch delay after surprise call |
|---|---:|---:|---:|
| Instrument | 60 s | 600 s | 90 s |
| Tools | 90 s | 630 s | 120 s |
| Provisions | 120 s | 660 s | 150 s |

All service values are assumptions. Only a complete cycle fitting the known gap can depart. At 30 s an unannounced 16-person inward call tests the policy against the two-car 9C baseline. One staged car carries six, returns empty and carries six more. The returning freight car takes the remaining four. The second delivery slips 480 s in all three cases. The model omits shared lock delays and simultaneous opposite-direction demand. A known gap protects scheduled departures only. Hold discretionary freight when two-car readiness is required. The trial ends at the hub and establishes no freight path through an isolated service lane.

Next measure actual landing demand, door dwell, accessible transfer times and medical reserve requirements before choosing an additional station. Run the analysis and tests in the 9J environment. No canon changes or deployment.
