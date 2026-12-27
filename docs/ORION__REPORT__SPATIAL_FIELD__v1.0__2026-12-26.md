# Orion 10R | Two walkers through a persistent field

L1 design evidence · 26 December 2026 · [Inspect the two views](ORION__MODEL__SPATIAL_FIELD__v1.0__2026-12-26.html) · [Numerical results](../catalog/ORION__RESULTS__SPATIAL_FIELD__v1.0__2026-12-26.json)

**A stationary scene needed zero RGB rewrites after initialization in this fixed-address model. It still gave incorrect views between sampled directions.** The next engineering constraint is the density and placement of outgoing rays near occlusion boundaries. The cleanest result concerns reuse of stored values. No claim of optical fidelity or hardware feasibility follows.

## Baseline and scope

Branch from main at 56de93a5d721e367d4b9f4fb8c8824028d47e3ab following the [station checkpoint](ORION__CHECKPOINT__STATION_DESIGN__v1.0__2026-12-26.md). [10Q #442](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/442) motivates the coordinate comparison. It remains independent of this test. [10P](ORION__REPORT__DUAL_FLOOR__v1.0__2026-12-26.md) supplies the conditional load model. All scenes and trajectories are synthetic. No tracking, crew sessions, L2 execution, canon edits or operating changes.

## What remains fixed

Sample a local 1.8 × 1 m patch of the optical boundary at z = 0 on a 36 × 20 grid. This coarse open patch represents only a small part of the immersive surface. It is not an interior screen. Rays indexed by exit position and viewing-plane coordinates at z = −2 m determine a three-dimensional path. At depth z, sample x + z(x − eye_x)/2 and similarly for y. The nearest surface is a glossy disk of radius 0.29 m at z = 1 m or a textured wall at z = 5 m. A directional specular term depends on horizontal slope. This is an analytic material, not a traced reflection or accommodation model.

Populate all outgoing directions across a 1.6 × 0.08 m viewing strip in advance. The field generator receives no walker positions. Evaluate two eye pairs separated by 64 mm, walking apart from ±0.24 to ±0.72 m over one second at 90 Hz. Opposite vertical excursions reach 35 mm. Each eye samples the nearest stored direction for every exit. Compare separately against the exact continuous ray at that eye. Observers have no simulated bodies, shadows or ability to disturb the scene. The two-eye simulation measures geometric parallax, not pupil coverage. No real-time localization is needed for the fixed table. Delivering the correct directions physically remains open.

## Motion and newly revealed surfaces

Across both walkers and both eyes, 248,694 of 259,200 successive exact RGB comparisons changed (95.95%). These are exit-indexed samples of a strongly textured scene. They are not the camera pixels from 10Q. Both walkers read 262,080 samples including the first frame. Recomputing the same field without observer inputs gives identical stored values. Zero motion-driven writes follows from that design. The testable question is what quality the finite field buys.

| Direction grid at 2 m | Stored RGB rays | Wrong surface / 262,080 | Missed reveals / 100 | Mean absolute channel error / 255 |
|---|---:|---:|---:|---:|
| 160 × 40 mm | 23,760 | 1,508 | 70 | 10.69 |
| 80 × 40 mm | 45,360 | 800 | 44 | 6.40 |
| 40 × 40 mm | 88,560 | 550 | 38 | 4.40 |
| 20 × 40 mm | 174,960 | 438 | 38 | 3.54 |
| 10 × 40 mm | 347,760 | 370 | 32 | 3.13 |
| 10 × 10 mm | 1,043,280 | 168 | 30 | 1.17 |

A reveal is one sampled ray changing from disk to background in the reference. A miss still reports the disk at that instant. The finest grid's low average error hides 30 missed reveals. Exact RGB matches are reported separately in the results. Storage grows from 136,080 bytes at 80 × 40 mm to 3,129,840 bytes at 10 × 10 mm before addressing, depth or calibration. These are local tables, not estimates of full-station capacity.

## Guarding the edges without tracking people

At z = 1 m, the viewing-plane displacement scales by 1/2. Nearest-bin displacement cannot exceed half the bin diagonal within this strip. Flag each stored ray whose projected point lies within one quarter of that diagonal of the disk rim. Compute this once per fixed address for the current geometry. The offline walker replay counts visits to flagged bins. At 80 × 40 mm the guard flags 5,058 visits including all 800 wrong surfaces. At 10 × 10 mm it flags 854 including all 168 errors. No surface error fell outside the guard. It flags uncertainty and does not repair it. Smooth colour gradients still differ outside the rim. Other depths, shapes and new occluders require their own conservative bounds. No spill or diffraction estimate is inferred from nearest-bin assignment.

## When the scene changes

Replay 91 instants. Compare a persistent RGB and depth table against full shading at every stored address. Move the disk centre from −0.5 to +0.5 m. Separately move a dark band over the background only. Finally invert the palette at frame 45 as a global revision. Use the union of old and new projected bounding boxes for the disk, both band footprints for lighting, and all addresses at the revision. Test exact 8-bit colour and the two possible depths. Affected entries are recomputed even if their final colour stays the same.

| 80 × 40 mm trial | Selective shades including fill | Changed RGB after fill | Peak changed | Conditional station MW |
|---|---:|---:|---:|---:|
| Static | 45,360 | 0 | 0% | 17.9834 |
| Moving disk | 402,864 | 13,444 | 0.353% | 17.9873 |
| Moving light band | 468,600 | 43,652 | 1.349% | 17.9962 |
| Global revision | 90,720 | 45,360 | 100% | 17.9967 |

Full shading costs 4,127,760 evaluations per case at this grid. At 40 × 40 mm it costs 8,058,960. Both grids had zero cached RGB or depth mismatches in all four cases. The light band changes zero depths. A full revision can fit the average yet require rewriting every address simultaneously. Stage and verify a replacement before switching scientific views. Never carry a stale revision across a cut.

The Python reference scans the full coordinate arrays to construct masks and runs full verification. Selective counts exclude both costs. RGB bytes count a hypothetical changed-only payload, not actual memory bus traffic. For example the moving disk needs 176,412 RGB payload bytes including fill. The algorithm updates candidate arrays even when colour is unchanged. No speedup or energy saving was measured.

## Electrical interpretation and next experiment

Feed (initial addresses + changed RGB) / (91 × addresses) into the 10P near-write fraction with full bridge refresh, 10 pJ/write and 15 W/m² surface demand. This extrapolates one patch over the near channel and ignores guard refinement, source capacity, readout, masking, light losses and extra electronics. Changing the grid changes storage substantially even when normalized fractions are similar. The results cannot establish compliance with the 18 MW allocation. Persistent settings do not supply continuous light.

**10S recommendation.** Refine only directional cells intersecting an occlusion boundary. Compare against uniform refinement at equal address count. Test a second depth, moving edges, coloured highlights and a position outside the supported strip. Measure false surfaces, reveal delay, RGB error, extra writes and guard maintenance. Keep the renderer independent of observer positions. Reject unrepresented rays rather than silently clamping them to a boundary.

Run python tools/ORION__ANALYSIS__SPATIAL_FIELD__v1.0__2026-12-26.py then python tests/ORION__TEST__SPATIAL_FIELD__v1.0__2026-12-26.py. The offline viewer calculates left-eye views separately in JavaScript and embeds both-eye statistics from the reference.
