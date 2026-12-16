# Orion 8A · An ordinary day

**Design study • 15 December 2026 • no canon or live state changes**

[Hour viewer](./ORION__MODEL__ORDINARY_DAY__v1.0__2026-12-15.html) · [Aggregate results](../catalog/ORION__RESULTS__ORDINARY_DAY__v1.0__2026-12-15.json) · [7Z layout](ORION__REPORT__STATION_SYNTHESIS__v1.0__2026-12-15.md)

Download the self-contained HTML to browse all 24 hours. Each slot starts at the indicated crew time. Its L1 event comes from advancing through that interval. The schedule, jobs and leisure are separate projections aligned by elapsed time. An event in the same interval does not confirm the projected activity.

## One day at seed 808

At midnight the schedule places six people on duty, twenty asleep and nine in hygiene time. That last group reflects fresh initialization. It establishes no simultaneous shower capacity. At 02:00 five take the next watch. At 06:00 fifteen start duty. The galley issues 26 portions, eleven to people whose recorded activity is eating. The other fifteen remain eligible for work through breakfast.

The work scheduler finishes the ring spin check during 06:00–07:00. At 09:00 it completes the scrubber rotation and stress telemetry review. Hydroponics follows in the next hour. These four selected tasks test scheduling and dependencies. Spin verification is a task label, with no telemetry attached. Research advances in four generic hourly intervals. The run establishes no particular scientific finding.

At noon everyone gets a portion. At 14:00 nine start work. Dinner serves 24 at 18:00. The resulting 85 portions fall 20 short of a three-per-profile comparison. Sleeping through service and eating while still counted at post need explicit galley and relief rules. No nutritional or individual judgment follows from those counts.

At 20:00 fifteen profiles have recreation time. Two synthetic pairs start games in the Deck 4 Observation Lounge. At 21:00 the Go pair continues and chess has a new pairing. At 22:00 another chess pairing forms while twenty profiles sleep and six stand watch. At 22:06 the station cycle wraps. Crew midnight comes 114 minutes later. Neither the schedule nor a game resets at the station wrap.

## What ran

* CloudBank [L1 runtime](https://github.com/AUo959/aurora-cloudbank-symbolic/tree/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation) ran without persistence, inbound messages or imposed emergencies. Its manifest reports CanonRec 1fc35f08a2937b10a2a3c15abe4b7ed39245b64e. Actual complement remains unknown. Character actions were zero. No independent human or conversational actor sessions participated.
* CloudBank OrionSimulationV2 supplied 35 distinct named profiles and native task allocation and effort. The separate [crew life model](../tools/crew_life.py) projected all 35 present for this trial. The 48-resident supply assumption remains separate. Names disambiguate placeholder IDs internally. Conflicting SIM identities between profiles and the technical register prevent inferring bridge authorization.
* The scheduler uses awake duty eligibility, hourly reassignment and the [powered watch](../catalog/powered_watch_scenario.json) tasks H2 at 06 and H4, H9 and H10 at 09. Benchmark emergent injections are off. Workers are assumed available locally. Job release times are fixtures. No individual route, certification, break, fatigue penalty or dialogue was verified. Unallocated watch time carries no inferred task.
* The existing powered-watch service rule adds one offline GUMAS turn per qualifying completion to one per hour, capped at four. The engine executed 26 turns. L2 outcomes never enter the L1 runtime. The 7Z two-pair power case held for 24 hours would reserve 430.454 MWh. This is a budget comparison only.
* [Lounge inventory](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/reference_sources/orion_station_life_infrastructure.md#L97-L119) supports both games. Assume one board each available and local access. Each free session draws independently with half probability of no game and a quarter each for chess and Go. Prior players first get a half chance to repeat their choice. Both must choose the same game again to continue. Existing pairs have priority, then roster order. These probabilities are uncalibrated. A matched pair models shared play without inferring enjoyment. Closing both boards removes every game and leaves all other output unchanged. Only aggregate play survives. No personal conversations, invitations, Liora display permissions or attendance records are supplied.

## Constraints for the station and its designers

| What must hold for this design | What to reserve in the layout |
|---|---|
| Relief has time to arrive and exchange responsibility. Adjacent hourly staffing sets have zero intersection at 02, 06, 14 and 22. | At 67.07 m radius the longest shortest arc on an unobstructed circular corridor is 210.71 m. At an assumed 1 m/s allow 211 seconds plus ten minutes of exchange, rounded up to 14 minutes. This only sizes a ring trial. Include door and queue delays separately. |
| Crew can reach the fixed Observatory and leave safely. | Carry the two spokes, shared hub and Deck A approach forward. Leave the missing collar and independent escape path unresolved. No bridge arrival, immersive voyage or continuous Observatory watch is credited. |
| Watchkeepers can eat with relief and night crews have access outside the service peaks. | Test a protected pickup point and staggered meals before sizing seating from portions. |
| Quiet off-duty use can coexist with research. | Preserve optional local recreation and the ability to close it independently. |

## 8B decision

Hourly ticks yielded six generic handoffs, six maintenance advances, four research advances, eight quiet slots and 67 fleet transitions. Quarter-hour ticks gave 26, 18, 20, 32 and 248 respectively over the same elapsed time. The clocks agree. Per-step draws give different opportunities for events. This single paired comparison cannot estimate real rates.

Prioritize a timed relief trial. Station operations should specify post qualifications and transfer of responsibility. Architecture should close the pressure route and provide transit bounds. Runtime maintainers should distinguish scheduled relief from stochastic background events and compare equal elapsed intervals at multiple cadences. Test a late arrival with the outgoing watch still responsible. Keep an uncovered post visible if relief cannot be established.

## Reproduction

Start from the 7Z parent e51757a10b2a54fd6a0027a73ff7ca367b571bd0 plus this change. Use a clean sibling aurora-cloudbank-symbolic checkout at the linked SHA with its runtime dependencies. The script checks HEAD. CANONREC points to the separate reference checkout above. Run from the control-plane root.

```sh
export PYTHONHASHSEED=0 CLOUDBANK=../aurora-cloudbank-symbolic CANONREC=../canon
python tools/ORION__ANALYSIS__ORDINARY_DAY__v1.0__2026-12-15.py
# Optionally set ORION_8A_BROWSER to a Chromium executable for Playwright.
python tests/ORION__TEST__ORDINARY_DAY__v1.0__2026-12-15.py
```
