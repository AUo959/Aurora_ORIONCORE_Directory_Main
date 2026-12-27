# Orion 10Q | Persistent environmental reconstruction

L1 design proposal · 26 December 2026 · [Interactive comparison](ORION__MODEL__SCENE_PERSISTENCE__v1.0__2026-12-26.html) · [Numerical results](../catalog/ORION__RESULTS__SCENE_PERSISTENCE__v1.0__2026-12-26.json)

**Retain the shared scene. Test replacing repeated RGB writes with local reconstruction of changing light and viewpoint.** The 10P visibility shortcut does not predict colour traffic. In the walking trial, 92,352 of 92,972 changed colours kept the same surface identifier. The result is a reason to measure the cost of local reconstruction before selecting optical memory.

## Evidence boundary

Based on [the station checkpoint](ORION__CHECKPOINT__STATION_DESIGN__v1.0__2026-12-26.md) on main at 1b7e58770714bff68b9161abefc7a5ce07f2e364. The [10P floor model](ORION__REPORT__DUAL_FLOOR__v1.0__2026-12-26.md) supplies the station load function, 44 m disk, retained 15 W/m² surface demand, full bridge refresh and 10 pJ per near directional write. Its 18 MW limit permits 2.4654% near writes before any extra address, memory, comparison or control costs. Reuse does not turn off illumination. The 10P visibility fixture remains a separate experiment.

No live simulation, actual crew data, photonic device, physical projection or canonical change. Synthetic analytic probes deliberately isolate causes. Their rates are neither scene probabilities nor estimates of an ordinary watch. No L2 state is created or changed.

## Experiment

Two directional views at 90 Hz over 91 frames, including a full initial write. Each view uses a 48 × 32 pinhole grid and then 96 × 64. Rays sample a textured horizontal plane, distant background and depth-ordered elliptical cutouts. The view origins are 64 mm apart except in the last case. The room uses three moving head-and-body silhouettes. Water uses a time-varying ripple lookup, weather uses moving illumination and the shadow is a prescribed travelling band. The starfield is an analytic angular pattern. A two-part craft crosses it. The cut moves the origin five metres at frame 45. The final case moves two probes apart with different viewing directions. No independent actor decisions, physically traced reflections or volumetric clouds are claimed.

For each ray compare successive 8-bit RGB triples, axial depth rounded to millimetres, 8-bit illumination multiplier and first visible surface ID. Any changed RGB component costs a full three-byte write. Also compare five bits per component, the union of changed screen coordinates across views and aligned 4 × 4 tiles. A retained surface ID does not establish identical visibility of every physical point. Depth is axial, not a focus measurement. The paired views are directional samples. They do not cover the full pupil or every wall exit. Moving camera slots and fixed emitter addresses are different coordinate systems.

## Results at 48 × 32 per view

All percentages except inclusive writes exclude startup. Peak is the worst single transition. The power column applies the inclusive RGB fraction to the whole 10P near channel as a sensitivity test.

| Environment | RGB mean | Peak | 4 × 4 mean | Inclusive writes | Station MW |
|---|---:|---:|---:|---:|---:|
| Static planetary landscape | 0% | 0% | 0% | 1.099% | 17.9834 |
| Walk at 1 m/s | 33.627% | 34.831% | 60.133% | 34.356% | 18.3879 |
| Room with three movers | 4.992% | 6.152% | 12.153% | 6.036% | 18.0434 |
| Moving shadow | 0.553% | 0.781% | 5.972% | 1.646% | 17.9900 |
| Rippling water | 29.570% | 30.371% | 43.953% | 30.344% | 18.3391 |
| Static starfield | 0% | 0% | 0% | 1.099% | 17.9834 |
| Craft crossing starfield | 1.353% | 1.400% | 4.132% | 2.437% | 17.9997 |
| Moving weather illumination | 43.825% | 47.038% | 99.450% | 44.442% | 18.5106 |
| Abrupt location cut | 0.592% | 53.320% | 0.700% | 1.685% | 17.9905 |
| Two separating observers | 30.031% | 31.478% | 59.977% | 30.800% | 18.3447 |

### Where a frame average hides a failure

- At 96 × 64 the spacecraft reaches 2.486% inclusive writes, or 18.00025 MW. At the coarser grid it uses 17.99965 MW. That difference is smaller than plausible omitted costs. Treat it as unresolved. Neither grid proves convergence.
- The cut changes 1,638 of 3,072 directional samples together. An average below the limit cannot guarantee that transition. Stage known destinations in a second buffer and switch only after all participating surfaces acknowledge a common revision. Test unannounced cuts separately. If the new field is incomplete, mark it unavailable rather than blending scientific states.
- The shadow changes 1,530 colours without any depth or surface change. Water changes 81,755. Weather changes 121,166. Their moving illumination or material terms must reach the output even when geometry is cached.
- In the walking case five-bit colour reduces changes to 21,085. This is still 7.63% of transitions, before startup. Quantization can hide scientific detail. No reduced-precision mode is approved.

### What the computation costs

At the lower grid each trial evaluates 279,552 directional samples and compares 276,480 transitions. The higher grid multiplies both by four. This reference recomputes every sample, so it demonstrates write opportunities only. At low resolution full RGB payload is 838,656 bytes per trial. Selective RGB payload is 9,216 bytes for static stars, 13,806 for shadow and 288,132 for walking. A one-bit dirty mask alone would add 34,560 bytes per low-grid trial. Byte totals exclude coordinates, depth, lighting metadata, memory reads and transport framing. The JSON records each scenario separately. The viewer holds the timeline and still preview at the lower grid while letting the power comparison change grids.

For each case, inclusive fraction = (initial samples + changed samples) / all evaluations. With near write fraction f the floor model gives 17.9700098422 + 1.2164246755 f MW. Cold-side margins in the results are inherited envelope calculations. No local cooling certification follows. The direction union measures where either view changed. It grants no automatic sharing of distinct RGB values.

## Design consequences and 10R

Keep the shared authoritative observation revision separate from per-direction visibility and optical state. Cache static geometry and material parameters. For a moving shadow, try sending its boundary and timing to local hardware. For weather or water, compare a time-indexed local function against sending every changed sample. Moving observers need a separate check in fixed output coordinates. A camera moving through a static field can see new colours without any change to that field.

**10R should compare camera motion with fixed emitter addresses.** Hold a world and optical array stationary while two synthetic viewpoints move. Then change only a light, an object and finally the scene revision. Compare full reconstruction to local reprojection with disocclusion checks. Count reads, writes, reconstruction operations and worst-frame demand. Reject stale colour or depth on any required ray. Keep scene access read-only and do not infer occupancy sensing permission.

Reproduce with python tools/ORION__ANALYSIS__SCENE_PERSISTENCE__v1.0__2026-12-26.py followed by python tests/ORION__TEST__SCENE_PERSISTENCE__v1.0__2026-12-26.py. The deterministic script rewrites only its own results. The viewer embeds the reference run for offline inspection.
