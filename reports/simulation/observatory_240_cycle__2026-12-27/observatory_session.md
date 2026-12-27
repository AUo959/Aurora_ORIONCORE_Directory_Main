# Observatory Exercise — 240-Turn Complacency-Cycle Test Case

**Run:** 2026-12-27T10:59:02Z | **Horizon:** 240 turns | **Seeds:** 42, 7, 99 | **Pipeline:** committed mechanic stack via `gumas_memory_run`

> Senior staff convened in the Observatory to run the living-galaxy dynamic under standing conditions for a full 240-turn horizon — twice the canonical sim window — and certify it from instruments, not memory.

## Watch stations

| Officer | Seat | Station |
|---|---|---|
| Cmdr. Alex Thorne | Station Commander | presiding — go/no-go on the verdict |
| Lt. Cmdr. Maya Shepard | Executive Officer | conflict trajectory + wave analysis |
| Dr. Amira Sato | Chief Ethics Officer | legitimacy erosion + surveillance load |
| Jiro Tanaka | Chief Engineering Officer | engine telemetry integrity |
| Dr. Amina Velin | Symbolic Systems Research Lead | oscillation + attractor analysis |

## Verdict (Cmdr. Thorne): **DYNAMIC GALAXY — CERTIFIED**

*Living* (control) requires: conflict **recurs**, the galaxy does **not** freeze into permanent peace, and does **not** collapse. *Dynamic* adds two more, from MECH-REB-004: conflict has an **off-ramp besides war** (negotiated settlement), and the conflict **cast rotates** (wounds close and new ones open, instead of the same ~13 reopening). Determinism (same seed → identical trajectory): **CONFIRMED**.

> **D9 note (collapse criterion):** collapse is judged on the conflict **load**, not a stability scalar. Calibration showed the honest internal-conflict-aware stability reads ~0.29 at *known* collapse (the permanent-war baseline) and ~0.31 here — the scalar can't separate health from collapse, because conflict is only 10% of the index. What separates them is that the baseline pins ~4 civil wars with zero settlements; a healthy galaxy runs <3 that resolve. Both stability numbers are reported below for transparency; neither gates the verdict.

## Cross-seed summary

| Seed | floor | mature plateau | honest plateau | waves | settlements | onsets | off-ramp share | recurs | off-ramp | rotates | DYNAMIC |
|---|---|---|---|---|---|---|---|:--:|:--:|:--:|:--:|
| 42 | 0.388 | 0.404 | 0.340 | 3 | 79 | 90 | 0.88 | ✓ | ✓ | ✓ | **✓** |
| 7 | 0.392 | 0.414 | 0.341 | 3 | 85 | 95 | 0.90 | ✓ | ✓ | ✓ | **✓** |
| 99 | 0.385 | 0.409 | 0.327 | 4 | 93 | 102 | 0.91 | ✓ | ✓ | ✓ | **✓** |

## Seed 42 — trajectory (12 eras x 20 turns)

- **Shepard (conflict):** civil-wars/era `[0.2, 1.3, 0.8, 0.5, 1.1, 0.85, 0.85, 1.2, 1.75, 1.4, 1.3, 1]` — 3 wave(s), peaks at era(s) [1, 4, 8]; 245 civil-war-turns, 90 insurgencies formed.
- **Shepard (off-ramps):** 79 negotiated settlements vs military suppression — of which **69 (87%) brokered by a trusted neighbour** (MECH-DIP-002), the rest ground to exhaustion. settlements/era `[0, 0.25, 0.15, 0.2, 0.35, 0.35, 0.4, 0.35, 0.4, 0.55, 0.4, 0.55]` — war is no longer the only way a civil war ends, and diplomacy is the faster path.
- **Velin (oscillation + honesty):** engine stability/era `[0.617, 0.611, 0.584, 0.57, 0.516, 0.491, 0.474, 0.442, 0.425, 0.42, 0.403, 0.405]` (floor 0.388); the **honest** internal-conflict-aware metric plateaus at 0.340 (floor 0.302) — D1 reveals the civil-war load the engine number masks.
- **Sato (legitimacy/complacency):** legitimacy/era `[0.653, 0.615, 0.579, 0.566, 0.544, 0.537, 0.524, 0.502, 0.487, 0.475, 0.468, 0.45]`; complacency/era `[0.045, 0.216, 0.381, 0.425, 0.39, 0.385, 0.398, 0.383, 0.329, 0.294, 0.309, 0.359]` — complacency builds in calm; conflict and *settlement* both renew the order (the latter is the peaceful path). 8 peace accords broke (MECH-DIP-003) — settled peace binds but is not unconditional; a broken brokered peace burns the broker's trust.
- **Velin (authentic decisions):** settlement rate by culture `{'hyper_rational': 0.228, 'sunk_cost': 0.125, 'status_quo': 0.206}` — spread 10% (MECH-GOV-002). Belligerent/face-saving cultures (zero-sum, sunk-cost) grind on; rational/survivalist orders take the off-ramp — same conditions, different choices.
- **Shepard (power politics):** trust toward the hegemon — balancers 0.5423, bandwagoners 0.71 (gap +0.17, MECH-POW-001). Proud/defensive cultures balance *against* the strongest; pragmatic/survivalist ones bandwagon *with* it — power politics decided by culture.
- **Sato (internal politics):** 9 successions (4 coups, 5 elections), 3 factions changed regime + culture (MECH-GOV-003) — a fallen leader's grip lost to scandal and illegitimacy; the new order decides differently, so politics shifts the faction's trajectory.
- **Velin (emergent consequence):** 5 factions permanently lost territory to their wars; economic-ceiling spread 0.16 (was ~0); war-torn factions end +0.258 weaker in power than the spared (MECH-TER-001) — a war's outcome reshapes the map, the economy, and the balance of power.
- **Tanaka (war economy):** economic health (output/potential) — at war 0.2821, at peace 0.7802 (gap +0.50, MECH-ECO-001). The economy busts in war and booms in reconstruction; a depressed economy feeds unrest, closing the loop war → economic depression → grievance.
- **Sato (cultural cost of conquest):** holding reconquered ground, 50 assimilation-impositions bred identity grievance vs 105 tolerant accommodations earning legitimacy (MECH-CUL-002) — conquest costs differently depending on the conqueror's culture (modest by design).
- **Tanaka (engine):** 90 insurgencies formed and retired (cast rotation; was ~13 pre-graft), 3185 migrations, 0 fragmentation events — engine phases all live.

