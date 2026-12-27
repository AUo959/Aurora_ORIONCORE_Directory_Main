# Orion 7B | One interval between major receipts

[Machine-readable results](../catalog/ORION__RESULTS__STATION_INTERVAL__v1.0__2026-12-13.json) · [Operating register v1.3](ORION__REGISTER__WHAT_MUST_BE_TRUE__v1.3__2026-12-13.md) · [Physical register v1.3](ORION__REGISTER__PHYSICAL_DESIGN__v1.3__2026-12-13.md) · [7A section](ORION__REPORT__INTEGRATED_STATION__v1.0__2026-12-13.md)

Base 10d34abff3b6df821ae01c351fbbc712fed52f40. Offline study. Keep CL-002, a separate approach from docking to the Core. Define reserve days against person-days and require verified cooling before operational use. No station state, people, endpoint permissions or canon changed.

## A choice of where to wait

On study day 163 at 06:00 a six-worker-hour equipment move competes with watch turnover. In the split case one eligible specialist finishes the one-hour watch task first. Handling takes seven elapsed hours including the wait. With two specialists it takes four. The shared lobby allows handling to finish in six but delays the watch task until the path clears. The model holds the engine for six hours. This priority rule is an experiment, not station doctrine.

| Approach | Start slots with no hold | Longest hold | Earliest logistics choice | Earliest minimum-hold choice after availability |
|---|---:|---:|---|---|
| Shared | 4 / 24 | 7 h | 06:00 | 07:00 |
| Separate | 24 / 24 | 0 h | 06:00 | 06:00 |

The shared approach avoids holds at 07, 08, 15 and 16 given this shift pattern. The two planning objectives disagree under shared access. No narrator or Liora settles the dispute. This is an objective comparison, not a human argument. Assess whether keeping physical separation is worth its volume versus waiting one hour. The 24 starts are sensitivities, not equally likely traffic. Egress, queues at the transfer, travel time, noise and common utility failures remain unresolved.

## A continuous 180-day reference

Use 24-hour study days indexed 0–179 and the 7A shift counts. Crew Life advances 48 synthetic posts continuously across 4,320 hours. Their 207,360 person-hours include 59,760 on shift, 60,480 asleep, 56,520 personal, 10,980 recreation, 10,980 meals and 8,640 hygiene. These are single-activity time labels. They cannot establish whether everyone had adequate rest, ate well or enjoyed the day. The eight visitors add life-support load only. They do not become extra workers. Post continuity substitutes for individual identity across rotations.

CloudBank AssignmentCoordinator assigns existing Agent and Task fixtures using on_shift_awake. One designated worker per shift, or two in the labor comparison, is eligible. One unit of work per worker-hour, reassignable at each hour. The 720 service tasks at 02, 06, 14 and 22 have a systems tag that matches the designated workers. Weekly care requires four hours, starting on day zero. One equipment movement follows an in-window receipt. This subset uses 830 worker-hours in the reference. No claim of full staffing, individual qualifications or a full maintenance backlog. Receipt day is the date routine supplies become usable. The subsequent move is for equipment.

The nominal case assumes 18 MW available and 18 MW heat rejection for the electrical load proxy. The 7A check, overdue service and shift availability gate the base turn plus completion bonus from the powered-watch policy. The reference asks for 5,040 turns. A single local GUMASAdvancedEngine run at seed 808 actually executed that schedule, reaching 840, 1,680, 2,520, 3,360, 4,200 and 5,040 turns at 30-day boundaries. Only the counts return. No L2 content, feedback task injections, live clock, mesh or observer writes. Alternative cases calculate turn requests only. Shared access requests 5,034. Without verified cooling or with 16.2 MW and no load shedding, the conservative rule withholds all requests. Those holds are model decisions, not predicted outages. The labor queue continues as a planning comparison. No physical energy cost per turn has been established.

## Stores and passage

The 72 mass cases cross three first receipt dates, three opening stock levels, two passenger allocations, two return inventories and two maintenance models. Forty cover all three routine accounts. These are conditional cases, not probabilities. Ten watch plans use selected cases. No emergency inventory credit. Model all subsequent demand even after a shortfall, stop watch claims at the start of the first affected day, and preserve the shortfall even if later delivery occurs.

* Eight paired seats are hypothetical, with three days of overlap on days 61–63. Without verified through service the eight requests remain overdue. No vessel was dispatched. At peak, 56 people require supplies. Carrier consumables stay outside the 48-post accounts.
* With 210 days of opening stock and a day-163 receipt, the reference ends with 6,249.6 kg of food solids, 4,838.4 L of water makeup and 280 kg titanium. Prior returns bring Earth demand to 33.9082 t. An empty recovery bank leaves 0.6434 t outside the 45 t slot. The competing high-demand model needs 234.7704 t. Routine goods take precedence. Unmanifested equipment is recorded but no component failures are inferred from missing tonnage.
* Receipt days 223 and 340 fall beyond the horizon. Both leave 24.1378 t of reference maintenance imports outstanding. With exactly 180 resident-days of stock per post, the visitors cause a day-179 shortfall of 14.88 kg food solids and 11.52 L water. Without overlap these accounts reach zero at the boundary. With 90 days of stock, the first gap is day 89 with overlap, day 90 without. The readout's food-only 90-day figure is extended to all three stocks solely as a stress test.

## Voluntary activity boundary

The no-grant comparison generated no display appearances. Separately, an optional, hash-pinned Liora draft ran with a synthetic Crew Lounge screen and immediate positive display acknowledgement. No Frontier Watch dependency. At 19, 20 or 21 the fixture chooser has a 6% chance per opportunity to select an available activity and avatar. It sees no personnel states. Off-duty synthetic sessions with separate seeded random streams make local choices. A favorite gives a .55 draw threshold and other options .10. Following a shared hour each session independently has a .5 continuation draw and chooses the original activity or its favorite. No outcomes are required. The screen is assumed visible to eligible sessions for this test. Room travel and actual presence sensing are absent.

At seed 808 there were 37 acknowledged offers and 59 shared activity-hours on 35 days. Of these hours 23 occurred without a fresh display. For example a story swap occurred at study hour 188 and continued at 189. These are hour records, not 59 distinct gatherings. No participation scores, identity lists, decline records, individual histories, private text or persistent chronicle events leave this comparison. The other 145 days contain no modeled group activity through this interface. They say nothing about other social life. Real friendship formation, disagreement between autonomous people and actual endpoint grants remain untested.

## Replay

Use the 7A checkouts and Python environment. Set CANONREC and CLOUDBANK to the pinned trees. The optional Liora input is tools/crew_life.py from [the separate draft revision](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/blob/7293c27d14fe97f2c1518e27d49e5d9125eedc7f/tools/crew_life.py). Supply the extracted file as LIORA_PORT. The analysis checks its SHA-256 before use. Omitting it returns null for both display comparisons. Omit ORION_7B_ENGINE to skip engine replay. Neither optional component is a runtime dependency for the station.

```sh
export PYTHONHASHSEED=0 ORION_7B_ENGINE=1
python tools/ORION__ANALYSIS__STATION_INTERVAL__v1.0__2026-12-13.py
python tests/ORION__TEST__STATION_INTERVAL__v1.0__2026-12-13.py
```

Next review the margin for omitted cargo, the effect of service priorities and measured heat rejection. Preserve days with no observed shared event as empty.
