# 10A | Can Orion sustain an ordinary Observatory week?

L1 design review, 20 December 2026. Parent [9Z #352](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/352), e946124c53ceca22b313c326da77301ecacf2fe7. [Results](../catalog/ORION__RESULTS__STATION_RECONCILIATION__v1.0__2026-12-20.json) · [Analysis](../tools/ORION__ANALYSIS__STATION_RECONCILIATION__v1.0__2026-12-20.py)

**Keep the seven research reservations in the working plan. Leave watch coverage open for review.** Every proposer has the nominal time. The late watch accumulates work despite successful morning transfers. A single maintenance window can exhaust the available relief overlap if a technical explanation must be given in person.

## The ordinary week

Each 02:00–02:00 day joins the protected 8O agenda to the 8F leave proposal via 8M identities. Two-hour bookings leave four hours before each proposer's shift ends. This is an upper bound before other duties, travel and cleanup. The last column is station-wide discretionary work outstanding on Delta, independent of research output.

|Day|Local time|Proposer|Question or task|Delta seats|Backlog|
|---|---|---|---|---:|---:|
|1|08–10|Maya Shepard|Conflict trajectory|4|2|
|2|08–10|Jiro Tanaka|Instrument audit|4|4|
|3|16–18|Amina Velin|Independent comparison|4|6|
|4|16–18|Amira Sato|Legitimacy|4|8|
|5|08–10|Jiro Tanaka|Mechanism check|4|10|
|6|08–10|Varya Lin|Migration|5|10|
|7|08–10|Alex Thorne|Review|5|10|

Three posts consume three Delta seats. Each remaining seat clears two work units against four arrivals. Five seats can keep pace but cannot clear accumulated work. One extra released seat on each of the first five nights would balance this fixture. No qualified person is identified by that calculation. Shepard owns roster adjustments. Retain leave, meals, exercise, sleep and unscheduled social time. The 8F earlier-sleep option leaves only 90 minutes of joint free time before hygiene and transit. No one is presumed available during that time.

The separate 8F disruption replay includes a day-three absence and a day-four missing confirmation. One morning post stays unresolved that day. Backlog ends at 12. Oppy flags a bearing at hour 52, Starling lacks acknowledgment at 76 and Archy's missing hour 100 leaves RiverThread's contiguous record at 99. The later receipts survive. Liora's optional activity and private exchanges are outside this calculation. These L1 companions never inherit human command.

## Where maintenance meets the research watch

The 8N 05:00–07:00 continuity probe is separate from the later bookings. Apply the worst delivered 9D dedicated-car duration less one 240-second trip, rounded up to whole minutes, as additional 8B delay. Retain its door and crossing allowance. This is a stress comparison using the same delay for the incoming specialist, without assigning them to a specific car. If any passengers remain held, conservatively test unavailable access. No probability is inferred.

|Meridian case|Added minutes|Verified note|Live fallback|
|---|---:|---|---|
|Watch exchange|8|06:07|06:17|
|Shuttle arrival|11|06:10|06:20|
|Maintenance|16|06:15|Open|
|Tow recovery|15|06:14|Open|
|No recovery|Unknown|Open|Open|

The fixture permits cover until 06:20. A checked note tolerates 21 added minutes and a live explanation 11. One additional second beyond either boundary fails under minute rounding. The note conveys research context only. Removing bilateral acceptance during an ordinary exchange leaves just 80 of 120 minutes observed. Preserve the unfinished work and arrange qualified relief. Do not assume the later booking happened or automatically cancel unrelated work.

## Physical and operational register update

Read alongside [7Z physical register](ORION__REGISTER__PHYSICAL_DESIGN__v4.0__2026-12-15.md) and [operating register](ORION__REGISTER__WHAT_MUST_BE_TRUE__v4.0__2026-12-15.md). Earlier proposals remain traceable.

|Source and physical reservation|Operational requirement and unresolved evidence|
|---|---|
|6D crew passage, 6D-7 shielding, 7B receipts|Protect return capacity and shielded access throughout a tour. No resupply or replacement crew credited this week. Operator, dose and actual inventory remain open.|
|7Z and 9X forward 120 m immersive sphere, elevated bridge and separate floor entrance|Preserve full-volume voyages and physical walking. The habitat rotates. Direct floor entry, protected shell crossing and recovery still need verification. A completed research readout establishes no physical voyage.|
|9X roughly 485 m axial assembly, fixed plant, docking, Medical, Engineering, command and Core|Preserve independent service access. Central lane closure strands Engineering and the Core threshold in the model. Keep proposed alternate drops uncredited. 9Y wide Lacewing maintenance overlaps MCP by 1.93 m.|
|9X 12 m rim, opposing 14 m terminals, 112 cabin doors, four shelter reservations|Closure of terminal 0 leaves 112 linked. Closing 0 and sector 2 leaves 84. Losing both terminals leaves zero. These are reachable doors, never a resident count.|
|9P two environmental rooms per side of the bearing|With W0 offline and 102 trial occupants, 60 on wheel and 42 fixed leaves zero wheel spare. Moving twelve onto the wheel creates a twelve-place deficit. Check receiving capacity before any relocation.|
|9Q–Z rotor-local coolant, opposed utility faces and segmented radiators|Reserve independent paths and accessible isolation valves. Demonstrate actual pipe routing, pressure drop, no-flow thermal mass, standby power and common-mode failures. No installed redundancy assumed.|

The 42 historical identities and 42 trial assignments do not establish a current manifest. The 102-person environmental cases and 112 cabin reservations cannot supply missing duty qualifications. 8K–M profile provenance is unchanged.

## Seven-day engineering replay

Each 9Z run covers 20,160 turns at one-second resolution. Steady peak 300.654 K. Thirty seconds of lost circulation every hour gives 301.216 K peak and 300.680 K final. Sampled daily maxima repeat to five decimals. Both retain 10.37 kW nominal watch reserve. The model holds broadside illumination, 0.25 absorption, COP 5, 25% cold load and 30 MJ/K storage constant. The independent 9Z ten-minute outage crosses the trial 305 K screen after 252 seconds. These results cannot price Observatory load changes or certify a whole station.

## Authority and next test

Orion's nonmilitary operator remains unspecified. Emergency command passes immediately to the highest available officer in established order. Records and acknowledgment follow. Specialists retain technical judgment. The 8K regression tests a sole available successor and unresolved peers with routine relief open. When both Thorne and Shepard are unavailable, precedence among available peer chiefs still needs a source or Pilot decision. No title, shift or software node resolves that gap.

For 10B, have Shepard's roster model compare protected maintenance windows against the same seven days. Identify who can actually be released, what work moves and whether the receiving watch can clear it without taking personal time. Track the outgoing officer through travel, rest and the next assignment. Keep the physical alternate route and pump qualification open in parallel.

## Reproduction

Python 3.10+ with NumPy. Set CANONREC to CanonRec 8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36 and CLOUDBANK to aurora-cloudbank-symbolic 2b0a7a2dfac44d4bcb33328d814efdaea6488e08.

    python tools/ORION__ANALYSIS__STATION_RECONCILIATION__v1.0__2026-12-20.py
    python tests/ORION__TEST__STATION_RECONCILIATION__v1.0__2026-12-20.py
    python tests/ORION__TEST__CREW_CENSUS__v1.0__2026-12-16.py

Roster, mesh receipts, bilateral decisions and faults are fixtures. Existing 8O, 9D, 9P and 9X records are read offline. The thermal and personnel studies share a duration, with no dynamic feedback between them. No independent crew decisions, station mutation, L2 write, canon promotion or deployment.
