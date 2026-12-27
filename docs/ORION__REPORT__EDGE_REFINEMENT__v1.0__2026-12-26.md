# Orion 10S | Refining optical boundaries at equal address counts

**L1 proposal · 26 December 2026** · [Compare trials](ORION__MODEL__EDGE_REFINEMENT__v1.0__2026-12-26.html) · [Results](../catalog/ORION__RESULTS__EDGE_REFINEMENT__v1.0__2026-12-26.json)

**Use edge refinement as a candidate for static occlusion boundaries. Keep a uniform reference for moving scenes.** During a crossing, updating the layout each frame halved missed reveals but increased colour error and exceeded the conditional allocation. Reserving samples for the entire path performed worse than uniform sampling. No configuration eliminated incorrect surfaces.

## Evidence and repeatability

Based on [the checkpoint](ORION__CHECKPOINT__STATION_DESIGN__v1.0__2026-12-26.md) at main 56de93a5d721e367d4b9f4fb8c8824028d47e3ab. [10R #444](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/444) supplied the geometry. Its independent reproduction here uses the landed [10P load model](ORION__REPORT__DUAL_FLOOR__v1.0__2026-12-26.md). The 80 mm single-disk baseline reproduces 800 wrong surfaces and 44 missed reveals. Ties use the lower horizontal coordinate, which can shift mean colour error slightly from 10R. No live simulation, identity collection, physical optical measurements or canon changes.

Run python tools/ORION__ANALYSIS__EDGE_REFINEMENT__v1.0__2026-12-26.py and python tests/ORION__TEST__EDGE_REFINEMENT__v1.0__2026-12-26.py. The viewer embeds the resulting trials. The JSON includes per-frame wrong surfaces and changed slots, not personal data.

## 1–3 · Where directions are allocated

A 36 × 20 patch spans 1.8 × 1 m at z = 0. Each exit serves the fixed viewing strip at z = −2 m, horizontal ±800 mm and vertical ±40 mm. Every trial uses three fixed height rows. Uniform spacing of 80 or 40 mm across each row gives 21 or 41 horizontal addresses per row. The comparison holds physical address count constant at each exit. It does not equalize compute or optical steering cost.

For each exit, project the 10 mm horizontal candidates to a disk plane at depth z. Rank by absolute radial distance to the rim scaled back into viewing-plane millimetres by 2/z. Keep every second uniform direction and both endpoints. Fill remaining slots first from candidates within one uniform pitch of any rim, then from omitted uniform directions. Round rim distances to six decimal places in millimetres for reproducible ranking. Break ties in ascending coordinate order. Occluded rims can consume addresses. The allocator receives scene geometry only. Nearest-direction lookup models an ideal discrete field. No continuous interpolation, wave propagation or optical spill is assumed.

## 4–6 · What two walkers see

Replay 91 instants at 90 Hz. Two eye pairs, 64 mm separation, move from ±240 to ±720 mm with opposite 35 mm vertical excursions. Evaluate 262,080 samples per trial against direct rays. A foreground disk at depth 1 m and radius 0.29 m has a directional highlight. A second at 2.5 m and radius 0.44 m uses reversed colour channels. The textured wall is at 5 m. The crossing moves disk centres oppositely by one metre each. The light trial sweeps a dark band across the wall behind stationary disks. The highlights are analytic proxies, not physically traced reflections.

A reveal occurs when the reference at an exit and eye changes to a farther surface. Count it as missed if the selected ray sees a different layer at that instant. Mean absolute RGB error averages all three 8-bit channels, including correct-surface samples. No assumed human perception threshold.

| Scene, 45,360 slots | Uniform wrong → refined | Uniform missed → refined | Reveals | Mean colour error, uniform → refined |
|---|---:|---:|---:|---:|
| Single disk | 800 → 370 | 44 → 32 | 100 | 6.40 → 6.93 |
| Overlap | 1,616 → 755 | 57 → 45 | 131 | 6.48 → 7.28 |
| Crossing | 2,041 → 909 | 244 → 121 | 635 | 6.50 → 7.34 |
| Moving light | 1,616 → 755 | 57 → 45 | 131 | 6.94 → 7.85 |

The unchanging field requires no writes after initialization for the first two scenes. In the moving-light case the geometry and allocation stay fixed. Uniform output changes 41,462 times and refined output 41,931 times. Lighting changes can be expensive even without retargeting.

## 7 · Outside the strip

The extended path ends at ±960 mm. The first eye leaves at frame 67. Across 364 eye-frames, 80 are outside. Lookup returns no direction beyond either limit, including a vertical overrun. This checks rejection, not automatic expansion. The extension count is separate from the in-strip quality results. A new field must be prepared and verified before claiming coverage. The existing field remains defined for others. No instruction to a walker or observer tracking follows.

## 8 · Increasing the equal budget

With 88,560 slots the crossing produces 1,299 versus 902 wrong samples and 186 versus 121 missed reveals. Refined colour error falls to 4.67 but uniform reaches 4.44. Doubling horizontal density alone leaves the same 121 missed reveals under refinement. A vertical, geometric or selection limit is possible. The trial does not identify which. Even 45,360 refined addresses beat 88,560 uniform on wrong surfaces in the crossing, while losing on colour error.

## 9 · The price of a moving boundary

Count one write if direction or quantized RGB changes in a slot, once if both do. Sorting by direction each frame can move values between slots unnecessarily. Retaining common directions preserves their slot numbers and assigns new directions to vacated slots. The test verifies identical direction sets every frame. The swept alternative preselects a fixed table using the minimum distance to 19 sampled future disk positions every five frames. This gives it advance knowledge and is not a continuous swept-volume guarantee.

| Crossing policy, 45,360 slots | Wrong surfaces | Missed reveals | Retargets | Writes after fill | Mean station MW |
|---|---:|---:|---:|---:|---:|
| Uniform | 2,041 | 244 | 0 | 19,654 | 17.9892 |
| Refined, sorted | 909 | 121 | 667,179 | 684,374 | 18.1851 |
| Refined, retain slots | 909 | 121 | 161,668 | 284,570 | 18.0672 |
| Fixed across sampled path | 2,290 | 246 | 0 | 25,390 | 17.9909 |

Retention removes 58.4% of sorted writes. It still requires about 14.5 times the uniform writes. The 10P proxy applies (initial addresses + writes)/(91 × addresses) to its near channel. It assumes 10 pJ/write, unchanged bridge and shell loads, and a trial 18 MW allocation. The retained case uses 7.99% versus a 2.4654% allowance. At this address count the allowance permits at most 56,407 post-fill writes. Extra steering cost would reduce that ceiling.

Each real-time rebuild tests 720 × 3 × 161 = 347,760 candidate directions against two rims, or 695,520 rim-distance evaluations before sorting. At 90 Hz this is 62.6 million evaluations/s for the patch. The code shades all allocated directions whenever the scene changes and uses comparisons to count changed values. Neither these computations nor control traffic and memory reads are priced in the station estimate. No thermal or electrical qualification follows.

## 10 · Development decision

The tested method needs independent steering at the proposed directional steps, stable per-slot routing, predictable update limits and a way to protect colour gradients away from edges. The 10 mm candidate spacing in a plane 2 m away corresponds to about 0.29° near normal. That is a sampling increment, not demonstrated beam resolution. This study establishes no minimum hardware specification for the entire observatory.

**10T recommendation.** Keep stable addresses and test an explicit write ceiling. Prioritize visible depth edges and high colour gradients together, and charge for stale entries carried forward. Compare against uniform sampling at identical storage and maximum writes per frame. Measure delay until a reveal is correct, worst burst and absolute colour error. Require a defined unavailable state when the budget cannot support the requested evidence.