## Seed 7 — trajectory (12 eras x 20 turns)

- **Shepard (conflict):** civil-wars/era `[0, 0, 0.75, 1.3, 0.55, 1.2, 1.1, 1.2, 1.4, 2, 1.7, 1.7]` — 3 wave(s), peaks at era(s) [3, 5, 9]; 258 civil-war-turns, 95 insurgencies formed.
- **Shepard (off-ramps):** 85 negotiated settlements vs military suppression — of which **80 (94%) brokered by a trusted neighbour** (MECH-DIP-002), the rest ground to exhaustion. settlements/era `[0.05, 0.05, 0.3, 0.25, 0.3, 0.4, 0.4, 0.35, 0.65, 0.4, 0.6, 0.5]` — war is no longer the only way a civil war ends, and diplomacy is the faster path.
- **Velin (oscillation + honesty):** engine stability/era `[0.63, 0.64, 0.611, 0.571, 0.514, 0.487, 0.449, 0.458, 0.429, 0.428, 0.43, 0.407]` (floor 0.392); the **honest** internal-conflict-aware metric plateaus at 0.341 (floor 0.304) — D1 reveals the civil-war load the engine number masks.
- **Sato (legitimacy/complacency):** legitimacy/era `[0.657, 0.623, 0.587, 0.569, 0.544, 0.527, 0.506, 0.508, 0.486, 0.47, 0.467, 0.449]`; complacency/era `[0.047, 0.27, 0.446, 0.396, 0.404, 0.386, 0.374, 0.388, 0.308, 0.318, 0.334, 0.363]` — complacency builds in calm; conflict and *settlement* both renew the order (the latter is the peaceful path). 11 peace accords broke (MECH-DIP-003) — settled peace binds but is not unconditional; a broken brokered peace burns the broker's trust.
- **Velin (authentic decisions):** settlement rate by culture `{'hyper_rational': 0.252, 'status_quo': 0.192, 'sunk_cost': 0.14, 'zero_sum': 0.147}` — spread 11% (MECH-GOV-002). Belligerent/face-saving cultures (zero-sum, sunk-cost) grind on; rational/survivalist orders take the off-ramp — same conditions, different choices.
- **Shepard (power politics):** trust toward the hegemon — balancers 0.5927, bandwagoners 0.6739 (gap +0.08, MECH-POW-001). Proud/defensive cultures balance *against* the strongest; pragmatic/survivalist ones bandwagon *with* it — power politics decided by culture.
- **Sato (internal politics):** 6 successions (3 coups, 3 elections), 4 factions changed regime + culture (MECH-GOV-003) — a fallen leader's grip lost to scandal and illegitimacy; the new order decides differently, so politics shifts the faction's trajectory.
- **Velin (emergent consequence):** 5 factions permanently lost territory to their wars; economic-ceiling spread 0.31 (was ~0); war-torn factions end +0.201 weaker in power than the spared (MECH-TER-001) — a war's outcome reshapes the map, the economy, and the balance of power.
- **Tanaka (war economy):** economic health (output/potential) — at war 0.2648, at peace 0.7388 (gap +0.47, MECH-ECO-001). The economy busts in war and booms in reconstruction; a depressed economy feeds unrest, closing the loop war → economic depression → grievance.
- **Sato (cultural cost of conquest):** holding reconquered ground, 124 assimilation-impositions bred identity grievance vs 47 tolerant accommodations earning legitimacy (MECH-CUL-002) — conquest costs differently depending on the conqueror's culture (modest by design).
- **Tanaka (engine):** 95 insurgencies formed and retired (cast rotation; was ~13 pre-graft), 3099 migrations, 0 fragmentation events — engine phases all live.

