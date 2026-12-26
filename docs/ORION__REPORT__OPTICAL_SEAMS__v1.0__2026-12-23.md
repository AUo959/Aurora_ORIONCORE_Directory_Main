# Orion 10I | Continuity across an optical seam

L1 review • 23 December 2026 • [10H #398](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/398) at d5462a5e3bd7dabf864f43f0f94254bb28d2bd22 • [Interactive viewer](ORION__MODEL__OPTICAL_SEAMS__v1.0__2026-12-23.html) • [Results](../catalog/ORION__RESULTS__OPTICAL_SEAMS__v1.0__2026-12-23.json) • [Analysis](../tools/ORION__ANALYSIS__OPTICAL_SEAMS__v1.0__2026-12-23.py)

**Bench-test a removable edge relay and an independently driven strip in parallel.** Both close the nominal geometric gap under ideal assumptions. Neither preserves the entire field after losing one cassette. Require a spatial scan in addition to moving witnesses. Do not authorize a scientific observation from this trial.

## Two cassettes and four moving eyes

[10H](ORION__REPORT__CASSETTE_BAY__v1.0__2026-12-23.md) supplies the 976 mm face, 1 m pitch and thermal proxy. Recenter a 24 mm joint on the [7Y](ORION__REPORT__HOLOPHOTONICS__v1.0__2026-12-15.md) second walker's shell source. Use 7Y's spherical intersection, one fixed landmark and two synthetic walkers at y = −50.4 m. A moves at x = 10, z = 3 + 0.16(t−1). B moves at x = 8, z = 4.2 − 0.18(t−0.8). Each eye offsets z by ±32 mm. Sample 180 frames over two seconds at 90 Hz. No crew tracking or live observations.

All rays lie on one horizontal section. The independent grid checks 601 points across ±30 mm at 0.1 mm pitch. The viewer shows required source positions, not a rendered simulation. Two-sided overlap assumes a physical exit aperture capable of providing the required direction. Software alone cannot make light emerge from an opaque frame.

|Trial treatment|Aligned missing rays / 720|With right edge shifted 5 mm|Missing scan points after shift|Missing rays with right unit off|
|---|---:|---:|---:|---:|
|Bare|20|26|289|334|
|10 mm extension on each side|4|8|89|326|
|14 mm extension on each side|0|0|9|322|
|Separate 30 mm strip|0|4|19|312|

Each of the 20 bare-edge misses leaves one eye without its partner's view. The 14 mm relays overlap by 4 mm when aligned. A 5 mm effective displacement opens the interval (2, 3) mm. The moving paths skip it entirely. The strip overlaps each side by 3 mm and a 5 mm shift leaves 2 mm open. The shift is an independent optical stress case, not predicted thermal expansion. Every failed-right trial has at least one missing ray in all 180 frames. Never substitute another eye's sample.

## Engineering options

- Relay the two edges through removable optics on the frame. Test throughput, angular range, phase, stray reflections and whether the elements obstruct rear withdrawal. Keep both sides independently isolatable.
- Drive a separate strip from the common scene revision and presentation clock. Give it a surveyed pose and its own fault status. Verify thermal load and how a technician can remove it without disturbing both carriers.
- For mutually incoherent outputs with linear intensity mixing, complementary weights avoid summing two full intensities. At 50% weighting the corrected hot case gives 0.927% brightness bias and 0.416 arcmin centroid bias. The two underlying directions remain 0.832 arcmin apart. This is no proof against ghosting. No coherent blend is evaluated.

## Thermal and calibration sensitivity

One carrier warms by 40(1−exp(−minutes/30)) K over 120 minutes while its neighbor is held fixed. Apply 10H expansion over half a face and bow at one tenth of the temperature rise through the backing. Treat both as co-directed displacement for sensitivity only. Assume per kelvin 0.2 percentage points of brightness mismatch, 0.1 percentage points of channel imbalance and 0.002 D focus error. Channel imbalance is a color proxy. No spectrum or wavefront was measured.

The proposed correction test assumes ideal sensing and independently clips correction at 6 and 3 percentage points, 0.06 D, 1 ms and 0.5 mm. Convert remaining displacement plus skew for a 1 m/s feature at 5 m to angular error. Thermal trials and coverage tests are independent.

|At 120 minutes|Brightness %|Channel %|Focus D|Skew ms|Direction arcmin|
|---|---:|---:|---:|---:|---:|
|Raw|7.85|3.93|0.079|2|1.86|
|Corrected|1.85|0.93|0.019|1|0.83|
|One frame late, corrected|1.85|0.93|0.019|10.11|7.10|
|Preview trial ceiling|10|5|0.10|11.12|5|
|Research trial ceiling|2|1|0.02|1|1|

These ceilings are design probes, not perceptual standards or scientific certification. Raw drift meets only the illustrative preview budget. Corrected drift remains inside both budgets at the 121 sampled minutes. One-frame delay fails both at the final sample. Stale calibration always withholds approval. No correction credits missing geometry, occluded data or absent emitters.

## Proposed acceptance procedure

Survey the aperture against known references, measure per-direction brightness and color, compare binocular focus and clock alignment, then repeat at temperature and after reseating. Block release on missing evidence. For recreational preview, restrict movement to verified coverage and clearly indicate degraded regions. For research, attach the calibration revision, masks and residuals to the observation. Preserve a distinction between a physical fault and a simulated absence. Suspend affected views and any traversal dependent on them.

Next test a four-cassette corner with vertical and diagonal motion, full pupils, finite angular output and a floor-to-bridge sightline. Resolve optical throughput and mounting interference before choosing a seam. No installation, canon promotion or deployment.

Use Python with the 10H dependencies. The analysis refreshes embedded viewer data and the results file.

    python tools/ORION__ANALYSIS__OPTICAL_SEAMS__v1.0__2026-12-23.py
    python tests/ORION__TEST__OPTICAL_SEAMS__v1.0__2026-12-23.py
