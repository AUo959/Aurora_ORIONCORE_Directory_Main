# Orion 10O | Adaptive optics for independent observers

L1 design study · 26 December 2026 · [Inspect frame 67](ORION__MODEL__ADAPTIVE_OPTICS__v1.0__2026-12-26.html) · [Results](../catalog/ORION__RESULTS__ADAPTIVE_OPTICS__v1.0__2026-12-26.json)

**Test fixed viewing zones first. Cache scene descriptions and invalidate visibility separately for each direction.** The floor remains the binding constraint. No tested full-detail configuration meets the combined address, spatial and electrical targets. No hardware qualification, canon promotion, crew tracking or execution of GUMAS occurred.

## What was carried forward

[10N #418](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/418) at 0abae54a0e35a7e2d44a2bc7c8a73031a6582cfb supplies the finite-source method and inherited [7Y](ORION__REPORT__HOLOPHOTONICS__v1.0__2026-12-15.md) geometry and station budget. [10M](ORION__REPORT__FACE_QUALIFICATION__v1.0__2026-12-24.md) supplies the 49-point pupil disk through 10J. The 2 mm pupil-plane spacing, 1 arcminute spatial pitch, 5 µm RGB source pitch, 90 Hz and 18 MW allocation are trial values. These are separate optical, visibility and load screens. No single end-to-end field reconstruction has been achieved.

## 1–3 · Apertures, spatial detail and finite sources

For a transverse viewing rectangle W × H in mm, provision ceil(W/2) × ceil(H/2) directional bins per cell. This is a best-case count with ideal routing and no guard or packing losses. One 1.2 m square costs 360,000 bins, two cost 720,000. Two 1.2 × 0.3 m zones cost 180,000. One 0.3 m square costs 22,500 and cannot serve both walkers. Concentrating directions into two narrow zones cuts demand by 75% against two full squares. Their smaller height restricts vertical movement. The replay probes a horizontal slice only.

| Local distance | Cell pitch | Spatial angle | Addresses | Ideal red aperture | Two-cell width |
|---|---:|---:|---:|---:|---:|
| Nearby floor, 1.60 m | 0.45 mm | 0.97′ | 8,100 | 0.64 mm | 0.90 mm |
| Walker to shell, 24.60 m | 6 mm | 0.84′ | 1,440,000 | 9.85 mm | 12 mm |
| Bridge to floor, 75.22 m | 18 mm | 0.82′ | 12,960,000 | 30.11 mm | 36 mm |

Each cell has floor(pitch/0.005)² addresses. For a 656.3 nm ideal circular aperture use D = 1.22λ/sin(atan(2 mm/distance)) following the [Rayleigh relation](https://openstax.org/books/university-physics-volume-3/pages/4-5-circular-apertures-and-resolution). Single cells miss all three aperture screens. A two-by-two group spans enough width in each case, assuming a filled effective aperture. This does not create extra addresses. Disjoint groups double spatial pitch and miss the one-arcminute target. Overlapping groups would need demonstrable independent control, calibration and suppression of stray orders. No wave propagation or measured angular spill is included.

**One floor has two jobs.** The 75 m path ends on the walking disk. An 18 mm part permanently installed there would lose nearby detail. Test switching or concurrent fine and wide-aperture modes on the same physical patch. Their combined source demand may exceed these separate cases. The 6 and 18 mm shell allocations below are hypothetical sensitivity cases, not a layout derived from this sightline.

## 4–5 · Privacy and physical placement

Preselect fixed volumes for a research session. Publish their coverage and keep physical route cues available outside them. A tile can receive public zone geometry and scene revisions without an occupant list. No face, gaze, presence or identity stream is required by this policy. A programme of timed steering could follow a known instrument path but cannot guarantee that a freely moving person remains inside it. Individual steering and occupancy sensing are untested and receive no savings credit. A narrow zone must never be a reason to require people to follow a prescribed path.

## 6–8 · Opposing motion, obstruction and persistence

At x = 10 m, y = −50.4 m, synthetic walkers move from z = ±2.5 to ±3.5 m over two seconds. Eyes are separated by 64 mm along z. Two point targets sit at x = 15, same height, z = 0 and 1 m. The 7Y sphere of radius 0.45 m moves at 4 m/s along z from −4.5 to 3.5 m at x = 12.5 m. Segment-to-sphere tests at 181 timestamps give 70,952 binary visibility samples. The synthetic sphere replaces the static blocker for this replay. This is geometric visibility, not the ability to emit the corresponding rays.

At frame 67, A sees 0/98 clear samples for target one and 55/98 for target two. B retains 98/98 for both. Observers disagree on at least one sample at 72 timestamps. One individual pupil has mixed visibility at one timestamp. Masking A for frames 60–89 marks 5,880 samples invalid and leaves B unchanged by construction. This software isolation check does not test light leakage.

| Visibility recomputed every | Incorrect samples | Falsely clear |
|---|---:|---:|
| 1 frame | 0 | 0 |
| 2 frames | 337 | 190 |
| 5 frames | 1,807 | 729 |
| 10 frames | 3,767 | 974 |
| 30 frames | 14,057 | 5,874 |

Only 784 of 70,560 sample transitions change state. A perfect change detector could retain most visibility bits here. It would still need to find the changes. The one-frame row is the reference itself. No saving is credited for holding colour, depth or optical phase. Proposed local processing keeps revision-tagged geometry, recomputes visibility over the swept obstruction and newly exposed region, and masks uncertain output. A missing field must not alter the underlying L2 state.

## 9 · Local load and station heat

Directional updates/m²/s = 90 × bins × 10⁶ / pitch_mm². At 24 bits per update and two narrow zones the demands are as follows.

| Pitch | Internal traffic per m² | Synthesis at 10 pJ/update |
|---|---:|---:|
| 0.45 mm | 1,920 Tb/s | 800 W/m² |
| 6 mm | 10.8 Tb/s | 4.5 W/m² |
| 18 mm | 1.2 Tb/s | 0.5 W/m² |

The first row prices required work even though it cannot fit the proposed sources. Assume synthesis becomes heat locally. Add the 15 W/m² baseline separately. Local buffering can reduce incoming traffic without erasing local work. No measured cooling, memory, steering or conversion costs exist here.

Use the 44 m disk at the floor pitch and split the remaining modeled sphere equally between 6 and 18 mm cells. Pass the total update count to 7Y as equivalent views. At 1 nJ/update the two zones require 150.808 MW station-wide. At 10 pJ they still require 19.185 MW with a −1.152 MW cold cooling margin.

| Floor pitch | Floor angle | Station MW at 10 pJ | Cold margin MW |
|---|---:|---:|---:|
| 0.45 mm | 0.97′ | 19.185 | −1.152 |
| 1.5 mm | 3.22′ | 18.078 | +0.121 |
| 2.25 mm | 4.83′ | 18.017 | +0.191 |
| 3 mm | 6.45′ | 17.996 | +0.216 |

The last case leaves only about 4.1 kW. Varying the 6 mm share from zero to all of the shell moves it from 17.905 to 18.086 MW. It trades away floor fidelity and excludes simultaneous fine and far-field output. It cannot justify adoption.

## 10 · What the next prototype must establish

At 0.45 mm pitch the two zones require at least 425 addresses per axis in a perfectly packed square, about 1.06 µm RGB pitch or smaller. This is a necessary count for the direct architecture. With the equal shell split the trial station leaves about 31.5 kW for floor synthesis after shell work at 10 pJ. The floor needs roughly 1.216 MW at that cost. Reduce its work by about 39× or demonstrate equivalent efficiency while preserving spatial pitch. More source pixels alone cannot close the power gap.

For 10P compare overlapping aperture control and a separate directional channel on one floor coupon. Demand simultaneous near and bridge imagery, disturb one channel, and measure spill, focus, skew, local heat and incremental power. Test swept-region invalidation against the full visibility reference before assigning savings. Keep ordinary movement voluntary and no personal data in the renderer.

Run python tools/ORION__ANALYSIS__ADAPTIVE_OPTICS__v1.0__2026-12-26.py followed by python tests/ORION__TEST__ADAPTIVE_OPTICS__v1.0__2026-12-26.py. The offline viewer embeds clear counts and independently calculates the hybrid power estimate. Counts can agree while individual rays differ. The JSON compares individual samples.
