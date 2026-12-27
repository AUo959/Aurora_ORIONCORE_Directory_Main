# Meridian 9D · Should the cars pass?

[3D timetable](./ORION__MODEL__MERIDIAN_TRAFFIC__v1.0__2026-12-17.html) · [Model](../tools/ORION__ANALYSIS__MERIDIAN_TRAFFIC__v1.0__2026-12-17.py) · [Results](../catalog/ORION__RESULTS__MERIDIAN_TRAFFIC__v1.0__2026-12-17.json) · [Tests](../tests/ORION__TEST__MERIDIAN_TRAFFIC__v1.0__2026-12-17.py)

Study on #300 at a1d866a1e66c230a8e352589d384fb1175b142e3. Keep the two dedicated 9C cars as the reference. Reserve space for a passing loop only after structural and rescue review. Test a separately powered retrieval vehicle before increasing dependence on a common spoke.

## Proposed hardware

Each rotating spoke has independently powered linear motor sections, captive guidance, holding brakes and one terminal at each end. Two independently driven cabins would depart opposite ends together. Reserve the entire movement before departure. Split the guideway into two lanes around mid-radius, with separate holding pockets at the approaches. Require confirmed turnout position, clear exit and positive separation before releasing either cabin. Hold both on loss of confirmation. Keep the 9C pressure and frame interlocks at the hub. No occupied cabin changes spokes or crosses a moving junction without capture. Independent propulsion still requires coordinated dispatch.

A candidate branch runs between radii 20 and 48 m. Horizontal offset in the viewer is exaggerated. Cabin clearance, track curvature, switch locks, reaction loads, Coriolis effects, braking distance and the ability to recover either cabin with its neighbor blocked remain unverified. No new pressure volume has been authorized. The extra lane needs a new structural envelope. The animation places the wheel at x=0, radius 67.07 m, 2 rpm, and fixed Observatory at x=90 m, radius 60 m. The purple external arc is only a reservation. The replay illustrates phase and direction, not acceleration or actual bearing clearances.

## Dispatch experiment

Each spoke starts with a six-place car at the wheel. The loop adds one at the hub. A request can dispatch a car empty for pickup. Medical calls take the next eligible whole cabin without preempting a movement. Other riders queue by arrival within each direction. Ideal pooling assumes access to either landing without added walking time. A 240 s crossing includes terminal service. Add a trial 30 s for coordinated passing. No independent mid-spoke overtaking. The loop also doubles fleet size, so this comparison cannot isolate the benefit of switching alone.

| Synthetic calls | Dedicated last delivery, seconds | Loop last delivery, seconds |
|---|---:|---:|
| 16 inward at opening | 720 | 540 |
| Plus 12 outward | 720 | 540 |
| Plus medical call at 70 s | 720 | 540 |
| 16 inward and 22 shuttle passengers outward at 90 s | 960 | 810 |
| Exchange with one spoke closed | 1200 | 810 |
| Exchange with 180 s common power interruption | 900 | 720 |
| Exchange with 900 s tow delay on one spoke | 1140 | 1170 |
| Seven unscheduled riders in four parties | 960 | 870 |

At 120 s additional passing time the morning advantage disappears. The medical call takes 650 s from request to delivery with dedicated cars and 470 s with the loop. No clinical response target or stretcher qualification is asserted.

At second 90 the fault trials suspend affected trips. Power restoration assumes safe restart. Tow assumes external help restores motion after fifteen minutes. Neither is demonstrated hardware. In the indefinite hold trial six people remain aboard the disabled dedicated car versus twelve across the two loop cars. The unaffected spoke finishes its share. Do not rank incomplete service by last delivery. Verify isolated survival time, communication, mechanical capture and evacuation access before crediting any rescue. The next decision is whether a separate rescue path fits without sharing the failed bearing, power bus or blocked track.

Run the Python study then its tests in the 9C environment. No canon, roster or live system changes.
