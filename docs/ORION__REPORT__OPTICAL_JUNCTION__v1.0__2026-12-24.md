# 10J | Four optical corners and a missing face

L1 review • 24 December 2026 • [10I #399](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/399) at 27d3a8cffb118dc962f6bf4f456889d39998f713 • [Viewer](ORION__MODEL__OPTICAL_JUNCTION__v1.0__2026-12-24.html) • [Results](../catalog/ORION__RESULTS__OPTICAL_JUNCTION__v1.0__2026-12-24.json) • [Analysis](../tools/ORION__ANALYSIS__OPTICAL_JUNCTION__v1.0__2026-12-24.py)

**Test a removable corner emitter separately from a standby face.** The first fills a nominal joint. The second must put light back across the missing exit surface. Sending the same scene data to a distant cassette cannot restore the same incident direction along a straight, unobstructed ray. A relay could move the effective exit point. Its hardware remains unproven.

## Four-way junction

Place the crossing at 10I's seam origin. [10H](ORION__REPORT__CASSETTE_BAY__v1.0__2026-12-23.md) leaves 12 mm from each axis to each face. The nearest corner is 16.97 mm from the origin. A 14 mm circular extension falls short by 2.97 mm at the centre. Extending the square by 14 mm on both axes requires up to 19.80 mm diagonal reach. These treatments do not have equal optical demands.

|Treatment|Missing rays, intact|Incomplete frames, intact|Missing rays, upper right removed|
|---|---:|---:|---:|
|Straight edge extensions without corner wrap|470|14|15,825|
|Rounded 14 mm relay|50|10|15,493|
|Rounded relay and independent 6 mm radius emitter|0|0|15,435|
|Square extension|0|0|15,435|
|Rounded relay, emitter and ideal standby face|0|0|0|

All except the standby case have incomplete frames throughout the two-second removal trial. The central emitter and square extension also cover all 90,601 grid points in the central 30 mm square at 0.1 mm spacing. This does not establish seamless blending. The switch is evaluated as two steady states. Removal motion, detection latency and switching transients remain untested.

## Moving observers and pupils

At 90 Hz three independent synthetic trajectories view the same 7Y landmark. Local coordinates in metres, time in seconds. Horizontal A follows (10, −50.4, 3 + 0.16(t−1)). Vertical B follows (8, −50.4 + 0.09(t−0.8), 4.2). Diagonal C follows (9, −50.4 + 0.07(t−1.1), 3.6 − 0.13(t−1.1)). These are eye locations, without claims about body clearance. Each pair uses the existing ±32 mm z offsets. Each eye samples 49 points on a 4 mm diameter disk perpendicular to the sightline. The positive sphere intersection is projected onto the tangent axes. All paths stay above the walking floor and inside the local patch.

The 52,920 paths measure geometric availability. Sample counts are not photometric weights. The rounded relay partially clips ten eye-frames while only two centre rays fail. Repeating with 197 points per pupil still finds ten partially clipped eye-frames. Changing pupil diameter to 2 or 6 mm gives six or ten respectively. These are synthetic probes without tracking.

The rays require 57.86°–58.51° relative to local inward normals. A 55° half-angle blocks every path even with square extensions. A 60° trial passes them. This unusually oblique target does not establish station-wide field requirements. Measure angular throughput, brightness, color, focus, phase and polarization at those angles before accepting a design.

## Standby coverage and operating limits

With the upper-right cassette removed, retain the independent centre and add an ideal rectangular output spanning −12 mm to the listed extent on each axis. The overlap assumes optical combination without obstruction. No second projector, power feed or physical panel is credited as installed.

|Positive extent|Missing paths|Incomplete frames|
|---|---:|---:|
|100 mm|12,883|180|
|250 mm|6,326|119|
|500 mm|104|10|
|750 mm|0|0|
|1,000 mm|0|0|

At 500 mm all eye centres pass. The pupils still lose 104 paths. At 750 mm only this particular moving group and target are covered. Do not shrink a permanent replacement on this basis. A credible candidate is a removable, independently powered service optic staged before withdrawal. Check collision with 10H's rear pull, independent timing and cooling, common-mode loss and recalibration. Keep affected views unavailable until measured. Physical traversal requires separate surface integrity.

## Bridge to floor

Reuse [7Y](ORION__REPORT__HOLOPHOTONICS__v1.0__2026-12-15.md) first-intersection logic at the elevated rail. Sweep a landmark at y = −50.4, z = 0 in 0.01 mm x increments from 20.261 to 20.264 m. Use 49 samples per eye in a fixed vertical plane. At x = 20.26269 m, 40 paths reach the 22 m radius floor disk first and 58 continue to the sphere. Thirteen sampled positions require both surfaces. This tiny numerical interval is geometry-specific, not a manufacturing tolerance. The 20 m walking radius is distinct from the 22 m optical disk. The target is virtual.

The floor must remain independently registered to the shell. A physical floor intercept cannot be bypassed by a shell behind it. Check integrated timing across both surfaces and preserve actual barriers, edge markings and occlusion. No invented observations or silent interpolation.

## Reproduction and decision

Run with NumPy and the 10I stack. The viewer displays each eye's closest sampled approach and static scenario totals. The floor slider is a separate rail experiment.

    python tools/ORION__ANALYSIS__OPTICAL_JUNCTION__v1.0__2026-12-24.py
    python tests/ORION__TEST__OPTICAL_JUNCTION__v1.0__2026-12-24.py

Next measure an oblique corner assembly with a finite aperture and a switchable backup. Require measured light distribution across both pupils during switchover before crediting redundancy. Offline design fixtures only. No canon changes, hardware approval or deployment.
