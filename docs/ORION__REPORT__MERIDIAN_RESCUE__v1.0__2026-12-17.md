# Meridian 9E · Recovery under rotation

[Interactive budgets](ORION__MODEL__MERIDIAN_RESCUE__v1.0__2026-12-17.html) · [Study](../tools/ORION__ANALYSIS__MERIDIAN_RESCUE__v1.0__2026-12-17.py) · [Data](../catalog/ORION__RESULTS__MERIDIAN_RESCUE__v1.0__2026-12-17.json) · [Tests](../tests/ORION__TEST__MERIDIAN_RESCUE__v1.0__2026-12-17.py)

Offline proposal on #301 at 258fdd62fe9f2f043d31a36ad1caa08321b5cd9c. Retain the dedicated 9C arrangement until recovery is independently demonstrated. No installed rescue hardware, qualified crew, atmosphere endurance or certified time is asserted.

## Design case

At 2 rpm a stopped cabin halfway along the radial guide remains in rotation at radius 34.535 m. Passengers experience about 1.515 m/s² toward the rim. Radial motion has ceased, so the travel-induced Coriolis component vanishes. The model starts after arrest. A failed brake, decompression, smoke or rotor instability invalidates this case.

Propose a captive mechanical brake and isolated cabin bus for emergency lighting, two-way status, air circulation, gas monitoring, carbon dioxide removal and thermal control. Keep passengers restrained during capture. Provide tactile handholds, a lit transfer threshold, accessible status indicators and a medical restraint attachment. A local indicator should distinguish confirmed contact from a pending call. No passenger crosses an exposed rotating gap.

## Two paths back to the wheel

1. A rim winch on an independent supply retrieves a single intact car along its original guide using an already attached line. Control outward acceleration and verify the landing before opening. A jam rules out this path. No haul credit for cars sharing a passing loop.
2. Reserve a parallel rescue guide on the rotating structure with separate anchors, power and a sealed vehicle carrying rescuers plus six passenger places. Provide docking faces reachable along both branches, a short compliant pressure collar and a stretcher path. The 9C capture, alignment, motion, pressure and opposite-door checks gate transfer. An unsuccessful capture adds a trial reset interval. Unverified sealing leaves occupants aboard. A damaged common support disables both routes. No credited third path.

Returning to the rotating rim avoids the hub bearing. The rescue vehicle must still clear disabled cars and switches. The drawing envelope, life support and accessible transfer rate need separate qualification. The paired trial approximates both lanes at equal radius and assumes one vehicle can reach both. No passenger is counted at Medical on rim arrival.

## Response and clock

The [staged protocol](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/operational_library_v2_2/ORION__L1_EMERGENCY_PROTOCOLS__v1.1.md) informs the sequence. The [manifest](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/reference_sources/ORION_STATION_CREW_MANIFEST.md) mentions emergency support by Repair Tender Beta. Neither establishes lift coverage. No tender availability is assumed.

Proposed division of work: the watch alerts and isolates, the officer in command coordinates, Engineering assesses structure and retrieval, qualified responders operate the bypass, Medical triages and receives, and the watch preserves an operational record. Automatic human succession follows documented precedence. Recording cannot confer authority. No new companion duties or personal records.

All times are scenario inputs. Alert at 30 s, assessment at 120 s, pull check by 240 s. Haul at 0.25 m/s plus 90 s landing. The bypass team prepares in parallel by 300 s, travels each way at an effective 0.5 m/s, docks in 120 s, transfers in 60 s plus 30 s per passenger and lands in 90 s. A retry adds 180 s. These rates include no separately modeled acceleration, medical complication or second-trip reset.

| Midpoint case | Last rim handover |
|---|---:|
| Successful haul | 07:41 |
| Jam, staffed bypass | 14:42 |
| Jam and capture retry | 17:42 |
| Two full cars, serial bypass | 24:24 |
| Team delayed 15 minutes | 29:42 |

The 9D fifteen-minute tow assumption is not validated. Near the hub two trips take 28:44 or 31:44 with one retry. A 30-minute placeholder fails by 104 seconds. Negative margin means the plan exceeds its budget, not a predicted clinical outcome. Establish actual endurance from independent power, atmospheric, thermal and leak tests at maximum occupancy. No finite reserve solves structural isolation indefinitely. Next compare independent access from both ends with a second rim rescue vehicle and account for shared failure modes.
