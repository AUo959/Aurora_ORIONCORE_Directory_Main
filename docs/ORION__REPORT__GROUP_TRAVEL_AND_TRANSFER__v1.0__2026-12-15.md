# Orion 7X | Walking together and changing frames

15 December 2026 · Offline design study on [7W](ORION__REPORT__ROTATION_AND_VOYAGES__v1.0__2026-12-15.md) revision 8630ec3c1a90c81e364bb54102eefa71b6d52c04

[Interactive trials](ORION__MODEL__GROUP_TRAVEL_AND_TRANSFER__v1.0__2026-12-15.html) · [Results](../catalog/ORION__RESULTS__GROUP_TRAVEL_AND_TRANSFER__v1.0__2026-12-15.json) · [Physical design](ORION__REGISTER__PHYSICAL_DESIGN__v3.8__2026-12-15.md) · [Requirements](ORION__REGISTER__WHAT_MUST_BE_TRUE__v3.8__2026-12-15.md)

**Keep the bridge and Nullplane fixed for the reference Observatory.** A crew could leave a spinning liner without stopping it if a transfer cabin takes them between frames. That requires more than a retractable walkway. The alternative architecture consumes space that the immersive experience also needs. All transfer calculations assume ideal rigid rotation. No route is qualified. The fixed design still needs the gravity, atmosphere and evacuation work identified in [7V](ORION__REPORT__CHAMBER_HABITABILITY__v1.0__2026-12-15.md).

## 1 · Where to board

Assume an inner sphere spinning about station x inside a stationary enclosure. At the 7W equatorial target, angular speed is 0.38354 rad/s. A portal at perpendicular distance ρ moves at ωρ. The equator travels 23.01 m/s. The [7U](ORION__REPORT__BRIDGE_AND_FLOOR__v1.0__2026-12-15.md) floor at 8 m rise has a centreline threshold 52 m from that axis, moving at 19.94 m/s if attached to the liner. Even perfect angular alignment repeats only once per 16.38 s. Passing alignment supplies no dwell. A rigid bridge connected to the station cannot follow the moving landing.

A fixed circular opening centred on the axis stays geometrically aligned if the mating opening is also circular. Its rotating lip still moves. At 2 m radius it travels 0.77 m/s. A central point has zero translation, but the orientation of a body spanning the opening changes. A through-passage with a qualified rotary joint is conceivable. This study uses an independently enclosed matching cabin instead, extending the [earlier wheel transfer proposal](ORION__REPORT__STATION_3D__v1.1__2026-12-13.md). It assumes no existing Observatory bearing or seal.

### Three ways across

| Arrangement | What moves | Principal constraint |
|---|---|---|
| Indexed stop | Restrain occupants, brake, align and lock the liner, then extend the gangway. Retract and prove clearance before restarting. | Spin gravity disappears before the bridge can be used. A jam off index may prevent docking. |
| Axial cabin | Board on the fixed side. Close and isolate the cabin. Release the fixed coupling, match angular speed and phase, capture the rotor side, verify conditions and transfer. Reverse for return. | Needs near-axis restraints, pressure interfaces, clearance, phase control and an onward route. |
| Rim shuttle | A separately driven carriage follows the rotor to match velocity and position at the destination. | Matching 23 m/s at the rim requires a substantial curved guideway, acceleration distance and fault recovery. |

A retractable walkway remains useful between parked interfaces. A short enclosed connector could also deploy after a matching cabin is captured. Rotation alone supplies neither pressure integrity nor a mechanical lock. The logic fixture requires five signals covering capture, alignment, synchronized motion, pressure compatibility and opposite door closed. Only one of 32 Boolean combinations releases the gate, with unknown inputs rejected. This is a truth table, not a controller or validation of real tolerances.

### From the pole to a walking surface

A person cannot simply step out at the pole and stroll to the equator. A guided carriage must support them while their apparent weight and local down direction change. A rotating radial lift starts at 2 m radius on a spoke at the equatorial plane. From a polar entrance, first traverse an axial connection to that plane. An alternative is a carriage behind the rotating optical lining following a meridian to the equator. Its restraint carries the component along the slope. It bypasses the central spoke but needs a continuous outboard channel and floor access at the destination. The 60 m path is a geometric reference with no clearance for actual car depth. A station-wide 120 m outer limit would force the walking surface inward.

| Trial | Sphere | Cylindrical track |
|---|---:|---:|
| Floor radius | 60 m | 45 m |
| Rim speed | 23.01 m/s | 19.93 m/s |
| Speed at 2 m coupling | 0.77 m/s | 0.89 m/s |
| Match plus straight radial lift | 75 s | 60 s |
| Maximum lateral acceleration term at 1 m/s radial motion | 0.77 m/s² | 0.89 m/s² |
| Stored rotation energy per tonne | 0.177 MJ | 0.199 MJ |
| Average braking torque per tonne over 120 s | 7.67 kN m | 7.47 kN m |

The 15 s linear spin match is an assumption. It does not guarantee phase acquisition. A 1 m/s cruise with two 2 s linear speed ramps adds 2 s to distance divided by speed. At the sphere the meridian arc from 2 m cylindrical radius measures 60 acos(2/60) = 92.25 m, giving 109.25 s including match. A straight lift also needs the axial link, approximately 60 m from pole to centre, so its apparent time advantage can disappear. At this cruise speed a separate 60 m axial ride with identical ramps adds 62 s. The matching geometry for the track at local x +26 m would need its own unobstructed station route. No times include queues, hatch cycling, pressure checks or passenger loading. The 45 m track has no spherical arc route. Only its radial option is considered.

