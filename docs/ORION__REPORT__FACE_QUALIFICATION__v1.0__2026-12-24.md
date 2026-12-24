# Orion 10M | Qualifying a four-face optical junction

L1 proposal • 24 December 2026 • [Inspect the joint](ORION__MODEL__FACE_QUALIFICATION__v1.0__2026-12-24.html) • [Numerical results](../catalog/ORION__RESULTS__FACE_QUALIFICATION__v1.0__2026-12-24.json)

**Build the fixed-face comparison first. Keep a removable control.** A refracting plate deserves a trial alongside guided image transfer. The grid found faults before the simulated observers. Require both tests after each exchange. No prototype has been built or qualified.

## Basis and limits

The [10L draft](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/402) at 0a427f94c345368feb3381df1a54a5fc052d24f1 supplies the 20 mm face envelope and carrier geometry. Its imports supply [10J](ORION__REPORT__OPTICAL_JUNCTION__v1.0__2026-12-24.md) pupils, [10H](ORION__REPORT__CASSETTE_BAY__v1.0__2026-12-23.md) thermal proxy and [10K](ORION__REPORT__OPTICAL_RECOVERY__v1.0__2026-12-24.md) timing context. All are proposals. This is an offline local study of one landmark, three walkers, 180 frames, both eyes and 49 samples per pupil. No live telemetry, observer tracking or station modifications.

## 1 · Fixed and removable faces

Use a common frame with four one-metre pitches. Retain 976 mm faces, 24 mm joints and 14 mm rounded reach. In A, three references hold each face while the rear 160 mm module moves. In B, remove the face with the module and remeasure its position. A keeps the front datum but adds a coupling interface that can move. B permits replacement of a damaged face but disturbs the exit. Test both with the same illumination and temperatures. The calculation isolates front reseating only. It assigns no front reseating error to A and no advantage in rear coupling.

## 2 · Transfer through protection

