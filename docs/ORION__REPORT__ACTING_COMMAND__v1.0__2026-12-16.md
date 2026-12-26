# Orion 8I · A week with and without Thorne

Paired check against #279 at ba2d858aa5e280d7ebc8900b54450a272fac3f92. Keep the existing week and change Thorne's availability for all seven days. Constancy is the assumed reason for absence. No flight or permanent roster change is implied.

| Measure | Aboard | Away |
|---|---:|---:|
| Hours with Thorne as scheduled lead | 48 | 0 |
| Hours with Shepard as scheduled lead | 8 | 48 |
| Hours needing another qualified watch officer | 112 | 120 |
| Longest continuous interval requiring other officers | 16 h | 40 h |
| Selected work items complete by week end | 56 | 56 |
| Days ending with that day's command review unfinished | 1 and 2 | 1 and 2 |
| Same check at equal work rates | 1 | 1 and 2 |

Day one is Lin's leave day. The observation handoff is upstream of both command review and calibration. Day two is Shepard's leave day. With Thorne away, the additional eight hours from 06:00 to 14:00 join two 16-hour intervals into one stretch from day one at 14:00 through day three at 06:00. This interval needs multiple properly relieved watches. It is neither proof of a vacancy nor a proposal for a 40-hour shift.

**Design consequence.** Before adding staff or calling Shepard back, verify the qualified officer, handover and limits on delegated review for each interval. Give Lin's handoff a qualified alternate too. A watch officer may hold the watch without authority to close every command item. Shepard retains roster responsibility. Thorne retains his office. Both cases preserve an objection and require Aurora and ethics checks in the 8H review fixture.

## What the week exercised

The 8F clock and leave overlay supply hours. The 8H test selects the scheduled lead, with duty officers left unassigned where qualifications are unknown. The 10:00 review probe is separate from completing paperwork. Eight daily [watch tasks](../catalog/live_watch_scenario.json) use CloudBank Task dependencies and AuroraOrchestrator events. Trial assignments are Lin H3/H12/H21, Tanaka H4, Vu H22, Sato H6/H14, and the scheduled lead H7. These are workload proxies. No physical transfer, maintenance, approval or science outcome is certified.

Seed 8 selects one available item per working person per hour. Lin has four hourly choices between calibration and core work in each run. Aurora generates three insight pulses during active work aboard and nine away. Changes in the active set change the random stream. These counts carry no leadership score. The inherited work rates differ by character, with a unit rate for missing profiles. Equalizing them reveals that the day-two result depends partly on those assumptions.

The same 8F sleep model carries fatigue across the week without scoring judgment. The reviewed Liora fixture offers optional afternoon activities. Both runs yield three story swaps, three movie blocks and one coffee. These are synthetic choices from a limited menu. No attendance histories are retained. The 8G recovery check separately preserves Oppy's bearing mismatch, the missing relay acknowledgment and an unresolved handoff in Starling's draft after Archy and RiverThread restore chronology. Those are injected faults. The disagreement probe cannot establish how either officer handles criticism.

This is a small offline comparison. Real actor choices, spontaneous disputes, unplanned equipment failures, relief qualifications and feedback from delays into sleep remain unverified. No new rooms, command powers or personnel follow from these results.

Run the [paired checks](../tests/ORION__TEST__ACTING_COMMAND__v1.0__2026-12-16.py) with the 8H companion checkouts and 8D reviewed LIORA_PORT. Without the optional fixture the social comparison is omitted.
