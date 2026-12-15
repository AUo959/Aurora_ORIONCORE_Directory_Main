# Orion 7U | One chamber, two ways in

15 December 2026 · Draft on 7T revision 0a988c3c62b84261785a54e9981cff362a2bd2d7

[Interactive section and bridge plan](ORION__MODEL__OBSERVATORY_SECTION__v1.0__2026-12-15.html) · [Trials](../catalog/ORION__RESULTS__BRIDGE_AND_FLOOR__v1.0__2026-12-15.json) · [Physical design](ORION__REGISTER__PHYSICAL_DESIGN__v3.5__2026-12-15.md) · [Operating requirements](ORION__REGISTER__WHAT_MUST_BE_TRUE__v3.5__2026-12-15.md)

**Take the equatorial bridge and a 44 m walking floor forward for engineering.** The bridge already rises 54 m above the floor. From command the crew can look through 102 m of open chamber along the forward axis. Walkers enter directly at terrain level. Remove the earlier common screen entirely, including its stowage mechanism. No arrangement here is cleared for occupation.

## What is fixed and what needs a decision

The [technical register](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/ORION_STATION_TECHNICAL_REGISTER_v2.6.json#L587-L616) preserves Deck A, the 120 m holophotonic sphere, Nullplane, variable gravity, Sentari, Triplex and ethical oversight. The [dossier](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/ORION_STATION_MASTER_DOSSIER_v2.6.md#L145-L164) gives the Command Dais a position “at core.” The Pilot specifies an elevated starship bridge and a separate walk-in floor. Interpret “near the radius” in this trial as near the perimeter, with a radial approach toward the centre. The command position is central on the bridge. The Pilot retains the decision on whether “at core” requires geometric centrality. A centred option remains selectable. Both options omit the screen.

## Enter from aft

Use local metres, x forward, y up and z across. Add 90 m to x to recover the 7M station frame. The candidate bridge runs from x −48 to −36, z ±8, deck y 0. The upper access traverses 12 m from the ideal inner skin to the aft threshold. Enter behind the central command position and pass down either side. Reserve low paired stations for navigation and time forward, with science and Sentari aft. These are candidate functions and furniture locations. Keep the forward centreline and overhead open. Triplex stays at command. Physical edges, station controls and exit markings remain legible when immersed.

Support the deck from the aft structure as a candidate, with load paths into the surrounding station frame. A point load at command has an 18 m lever arm to an equatorial shell attachment. Even a hypothetical 10 kN downward load there contributes 180 kN m before deck weight or dynamics. Resolve bending, vibration, optical alignment and penetration reinforcement before choosing a cantilever.

| Command location (x, y) | Height above floor | Aft approach | Clearance over barrier to central walker from bow |
|---|---:|---:|---:|
| −42, 0 | 54 m | 12.00 m | 0.202 m |
| −42, 12 | 66 m | 10.79 m | 0.135 m |
| −42, 20 | 74 m | 8.57 m | 0.091 m |
| 0, 0 | 54 m | 54.00 m | Walker directly below deck |

Raising the rim bridge shortens the approach but narrows the sightline. A central bridge gives the 7S field its intended command gravity while putting solid structure directly above the walking team. The equatorial rim option favours room above the walkers and has no tilt from the old field at the command point.

## Walk in at the apparent bottom

Use a horizontal chord with a 1 m deep floor assembly. A horizontal plane touching the pole would have zero walking area. At 6 m above the pole a 22 m radius disk offers 1,521 m² gross. Along the diameter a person walking at an assumed 1.2 m/s would take 36.7 seconds edge to edge. Real travel stops short of the boundary. A provisional 2 m perimeter reserve leaves a 40 m crossing. Keep fixed landmarks at the entrance and preserve the real edge even when the scene extends beyond it.

The lower centreline runs 5.15 m from the shell to x −21, overlapping the disk by 1 m for a 4 m wide landing. The service margin is 60 − hypot(22, 55) = 0.763 m radially at the underside corner. At 4 m rise the slab penetrates the ideal sphere. At 8 m the margin increases to 2.62 m. If optics, structure or drives require a metre of continuous radial space, select the 8 m case or shrink the disk. Access lengths end at ideal tread intersections. Real portals require shaped collars, structural cutouts, door sweeps and exterior routing. The old twin tubes cannot be assumed to serve these points.

## Who sees whom

A standing eye at 1.6 m, 0.2 m back from the bow, looks over an assumed opaque 1.1 m barrier toward a 1.6 m target at the floor centre. Only 20 cm clearance remains at the barrier. A 1.2 m eye at the same offset loses that view. At command the central ray hits the deck. At the bow the near rim is still hidden. No claim of uninterrupted supervision follows. Evaluate a transparent load-bearing edge, accessible viewing position and a clear emergency route in the next mock-up. The walker also sees the real bridge above and behind them. Any optical treatment of its underside must preserve actual hazards and exit cues.

For a space voyage the deck can follow an approved L2 frame. For an expedition anchor the selected terrain to the stationary floor at human scale. During a shared watch the bridge is a physically elevated vantage over that same terrain. Preserve one revision, epoch, orientation and scale. A kilometre-wide orbital overview and a simultaneous life-size street scene need separate validated ray fields or separate sessions. Stop frame changes during walking unless the team has explicitly transitioned. Do not assume continuous walking compensation, arbitrary physical terrain, or L2 write access.

## Two engineering failures to resolve

1. **Gravity.** Reusing the [7S law](ORION__REPORT__BOUND_FIELD__v1.0__2026-12-14.md) gives 0.266 g downward at command and 0.580 g upward under the central walker. At the forward floor rim the field pulls 0.173 g up and 0.072 g inward. A solid surface cannot press a person down from below. Reject that prescription for this geometry. Test a common downward gradient through the occupied space with transition outside, including the effects on adjacent decks. No independent gravity generators are assumed.
2. **Atmosphere and escape.** Unsuited access in one open chamber connects roughly 904,779 m³ before displacement. At an illustrative 1.2 kg/m³ the initial gas inventory alone approaches 1,086 tonnes. A smaller enclosed occupied region would introduce optical and pressure boundaries. Resolve this with station engineering before reusing earlier gallery budgets. Separate entries serve separate levels. Loss of either leaves that level without a demonstrated alternate exit. Test isolation, independent lighting, local refuge and assisted return from each level.

## Reproduction

    python tools/ORION__ANALYSIS__BRIDGE_AND_FLOOR__v1.0__2026-12-15.py
    ORION_7U_BROWSER=/path/to/chromium python tests/ORION__TEST__BRIDGE_AND_FLOOR__v1.0__2026-12-15.py

The first command updates the JSON and embedded section data. The browser test requires Playwright. Twelve geometric cases compare deck corners, floor underside, approach centreline lengths, central-section sightlines and prescribed acceleration. The drawing is a design instrument. It performs no optical rendering of GUMAS, live crew simulation, structural qualification or deployment. Previous models remain historical comparisons.