## Seed 99 — trajectory (12 eras x 20 turns)

- **Shepard (conflict):** civil-wars/era `[0, 0.9, 1.85, 1.15, 1.25, 1.9, 1, 2.05, 2.2, 1.85, 2.05, 1.6]` — 4 wave(s), peaks at era(s) [2, 5, 8, 10]; 356 civil-war-turns, 102 insurgencies formed.
- **Shepard (off-ramps):** 93 negotiated settlements vs military suppression — of which **79 (85%) brokered by a trusted neighbour** (MECH-DIP-002), the rest ground to exhaustion. settlements/era `[0.05, 0.2, 0.35, 0.2, 0.25, 0.45, 0.45, 0.5, 0.6, 0.4, 0.7, 0.5]` — war is no longer the only way a civil war ends, and diplomacy is the faster path.
- **Velin (oscillation + honesty):** engine stability/era `[0.614, 0.624, 0.575, 0.542, 0.49, 0.493, 0.478, 0.449, 0.447, 0.43, 0.416, 0.408]` (floor 0.385); the **honest** internal-conflict-aware metric plateaus at 0.327 (floor 0.297) — D1 reveals the civil-war load the engine number masks.
- **Sato (legitimacy/complacency):** legitimacy/era `[0.654, 0.618, 0.583, 0.561, 0.534, 0.524, 0.523, 0.504, 0.506, 0.492, 0.462, 0.454]`; complacency/era `[0.047, 0.239, 0.34, 0.359, 0.38, 0.35, 0.326, 0.326, 0.234, 0.256, 0.297, 0.323]` — complacency builds in calm; conflict and *settlement* both renew the order (the latter is the peaceful path). 11 peace accords broke (MECH-DIP-003) — settled peace binds but is not unconditional; a broken brokered peace burns the broker's trust.
- **Velin (authentic decisions):** settlement rate by culture `{'hyper_rational': 0.244, 'sunk_cost': 0.133, 'status_quo': 0.2, 'zero_sum': 0.155}` — spread 11% (MECH-GOV-002). Belligerent/face-saving cultures (zero-sum, sunk-cost) grind on; rational/survivalist orders take the off-ramp — same conditions, different choices.
- **Shepard (power politics):** trust toward the hegemon — balancers 0.5431, bandwagoners 0.6681 (gap +0.12, MECH-POW-001). Proud/defensive cultures balance *against* the strongest; pragmatic/survivalist ones bandwagon *with* it — power politics decided by culture.
- **Sato (internal politics):** 6 successions (3 coups, 3 elections), 5 factions changed regime + culture (MECH-GOV-003) — a fallen leader's grip lost to scandal and illegitimacy; the new order decides differently, so politics shifts the faction's trajectory.
- **Velin (emergent consequence):** 5 factions permanently lost territory to their wars; economic-ceiling spread 0.34 (was ~0); war-torn factions end +0.219 weaker in power than the spared (MECH-TER-001) — a war's outcome reshapes the map, the economy, and the balance of power.
- **Tanaka (war economy):** economic health (output/potential) — at war 0.2932, at peace 0.7514 (gap +0.46, MECH-ECO-001). The economy busts in war and booms in reconstruction; a depressed economy feeds unrest, closing the loop war → economic depression → grievance.
- **Sato (cultural cost of conquest):** holding reconquered ground, 182 assimilation-impositions bred identity grievance vs 100 tolerant accommodations earning legitimacy (MECH-CUL-002) — conquest costs differently depending on the conqueror's culture (modest by design).
- **Tanaka (engine):** 102 insurgencies formed and retired (cast rotation; was ~13 pre-graft), 3028 migrations, 0 fragmentation events — engine phases all live.

## Reading

Over the full 240-turn horizon the galaxy now shows **dynamic** behaviour, not merely controlled. Conflict still recurs in waves (the complacency cycle, MECH-SOC-006), but civil wars now **end**: a grinding, costly, stalemated insurgency can reach a negotiated **settlement** (MECH-REB-004) that retires it and spends its grievance, so the conflict **cast rotates** (dozens of distinct insurgencies form and resolve, where pre-graft the same ~13 reopened forever). War is no longer the only off-ramp. The honest, internal-conflict-aware stability (D1) sits well below the engine's headline number — the civil-war load the old metric masked — and is reported as the true reading. Nothing here is tuned to a target; the de-escalation rule is the engine's own (`calc_deescalation_probability`).

_Artifacts: `metrics.json` (full machine-readable), `per_turn.csv` (every turn x every metric). Re-run: `python3 tools/observatory_240_cycle.py`._
