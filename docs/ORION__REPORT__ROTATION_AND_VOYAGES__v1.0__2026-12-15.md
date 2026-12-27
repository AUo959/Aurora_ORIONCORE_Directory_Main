# Orion 7W | Walking the Observatory

15 December 2026 · Offline trials on [7V](ORION__REPORT__CHAMBER_HABITABILITY__v1.0__2026-12-15.md) commit 7e4efc10653fbf9a52fd22c45bc73e460221df32

[Interactive experiments](ORION__MODEL__ROTATION_AND_VOYAGES__v1.0__2026-12-15.html) · [Cases](../catalog/ORION__RESULTS__ROTATION_AND_VOYAGES__v1.0__2026-12-15.json) · [Physical design](ORION__REGISTER__PHYSICAL_DESIGN__v3.7__2026-12-15.md) · [Requirements](ORION__REGISTER__WHAT_MUST_BE_TRUE__v3.7__2026-12-15.md)

**Keep the shell stationary and give the renderer the first responsibility for expanding the experience.** The elevated bridge remains open and the expedition party occupies a shared, locked Nullplane. No central display. Gravity at both levels and the transition through the floor entrance remain unresolved. Neither a rotating track nor kinetic travel is an installed capability.

## What a spinning sphere buys

At radius R = 60 m choose angular speed ω = √(0.9g/R), or 3.6625 rpm. The surface at latitude φ is R cos φ from the spin axis. Apparent acceleration in the rotating frame points away from that axis. Its component into the floor is 0.9g cos²φ. Its signed component along increasing latitude is −0.9g sinφ cosφ. The feet must resist motion toward the equator. On a smooth surface without restraints the static friction coefficient needed to hold position is at least |tanφ| away from the poles. At a pole the load itself vanishes. Increasing rpm cannot change the direction ratio. The viewer rotates the diagram so the axis is vertical on the page.

| Latitude | Into floor, g | Toward equator, g | Interpretation |
|---:|---:|---:|---|
| 0° | 0.900 | 0 | Level footing in the rotating frame |
| 5° | 0.893 | 0.078 | ±5° belt spans 3,943 m² |
| 10° | 0.873 | 0.154 | ±10° belt spans 7,856 m² |
| 30° | 0.675 | 0.390 | Strong slope toward equator |
| 45° | 0.450 | 0.450 | Equal components |
| 90° | 0 | 0 | No weight from spin |

