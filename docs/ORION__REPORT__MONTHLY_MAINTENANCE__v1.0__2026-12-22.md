# 10F | A month of maintenance aboard Orion

L1 review • 22–23 December 2026 • [10E draft #386](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/386) at 480a80fa2294819bfb13709feaa975923bc71cd6 • [Reproducible ledger](../catalog/ORION__RESULTS__MONTHLY_MAINTENANCE__v1.0__2026-12-22.json) • [Analysis](../tools/ORION__ANALYSIS__MONTHLY_MAINTENANCE__v1.0__2026-12-22.py)

**Test segmented hull inspection with Engineering before changing fleet size.** The reference requests 704 human hours and 468 drone-hours. Only 680 human hours and 252 drone-hours fit, because the largest inspection remains open. Nine smaller visits fit with 48 additional human hours. Equal drone-hours do not establish equivalent coverage, safety or scientific quality.

## Evidence boundary

The Workbench lists L1-10E as proposed. Its 18 historical airframes, 12 independent emergency units, four-hour recharge and initial full batteries are assumptions here. Current status, locations and a representative station-wide work-order history were unavailable in the reviewed records.

[Archimedes cycle 47](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/fleet/ORS-03_ARCHIMEDES.json#L480-L524) planned 12 hours with Chen, Rivas and 18 units. At 68% inspection it recorded 12 findings, eight repairs and three sealed impacts. No elapsed exposure interval establishes an impact rate. The reported 2.1 mm repair exceeds the stated under-2 mm objective. No general repair permission follows. Charging all 18 against all 12 hours is an upper occupancy trial.

The [equipment addendum](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/reference_sources/orion_station_technical_addendum_equipment_and_personnel.md#L94-L144) supplies the Gamma maintenance cadence. [ORD](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/fleet/ORD_SERIES.json) supplies physical roles and six pads per host. [6D-13](ORION__REPORT__MAINTENANCE_ECONOMY__v1.0__2026-12-13.md) models renewal mass. It cannot supply labor rates. [10D](ORION__REPORT__MAINTENANCE_WINDOWS__v1.0__2026-12-20.md) retains access and qualification holds.

## Reference demand ledger

Every frequency and labor allowance below is a scenario input unless explicitly sourced above. A job reserves four hours per person or drone except the 12-hour cycle and eight-hour teardown. E and T denote engineer and technician hours. No individual assignment is made.

|Work|Events|E|T|Gamma flight hours|
|---|---:|---:|---:|---:|
|Hull and structural inspection|1|12|12|216|
|Independent impact follow-ups|3|12|12|36|
|Radiator exterior inspection|7|28|28|168|
|Immersive aperture calibration and cleaning|10|40|40|0|
|Residential wheel inspection|6|24|24|0|
|Meridian maintenance reservation|6|24|24|0|
|Life-support rounds|30|0|120|0|
|Industrial shop upkeep|15|60|60|0|
|Four arrival inspections and four departure checks|8|16|32|48|
|Gamma supervised drills|4|16|16|0|
|Individual monthly inspections|18|0|72|0|
|Rotating teardown|2|16|16|0|
|Total|110|248|456|468|

The three follow-ups are separate hypothetical damage beyond in-cycle repairs. Daily automated checks consume no credited human hours. Drill rows reserve staff only. The twelve-unit synchronization test still requires a separately cleared formation. No quarterly overhaul is due in this trial. Gamma receives no credit for internal optics, rotating machinery, atmosphere or industrial repairs. Radiator work assumes an exterior route. Closed access leaves 15 requests open. No repair outcome or equipment outage duration is inferred.

## Timing and sensitivity

Thirty days, 180 four-hour blocks starting at midnight. Jobs enter by priority then due time. No preemption. Each block has up to two released engineers and three technicians, an optimistic capacity ceiling independent of the watch roster. A delay is any start after the request block. The scheduler retries until month end, except an emergency requires immediate allocation. Unavailable equipment and staff prevent starts. The clock is too coarse to authorize an actual Meridian closure or clear a research reservation.

|Trial|Scheduled / requested|Late starts|Longest delay among starts|
|---|---:|---:|---:|
|Reference|109/110|17|16 h|
|Low demand|95/96|6|4 h|
|High demand|133/134|34|20 h|
|One engineer and one technician|109/110|68|28 h|
|Three engineers and five technicians|109/110|6|12 h|
|Both hosts away days 8–16|109/110|25|220 h|
|Six-drone hull visits|118/118|26|16 h|
|Same with both hosts away|118/118|36|220 h|
|30 units, full cycle|122/122|25|48 h|

Low and high combine 2/8 visits, 0/12 follow-ups and 0/14 radiator checks. Demand spans 600–880 human hours and 240–792 drone-hours. These are deliberately contrasting schedules, not confidence limits. At 160 productive hours per person the reference represents 1.55 engineer and 2.85 technician equivalents. Travel, training, illness, continuous duty, specialist endorsements and overlapping watches prevent interpreting that arithmetic as headcount. The split trial actually reaches two simultaneous engineers and three technicians. Shepard and department heads must confirm release. No companion replaces those hours.

## Fleet availability and failure cases

- Twelve reserved plus eighteen simultaneously working requires 30 available for this particular all-at-once policy. Twenty-four still leaves the cycle open. Removing the reserve permits it with 18 but leaves zero free. Thirty with an injected day-12 emergency also reaches zero free for four hours. This tests dispatch capacity only.
- The split trial uses nine six-drone blocks at equal aggregate exposure. One unavailable airframe leaves nine segments, seven radiator jobs and one inspection open. A fully charged replacement at day 15 plus a separate audit clears them, with a 328-hour maximum delay. This is a supply sensitivity. Actual battery health, serial ages, replenishment and the 20,000-hour retirement clock require a real inventory.
- Either host away alone leaves the reference counts unchanged. At 30 units Archimedes absence moves the full cycle from day 12 to day 17. Pioneer provides charging without inheriting the Archimedes mission. With neither host, charging stalls. No station pads are credited. With zero pads throughout only 79 requests start. The model assumes all airframes stay local even when ships depart, a favorable bound.
- Each flight occupies its units through return, then reserves an entire charge block. At 120 W average the reference allocates 30.24 kWh of battery draw and the split case 56.16 kWh. Tool peaks, losses, outbound routing, parts and standby consumption remain unknown. Ready counts exclude charging, waiting and servicing units. Jobs at month end may still owe recharge.

## Review decision

Preserve independent maintenance access to optical sectors, serviceable radiator sections, workshop space and separated ready and charging queues as proposals. Validate segmentation against one actual exterior inspection map. Record start and release times, qualifications, units on task versus held, pad occupancy, parts, deferred work and lost Observatory minutes. Test the optical windows against actual bookings and finer Meridian traffic before adopting a schedule.

Results contain all scenario summaries and detailed reference, split and concurrent ledgers. Demand, allocation and peak vectors use E then T, with drone-hours third where applicable. Inventory rows give hosts, busy, charging, waiting and ready. Slot zero is day one midnight. IDs are local indices. Use Python with 10E dependencies and pinned CanonRec and CloudBank checkouts linked above.

    python tools/ORION__ANALYSIS__MONTHLY_MAINTENANCE__v1.0__2026-12-22.py
    python tests/ORION__TEST__MONTHLY_MAINTENANCE__v1.0__2026-12-22.py

Offline scheduling fixtures. No live actors, station writes, deployment or canon promotion.
