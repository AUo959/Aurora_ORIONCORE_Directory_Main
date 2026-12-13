# Orion 7F | Interactive station geometry

[Download the standalone model](ORION__MODEL__STATION_3D__v1.0__2026-12-13.html) · [Physical register](ORION__REGISTER__PHYSICAL_DESIGN__v2.0__2026-12-13.md) · [Operating register](ORION__REGISTER__WHAT_MUST_BE_TRUE__v2.0__2026-12-13.md)

Use GitHub's download raw file option and open the HTML locally in a current browser with JavaScript enabled. Everything runs in memory. No installation, data service, network requests, tracking or live control. Base revision 4ba35abfc90e9be657649a730145f010c6b4414a.

## Three experiments

1. Choose **Arena** to expose the central gallery and two access tubes. Change diameter from 120 to 140 m. At fixed center x = 90 m the sphere now intrudes 10 m into the fixed trunk. The model keeps the tubes fixed so an attachment problem stays visible. The Observatory cannot grow independently of the watch route.
2. Reset and select **Docks**. Set working margin to 3 m. The expanded Lacewing envelope intersects Pioneer and the reserved hangar box. Switch dock order to **Trial B**. Both overlaps disappear. The separate worst-case sector test still reports −0.73 m. It assumes the largest hull could occupy any sector. Neither test knows a certified berth number.
3. Reset and select **Wheel**. Run 2 rpm for a 30-second revolution. Switch width to 24 m. The earlier band study gives 168 cabin pitches, 38,816 m³ of planned interior and 16.8 m axial clearance to the expanded Pioneer box at the default margin. New supports, staffing and services are unpriced. Use **Decks** to examine the stationary rooms and proposed bypass.

Drag to orbit, Shift-drag to pan, scroll to zoom or use the zoom buttons. Arrow keys and plus/minus work with focus on the model. Click a solid or use Inspect for its source status. Presets reset framing and visible layers while retaining dimensions. Cutaway removes the front hemisphere in the reference Arena orientation and exposes sector markers. Transparent changes the sphere and wheel surfaces plus room blocks. Reset restores the complete reference. The model starts paused.

## Reading the model

Mint identifies recorded features and hull dimensions. Amber identifies design proposals. Violet flags unresolved forms. A recorded feature can have a proposed position. The Observatory, for example, has a recorded 120 m diameter and an assumed center. The violet shield and reactor cylinders reserve space only. Light and dark panel seams aid orientation. Sector ticks indicate cabin pitches on a representative face, not detailed interiors. The geometric viewer uses orthographic projection and depth-sorted polygons. Overlapping surfaces can draw out of order. Numerical checks use model coordinates independently of display order and visibility.

Source chain from the [station layout](ORION__REPORT__PHYSICAL_STATION__v1.0__2026-12-13.md), [shuttle study](ORION__REPORT__SHUTTLE_COMPLEX__v1.0__2026-12-13.md) and [volume ledger](ORION__REPORT__VOLUME_BUDGET__v1.0__2026-12-13.md). The 425 m reference span includes a 30 m plant reservation at the aft end. Its slider translates the three radiator banks with it. Each is 150 m long, with two nominal emitting faces. Panel seams, obstruction, hydraulic connections and mutual heating are excluded from the estimate. The 300 K calculation scales the [7D proxy](ORION__REPORT__STATION_SURVIVABILITY__v1.0__2026-12-13.md) by width. Planned room volume is inherited from 7E and changes only with band count. It is not a mesh volume.

## Docking test

All trial hulls are oriented radially at radius 22 m, beam parallel to the station axis, with clearance added to every face. The hangar at 270° is an empty Pioneer-sized work allocation. Slots are angles in the model, never bay IDs.

| Slot order in degrees | Helios | Liora | Archimedes | Pioneer | Lacewing | Hangar |
|---|---:|---:|---:|---:|---:|---:|
| Reference | 0 | 45 | 90 | 180 | 225 | 270 |
| Trial B | 225 | 45 | 90 | 180 | 0 | 270 |

Test all 15 pairs of oriented prisms. Each pair shares an axial direction, so checking axial intervals followed by the four radial and tangential face normals suffices. Mere contact is excluded from the overlap count. The separate sector margin uses (22 − clearance) × tan(22.5°) − 5.6 − clearance. At 2 m both orders pass the pair test and the reference sector margin is 0.684 m. At 3 m the reference has two intersections and Trial B has none. This result depends on the stowed hull assumptions. No ship has been reassigned.

## Review limits

Only the five ORS hull envelopes are drawn. Constancy, probes, drones, support vessels, proposed tugboats and Wayfarer remain outside the simultaneous fixture. Auxiliary port layouts, doors, collars, external cradle supports, solar wings, Halo structures, antennae and dynamic approach paths are unresolved. The MCP facility and additional 7E rooms remain in the ledger without invented coordinates. The wheel rotates visually. Its full sweep is not a collision simulation. Changes can deliberately disconnect assemblies. The display checks selected axial bounds and dock pairs only. A clear readout does not establish structural fit or operational readiness.

Run python tests/ORION__TEST__STATION_3D__v1.0__2026-12-13.py with Node on PATH. For the interactive test install Python Playwright and set ORION_7F_BROWSER to a Chromium executable. The browser test checks presets, mobile width, layer controls, spin, reset, inspection, margin and occupancy changes. No independent crew sessions, canon mutation or deployment.
