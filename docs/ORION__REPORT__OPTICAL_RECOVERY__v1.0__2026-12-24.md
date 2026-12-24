# Orion L1 · 10K · Optical performance and failure recovery

**Proposed engineering study, 24 December 2026.** The strongest candidate for a bench test is a pair of independently supplied outputs sharing the same directions. Either must carry full calibrated output alone. A spare that takes over after a fault can restore every path and still leave a measurable interruption. Whether crew notice remains open.

## Evidence and scope

[10J](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/400) at 79a4aaf18155f4e3e0df9141178c05d0af74a1e8 supplies pupils, seam geometry and the inherited [7Y budget](ORION__REPORT__HOLOPHOTONICS__v1.0__2026-12-15.md). Both are proposals. Three synthetic walkers, one landmark, 180 held frames at 90 Hz, two eyes and 49 equally weighted points per eye yield 52,920 samples. No live session, human perception test or installed hardware. Trials isolate effects. Combining their best cases would require simultaneous verification.

## Angular output, relay transmission and both eyes

Assume unit target luminance. Model directional response as cos(angle) raised to 0, 1 or 2, an assumed transfer curve independent of geometric projection. Multiply by 0.60, 0.80 or 0.95 for the nearest rounded relay outside the panel face. The independent 6 mm radius centre takes priority at 0.90 transmission. Of all samples 20,773 use relays and 106 use the centre. Assume ideal per-direction calibration capped at 1×, 2× or 3× drive. Actual normalized output is the smaller of unity and throughput times available drive. No absolute luminance or efficiency is known.

For linear cosine falloff and 80% relay transmission, the dimmest pupil mean rises from 41.95% to 83.89% to 100%. The largest simultaneous left/right difference first **increases** from 10.65 to 16.11 percentage points as the brighter paths reach target first, then falls to zero. At 2×, 446 of 1,080 eye-frames fall below the illustrative 95% threshold. The weakest path needs 2.38445× capacity. A matched pair can still be dim. These are light averages, with no claim about focus, colour, depth fusion or optical phase.

## Synchronization across the chamber

10J found a bridge sightline requiring 40 floor and 58 shell samples at once. Use one presentation timestamp across both surfaces, relays and standby. For a moving feature, relative angular error in arcminutes equals degrees per second × milliseconds × 0.06. At 30°/s a 0.5 ms offset gives 0.9 arcminute and a stale frame gives 20. At 90°/s the same offset gives 2.7. A trial one-arcminute budget at 90°/s allows 185 microseconds total skew, including scanout. This is a design comparison, with no perceptual threshold assumed. Test with timestamped moving edges and simultaneous optical pickups on both surfaces.

## Fault timing and continuity

Remove the upper-right panel. Surviving relays take overlapping paths immediately. For remaining affected paths assume a 750 mm backup, full calibration, current scene data and instantaneous restoration after detection plus startup. Sweep 177 onset frames at four quarter-frame offsets. Integrate the affected fraction of each held pupil over the outage within each frame. Equal sharing retains half the affected light until the surviving output increases to full. These are engineering probes with no failure probabilities.

| Detection + startup (ms) | Worst single-eye frame loss, dark standby | Equal sharing |
|---|---:|---:|
| 0 + 0 | 0% | 0% |
| 0.2 + 0.3 | 4.5% | 2.25% |
| 1 + 2 | 27% | 13.5% |
| 4 + 8 | 100% | 50% |
| 12 + 18 | 100% | 50% |

At 3 ms the peak binocular gap also reaches 27 or 13.5 percentage points. For an illustrative 5% frame-loss ceiling the fully affected eye allows 0.556 ms dark or 1.111 ms shared. Longer faults can span several frames. A frame-boundary-only restart adds up to another 11.11 ms of waiting. The model assumes mid-frame switching and excludes ramp, overshoot and stale data.

## Adjacent failures

The upper-right loss alone leaves 15,435 missing samples before takeover. Removing both upper panels leaves 22,946. One upper-right backup leaves 6,729 missing and at least one completely dark pupil. A mirrored second backup closes the sampled gap. Each footprint extends from −12 to 750 mm on its local axes. Centre and lower relays remain powered. Two backups sharing a failed feeder cannot earn this result. Physical removal may also take the backup aperture with it. Preserve independent optical exits or declare that region unavailable.

## Power and heat

Retain 6,000 equivalent views, one arcminute and 1 nJ/sample. The inherited full shell plus disk spans about 46,759 m². Each additional continuous W/m² costs 46.76 kW. The 15 W/m² baseline leaves 64.41 kW under the trial 18 MW allocation, about 1.38 additional W/m² across the chamber.

| Total W/m² | Station MW | Cold margin MW | Allocation |
|---:|---:|---:|---|
| 15 | 17.936 | +0.285 | fits |
| 16 | 17.982 | +0.231 | fits |
| 16.5 | 18.006 | +0.204 | exceeds |
| 20 | 18.169 | +0.016 | exceeds |
| 21 | 18.216 | −0.038 | exceeds |
| 30 | 18.637 | −0.522 | exceeds |

The hot margin stays positive in this sweep. Drive capacity does not determine continuous demand. Measure idle electronics, conversion losses, any duplicated rendering and local heat flux separately. The concentrated landmark sample cannot establish how much of the sphere needs extra drive.

## Review and reproduction

Run python tools/ORION__ANALYSIS__OPTICAL_RECOVERY__v1.0__2026-12-24.py then python tests/ORION__TEST__OPTICAL_RECOVERY__v1.0__2026-12-24.py. The [results](../catalog/ORION__RESULTS__OPTICAL_RECOVERY__v1.0__2026-12-24.json) contain all sweeps. The [calculator](ORION__MODEL__OPTICAL_RECOVERY__v1.0__2026-12-24.html) isolates the frame-start bound and power trade. All changes are additive and offline.

For 10L, test a four-panel junction and a separate floor/shell pair under load. Interrupt one driver, two neighbours and a common feed. Measure per-eye output, time to first correct frame, skew, electrical draw and temperature. Include stuck-bright faults. Keep unsupported regions out of precision work until recovery is verified. No operating rule or installation has been adopted.
