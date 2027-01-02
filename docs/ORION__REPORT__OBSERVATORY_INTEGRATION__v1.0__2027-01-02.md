# Orion 10V | Integrated Observatory section

L1 proposal · 2 January 2027 · [Interactive section](ORION__MODEL__OBSERVATORY_INTEGRATION__v1.0__2027-01-02.html) · [Results](../catalog/ORION__RESULTS__OBSERVATORY_INTEGRATION__v1.0__2027-01-02.json)

**Preserve the open sphere, elevated research dais and independent walking level. Hold engineering acceptance.** A common exit can geometrically serve both levels, but an occupied sightline, a shared tray or a clock fault can defeat that arrangement. The remaining power allowance is too small to commit to production.

## Basis and boundaries

Main 3facf0cba84fec31456b745e795d84e0dfaaebe8. [9X](ORION__REPORT__INTEGRATED_ORION__v1.0__2026-12-19.md) supplies the current layout and lower entry correction. [7U/V-era deck study](ORION__REPORT__BRIDGE_AND_FLOOR__v1.0__2026-12-15.md) supplies the candidate deck and rail. [10P](ORION__REPORT__DUAL_FLOOR__v1.0__2026-12-26.md) supplies 7Y intersection and energy functions. Two current-first write traces are frozen from [10U #483](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/483) at 0e52de086bc013d1d553f5c902606982ecb26867, results blob 404f7cc59c8e5409591bb3e2d6bd5e2500e94866. Sum current writes and moves per frame. The draft is evidence only, with no execution dependency.

The immersive 120 m chamber and Pilot's two entry experiences anchor the design. The following dimensions, field technology and operating rules remain proposals. No live station, GUMAS or crew sessions were used.

## 1–3 · Section through the station

The observatory occupies the forward end of the approximately 485 m proposed assembly. Local x points forward, y up. Add 90 m to x for station coordinates. The habitat rotates separately. Keep the chamber stationary, the volume open and station command in the trunk. The dais supports research voyages. No central screen. An accepted mechanism for the proposed gravity field remains missing.

| Interface | Retain for review | Still required |
|---|---|---|
| Shell | 60 m optical radius, curved exit, rear-service equipment, independent pressure structure | Global tessellation, stays, penetrations, pressure and protection |
| Upper level | y = 0, x −48 to −36, z ±8, 12 m aft access, centre command position, paired side consoles | Collar to lobby, vibration and support loads, accessible clear view |
| Lower level | y = −52, disk radius 22 m with active radius 20 m, supported laminate above removable optics | Load qualification, ribs, traction, two-channel combination |
| Lower entrances | One 3 m wide, 0.3 m thick slab per end, 8.93 m each including 1 m overlap | Overlap joint, exterior radial connection, pressure collars, refuge and gravity transition |
| Access outside | Retain the 30° offset approach for review | Resolve support interference and landing. Neither route earns evacuation credit |

The optical volume includes the floor and bridge. Do not add separate cabin volumes for these spaces. The interactive section uses one scale for the main geometry and an enlarged floor inset. Portal paths, icons and equipment thicknesses are schematic.

## 4 · Two directions from the same hardware

The bridge eye at (−36.2, 1.6, 0) targets (15, −50.4, 0). The trace ends on the floor at x = 16.5754 m. A vertical near ray and a near ray from 0.6 m farther forward through its halfway point both end there. This tests one exit in the active area, with independent near and far directions. It does not demonstrate emission or optical isolation.

An opaque centreline cylinder of radius 0.25 m and height 1.8 m blocks the bridge ray when its centre lies between x = 14.553 and 16.825 m. At +0.6 m from the exit the cylinder clears it. The near eye is a geometric probe only. The cylinder describes obstruction of the far channel. Do not move a walker to preserve an observation. Flag the blocked direction, use a verified alternative viewpoint or defer that measurement.

An opaque 1.1 m bow rail clears the 1.6 m eye ray by 297 mm. A 1.2 m eye aimed at the same exit falls 102 mm below the rail top. Test an optically clear load-bearing barrier and accessible viewing positions. Structural protection cannot be removed to make the view work.

## 5–6 · Reconstruction and distributed control

Keep approved observation revision, shared geometry, per-direction colour and depth, and output validity distinct. Use a common presentation timestamp with independent optical verification. Prepare a second buffer before switching a global revision. Two 24-bit RGB buffers for 45,360 trial slots take 272,160 bytes before depth, addresses, timing and validity. This local count does not size station memory. A current slot may still represent a wrong surface.

10U supplies 28,379 and 30,096 post-fill writes for ordinary and disrupted 91-frame traces. Its disrupted run still recorded 1,565 missing and 2,180 incorrect samples. The replay here prices those traces against the existing bridge allowance. Geometry, service gates and energy are separate checks, without an end-to-end dynamic light-field solution.

## 7 · Electrical and thermal ledger

10P retains 15 W/m² surface load, shell synthesis, a continuously refreshed bridge channel and a 10 pJ near write cost. Avoid counting the bridge twice. Apply one initial fill plus the measured trace over 91 frames. Test additional floor electronics across 1,520.53 m².

| Added W/m² | Ordinary MW | Disrupted MW | Disrupted cold margin MW |
|---:|---:|---:|---:|
| 0 | 17.99174 | 17.99225 | 0.220 |
| 2 | 17.99478 | 17.99529 | 0.216 |
| 5 | 17.99934 | 17.99985 | 0.211 |
| 10 | 18.00695 | 18.00745 | 0.202 |

At 5 W/m² only 151 W remains in the disrupted allocation. Average break-even is 5.10 W/m² additional. The inherited hot margin stays above 7.6 MW. At 10 W/m², 24 of 90 disrupted transitions exceed 18 MW even excluding startup. The JSON peak is post-fill only. A full fill at a one-frame rate implies 19.186 MW without extras. Stage startup and price buffering explicitly. These are equivalent load estimates, not measured peaks. Generation nameplate cannot establish usable distribution, local cooling or heat rejection. Pumps, calibration, steering, backup supply and actual memory traffic remain unpriced.

## 8–9 · Service and abnormal operation

[10H](ORION__REPORT__CASSETTE_BAY__v1.0__2026-12-23.md) supplies a candidate local rear bay. Keep the shell cassette behind fixed exits, a separate underfloor tray below load-bearing supports and isolated fluid/electric branches. Ideal vertical depths are 8.00 m at centre, 4.57 m at active edge and 3.82 m at rim. Subtract stays, access and shell clearance before claiming space. Engineering must qualify carriage, capture, isolation and recovery. [10E](ORION__REPORT__ROBOTIC_WORKFORCE__v1.0__2026-12-22.md) allows investigation of Gamma exterior inspection subject to authorization and availability. No interior handling or staffing credit.

The 14-frame fault fixtures deliberately set availability at frames 42–55. A near or far driver loss masks that channel, obstruction masks the affected bridge direction, and shared tray or timing loss masks both. Independent route cues remain assumed except in the combined blackout test. In that test hold affected use and defer movement to station safety personnel. Preserve physical rails, tactile cues, both lower routes and independent lighting. Restored flags are simulated inputs, not proof of safe recovery. Require measured darkness, sound structure, route verification and synchronized images before release. These fixtures confer no command authority or safety approval.

## 10 · Development sequence and 10W

1. Survey the full-scale rail, deck, collar and support mock-up at multiple eye heights. Trace unobstructed and occupied paths including both entries.
2. Bench-test one supported transparent floor intersection under simultaneous near and bridge output. Measure spill, angular fidelity, thermal drift and interrupted service.
3. Meter drivers, storage, steering and heat transport under separate motion and supply disturbances. Require a revised allocation if overhead exceeds the measured margin.
4. Close gravity, pressure, route and emergency requirements before occupied testing. Keep the design registers provisional.

For 10W prioritize the bridge sightline and accessible approach survey. Map the floor area visible from command, side consoles and bow across multiple heights. Separate deck blockage, rail blockage and ordinary physical occupancy. Retain genuine occlusion in the research record.

Run python tools/ORION__ANALYSIS__OBSERVATORY_INTEGRATION__v1.0__2027-01-02.py followed by python tests/ORION__TEST__OBSERVATORY_INTEGRATION__v1.0__2027-01-02.py. No deployment or canon changes.
