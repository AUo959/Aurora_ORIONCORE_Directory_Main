# Orion 7Y | One arch, three viewpoints

15 December 2026 · Offline engineering study on [7X](ORION__REPORT__GROUP_TRAVEL_AND_TRANSFER__v1.0__2026-12-15.md) revision 874e7f19a3e7fa19b1c56dba61b4bb169c46ac6e

[Interactive optical sections](ORION__MODEL__HOLOPHOTONICS__v1.0__2026-12-15.html) · [Cases](../catalog/ORION__RESULTS__HOLOPHOTONICS__v1.0__2026-12-15.json) · [Physical design](ORION__REGISTER__PHYSICAL_DESIGN__v3.9__2026-12-15.md) · [Requirements](ORION__REGISTER__WHAT_MUST_BE_TRUE__v3.9__2026-12-15.md)

**Treat the Nullplane as part of the optical boundary.** In the test below a working shell can supply both walkers while leaving the bridge unable to see their landmark. The missing ray originates underfoot. Keep the bridge open and test one floor sector before committing to a complete spherical installation.

## Evidence and scope

The [register](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/ORION_STATION_TECHNICAL_REGISTER_v2.6.json#L587-L616) specifies a 120 m holophotonic sphere, Triplex, a variable Nullplane and twelve-channel Sentari synthesis. The [event appendix](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/NARRATIVE_CYCLE_01_REFLECTION_EVENT.md#L454-L467) records solid mode, lighting changes and 0.9 g. The individual channels and optical mechanism remain open. The [L3 framework](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/CODEX_PHASE6_L2_L3_SYSTEMS_COMPLETE.md#L248) shares a name. This grants no sensing, emotion control or cross-layer authority.

## How a selected voyage becomes light

1. Senior staff select the authorized revision, tick, subject, scale and coordinate frame. Keep the Triplex boundary. A read-only adapter would issue immutable references to geometry, motion, material, illumination and any sensory fields actually present. Reject missing state. Only the synthetic 7X reader is used here.
2. Share reconstructed geometry across overlapping viewing regions. Keep a coarse background only where supported. Resolve nearer surfaces, shadows and reflected paths separately for each direction. A clipped foreground object cannot be replaced with its background without recording the loss of fidelity. On a stale update keep the last identified frame or fade the affected layer with an explicit station cue.
3. Distribute time-stamped scene changes to sector processors. Each sector would synthesize outgoing directions locally. A candidate tile combines a controlled light source, directional illumination, phase and amplitude modulation, relay optics, an output aperture, calibration references and a cooled backplate. Baffle stray paths. Retain a separate physical pressure barrier and fixed edge illumination. No central screen.
4. For a point between a source and a viewer, light converges at the apparent point then diverges toward the eye. For a point apparently beyond an aperture, deliver the divergent wavefront that would have arrived from farther away. Direction alone supplies parallax. Correct focus requires structure across the pupil. A point cannot be viewed from all directions using one beam. An object that looks suspended has no material surface.
5. Register sectors to a common clock and surveyed station coordinates. A common timestamp alone cannot align optical phase. Keep coherent synthesis within separately calibrated apertures unless cross-sector phase stability is demonstrated. Test overlapping apertures for brightness steps, color, speckle, focus errors and ghost views. The field must cover moving observers without requiring identification or recording. Fixed viewing cells are the design trial. Six sampled rays cannot establish continuous coverage.

[MIT's tensor-display prototype](https://dspace.mit.edu/entities/publication/41e7f033-537c-4a08-86a5-d4d10d0b2562) demonstrates a precedent for compressed directional synthesis. [Holographic display research](https://pmc.ncbi.nlm.nih.gov/articles/PMC8208705/) informs the separate wavefront problem. Neither establishes this scale. As a sampling check, a simple phase array steering green light at 550 nm to ±30° needs pitch at most λ/(2 sin 30°) = 550 nm to sample that phase ramp without aliasing. Uniformly covering 46,759 m² at that square pitch implies about 1.55 × 10¹⁷ sites before color. This illustrative direct architecture is a poor starting point. Test coarse directional steering with local fine modulators. Optical throughput, thermal distortion, exposure limits and actual address count remain unknown.

## An optical path that ends in the floor

Use metres relative to the chamber centre, y up. The 7V floor is at −52 m. Select a feature 1.6 m above the floor on the 7X arch at (15, −50.4, 0). For each eye continue the sightline through the target and intersect the first physical optical surface. The rail clears the 7U barrier at this bearing. Other hardware and bystanders are excluded.

| Eye position | Bearing from +x | Range | First required aperture |
|---|---:|---:|---|
| A (10, −50.4, −3) | +30.96° | 5.831 m | Shell (31.09, −50.4, +9.65) |
| B (10, −50.4, +3) | −30.96° | 5.831 m | Shell (31.09, −50.4, −9.65) |
| Forward rail (−36.2, 1.6, 0) | 0°, elevation −45.44° | 72.976 m | Floor (16.575, −52, 0) |

The display must present a focus demand of about 0.1715 dioptres to each walker and 0.0137 to the rail. Left and right samples use ±32 mm station z offsets as a fixture. All six rays intersect the same feature. The rail is a vantage point, not the command seat. The additional 62 centre rays along the 7X split path require shell apertures at this particular eye and target height. Five are blocked by the virtual obstacle.

**Occlusion and reflections.** A virtual sphere of radius 0.45 m at (12.5, −50.4, −1.5) hides the direct point from A only. A virtual mirror at z = 6 m still gives A a clear reflected path of 15.81 m and B one of 10.30 m. Reflect the target across the plane, intersect each line and test both legs. For a point light at (12.5, −46, −1.5), one floor sample below the sphere lies in shadow and another 2.5 m away is lit. These are ideal geometry checks. They do not reproduce measured materials. A virtual occluder can withhold generated light. It cannot remove uncontrolled real illumination or make physical crew transparent.

**Failure.** Disable the floor aperture. With the obstacle present, A still has the virtual occlusion, B retains the direct shell ray and the bridge loses its direct point. Keep that view explicitly unavailable. A second test places a target at (10, −55, 3) below B. The optical path reaches the floor before reaching the represented point. The tile must synthesize depth beyond its surface. Neither case proves that a load-bearing, scratched or covered tile can do this. A real boot blocks the path. Test aperture redundancy around occupied areas, preserve crew silhouettes and never hide the actual perimeter. Treat kinetic mode as a separate calibration problem because moving apertures change the ray geometry.

## Proposed Sentari interface for review

These twelve logical outputs are a design proposal. No individual assignment has been recovered. The station operators and canon owner must reconcile the channel map before wiring hardware. Multiple lanes may share an actuator. Every lane carries source revision, tick, output time, validity, authorized mapping and expiry. Unknown values remain unavailable. No real collision, pressure change or gravity command follows directly from L2.

| Lane | Input and proposed physical output | Limit or failure state |
|---|---|---|
| 1 | Geometry and radiance to directional light | Invalidate missing rays |
| 2 | Surface depth to wavefront focus | Flag flat or degraded depth |
| 3 | Environmental illumination to ambient fixtures | Preserve real route cues |
| 4 | Located acoustic sources to directional speakers | Require propagation data or label approximation |
| 5 | Acoustic enclosure to reverberation synthesis | Suppress unsupported ambience |
| 6 | Selected data to explicit analytical sonification | Optional and identified, including vacuum scenes |
| 7 | Contact events to local vibration | Only with approved hardware and consent |
| 8 | Terrain texture to a stationary tactile patch | Neutral surface on missing material |
| 9 | Locomotion request to bounded floor motion | Locked in this trial |
| 10 | Simulated airflow to local air movement | Life support takes priority |
| 11 | Thermal scene to bounded local warmth | No atmosphere setpoint changes |
| 12 | Chosen viewpoint motion to synchronized motion cues | Visual reference only until qualified |

Use a common presentation clock. At an illustrative 343 m/s, a 73 m direct acoustic path takes 213 ms, roughly 19 frames at 90 Hz. A floor speaker alone cannot supply an immediate local cue at the bridge. Separate the delay intended by the represented event from the path to each real listener. Use synchronized local reproduction where possible and explicitly mark an analytical sound. No assumption of independent sound zones in an open sphere. Test cross-talk. Real station alarms and stop controls remain independent. No background monitoring is needed for this study.

## What the electrical budget permits

Reuse [7N](ORION__REPORT__OBSERVATORY_PHYSICS__v1.0__2026-12-14.md) equivalent spherical samples 4π/θ², θ in radians. At one arcminute each equivalent view has 148.5 million samples. At 90 Hz and 24 bits, six views imply 1.925 Tb/s before overhead. These are reference raster equivalents, neither measured network traffic nor a bound on physical wavefront synthesis. A six-view system alone would not serve an unrestricted moving group.

For V equivalent views use samples/s = V × 90 × 4π/θ². Multiply by trial energy per sample. Add independent surface electricity across the full shell and 44 m disk. The area includes the shell below the disk as installed reserve. Replace [7Q](ORION__REPORT__ENERGY_DEMAND__v1.0__2026-12-14.md) rendering and gallery allocations once, leaving 17.154 MW. Feed each total back through its two-pair cooling model at 40% conversion efficiency. The trial assigns all electrical power to local dissipation before conversion losses. No unpriced gravity, kinetic, extra sensory, optical calibration or auxiliary hardware is certified by the result.

| Views at 1 arcminute | Synthesis at 1 nJ/sample | Surface at 15 W/m² | Station | Cold margin | Hot margin |
|---:|---:|---:|---:|---:|---:|
| 6 | 80 W | 701 kW | 17.855 MW | +0.377 MW | +7.886 MW |
| 6,000 | 80.2 kW | 701 kW | 17.936 MW | +0.285 MW | +7.777 MW |
| 6,000,000 | 80.196 MW | 701 kW | 98.051 MW | −91.848 MW | −100.379 MW |

Of 54 combinations of three view counts, three angular pitches, three surface loads and two sample costs, 22 pass both cooling checks and 21 fit the 18 MW allocation. This is a sensitivity grid with no probability weights. With synthesis set to zero, the 18 MW allocation allows only 846 kW across the boundary, about 18.1 W/m². At 25 W/m² the surfaces alone exceed that budget. Surface electricity cannot establish brightness without optical efficiency and accepted angular coverage. No evidence links this installation to the full 1.2 GW rating.

## Reuse across Orion

The strongest common investment is precise optical steering, calibration, time distribution and computation near each aperture. A constrained [Constancy briefing](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/fleet/ORF-01_CONSTANCY.json#L104-L115) and a proposed Liora alcove could reuse smaller presentation modules. The [Surveyor uplink](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/fleet/ORP-1_ALPHA_SURVEYOR.json#L176-L180) and [drone lidar](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/fleet/ORD_SERIES.json#L96) are plausible users of related pointing and timing techniques. Shared hardware lineage is unverified. Aurora could coordinate authorized revision selection and provenance. No new intelligence, authority, propulsion or gravity mechanism follows from these optics.

## Reproduce and decide

    python tools/ORION__ANALYSIS__HOLOPHOTONICS__v1.0__2026-12-15.py
    ORION_7Y_BROWSER=/path/to/chromium python tests/ORION__TEST__HOLOPHOTONICS__v1.0__2026-12-15.py

The analysis regenerates [data](../catalog/ORION__RESULTS__HOLOPHOTONICS__v1.0__2026-12-15.json) and the embedded viewer cases. Browser tests require Playwright. Offline synthetic points only. No live actors, wave-optics solver, deployment or canon edits. Next build a scaled sector experiment with a floor seam, two lateral pupils and an elevated third station. Measure focus versus commanded depth, angular cross-talk, latency, occlusion under a covered tile, power per delivered view and watts per surface area. Those measurements decide whether the architecture merits expansion.
