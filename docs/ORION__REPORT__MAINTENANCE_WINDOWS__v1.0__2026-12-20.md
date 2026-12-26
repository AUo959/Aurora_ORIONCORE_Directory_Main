# 10D | Maintaining Orion through watch changes

L1 review · 20 December 2026 · [10C #358](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/358) at 85331d76498508308c3ab4c353b7ce783f955648 · [Analysis](../tools/ORION__ANALYSIS__MAINTENANCE_WINDOWS__v1.0__2026-12-20.py) · [Results](../catalog/ORION__RESULTS__MAINTENANCE_WINDOWS__v1.0__2026-12-20.json)

**Keep 03:00–03:30 as a candidate for one-lane work only when Engineering has released a qualified technician and the other lane is usable.** Do not book the same person for the analysis cell. If either condition fails, defer preventive work. A critical hull alert supersedes this work in the emergency trial. Escalate through existing station procedures even when Gamma cannot deploy.

## Meridian across two watches

Use 10C's four-person preparation trial and three Observatory relief positions. Both cars start on the wheel at 01:00. Carry side and next free time across the whole interval including empty crossings. Use 9D dedicated four-minute trips, six places, 8C three-minute approach, 15-minute briefing and conditional 20-minute overlap. The new dispatcher handles timed closures. It makes no trip straddling an outage. Team transfers require all three arrivals. Positive approvals are fixtures. The morning team calls together at 05:38 unless varied. Returns include two minutes on the wheel.

|Lane 0 closed|Delta by 02:00|Both changes by deadlines|Both with one ten-minute delay and ten extra briefing minutes|
|---|---:|---:|---:|
|Neither lane closed|15|100|13|
|01:30–02:00|2|100|16|
|03:00–03:30|15|100|13|
|05:30–06:00|15|100|13|

Counts out of 100 matched day-three seeds. Waiting until the team is together for one loaded trip raises the 01:30 closure stress result from 16 to 50. The small advantage of one lane over two under stress reflects greedy dispatch and incidental grouping. It cannot justify closing a lane to improve service. These trials replace 10C's morning queues with fixed calls to isolate vehicle position. No unrelated traffic is present. The 03:00 gap is empty by construction and still needs actual demand testing.

**The last usable minute.** Move the morning call to 05:58 with lane 0 closed from 05:30. In just 2 of 100 traces the remaining car can deliver on time. At 05:00, returning lane 1's idle car to the wheel when necessary restores 100 of 100. In seed 0 it travels empty from 05:00 to 05:04, takes Alpha across from 05:58 to 06:02, allows relief at 06:20 and returns Delta to residential access at 06:29. A 05:59 call misses the cutoff even with an immediately available car. Missing acceptance leaves Delta's group return unresolved.

## Gamma Swarm is a maintenance resource with its own maintenance load

[CloudBank ORD design](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/fleet/ORD_SERIES.json) and [fleet projection](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/l1_fleet.py) identify ORD-1 as physical maintenance drones. The offline projection returns identity only, with location unresolved. The MCP policy library does not establish physical readiness. No live calls or inferred dispatch.

|Work|Responsibility and limit|
|---|---|
|Hull condition|Gamma can scan, diagnose and support patches, welding and EVA. Oppy coordinates tasks, charging and separation. Janus validates scope and crew safety. Preserve human deployment authority, confirmation where required and recall.|
|Meridian|Engineering owns isolation, hands-on inspection and return to service. No verified Gamma access, tools or qualification for the rotating interface. No drone repair time credited.|
|Routine checks|Battery, tool verification, drift and link checks are automated. Humans supervise weekly synchronization and interlock tests. Monthly physical inspection and lubrication, quarterly recalibration and rotating teardown need shop time.|
|Station continuity|Shepard releases roster capacity. Aurora coordinates the research queue. Preserve technical receipts through Archy and RiverThread, measurement and delivery checks through Oppy and Starling. No human post is replaced. Liora receives no maintenance or monitoring assignment.|

The [equipment addendum](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/reference_sources/orion_station_technical_addendum_equipment_and_personnel.md#L93-L146) names Marcus Chen and Gamma specialist Carmen Rivas. Preserve Rivas's other mission assignments. Neither historical role places someone on this watch. The [manifest](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/reference_sources/ORION_STATION_CREW_MANIFEST.md#L409-L416) gives 12 units and also lists 18 deployed. Use 12 for this design trial. Keep mission and host counts separate until dated inventory resolves them.

### Concurrent work at 03:00

Test one half-hour panel task, the 10B half-hour research request and a separate exterior review. The panel is a workload proxy. Its duration and the proposed isolation interval have no measured repair-time basis. Assume the technician is already at the site. A distinct qualified reviewer, verified access, human authorization and Janus clearance are positive fixtures only in the applicable tests.

|Day-three case|What fits|
|---|---|
|Four Delta assignments|Three posts and one qualified panel technician. Research waits at least until the technician is released or another person accepts it.|
|Four plus independently released technician|One unposted person remains for analysis subject to qualification. The technician's displaced duties remain open.|
|Three after fleet exclusion|All three on post. No internal panel or analysis capacity.|
|Two with additional absence|One post missing. Escalate coverage. No routine work credited.|
|Emergency with six ready|Suspend routine panel and analysis. Full formation unavailable. No automatic admission of charging units.|

A separate six-unit routine formation can reach review with six other units charging. A breach while those six are busy raises a recall request. It gives zero immediately free units. Even after recalling six, another six must be ready for the all-twelve emergency case. One offline unit blocks that formation. A separate all-ready case reaches intervention review only with positive confirmation. This screens eligibility only. No response time, repair success, substitute formation or saved labor hours are inferred. Crew separation, structural approval and actual work-site geometry require evidence behind the clearance input.

## Physical and operating register supplement

- Preserve unobstructed access to the station backup drone bay and host servicing spaces. [Archimedes](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/fleet/ORS-03_ARCHIMEDES.json) has a 24-unit capacity reference. The addendum cites 18 charging positions, while ORD specifies six pads each on Archimedes and Pioneer. Do not sum these counts. Keep the 7E Delta Scout cell separate.
- The [45 cm deployment hatch](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/reference_sources/orion_station_technical_addendum_equipment_and_personnel.md#L634-L639) cannot pass the full rigid 60 × 40 cm rectangular cross-section end-on. That envelope needs about 72.1 cm clear diameter before tolerances. Verify actual stowed geometry, host and variant before choosing an opening. No folding mechanism assumed.
- At 120 W constant draw, 2.4 kWh yields 20 ideal hours, versus 36 hours listed. Archimedes lists two-hour charging and ORD four. Reconcile tool duty, pack state and charging hardware before budgeting continuous coverage. Six ready and six charging are conditional snapshots.
- Keep meals and personal windows protected. No earlier wake-up, borrowed recreation, forced acceptance or silent overtime. Actual sleep and technician travel were not measured.

Next test a real host-to-worksite route and charge ledger with Engineering, then inject medical traffic and delayed reopening into the same car ledger. Fleet records own unit reconciliation. The Pilot retains canon decisions.

## Reproduce

Python 3.10+, NumPy, CANONREC at 8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36 and CLOUDBANK at 2b0a7a2dfac44d4bcb33328d814efdaea6488e08. Trips store lane, start and end minutes after midnight, departure side (0 wheel, 1 fixed) and load. No independent actor decisions, deployment or canon change.

    python tools/ORION__ANALYSIS__MAINTENANCE_WINDOWS__v1.0__2026-12-20.py
    python tests/ORION__TEST__MAINTENANCE_WINDOWS__v1.0__2026-12-20.py
