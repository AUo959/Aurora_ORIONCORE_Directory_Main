# Orion 10N | What must the observatory emit?

L1 proposal • 26 December 2026 • [Interactive walk](ORION__MODEL__FIELD_RESOLUTION__v1.0__2026-12-26.html) • [Replay results](../catalog/ORION__RESULTS__FIELD_RESOLUTION__v1.0__2026-12-26.json)

**Expand scene detail at the edges. Keep optical delivery on a separate budget.** Three walkers can reuse much of an unchanged environment even as they separate. The proposed direct lenslet array still fails a demanding pupil-spacing probe. No installed capability, new canon or deployment follows.

## Three different workloads

[10M #403](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/403) at 91ae65a79d364afaf682d5abfb1d2756b5afde9b supplies the optical baseline. Its imports expose [7Y](ORION__REPORT__HOLOPHOTONICS__v1.0__2026-12-15.md) geometry and station power functions. The following are synthetic design comparisons. L2 remains authoritative for its own state. A proposed L1 cache could hold approved scene descriptions keyed by region, time and revision. Multiple views can reuse geometry while requiring different shading, occlusion and output directions. Never let a cache miss change L2 history or present stale detail as evidence.

## Expanding the edges

On a flat scene slice, each of three synthetic walkers requests all 25 cm tiles touching a 2 m detail disk. Sample at 10 Hz through six seconds out and six back at 1 m/s. One formation walks in parallel a metre apart. The other moves radially along three axes 120° apart, starting 0.6 m from their centre. The comparison counts equal-cost tiles. No hardware tracking or crew data is involved.

Take the union of the three padded disks and discard tiles outside it at every tick. Count the initial fill and every newly entering tile. A late step occurs when the previous padded set lacks any currently required tile after initialization. Assume delivery within one tick. Here is the 11 cm guard case.

| Movement | Peak tiles | Saved by sharing vs separate requests | Further saving vs full union reload | Late steps |
|---|---:|---:|---:|---:|
| Together | 402 | 48.35% | 96.61% | 0 |
| Separating | 786 | 8.35% | 97.00% | 0 |

At six seconds the separated group shares no tiles. Only 28 of 784 are new. Without a guard, 120 and 110 of 120 transitions respectively lack some required detail. With 25 cm, peaks rise to 444 and 880. These are cache occupancy results, not network latency measurements. Guard distance should cover motion during real worst-case delivery plus uncertainty. A new viewpoint, sudden time jump or scale change may require a cold fill.

If fraction f of retained tiles changes each tick, multiply the unchanged saving by 1−f. For the separated run 10% invalidation leaves 87.3% savings and 100% leaves zero. Keep broad context resident, refine newly exposed edges and invalidate moving foreground independently. Mark unavailable regions and pause affected measurements if required resolution cannot arrive. This toy slice excludes vertical motion, visibility, distant landmarks and texture size. It cannot demonstrate a full voyage.

## Source density and directional resolution

Assume a 3 mm cell fed at a 5 µm full RGB pitch. One sample per direction gives 600 × 600 bins per cell, 40 billion RGB addresses/m² and about 1.87 quadrillion across the 46,759 m² shell and disk. This intentionally dense stress case ignores packaging. Increasing cell size improves directional sampling at fixed source pitch and sacrifices spatial detail. See the [Berkeley microlens study](https://digicoll.lib.berkeley.edu/record/205853/files/EECS-2020-27.pdf).

Assume uniform angular steps on each axis. At distance D, cell pitch subtends atan(0.003/D), and adjacent directions intersect a transverse plane about D tan(span/600) apart near the central direction. Treat 2 mm pitch across a 4 mm pupil as an exploratory probe. It guarantees neither correct focus nor an exact count of rays.

| Distance | Spatial pitch, arcmin | Direction gap at 120° | Gap at steered 5° |
|---|---:|---:|---:|
| 1.6 m | 6.45 | 5.59 mm | 0.23 mm |
| 10 m | 1.03 | 34.91 mm | 1.45 mm |
| 25 m | 0.41 | 87.27 mm | 3.64 mm |
| 75 m | 0.14 | 261.80 mm | 10.91 mm |

The nearby walking floor needs finer spatial detail. A distant wall needs finer angular control. A narrow sector must be aimed, and observers outside it need additional sectors. At 75 m roughly 3,273 angular intervals per axis are needed even over 5°. With 600 intervals the span would have to shrink to about 0.92°. These are geometrical samples before diffraction.

## Binocular delivery and accommodation

Two eye images can encode disparity. Accommodation also depends on the distribution of rays across each pupil. See [Effects of ray position sampling](https://pubmed.ncbi.nlm.nih.gov/31045087/). The 7Y target is 5.83 m from the unobstructed walker while its source lies 24.60 m away. Retain the other walker's obstruction. At the elevated deck the target is 72.98 m away and the source on the floor is 75.22 m away. Requested focus is approximately 0.1715 and 0.0137 dioptres respectively.

Applying 10M's ideal circular-aperture criterion at 656.3 nm to a 2 mm separation yields effective apertures around 9.85 mm and 30.11 mm on those paths. A single 3 mm aperture falls short under this criterion even if the pixel count increases. Test coordinated larger apertures or different wavefront reconstruction. This bound applies to resolving independent diffraction spots, not every possible architecture. No phase propagation, focus response or human study was run.

## Cassette processing, bandwidth and cooling

At 90 Hz and 24 bits per RGB update, the 5 µm full-refresh comparison costs 86.4 Tb/s per square metre, about 4.04 exabits/s overall. Even 1,000:1 transport compression would leave about 4.04 Pb/s. Ratios are hypothetical. Local synthesis could replace raw transmission with geometry, material changes and timestamps. It must still generate the outgoing field and synchronize across seams. The 7Y equivalent-view conversion preserves sample rate only.

| Updates at 1 nJ each | Synthesis | Total station draw with 15 W/m² surface |
|---|---:|---:|
| 100% | 168.334 MW | 186.189 MW |
| 1% | 1.683 MW | 19.539 MW |
| 0.1% | 0.168 MW | 18.024 MW |
| 0.01% | 0.0168 MW | 17.872 MW |

The 0.1% row is linear interpolation from the same equation. The proposed 18 MW allocation leaves about 144.6 kW for synthesis, enough for 0.0859% of dense updates at 1 nJ or 8.59% at 10 pJ. At full refresh that budget permits about 0.86 pJ/update. Surface demand stays constant. The inherited dense case misses both cooling margins. The JSON sweeps 2, 5 and 10 µm, two energy costs and two surface loads. No credit for changes in light output, tracking, memory, decoding or pump work. Measure them before claiming feasibility.

For comparison, three observers × two eyes × 49 full-sphere pupil views at one arcminute give 294 equivalent views, 94.31 Tb/s and 3.93 kW synthesis at 1 nJ. This optimistic representation counts requested views only. It does not implement routing, optical isolation, accommodation or observer localization. A selected region of interest may save work without personal tracking. Any person-specific steering requires a separate privacy and authority decision.

## Decision for 10O

Test a floor patch and a distant shell patch with the same finite source count. Compare permanently illuminated viewing zones, tiled steering and a larger shared aperture. Replay two simultaneous targets plus a moving occluder. Record angular spill, missing pupil samples, focus error, local traffic and energy per delivered update. Require loss of one sector to leave other views and L2 state unchanged. The development priorities are independent control of spatial and angular detail, adequate effective aperture, efficient local reconstruction and verified power under simultaneous demand. The study establishes no need for new physical laws.

Reproduce with python tools/ORION__ANALYSIS__FIELD_RESOLUTION__v1.0__2026-12-26.py and python tests/ORION__TEST__FIELD_RESOLUTION__v1.0__2026-12-26.py. The viewer recalculates motion independently. All results are offline proposals.
