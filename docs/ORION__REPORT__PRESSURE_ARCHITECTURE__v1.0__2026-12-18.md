# Orion 9M | Pressure architecture and circulation

Review proposal on [9L](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/309) at 762a751b9057257132628504fe88f9268fa8718f. [Interactive study](ORION__MODEL__PRESSURE_ARCHITECTURE__v1.0__2026-12-18.html) · [Analysis](../tools/ORION__ANALYSIS__PRESSURE_ARCHITECTURE__v1.0__2026-12-18.py) · [Cases](../catalog/ORION__RESULTS__PRESSURE_ARCHITECTURE__v1.0__2026-12-18.json) · [Tests](../tests/ORION__TEST__PRESSURE_ARCHITECTURE__v1.0__2026-12-18.py)

## What the drawing must reserve

Use nested pressure vessels around occupied space. Carry wheel loads in the rotating frame and Observatory loads in the cradle. Give neither frame airtightness credit. Place inspectable end closures on each inhabited barrel and sealed penetrations where services cross. Outer debris and radiation protection must allow inspection of the inner shells. Separate pressure retention, smoke control and shelter endurance in the design review.

| Area | Proposed section | Failure to guard against |
|---|---|---|
| Wheel | Eight isolatable arcs. Put radial bulkheads at sector boundaries, away from cabin doors. Retain circulation in both directions and reserve local shelter at sectors 0 and 4. | A sector breach closes both ends. The opposite path may remain usable. Both spokes still depend on the hub. |
| Spokes and hub | Use pressure cabins within guides. At the centre use a matched moving transfer chamber, with one hatch facing the rotating landing and one facing the stationary landing. Close and prove both before changing speed. | A continuous open passage across a moving joint could couple both atmospheres. No rotary seal earns sole containment credit. |
| Fixed trunk | Divide crew and service decks with a pressure floor. Use separate transverse walls on each deck along actual room boundaries. Protect the crossover as a lock. | The three 9L marker planes at −30, 0 and +20 m cannot simply cut through rooms. A common transfer loss removes Hub and Crossover together in this trial. |
| Aft | Reserve separately enclosed shelter bays accessible from Medical and Engineering. Provide an equipment withdrawal pocket and an isolated inspection passage on the Engineering side. | A shared corridor, ventilation return or supply can defeat separation. No alternate maintenance route is counted. |
| Forward | Maintain the existing refuge reservation. Carry its tube to a second sealed vestibule with its own shell penetration and independently supported approach. | Two tubes converging at one collar fail together. Penetration placement must clear the cradle and projection equipment. |
| Observatory | Retain one pressure envelope for the open immersive sphere. Put protected waiting areas outside it at the elevated entrance and lower approach. | A deck-side vestibule cannot protect someone still in the chamber. The lower 7.93 m approach gap remains unresolved. |
| MCP and Core | Keep the crew lock separate from hangar air. End routine travel at the controlled Core threshold. | Neither the cargo opening nor an equipment access panel provides an assumed escape path. |

For a first load check, a hypothetical 1.2 × 2.1 m hatch at 100 kPa differential carries 252 kN normal force from pressure alone. Require a load path through frame and wall, a separate equalization line and proof of pressure balance before ordinary release. This illustrative load sets no hardware rating. Wall thickness, fatigue, seals, clear passage for a stretcher and structural margins remain open.

## Crossing during pressure loss

An individual fully inside a sound lock can remain between closed doors. Evaluate only the healthy destination. Reuse the 9C transfer checks for clamping, alignment, synchronization, compatible pressure and opposite-door closure. Unknown evidence leaves release pending. A release permission never moves a person or completes a handoff.

An individual occupying a sill defeats the assumption that both sides can be isolated. Inhibit motion of that leaf, keep the far leaf closed, signal locally and request assistance. Treat the lock and affected side as potentially connected. Fall back to the next intact boundary and isolate bypass ducts. No successful retreat, survivable pressure interval or closure is presumed. If the lock itself fails, issue no automatic release. The interactive crossing trial ends at this decision. It does not simulate responders or automatically recalculate the connected leak.

Use local obstruction sensing without identity records. Reserve independent door power, position indication, manual controls, pressure taps on both sides, interseal leak checks and accessible isolation valves. On restoration verify structure, atmosphere, valve state, hatch seating and equalization before clearing a boundary. No remote command overrides an occupied sill in this proposal.

## What the route trials establish

The [9C network](../tools/ORION__ANALYSIS__STATION_CIRCULATION__v1.0__2026-12-17.py) supplies topology and route search. [9K](ORION__REPORT__MERIDIAN_NETWORK__v1.0__2026-12-18.md) and [9L](ORION__REPORT__STATION_INTEGRATION__v1.0__2026-12-18.md) constrain service access. [7D](ORION__REPORT__STATION_SURVIVABILITY__v1.0__2026-12-13.md) motivates separated entrances. Preserve the [9E](ORION__REPORT__MERIDIAN_RESCUE__v1.0__2026-12-17.md) restriction on rescue during decompression.

The study removes all nodes of a failed volume after hypothetical successful isolation. Edges have unit cost. Counts describe locations, never occupants. The deck and MCP links are design assumptions. Neither the legacy lower lift nor the unbuilt floor connection earns credit. The lower collar and floor therefore start unserved. The wheel shelter candidates and forward refuge have no certified endurance.

| Trial | Additional locations without a shelter path |
|---|---|
| Upper collar lost | Observatory deck. A separate reserve collar removes this loss. |
| Fixed transfer lost | Reception, MCP crew lock and Medical form one group. Engineering and Operations form another. |
| Fixed transfer lost with both aft shelter reservations usable | None beyond the two unresolved lower locations |
| Service lane closed | Engineering and Core threshold |
| Bearing unavailable | Wheel separated from Hub. Local shelter paths remain within the wheel. |

The aft trial places shelter at each host node, so failure of that host also removes its shelter. Independent protected access from both groups to a common bay could be studied later. The graph cannot settle capacity, leakage, power, local oxygen, carbon dioxide removal, thermal endurance or time to rescue. No occupancy count, canon change, command reassignment or deployment follows. Emergency succession remains automatic under established human precedence. Routine relief still requires acknowledgment.

## Next drawing and test

Section the upper and reserve collars against the actual stays. Fit the aft refuge pockets against Medical and Engineering without taking away maintenance clearance. Measure trapped air volume, leakage and response time for the obstructed threshold case before crediting a refuge duration.

Run `python tools/ORION__ANALYSIS__PRESSURE_ARCHITECTURE__v1.0__2026-12-18.py` then `python tests/ORION__TEST__PRESSURE_ARCHITECTURE__v1.0__2026-12-18.py` from repository root.