For external angle θ and index n, a planar parallel plate gives internal travel across the face of t tan(asin(sin θ / n)). The second surface restores the external direction in air. This is the transverse distance inside the plate. The [SCHOTT N-BK7 table, page 13](https://media.schott.com/api/public/content/38cbbe876d324e03b1881d33f3d26635#page=13) supplies the two indices.

| 20 mm trial | Maximum travel | Samples over 14 mm |
|---|---:|---:|
| Air | 32.654 mm | 52,920 |
| 656.3 nm, n = 1.51432 | 13.629 mm | 0 |
| 486.1 nm, n = 1.52238 | 13.524 mm | 0 |

Only 0.371 mm remains at red against the comparison length. The maximum red-blue difference is 105.3 µm for equal incident angles and common entry. This is a registration demand, not observed fringing. The 14 mm relay reach is not a verified aperture. No clipping, transmission, coating, curvature or image quality conclusion follows. A solid slab consumes the entire allowance. Measure the real stack including bonds and gaps. At the worst sampled angle, replacing 1 mm of red glass with air adds about 0.95 mm of travel, enough to cross the comparison length.

Compare a [fibre-optic image plate](https://www.hamamatsu.com/content/dam/hamamatsu-photonics/sites/documents/99_SALES_LIBRARY/etd/FOP_TMCP1040E.pdf) with final direction generation at its exit. Image transfer alone does not demonstrate preservation of all input angles. Reject guided transfer if neighbouring directional channels cannot be separated.

## 3 · Direction generation

In the bench coupon place independently addressable RGB subimages near a lenslet focal plane. Source displacement u selects a nominal direction atan(u/f) for focal length f in a simplified rectilinear mapping. At 58.5° the ratio u/f is about 1.63. Test off-axis lenslets or steered local axes before committing to this extreme field. Spatial and angular samples compete for the same source pixels, as discussed in the [Berkeley light-field study](https://digicoll.lib.berkeley.edu/record/205853/files/EECS-2020-27.pdf).

Using the [circular aperture Rayleigh criterion](https://openstax.org/books/university-physics-volume-3/pages/4-5-circular-apertures-and-resolution), D = 1.22 λ / sin(1 arcminute), ideal on-axis apertures are 2.04, 2.31 and 2.75 mm at 486.1, 550 and 656.3 nm. This conditional screen treats one arcminute as directional separation. Image-detail pitch and view spacing can differ. Aberration, projected aperture and oblique incidence need separate analysis. These values cannot establish a production lenslet pitch.

## 4 · Independent channels

Inject A and B separately, then together, through matched relay paths. Record directional luminance and registration for A, B, equal sharing and each solo restoration. Include combiner losses in the power measurement. Test common exit obstruction separately. Removing the upper-right supply entirely still loses 15,435 samples with the centre present. Removing only the independent centre from an otherwise aligned assembly loses 50. Neither active sharing nor a wider centre replaces a missing face.

## 5 · Focus, colour and leakage

Scan a 4 mm pupil camera and a second camera 64 mm away along the inherited paths. Compare through-focus sharpness at requested depths 0.5, 1, 2, 5 and 10 m (2, 1, 0.5, 0.2 and 0.1 dioptres). Measure peak focus, modulation versus spatial frequency, interocular difference, spectral output and registration separately per bank, colour and angle. Alternate bright and black adjacent views. Leakage of 0.1%, 1% or 5% of white alone would cap white-to-black contrast at 1000, 100 or 20 respectively. These are probes. Science must define acceptable contrast, colour and depth errors for the intended observation.

## 6 · Thermal movement

Hold pitch centres fixed and contract each half-width by 488 mm × 23 ppm/K × temperature drop. The coefficient represents the inherited carrier proxy, not measured optical glass. Scan ±20 mm in both axes at 0.1 mm intervals. Keep the centre independent. The 60 K stress case retracts each edge 0.67344 mm. This is not an expected operating temperature swing.

| Centre radius at 60 K drop | Uncovered grid points of 160,801 | Missing pupil samples of 52,920 |
|---|---:|---:|
| 6 mm | 124 | 8 |
| 7 mm | 0 | 0 |
| 8 or 9 mm | 0 | 0 |

Test 7 mm first against the 6 mm control. Check interference, overlap brightness and differential expansion. A finite grid cannot exclude sub-grid holes.

## 7 · Repeated exchange

At a 20 K drop, move only the upper-right face away from the junction along both axes by 0.25 mm plus an assumed wear increment per subsequent exchange. Repeat 20 times. These are deterministic adverse trends, without lifetime probabilities.

| Added error per exchange | First grid miss | First pupil miss |
|---|---:|---:|
| 0 | None | None |
| 25 µm | 10 | None |
| 50 µm | 6 | 15 |

Measure the four datums after every cycle. Repeat with reversed offsets, rotation, bow and real thermal gradients before setting tolerances. Withhold acceptance on any uncovered required sample. A full grid pass still requires optical tests.

## 8 · Uncontrolled emission

Use simulated faults first. Exercise a stuck driver, upstream isolation failure, missing monitor and common power loss. Only three of eight Boolean combinations document both a successful isolation path and independent darkness verification. This is a logic truth table, never a reliability estimate or safety clearance. Missing confirmation keeps the sector unavailable. Record time to darkness, residual light and monitor disagreement per bank and centre in an enclosed instrumented fixture. A qualified optical safety review must select the applicable source standard before exposure testing. [IEC 62471](https://webstore.iec.ch/en/publication/7076) addresses lamp systems and excludes lasers. No crew exposure test is proposed.

## 9 · Production

Track serials for each substrate, relay, lens array, bank and centre. Record surface figure, coating uniformity, coupling repeatability and hot alignment maps before matching parts. At independent first-pass face yields of 90%, 95% and 99%, four acceptable faces together occur with probability 65.61%, 81.45% and 96.06%. This excludes centre, frame, common batch defects and rework. Use measured lots before predicting spares. Do not extrapolate a planar junction to spherical tessellation.

## 10 · Prototype decision

Start with small matched optical coupons. Advance to a 2 × 2 fixture on the 60 m curvature only after resolving through-stack travel, angular separation and measured power. Preserve the 984 mm extraction opening and independent centre mount. Compare both mechanical arrangements, map the seam, cycle one carrier, interrupt each bank and repeat with adjacent failures. Archive raw maps with configuration, uncertainty and timestamps. Mask the affected region throughout replacement.

| Maturity | Assessment |
|---|---|
| Available techniques | Refractive glass, image guides, lenslet experiments, calibrated cameras and bench metrology support a comparative experiment. |
| Engineering extrapolation | Individually registered curved exits, replaceable feeds, isolated drivers and a thermally stable four-face assembly need fabrication and measurement. |
| Potential breakthrough | Delivering simultaneous full-colour, focus-correct views across the chamber at useful resolution, field, refresh and power remains unproved. No new physical law is established as necessary. |

Reproduce with python tools/ORION__ANALYSIS__FACE_QUALIFICATION__v1.0__2026-12-24.py and python tests/ORION__TEST__FACE_QUALIFICATION__v1.0__2026-12-24.py. The viewer computes the local grid separately. Next resolve the joint spatial, angular and power budget with a finite source pixel count before selecting hardware.
