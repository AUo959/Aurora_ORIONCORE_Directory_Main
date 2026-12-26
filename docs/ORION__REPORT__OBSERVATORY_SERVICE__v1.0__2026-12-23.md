# 10G | Servicing the immersive Observatory

L1 design review • 23 December 2026 • [10F draft #396](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/396) at 490157f14de3d2de75b2b1cfb68e3ad823a53570 • [Results](../catalog/ORION__RESULTS__OBSERVATORY_SERVICE__v1.0__2026-12-23.json) • [Analysis](../tools/ORION__ANALYSIS__OBSERVATORY_SERVICE__v1.0__2026-12-23.py)

**Preserve the 60 m optical radius. Test local rear-access bays connected by service tracks before reserving a continuous occupied shell.** Protect both bridge and floor entry. Keep day three's research reservation pending a verified work boundary or a replacement service window.

## 1. Structure and pressure

The [7Z layout](ORION__REPORT__STATION_SYNTHESIS__v1.0__2026-12-15.md) fixes the trial sphere at x=90 m. The habitat rotates separately. The 44 m disk at local y=−52 has a 40 m active walking diameter. The elevated command deck and both lower routes remain. [Pressure architecture](ORION__REPORT__PRESSURE_ARCHITECTURE__v1.0__2026-12-18.md) keeps one chamber pressure envelope. [9X](ORION__REPORT__INTEGRATED_ORION__v1.0__2026-12-19.md) leaves collars and exterior connections unresolved. No existing annulus is assumed available.

Proposed section from viewer outward — optical face, replaceable light and steering module, surveyed mounting frame, isolated power/data and coolant connections, service clearance, independent pressure boundary and external protection. The load-bearing walking floor needs its own transparent load path and accessible underside. A cassette must never serve as a pressure plug. Preserve physical edge cues during outages. Neither shell nor floor becomes a central screen.

## 2. Replaceable modules

[7Y](ORION__REPORT__HOLOPHOTONICS__v1.0__2026-12-15.md) counts the complete shell plus disk, including surfaces hidden from some viewpoints. Approximately 46,759 m² gives these equivalent square areas. Edge shapes, seams, penetrations and yield remain unresolved.

|Side|Equivalent units|Corner departure from tangent plane|Trial mass|Minimum round opening edge-on|
|---|---:|---:|---:|---:|
|0.5 m|187,038|1.04 mm|2 kg|0.531 m|
|1 m|46,760|4.17 mm|8 kg|1.016 m|
|2 m|11,690|16.67 mm|32 kg|2.008 m|

Trial depth 0.18 m and 8 kg/m². Allow additional clearance for handling fixtures. Start with a one-metre carrier holding smaller individually calibrated elements. Build and survey a curved test segment, record optical response and thermal deformation, then test removal, blind alignment and repeated reseating. No demonstrated mass, fabrication tolerance or supplier.

## 3. Space behind the image

Using 7Z's reported 2.62 m radial underside margin, moving optics inward 2 m leaves 0.62 m there and shifts the lower intersection by 4.24 m. At 3 m the envelopes overlap by 0.38 m. Even a positive residual does not preserve the optical paths. Moving a full 2 m layer outward adds about 93,527 m³ of gross envelope and extends each lower approach by 3.83 m. This is neither usable volume nor an approved pressure increase. Local outward pockets still need checks against stays, hoops, shielding, pressure and evacuation routes.

## 4. Calibration and replacement

Before withdrawal, identify the affected footprints, retain the previous calibration and isolate the service sector. Support the module mechanically, verify safe isolation, exchange it from behind and check connections. Survey pose, test time alignment, luminance, color, angular output, focus and seams at thermal equilibrium. Compare both eyes from both walkers and the bridge before releasing the affected region. Repeat after impact, thermal excursion or replacement. A one-arcminute angular offset corresponds to about 0.29 mm at 1 m and 17.45 mm at 60 m. These are geometric sensitivities. They do not establish tolerable registration error or coherent phase control.

## 5. Gamma and specialist boundaries

[10E](ORION__REPORT__ROBOTIC_WORKFORCE__v1.0__2026-12-22.md) supplies the 0.721 m rigid end-face diagonal. A 0.45 m port fails. A hypothetical 0.8 m opening passes that one bound but cannot pass the one-metre cassette edge-on and grants no route clearance. Consider external thermal surveys and inspection of approved attachment points. No internal flight, optical handling, magnetic grip, pressure access or labor savings credited. Oppy coordinates approved work, Janus retains safety checks and Engineering owns service release. Science separately validates the instrument.

## 6. Human access

Trial eight pole-to-pole meridian tracks at radius 61 m with equatorial staging and lateral travel on latitude arcs. The pole is 95.8 m from staging. Maximum equatorial cross-travel is 24.0 m. A conservative round-trip travel bound is 39.9 minutes at 0.1 m/s or 13.3 at 0.3 m/s. These add separate maxima and assume a clear path. Four and sixteen tracks are sensitivity cases. The one-metre radial offset is a path centre, not clearance. Use restrained carriers, captive tools and an independent recovery path. Lower access must avoid walking-floor supports and entry slabs. No gravity, continuous rail, suited-person fit, rescue time or safe occupied passage has been demonstrated.

## 7. Can an incomplete chamber support science?

Replayed 7Y's two walkers and elevated bridge for the same target, sampling both eyes. A half-metre-radius outage at each source removed both rays only for that viewpoint. The bridge's source is on the floor at local (16.575, −52, 0). A remote upper-shell patch removed none of the six. A tiny synthetic fault removed one eye's ray. The obstacle control retained true occlusion.

Permit a reduced observation only after checking all required positions, movement envelopes, focus and binocular continuity. Flag missing evidence explicitly. Suspend the affected view if one eye fails. Stop physical traversal if floor or edge integrity is uncertain. Never interpolate missing scientific evidence into a successful observation. Six rays cannot qualify an entire scene or authorize concurrent human servicing.

## 8. Deferred work and schedule

10F's ten proposed optical windows are 16:00–20:00 every third day. Aligning day one with [10A](ORION__REPORT__STATION_RECONCILIATION__v1.0__2026-12-20.md) gives one overlap in the available week, Velin's day-three 16:00–18:00 comparison. No extrapolation of that agenda beyond seven days. Shepard should seek protected time with Science and Engineering.

One pair, 60 minutes per window for access, isolation and release, then whole exchanges only. At a hypothetical 0.1% monthly service incidence, one-metre modules require 47 interventions. At 60 minutes each, 30 fit and 17 remain. Losing a whole window increases that to 20. At 30 minutes all 47 fit. At 120 minutes only ten fit. The 27 cases vary side, incidence and duration. These estimates consume the same 80 person-hours reserved by 10F. They assume zero initial backlog, work ready to batch and no separate calibration demand. Overhead could be too short for remote work.

Pending area is an upper proxy for equivalent affected surface if each pending module fails completely. It cannot predict fidelity loss. Prioritize by required rays and physical safety, then measured drift and queue age. A small floor defect can matter more than a large unused patch.

## Review handoff

Next validate a representative curved bay and floor cassette jointly, including withdrawal sweep, recovery, thermal drift and moving-eye tests. Resolve pressure and route interfaces before expanding the sphere. No new canon, deployment, live actors or actual hardware testing.

Use Python with the pinned 10F dependencies and companion checkouts.

    python tools/ORION__ANALYSIS__OBSERVATORY_SERVICE__v1.0__2026-12-23.py
    python tests/ORION__TEST__OBSERVATORY_SERVICE__v1.0__2026-12-23.py
