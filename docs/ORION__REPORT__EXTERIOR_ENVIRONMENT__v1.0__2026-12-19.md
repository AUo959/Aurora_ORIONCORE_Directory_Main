# Orion L1 • 9Y | Exterior environment

Design trial, 19 December 2026. Based on [9X](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/322) at 8406744f268a59911daba259eafbc870f60f6006. No changes to canon, flight rules or live state.

## What the designers should draw

Keep the radiating belt visually continuous except at the two opposed transfer terminals. Trial a pale, high infrared emissivity finish with measured end-of-life solar absorptance at or below 0.25. Reserve removable cladding, sector numbers, handholds and shielded local work lights for the end faces and terminal shoulders. Keep markings off active thermal surfaces. Put alignment cues on the stationary berth frames so a pilot can distinguish them from moving sector marks. Keep light out of residential sightlines and the Observatory approaches. Photometry, actual coatings and attachments remain open.

Keep the narrow space between Lacewing and the MCP bay visibly empty. Do not draw permanent service platforms there until the bay sweep is resolved. Preserve the full Observatory sphere and separate entry routes. This study changes no interior projection geometry.

## One turn at 2 rpm

The 9X area after terminal exclusions is 2,037.43 m². Holding all of it at 300 K gives 413.37 W/m² emission. The inherited 517.62 kW includes wheel load, its share of transfer loss and 60 occupants. Break-even absorbed flux is 159.3 W/m² on average across the area. The calculation replaces the earlier uniform incident allowance. It reproduces the earlier margin when given 80 W/m².

|Sun angle from +X|Absorptance|Minimum kW|Mean kW|Maximum kW|
|---|---:|---:|---:|---:|
|60°|0.40|−18.74|4.03|19.36|
|90°|0.40|−69.39|−43.27|−25.85|
|90°|0.25|72.40|89.12|100.70|
|90°|0.12|195.28|203.86|210.37|

At 60° the adverse finish can recover over a turn if heat can move and be stored quickly enough. At 90° it accumulates about 1.30 MJ every 30 seconds. Storage alone cannot sustain that watch. Even the 0.25 case reaches 361 W/m² locally, leaving only about 53 W/m² there for internal heat. Whole-wheel surplus assumes redistribution.

For a trial 285 K source and 300 K sink the ideal cooling COP is 19. At an assumed COP of 5, lifting all 517.62 kW would require 103.52 kW of local work. The 43.58 kW watch reserve through 96% transfer permits at most 209.18 kW of cold load at that COP before auxiliaries. Pump work also heats the radiator. Separate warm equipment returns from genuinely cold loads before sizing the lift.

## Geometry and limits

- Sample 360 fixed azimuths and rotate the two 14.8 m masks in one-degree steps. Normalize to the exact 9X area. Sun lies in XZ toward +Z at 15° intervals. Use [NASA mean solar irradiance](https://nssdc.gsfc.nasa.gov/planetary/factsheet/earthfact.html) of 1,361 W/m². These are attitude trials with one solar azimuth. No orbit history, eclipse, reflected light, local terminal lips or finite panel width.
- Outward rays from R + 0.36 m increase transverse distance. Neither the 60 m sphere at X = 90 m nor the inner hot banks can intercept them. The forward side at X = 6 m and radius 65.8 m has 131 of 360 rays shadowed at 15°. An axial forward view misses the sphere by 5.8 m, while a 10° inward sightline intersects it. An illustrative sector 2 aft lounge ray meets modeled hardware for 140 of 360 samples, about 11.7 seconds per turn. A sightline is a single direction through a hypothetical opening.
- Use the 9X ship dimensions and oriented envelopes for five ships, MCP, wings and three cold banks. First-hit diffuse infrared uses 290, 330 and 300 K respectively for hulls, wings and banks, with 0.9 emissivity and 0.9 receiver absorptivity. At 1,024 cosine-weighted rays per position the least open fraction is 96.1%. Doubling from 512 changes wheel mean incident infrared by at most 0.23 W/m² across phases. This measures sampling sensitivity only. Omitted hardware, secondary reflections and mutual temperature changes remain unresolved.
- A fixed +X wing trial samples 140 equal tiles. The sphere and berth envelopes leave a cosine-weighted illumination index of 0.607 at axial Sun and zero at broadside. The index omits wheel and hub shadows and grants no electrical credit. A complete array model needs articulation limits and string topology.
- Extrude each ship envelope 100 m radially with symmetric padding. Test transverse separating axes against stationary neighbors and axial separation from wheel and wings. The reported gap is a separating-axis measure. At 2 m padding the closest is Lacewing at 2.07 m. At 6 m it overlaps MCP by 1.93 m on the best axis. Test one movement at a time. No plume, attitude errors, open doors, tools or simultaneous traffic were modeled. Hold wide maintenance arrangements for a separate sweep.

## Reproduce and continue

Run from repository root with Python and NumPy.

    python tools/ORION__ANALYSIS__EXTERIOR_ENVIRONMENT__v1.0__2026-12-19.py
    python tests/ORION__TEST__EXTERIOR_ENVIRONMENT__v1.0__2026-12-19.py

Open the generated HTML offline. Catalog margin arrays give minimum, mean and maximum kW followed by peak absorbed W/m². The browser uses rounded fluxes. These are numerical fixtures without independent crew actors.

For 9Z, test a segmented coolant loop over repeated turns. Sweep cold-load fraction, thermal capacity, transport delay and pump outages against the 9X watch reserve. Require bounded temperatures and recovery after a full cycle before accepting a finish. Carry the Lacewing service envelope and wing obstruction model as separate open checks.