Lateral acceleration magnitude on a radial leg is 2ω times radial speed. As the car moves out, the drive exchanges angular momentum with the rotor. The torque table uses I = 2MR²/3 for a thin sphere and MR² for a hoop, E = Iω²/2 and average torque Iω/120. A 1,000 tonne liner would store about 177 MJ, requiring about 1.47 MW mean energy removal for that illustrative stop. Real inertia includes equipment and any entrained air. Counterrotation, momentum storage or external torque must account for the reaction. A stationary pressure hull does not guarantee stationary air beside a moving liner. A separate rotating pressure vessel instead introduces seals and a rotating gas inventory.

### Leaving during failure

Loss of a single cabin strands that path. A second available path restores the simplified logical connection only with the assumed common functions intact. Loss of the shared interface or common drive defeats both. The far pole is a candidate for a second independent route only if it reaches a separate fixed refuge with independent services. It has no established connection today. Reserve a co-rotating refuge, independent support for an immobilized cabin and a separately powered parking option. Prove assisted passage, capacity, gas and power endurance, and recovery from an off-index jam before relying on either route. A loss of drive can leave a rotor coasting. A controlled stop also requires independent restraint as apparent weight falls with the square of speed. An emergency stop is not an evacuation plan.

## 2 · Expand the view around each walker

Use the 7V locked 44 m disk with 2 m passive perimeter. Model each body as a horizontal disk of radius 0.5 m. Its centre therefore has 19.5 m available. This is a provisional geometric allowance without stopping distance. Each walker requests integer grid centres within 8 m of their position at one synthetic tick. Merge by revision, tick and coordinate. Tile (0,12) is absent. The arch at (15,0) has one identity. Reject other revisions and ticks. A missing key remains absent even when another walker can see the same patch.

For each simultaneous straight step compute minimum separation by projecting the origin onto the relative-motion segment, clamped to that segment. A collision or edge violation stops the accepted run. Subsequent positions are diagnostic proposals in the viewer. User-selected motion, head orientation, scene occlusion and adaptive walking policies are not modeled.

| Fixture | Accepted poses in time | Per-view tile requests | Distinct per step, summed | Newly needed vs prior step | All eye points visible from rail |
|---|---:|---:|---:|---:|---:|
| Split around opposite sides and reunite | 31/31 | 12,310 | 10,880 | 1,268 | 31/31 |
| Separate across diameter | 19/25 | 7,486 | 6,916 | 841 | 15/19 |
| Three walkers on a 15 m radius circuit | 61/61 | 36,529 | 36,529 | 5,113 | 61/61 |
| Swap positions between samples | 2/4 | 788 | 518 | 293 | 2/2 |

**Split.** Walkers start at (−15, ±1), reach (0, ±13), then meet on opposite sides of the same arch at (15, ±1). A 1 m minimum body gap remains. No driven floor intervention is indicated by this geometric test. The forward rail sees all sampled eye points using the 7U edge test from (−36.2, 1.6, 0) toward floor eye height −50.4 m. This checks one level barrier, excluding bodies, hardware and simulated occlusion. It does not confer visibility on the command seat or provide a separate overview scale.

**Compute.** Sharing eliminates 11.6% of the split pair's raw tile requests. Reusing the previous frame's keys, including known gaps for the fixed tick, leaves 1,268 new requests, 89.7% fewer than uncached per-view requests. On the circuit the three windows never overlap, but temporal reuse still helps. These counts exclude the bridge's imagery, full-field background, network cost, optical synthesis and changed simulation ticks. They measure no GPU time or power.

**Separation.** Starting at ±1 m, each has 18.5 m available outward. Step 18 fits. Step 19 exceeds the boundary by 0.5 m. The desired final separation of 50 m would require a shared scale of 0.78 or less. At 0.75 scale there is 0.75 m edge clearance, but a 1.2 m spacing elsewhere would shrink to 0.9 m and overlap the body proxies. Scale changes apply to the represented scene, never to actual bodies. They cannot recover a walk already taken. Pause, agree on a new frame, reposition physically and verify all clearances before resuming.

**Crossing.** The requested swap at x = ±1 m places the two bodies apart at both samples, but their centres coincide halfway through. Stop before that step. A staggered crossing could be tested before adding mechanical intervention. No kinetic floor was needed for the split or loop fixtures. The two failed paths show where management is needed, without proving that a driven floor would solve them.

## Reproduction

    python tools/ORION__ANALYSIS__GROUP_TRAVEL_AND_TRANSFER__v1.0__2026-12-15.py
    ORION_7X_BROWSER=/path/to/chromium python tests/ORION__TEST__GROUP_TRAVEL_AND_TRANSFER__v1.0__2026-12-15.py

The analysis regenerates the JSON and interactive data. The optional browser check uses Playwright. These are deterministic fixtures, independent trajectories with supplied paths, no autonomous crew actors, live GUMAS state, hardware certification, canon edit or deployment. Next compare a stationary floor with an externally routed rotating meridian using dimensioned doors, actual carriage size and one disabled exit.
