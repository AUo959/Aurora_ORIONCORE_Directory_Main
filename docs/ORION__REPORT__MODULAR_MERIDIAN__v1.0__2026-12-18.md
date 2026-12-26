# 9J · Can the cabin stay occupied?

[Route and custody viewer](ORION__MODEL__MODULAR_MERIDIAN__v1.0__2026-12-18.html) · [Analysis](../tools/ORION__ANALYSIS__MODULAR_MERIDIAN__v1.0__2026-12-18.py) · [Ledger](../catalog/ORION__RESULTS__MODULAR_MERIDIAN__v1.0__2026-12-18.json) · [Tests](../tests/ORION__TEST__MODULAR_MERIDIAN__v1.0__2026-12-18.py)

Offline proposal on #306 at 5a0da77311dab98f8ff33cfa9f208d169fb0d3bf. Keep the same sealed pressure vessel and passenger restraints throughout. Change the carrier outside the hull. No through journey is available in the existing layout.

## Why the route changes

The [fixed strips and tubes](ORION__REPORT__PHYSICAL_STATION__v1.0__2026-12-13.md) provide 2 m lanes and 3 m passages. Even the bare 3.2 m vessel exceeds them by 1.2 and 0.2 m. Preserve both pedestrian paths. The proposed 9I forward lobby face at x=8.4 m would also block a straight exit. Move that lobby off the through axis or decline the trip. The base case declines it.

## Proposed occupied route

Assume the forward pocket on the lower side at y=−13 m, z=0. Start at a wheel transfer landing with a boarded, sealed cabin. Quarters remain a walk away. Use 9G radial travel, 9H braking and 9I withdrawal. A synchronized receiving ring holds speed during the first capture. Select launch phase so that capture time plus braking ends at the lower pocket. Additional phase wait is excluded. The rear pocket cannot use this route without another connection.

| Elapsed seconds | Supported by | Next operation |
|---:|---|---|
| 0 | Spoke | 57 s radial movement |
| 77 | Annular carrier | 15 s deceleration |
| 112 | Axial table | 20 s withdrawal |
| 152 | Stationary rail | 23 s forward movement |
| 195 | Arc carriage | 63 s descent |
| 278 | Reception berth | 30 s pressure and door checks |
| 308 | Reception berth | Door enabled only with confirmation |

Every exchange includes a proposed 20 s capture allowance. Each carrier needs compatible external load points, independent retention, a verified secondary load path before release and a service coupling separate from the pressure wall. Keep the cabin on its isolated bus during switching. The ledger assumes successful mechanical verification except for the injected fault. It tests release order, not latch strength, power continuity or emergency extraction. A held ring cannot be assumed clear for another car.

The straight rail runs from x=5.2 to 25.293 m. Stop at the non-tangent junction. A different cradle follows 60.819 m of the 66 m exterior arc about (90,0) to (61.231,−59.4). Both legs use 1 m/s with two extra seconds for ramps. The 9F vessel and allowances fit a bounding sphere of radius 3.183 m. This leaves 2.817 m to the ideal 60 m shell along the arc and at closest straight approach. The calculation excludes guide structure, dynamic deflection and overlapping handoff mechanisms.

## Hold points

The [four stays](ORION__REPORT__STATION_3D__v1.1__2026-12-13.md) start near x=24 m. Their full swept clearances, the relocated lobby, pressure lock, field exposure and stretcher turn are unresolved. The reception point lies outside the walking floor entrance. No door into vacuum is intended. A sealed connecting passage and independent evacuation path remain necessary. The 308 s excludes boarding, queues, alignment waits and the final walk. Do not replace 9B roster allowances with this number.

Test a full-scale interface envelope at the stay roots and the lower collar before extending Meridian to other destinations. Run the analysis and tests in the 9I environment. No new installations, canon changes or deployment.
