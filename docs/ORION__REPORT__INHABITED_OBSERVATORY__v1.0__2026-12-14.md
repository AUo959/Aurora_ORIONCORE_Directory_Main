# Orion 7M | The inhabited Observatory

14 December 2026 · Offline layout trial on 7L 8a9109383a8a58f95a5b7422ce80a6934bf47347

**Give the observers a shared reference, separate controls and two ways around the workstations.** A fourth position allows relief to arrive while the outgoing operator remains in place. The first layout failed when a single turn was blocked. The revised layout retained one screened path from every post.

[Interactive model v1.6](ORION__MODEL__STATION_3D__v1.6__2026-12-14.html) · [Geometry and watch results](../catalog/ORION__RESULTS__INHABITED_OBSERVATORY__v1.0__2026-12-14.json) · [7L limits](ORION__REPORT__OBSERVATORY_AUTONOMY__v1.0__2026-12-14.md)

## Entering the chamber

The [technical register](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/ORION_STATION_TECHNICAL_REGISTER_v2.6.json#L587-L616) puts the 120 m spherical chamber on Deck A and records the entrance inscription “Where reason learns to imagine responsibly.” Preserve that text at the approach. It identifies Dr. Anara Velin, Dr. Mateo Rivas and Dr. Yuki Tanaka as primary operators. Neither attendance nor simultaneous assignments follow from that list.

From the lobby a crew member travels through one of the two 55 m tubes to the proposed central gallery. A fixed handrail and a tactile branch marker at the mouth should make the way back recognizable with the field dark. The incoming operator takes the relief position before taking a working restraint. Keep a clear sightline to the outgoing operator and put the handoff display within reach from either side. These are design requirements for a mock-up.

The 16 m diameter, 10 m long staffed gallery inside the larger arena remains the 7C interpretation. The register records variable gravity and the Nullplane. No acceleration law or load-bearing performance is assumed. The working trial uses restraints and handholds in the fixed frame. A gravity transition needs its own motion and load case.

## Where people and equipment fit

| Position | Center x, y, z in m | Function |
|---|---|---|
| Dais | 90, −0.4, 0 | Existing 4 × 0.6 × 3 m trial envelope, Triplex boundary unchanged |
| A, B, C | 87.8 / 90 / 92.2, 1.3, −3.2 | One watch function and two research functions in this fixture |
| Relief | 93.6, −1, −3.2 | Temporary overlap without taking another desk |
| Upper and lower gallery mouths | 85, ±3, 0 | Separate local approaches to the shared lobby |

Each post reserves 0.9 × 1.8 × 0.9 m. The small console glyph is inside that envelope. Use foldaway controls, reversible restraint access and redundant text and shape cues. Verify reach with a range of bodies and mobility aids. No anthropometric certification follows from a box. Maintain the two 7L service bays. Keep replaceable modules tethered and move them one at a time. A maintenance blockage is tested at the upper mouth. The full path of a removed module is still open.

### The obstruction that changed the layout

Both trial paths originally turned at (86.2, 1.3, −5). A one-metre cube there stopped both routes from all four positions. In the revision, release toward z −5. For the upper tube, turn toward x 86.2. For the lower tube, go toward x 93.8, cross to y −3, then return to x 86.2 and enter the tube. The longer route costs travel distance. It keeps the same obstruction out of both approaches at once.

| Test | Minimum available centerline clearance | Result for a 0.9 m radius moving sphere |
|---|---:|---|
| Both mouths open | 1.20 m | Both routes pass from each post |
| Upper mouth under maintenance | 1.20 m on lower | Lower passes |
| Original turn blocked | 1.10 m on revised lower | Lower passes |
| Both mouths blocked | 0 | Close staffed review |

The [analysis](../tools/ORION__ANALYSIS__INHABITED_OBSERVATORY__v1.0__2026-12-14.py) computes segment-to-box distance for axis-parallel paths against the other three occupied envelopes, table, display and service bays. It uses the inner optical radius of 7.325 m, end planes and the final 1.5 m radius mouth. A 1.25 m radius fails the nominal screen. Clearance entries are upper/lower pairs in table order. The two routes share the initial release. Sequential movement only. No claim of independent pressure zones, full stretcher turns, evacuation time or safe passage beyond the mouths.

## How three views share one reality

Open Gallery. Change A from turn 1,440 to 240. Its cumulative event count changes from 49,244 to 8,332. B remains at 32,861 and C at 16,638. The central bars stay anchored to the six [measured seed-808 checkpoints](../catalog/ORION__RESULTS__CORE_OBSERVATORY__v1.0__2026-12-13.json). Choose Core offline to see historical review. Close both mouths to withdraw values. The controls are three independent selectors in one offline page. They do not represent independent authenticated sessions.

Proposed physical implementation uses fixed directional optical panels, a common calibrated scene and local repeaters for divergent time or scale choices. Angular samples reach bounded viewing positions. Each desk reads an approved snapshot with its own camera transform. A change to the world requires a separate authorized branch. Acknowledged branch, turn, age and access scope must travel with each rendered view. Maintain human and Triplex review for interventions.

From the trial eye centers, rays to the entire 3 × 2 m common display clear adjacent post boxes and the dais. The outer centerline angle is about 35° from the screen normal and the far horizontal edge approaches 50°. Optical testing must cover those angles. The model draws bars, without implementing light-field emission, Sentari synthesis or a kinetic floor. The 7L feed at 72.48 Gbit/s fits one 100 Gbit/s path. Three full independent feeds would require about 217.43 Gbit/s. Local count selection demonstrates a modest alternative. No additional full-scene bandwidth is credited.

## Eight hours on watch

This is an elapsed-time workload fixture. Eight hours spans 86 complete 331.5-second steps plus 291 seconds starting on a boundary. It does not establish an eight-hour station shift. Three such shifts exceed the 22.1-hour day by 114 minutes. Operations must decide how to stagger relief.

| Elapsed time | Work and physical consequence |
|---|---|
| 00:00 | Outgoing custody is already established for the test. Check branch, turn and mode before comparing views. |
| 03:35–04:05 | Optional break fixture removes one research function. Watch custody remains occupied. Engineering coverage is assumed separately. |
| 07:45 | Incoming relief joins at the fourth post. The 15-minute overlap trial reaches the required duration at 08:00. |
| 07:55 alternative | Only five minutes remain. Hold transfer and seek qualified coverage. No automatic extension of the outgoing assignment. |

The minute-by-minute test counts 1,455 person-minutes with on-time relief, 1,425 with the break. The [runbook](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/operational_library_v2_2/ORION__L1_OPERATIONS_RUNBOOK__v1.1.md) requires mode, health, incidents, communications windows and alerts. The overlap threshold is proposed. Eligibility in the viewer checks timing and room availability only. No actual transfer, named crew behavior or personal records were generated.

Assume three 150 W repeaters and 120 W sensible-plus-latent heat per occupant. Local heat rises from 810 W to 930 W during relief. Reserve the repeaters within the 240 kW presentation allowance and verify the fit. Human heat belongs in the habitat load accounting. Keep fans and bright maintenance lighting away from the eye positions. Temperature, airflow around restrained occupants, carbon dioxide pockets, speech intelligibility and glare require measurements. In reserve mode shed the repeaters unless the 24 kW review budget is verified. The 100-minute limit in 7L remains an equipment estimate.

## Next decision

Build a full-scale gallery mock-up around the outer desk and the lower turn. Measure aided release, turning, handoff reach and off-axis legibility with one route unavailable. Keep the 120 m arena and the gallery distinction provisional until the optical team can explain the required active volume.

[Physical register](ORION__REGISTER__PHYSICAL_DESIGN__v2.7__2026-12-14.md) · [Operating requirements](ORION__REGISTER__WHAT_MUST_BE_TRUE__v2.7__2026-12-14.md) · [Tests](../tests/ORION__TEST__INHABITED_OBSERVATORY__v1.0__2026-12-14.py)

Run from the repository root. Set ORION_7M_BROWSER to Chromium with Python Playwright installed to include the interactive test.

```sh
python tools/ORION__ANALYSIS__INHABITED_OBSERVATORY__v1.0__2026-12-14.py
python tests/ORION__TEST__INHABITED_OBSERVATORY__v1.0__2026-12-14.py
```