The entire area of a latitude belt is 4πR² sin|φ|. Even ±5° has about 2.6 times the gross area of the 44 m disk, with a 377 m equatorial lap. These are geometric opportunities, not predictions of human tolerance. At 23.0 m/s equatorial speed, co-rotating entrances, shell optics and gas are material constraints. A fixed bridge would meet moving air or need isolation. Spinning the whole station about the longitudinal axis leaves a bridge near that axis with little weight. Changing axes merely moves the poles. See [NASA's overview of rotational gravity](https://ntrs.nasa.gov/search.jsp?R=19740010644) for the human factors to investigate.

## Can spin supply only part of gravity?

Yes, wherever local down aligns with the spin radius. On a 48 m cylindrical track 2 rpm supplies 0.215 g. A proposed co-directed field could supply the other 0.685 g locally. A fixed downward field adds at the bottom, points against spin at the top and acts sideways at the flanks. It cannot fill that gap uniformly.

A different experiment spins the horizontal disk about its vertical axis. At 2 rpm and 20 m from centre spin adds 0.0895 g horizontally. With a uniform fictional 0.9 g vertical field the resultant is 0.9044 g. A level walking surface in that frame would be a paraboloid rising ω²r²/(2 × 0.9g), about 0.99 m at 20 m. At 4 rpm the rise becomes 3.98 m. At the centre spin adds nothing. The lower entrance would still need a stationary transfer. Keep this as an alternative geometry.

## A cylindrical path inside the sphere

Reuse [7N](ORION__REPORT__OBSERVATORY_PHYSICS__v1.0__2026-12-14.md) width 6 m, 2 m backing, 2 m shell reserve and 3 m occupied height. Run the axis along station x and put the track centre at local x +26 m. The nearest edge lies at +23 m, just 1 m beyond the 22 m floor footprint in axial projection. The envelope test is 58 − hypot(29, r + 2). It does not clear unseen services or the optical paths.

| Radius | rpm | Feet g | Lap | Margin |
|---:|---:|---:|---:|---:|
| 50.30 m | 4.00 | 0.900 | 316.1 m | −1.80 m |
| 48 m | 4.09 | 0.900 | 301.6 m | 0.20 m |
| 45 m | 4.23 | 0.900 | 282.7 m | 2.77 m |

The 45 m option gives 1,696 m² gross, about 12% more than the disk. Its advantage is an uninterrupted route. For steady walking at ±1.2 m/s relative to the floor, required normal acceleration (ωr ± v)²/r ranges from 0.795 to 1.012 g. These are point-motion values, excluding gait. A standing head 1.8 m inward receives 0.864 g. Thin-ring kinetic energy is 0.199 MJ per rotating tonne. Bearings, torque exchange, controlled stopping, air entrainment and clearance for passengers entering at nearly 20 m/s need explicit solutions. This structure would occupy the visual volume permanently. Compare a separate expedition annex only if sustained walking warrants a new installation.

## Four architectures under the same constraints

| Candidate | What it can provide | What it fails to establish |
|---|---|---|
| Local generators | A prescribed 0.9 g near each occupied level | The 7V source law reverses to +7.89 g at the lower crossing. A 1 m lift between floors at equal local weight does not determine the potential between them. |
| Station-wide field | A mathematical constant gradient spanning both decks and entrances | At 0.9 g over 54 m the potential difference is 477 J/kg. Extending it through the core loads nominal zero-g facilities. A perpendicular 0.3 g spinning habitat would feel 0.949 g tilted toward the axial field. Moving the boundary relocates the transition problem. |
| Hybrid | Existing rotation where suitable, independent zero-g zones and a fixed Observatory with a proposed occupied field | Best next study because it preserves both existing modes. A track alone leaves the bridge unsupported. A smooth transition through real routes and a reaction mechanism are missing. |
| Altered matter coupling | Can postulate an extra acceleration or a surface force | A boot restraint cannot accelerate a released ball or atmosphere. Changing inertia alone produces no force at rest. A universal extra acceleration returns to field and energy accounting. No propulsion credit for internal reactions. |

Require the same release, support, gas, power and closed-loop work tests in each case. An 80 kg test mass lowered 54 m at constant 0.9 g releases 38.1 kJ. Every alternate return path must restore it, including switching work. The station-wide comparison uses a perpendicular example only. A rotating component aligned and then opposed to a transverse field experiences a changing resultant.

## Expand at the edges

The senior staff selection defines one read-only revision, tick, coordinate frame and scale. A proposed renderer asks for the union of visible regions and a forward margin around each viewpoint. Load shared geometry once, then compute the appropriate rays separately. Preserve context at large distances with coarser representations only where supported. For a purely optical system the viewpoints can be fixed viewing cells. No face recognition, personal logs or monitoring is assumed. The Pilot's suggestion applies to presentation. Expanding a view cannot cause GUMAS to invent a street, person or event.

The executable experiment makes that proposal falsifiable on a one-dimensional strip. Each walker requests 17 integer tile centres from −8 through +8 m relative to their longitudinal position. A strip covers the transverse lanes. One synthetic tick is available. Tile +12 is absent. A second test moves the gap to zero. The source has no procedural filler.

| Case | Observed result |
|---|---|
| Three parallel walkers, 2 m between lanes | 51 requests reduce to 17 distinct keys. At 19 m of travel each sees the same missing tile. |
| Two starting 2 m apart | Initially 19 distinct keys. At 7 m each they share one key. At 8 m each they need all 34. |
| Two approach, then turn back | At closest approach 15 keys overlap. The central gap is unavailable to both in the second fixture. Equal positions on return reproduce equal requests. |
| Request tick 18 from tick 17 source | All 17 distinct keys unavailable. No stale substitution. |

This measures request overlap, not rendering speed. It exercises synthetic poses, not independent actors or live L2. A production key also needs revision, object identity, resolution and access scope. A common subject must retain one identity across detail levels.

### The physical limit

With the 7V perimeter reservation, the active diameter is 40 m. Two point walkers at ±1 m can each move 19 m outward. Another metre each gives 42 m separation. No shared translation or rotation can fit that span. At most a 40/42 scale factor could fit those two points, changing perceived distances. A pairwise diameter test is only necessary for larger groups. Three points forming a 36 m equilateral triangle require a 20.78 m circumradius. Bodies, turns and stopping margins shrink the usable area further.

Keep the terrain anchored during ordinary walking. If a route curves naturally, the same physical space can be reused without changing the scene. A 15 m radius circle on the fixed floor already offers a 94.25 m lap. A circuit around a courtyard can be literal. Treating repeated laps as an endless straight street would change heading, distance and what observers can see across the circle. If walkers diverge too far, offer an explicit pause and regroup, a jointly selected move to a new anchor, or stop at the limit. Preserve the tick or label continuing time. No hidden steering or mechanical recentering. [Multi-user redirected walking research](https://pubmed.ncbi.nlm.nih.gov/30794513/) motivates a separate comparison if ever desired.

## Reproduce

    python tools/ORION__ANALYSIS__ROTATION_AND_VOYAGES__v1.0__2026-12-15.py
    ORION_7W_BROWSER=/path/to/chromium python tests/ORION__TEST__ROTATION_AND_VOYAGES__v1.0__2026-12-15.py

The analysis regenerates JSON and embedded viewer data. The optional UI test uses Playwright. No deployed components, canon edits, physiological certification or live session reads. Next compare real two-dimensional paths, body clearances and sightlines from the bridge using one floor, with a deliberate meeting at the same landmark after a split.
