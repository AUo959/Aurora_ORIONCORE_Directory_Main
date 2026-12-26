# 10C | Orion between 01:00 and 06:40

L1 offline review · 20 December 2026 · [10B #356](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/356) at a6f7e6b7d553e6b182e1aa2415bd13970e78c3ea · [Analysis](../tools/ORION__ANALYSIS__OVERNIGHT_STATION__v1.0__2026-12-20.py) · [Results](../catalog/ORION__RESULTS__OVERNIGHT_STATION__v1.0__2026-12-20.json)

**Budget the change of watch as work.** Keep Delta's 01:00 wake time and test paid or otherwise duty-accounted preparation and relief overlap at both ends. Preserve sleep. Keep a qualified alternate clear of planned Meridian maintenance until degraded operation is tested. The available records cannot certify staffing.

## One trace, day three, seed 10

|Time|What the fixture permits|
|---|---|
|01:00|Delta wakes. Four assignments remain after leave. Charlie comes from the preceding day's 22:00 shift.|
|01:40–01:42|Three incoming team members request Meridian after washing, dressing and eating.|
|01:49|Last incoming person reaches the bridge. The team begins a 15-minute briefing.|
|02:04|Three positive qualification and bilateral response fixtures allow relief.|
|02:13|Charlie's outgoing group reaches the residential side, ahead of the 02:30 personal window.|
|03:00|One unposted assignment exists. A 30-minute analysis request still requires specific qualification and release.|
|05:00–05:20|Alpha wakes and the separate early pickup trial opens.|
|06:00, 06:01, 06:08|The three modeled morning transfers complete separately.|
|06:21|The grouped return estimate reaches the residential side. Breakfast is open. Nobody is assumed to eat, socialize or go straight to bed.|

This is a reproducible timing trace, not an account of independent human choices. The seven-day replay uses seeds 8–14. Its first handoffs span 02:02–02:09 and its estimated final returns span 06:17–06:21. Day one uses day seven's Charlie cohort as a cyclic boundary.

## Matched day-three trials

Each row uses the same 100 seed labels, 0–99. These counts describe the tested variations, not station reliability. The reference assumes pre-authorized 20-minute cover at each change, the proposed night pickup at sector 6, early Alpha pickup, two lanes, connected routes and affirmative human responses.

|Change from reference|By 02:00|By 02:20|Both changes complete|Latest successful Delta return|
|---|---:|---:|---:|---|
|Reference|15|100|100|06:27|
|Split food pickup near 0 and 4|39|100|100|06:27|
|Only scheduled 06:00 breakfast for incoming Delta|0|0|0|—|
|No Charlie extension|15|15|15|06:25|
|One incoming person ten minutes late|0|97|97|06:27|
|One lane available|2|100|100|06:30|
|Ten extra minutes of technical explanation|0|94|94|06:27|
|One lane, late arrival and extra explanation|0|16|16|06:28|
|No early Alpha pickup|15|100|0|—|
|One missing morning confirmation|15|100|0|—|
|Fleet assignments away|15|100|100|06:27|
|Fleet away plus absence|0|0|0|—|

The reference needed up to 11 minutes beyond 02:00. Moving pickup helped but still left 61 late changes. The meal control requires eating before duty. It cannot establish that every person needs food on waking. An unavailable transfer leaves coverage unresolved. No unattended post is marked filled, no unapproved overtime is assigned and no replacement is generated. In the missing-confirmation trace two posts transfer while one stays open. No collective return is credited.

## Staffing and the powered watch

[10B](ORION__REPORT__OPERATIONAL_COMPLEMENT__v1.0__2026-12-20.md) identifies Thomson, Kyros, Menon, Drev and Nguyen in the synthetic Delta pool. Their roles establish no blanket post endorsements. The model reserves three concurrent Observatory positions. It does not separately fill OOW, plant, security, medical or ethics response. Shepard owns routine coverage. Department heads must identify qualified primaries, alternates and release from competing work. Emergency succession is independent of acknowledgment, with unresolved peer precedence unchanged.

Use the [archived powered-watch receipt](../reports/simulation/powered_watch_v1__2026-06-13/engine_telemetry.json) and current scenario estimate for an illustrative 03:00 request. Only the estimated duration is reused. No new GUMAS incident is generated.

|Condition|Delta assignments|Gross unposted minutes 03:00–04:00|Response|
|---|---:|---:|---|
|Leave|4|60|Pending unless a qualified person is released. Then 30 minutes remain before ordinary work.|
|Fleet away|3|0|Keep pending even with an endorsement.|
|Fleet away plus absence|2|Unknown|One continuous post lacks a person. Escalate the coverage gap first.|

No ordinary work units are converted to minutes. Any displaced assignment needs a new owner or an explicit deferral. Aurora can retain the pending analysis, Oppy check data, Starling check delivery, Archy preserve receipts and RiverThread expose gaps. These are role boundaries, not executed services. Liora's invitations remain voluntary. Private responses and attendance never enter the staffing calculation.

## Physical and operational register supplement

- Preserve quiet, illuminated paths from residential sectors to wash banks 0 and 4, the two terminals and the fixed-side bridge approach. Keep both directions available for outgoing crew.
- Test two small food collection points outside the hygiene rooms against a single sector 6 station. Preserve two total service lanes. Food separation, storage, staffing, cleaning, power and noise remain design checks. No overnight galley opening or new installation is assumed.
- Retain early Alpha food access as a distinct proposal. Verify 05:20 service and night provisioning together before reserving equipment. Keep ordinary breakfast at 06:00 in the underlying clock.
- Keep the 02:30–04:30 personal window and 15:30–17:30 Delta window free from routine assignments. Arrival is an opportunity only. Check actual hygiene, recreation and food queues before claiming two usable hours.

## Model limits and next decision

10B supplies leave and vessel exclusions. 8B supplies walking time and the duty clock. Incoming preparation adds five minutes, a seeded zero-to-five-minute delay, sector-center walking, 15 minutes hygiene, two minutes pickup and 8–13 minutes eating. No hygiene queue is assumed for this small inbound group. 9D dispatches actual trial calls and replays them with the Charlie return. 8C models the morning independently, including its own queues and affirmative fixtures. A fresh 9D return probe starts with cars on the wheel after the last post releases. It replaces the morning return estimate for reporting and does not track continuing traffic. Return means residential access plus two minutes, without a cabin assignment.

The first three slots are timing placeholders. Collective inbound release requires all three. The return estimates do not prove continuous vehicle availability, pressure safety, actual rest or individual whereabouts. No deployment, independent actor run, private data collection or canon change.

**10D proposal.** Compare moving maintenance outside turnover against pre-positioning qualified relief. Carry the same vehicle positions and duty commitments across both transfers. Record who takes displaced work, whether a meal remains available and how much protected personal time survives.

Reproduce with Python 3.10+, NumPy and the 10A CanonRec and CloudBank revisions.

    python tools/ORION__ANALYSIS__OVERNIGHT_STATION__v1.0__2026-12-20.py
    python tests/ORION__TEST__OVERNIGHT_STATION__v1.0__2026-12-20.py
