# Orion 10P | Two views through one floor

L1 proposal · 26 December 2026 · [Interactive section](ORION__MODEL__DUAL_FLOOR__v1.0__2026-12-26.html) · [Results](../catalog/ORION__RESULTS__DUAL_FLOOR__v1.0__2026-12-26.json)

**Keep the walking deck supported independently of removable optics. Test two optical channels beneath one laminate.** The selective replay reproduced the moving obstruction with 90.21% fewer exact intersection tests. Station power remains unresolved because the replay measures binary visibility only. No equipment, occupancy, operational rule or canonical change is approved.

## Evidence and geometry

[10O #429](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/429) at 40da3ab7c7e137b05744de1d87ffc590ffdd2fbd supplies the two-walker reference, aperture screen and inherited 7Y station budget. The [10G service study](ORION__REPORT__OBSERVATORY_SERVICE__v1.0__2026-12-23.md) supplies the 44 m disk with 40 m active walking diameter at local y = −52 m inside the 60 m radius. All are design inputs. The elevated deck remains at its established trial location. The selected bridge ray reaches the floor at x = 16.575 m, within the walking area. The patch needs simultaneous near and far output.

## 1 · Transparent load path

From the walking surface down, propose a replaceable wear layer, supported transparent laminate, surveyed frame, optical gap and independent captive equipment tray. Transfer foot and impact loads through fixed bearings and ribs into a deck truss. Keep gravity reactions, restraints and pressure integrity independent of the tray. Lay out a 1 m pitch two-by-two test panel including a real support intersection. Test rib shadows at every view angle. A failed load-bearing panel closes its section even if the optics work.

| Equivalent solid thickness | Mass per m² | Full disk | Bridge-ray transverse travel |
|---|---:|---:|---:|
| 10 mm | 25 kg | 38.0 t | 5.20 mm |
| 20 mm | 50 kg | 76.0 t | 10.41 mm |
| 30 mm | 75 kg | 114.0 t | 15.61 mm |
| 40 mm | 100 kg | 152.1 t | 20.81 mm |

Trial density 2,500 kg/m³, index 1.52 and 44.56° incidence. Internal travel is thickness × tan(asin(sin incidence / index)). These mass equivalents exclude framing, adhesive, openings and hardware. No thickness is selected. The 30 mm case exceeds 10L's 14 mm comparison distance, which is not a floor aperture limit. Test lamination, air gaps, refraction and mounting together. [ASTM E2751/E2751M](https://store.astm.org/e2751_e2751m-21.html) is a terrestrial walkway reference. Structural engineering still needs L1 acceleration cases, point and rolling loads, edge impact, vibration, residual capacity after breakage and load-induced optical drift. No compliance or strength calculation is claimed.

## 2–3 · Two channels and aperture sharing

Provide a fine near array with two fixed 1.2 × 0.3 m zones. A second independently gated channel addresses one 1.2 m square at the bridge. Test interleaved distributed exits against a common optical combiner. Avoid stacking an opaque emitter over the far path. A second channel supplies separate addresses but costs transmission, heat and alignment. The fixed zones require no person-specific steering. They do not establish free movement over the entire disk.

| Probe | Near | Bridge |
|---|---:|---:|
| Distance | 1.6 m | 75.22 m |
| Spatial pitch | 0.45 mm | 18 mm |
| Directions at 2 mm spacing | 180,000 | 360,000 |
| Addresses at 5 µm RGB pitch | 8,100 | 12,960,000 |
| Ideal red aperture | 0.64 mm | 30.11 mm |
| Two-cell width | 0.90 mm | 36 mm |

At 1 µm effective RGB pitch the near count becomes 202,500. This is an address target only. The two-cell widths require overlapping control to retain spatial detail. No phase, focus, fill factor or colour fidelity has been demonstrated. Test near-only, far-only and simultaneous patterns including different depth sweeps and obstruction transitions. Hold a channel unavailable if the shared exit cannot separate its contribution.

## 4 · Persistence and moving occlusion

[Nonvolatile photonic circuits](https://www.nature.com/articles/s41566-026-01934-y) demonstrate retention of programmed settings. For Orion, test persistent routing and calibration separately from fast scene modulation. Keep light input, monitoring, drivers and cooling powered in every illuminated case. Never resume from retained settings after an outage without verifying revision, calibration and intended output. No write endurance, switch energy or visible-spectrum scaling is assumed from the paper.

The 10O fixture has two targets, 181 instants at 90 Hz, two opposing walkers, two eyes each and 49 synthetic points per pupil. A 0.45 m radius obstruction moves at 4 m/s. For each exact ray test store the signed clearance between the finite segment and sphere. Segment distance changes by at most the centre displacement plus the greater endpoint displacement. Here 4.51 m/s covers the centre, 0.5 m/s walker and small pupil-plane rotation (2 mm radius and at least 5 m range). Reduce absolute clearance by speed/90 each step. Retain its sign until uncertainty reaches zero, then recompute. Reinitialize on changed geometry, discontinuity, unknown speed, new object or time jump. No stored crew positions or live tracker.

| Assumed relative bound | Exact tests | Wrong visibility samples |
|---|---:|---:|
| All rays, all instants | 70,952 | 0 by definition |
| 4.51 m/s | 6,945 | 0 |
| 4.51 m/s with nine-frame resets | 12,489 | 0 |
| 9 m/s | 12,250 | 0 |
| 2 m/s, deliberately invalid | 784 | 9,451 |

Every error in the invalid case falsely cleared an obstructed path. The replay checks each ray against full recomputation and matches 10O's per-eye-pair totals. The algorithm still updates clearance bookkeeping every tick. No wall-clock speedup is claimed. This fixture exercises the inherited walker geometry, not a simulated bridge observer passing through the new floor assembly.

## 5–6 · Interference and wear

Leakage error relative to the dim channel equals coupling fraction × bright/dim ratio. With a 100× brighter bridge pattern, 0.1% leakage adds 10% to the dim signal. At 1% it equals the entire intended dim signal. Sweep both directions, measure dark level, focus, angular spill and colour under load. No permissible leakage threshold has been selected.

Compare clean, abraded, dusty, wet and cleaned coupons under oblique illumination. Measure glare, traction, haze, spectral transmission, contrast and delamination before and after wear-layer exchange. At 95%, 85% and 70% total transmission, equal output needs 1.05×, 1.18× and 1.43× incident light. Measure absorption separately from scatter. [ASTM D1003](https://store.astm.org/standards/d1003) applies to transparent plastic coupon haze and transmission only. The assembled floor needs its own inspection criteria.

## 7 · What the station can afford

Use the 10O equal shell split at 2.5 W/m² synthesis, 15 W/m² baseline for all surfaces, 10 pJ per new directional value, and 90 Hz. The 1,520.53 m² disk uses 800 W/m² for full near synthesis plus 1 W/m² for full bridge synthesis. Full refresh gives 19.1864 MW station load and −1.154 MW cold margin. The 7Y budget function receives equivalent compute work, without credit for extra light losses or duplicate electronics.

The reference contains 784 visibility transitions plus 392 initial states. If RGB writes followed exactly those bits, the near write fraction would be 1.6575%. This deliberately optimistic proxy excludes shading, motion within a visible region, reflections and changes in focus. At zero extra overhead the 18 MW allocation permits 2.4654%. At 5 W/m² extra it permits 1.8404%. At 25 W/m² even zero near writes exceed the allocation.

| Cost per exact test | Extra electronics | Station load | Margin to 18 MW |
|---|---:|---:|---:|
| 0.1 pJ | 0 W/m² | 17.99136 MW | +8.64 kW |
| 0.5 pJ | 0 W/m² | 17.99613 MW | +3.87 kW |
| 1 pJ | 0 W/m² | 18.00208 MW | −2.08 kW |
| 0.5 pJ | 5 W/m² | 18.00373 MW | −3.73 kW |

These prices are sensitivity inputs. Extrapolating the observed test fraction to 80 trillion near values/s/m² leaves approximately 0.83 pJ per exact test before other overhead and 0.19 pJ with the extra 5 W/m². Actual electronics costs are unknown. Separately meter memory traffic, margin updates, illumination, cooling and transient writes. Use separate cold plates, valved branches, leak pickup and independent cutoffs. At the 816 W/m² full-refresh local electrical case, treating all load as local heat with 4,000 J/kg/K and 5 K rise requires 0.0408 kg/s/m². This is a stress calculation. Never rely on sparse averages for peak protection.

## 8–9 · Access, interruption and orientation

The ideal vertical space to the spherical surface is 8.00 m at centre, 4.57 m at the active edge and 3.82 m at the rim. Deduct supports, baffles, utilities and protected sightlines before reserving any track. Conserve the underlying shell. Check actual access around both lower routes. No annular service volume or Gamma access is inferred.

With a verified intact deck and independent physical route, establish exclusion, mask affected near and far rays, capture the tray, isolate power and fluid, check darkness and retract interfaces. Lower the tray onto a restrained track. Stop on resistance. Refit and verify retention, leaks, thermal stability, timestamps, both views and seam registration. The code screens only prerequisites for exchange review. It grants no operating authority. Structural work requires its own closure.

Keep physical boundaries, tactile cues and independently powered route lighting recognizable without scene data. On invalid orientation or support status, hold affected use and defer movement decisions to established station safety personnel. Test obstruction, power loss, stuck-bright output, loss of one route and complete darkness of both optical channels without occupants. No evacuation performance or emergency lighting capability is certified.

## 10 · Prototype decision

Run python tools/ORION__ANALYSIS__DUAL_FLOOR__v1.0__2026-12-26.py and python tests/ORION__TEST__DUAL_FLOOR__v1.0__2026-12-26.py. The [viewer](ORION__MODEL__DUAL_FLOOR__v1.0__2026-12-26.html) estimates mass and price sensitivity. The [results](../catalog/ORION__RESULTS__DUAL_FLOOR__v1.0__2026-12-26.json) retain full per-frame check counts. All cases are offline.

For 10Q, replay direction-dependent colour and depth on a finite floor patch. Compare static scenery, a moving shadow, moving observer, reflective surface and abrupt scene cut. Count actual changed output values and bytes moved. Measure how much of the 2.4654% theoretical write budget survives before selecting a photonic storage technology. Keep structural coupons and optical measurements independent of that decision.
