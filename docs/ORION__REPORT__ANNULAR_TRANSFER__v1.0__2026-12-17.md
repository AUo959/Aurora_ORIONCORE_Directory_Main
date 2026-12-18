# 9H · Meridian annular exchange

[Replay](ORION__MODEL__ANNULAR_TRANSFER__v1.0__2026-12-17.html) · [Model](../tools/ORION__ANALYSIS__ANNULAR_TRANSFER__v1.0__2026-12-17.py) · [Results](../catalog/ORION__RESULTS__ANNULAR_TRANSFER__v1.0__2026-12-17.json) · [Tests](../tests/ORION__TEST__ANNULAR_TRANSFER__v1.0__2026-12-17.py)

On #304 at bfa7ab74be8e6f8f1593701b4635694b340ee324. Carry a paired single-plane ring forward as a space-saving option. Retain split planes for independent service. Neither arrangement has a verified structural fit.

## Mechanical proposal

Reserve a stationary circular guide centred on the wheel axis at 13 m, outside the 10 m bearing. Two separately driven captive carriages meet opposing rotating spoke ends at matched speed. Capture the sealed capsule before releasing its radial carrier. Keep all radial shoes recessed while indexing. Brake toward opposing fixed lobbies, lock mechanically and extend sealed axial connectors only when stationary. Require 9C interlocks before opening. Retract and verify clearance before spin-up. No permanent walkway bridges the moving joint.

A 4.4 m diameter cradle sweeps radii 10.8–15.2 m. One 4.6 m axial reservation leaves 1.7 m per face inside the 8 m wheel allowance. The 9G split layout needs 10.2 m. A single plane increases the assumed connector reach from 0.9 to 3.7 m at the old ±6 m lobby faces. Guide structure, retracting machinery, rescue access, independent catches, seals and through-spoke clearance have not been fitted. Do not count the entire width saving as usable. A jammed ring remains a common failure.

## Phase accounting

Start at simultaneous capture, excluding spoke travel. The 2 rpm wheel advances 12 degrees per second. For ramp duration T use half-cosine speed ramps between wheel speed and rest. Each covers half the distance of constant-speed travel. For actual stationary dwell D the wheel gains T+D seconds of phase. Return to the original spoke requires that sum to be a multiple of 30 s. Round the required dwell upward to that boundary. The output ends are earliest rejoin times. Holds have no end.

| Ramp each way | Landing angle from capture | Peak tangential acceleration | Rejoin with 30 s minimum dwell |
|---|---:|---:|---:|
| 10 s | 60° | 0.428 m/s² | 70 s |
| 15 s | 90° | 0.285 m/s² | 75 s |
| 20 s | 120° | 0.214 m/s² | 80 s |
| 30 s | 180° | 0.143 m/s² | 60 s |

Choose capture phase to suit the fixed doors. These are separate trials, not selectable ramps from one fixed release phase. The 30 s ramp happens to fit 30 s dwell exactly. One extra second pushes return to 90 s. At 15 s ramps, 45 s dwell fits a 75 s exchange. At 46 s one side needs 105 s. The other can still return at 75 s on a separate plane. Paired operation waits until 105 s for both.

A free independent restart in the same plane would put the early car at its peer's centre at 82.5 s in that case. The viewer stops at first envelope contact. This assumes a rejoined carriage stays on the ring, with no bypass, off-track stowage or alternate spoke. The split end view superposes two planes separated by a metre of axial clearance. Synchronized opposed motion preserves 26 m centre distance ideally. An unplanned asymmetric brake fault requires separate analysis.

## Energy and decisions

At 2.723 m/s the ideal kinetic energy available per moving tonne is 3.71 kJ, about 1.03 Wh. Recovering even all of it cannot establish a useful power reserve. Size braking independently of bus acceptance. Half-cosine ramps smooth endpoints but increase peak tangential acceleration above 9G's linear average. Neither passenger comfort nor throughput follows from one exchange. Test asynchronous faults, launch-phase waits, recovery and full traffic queues before selecting an architecture.

Run analysis then tests in the 9G environment. No canon changes or deployment.
