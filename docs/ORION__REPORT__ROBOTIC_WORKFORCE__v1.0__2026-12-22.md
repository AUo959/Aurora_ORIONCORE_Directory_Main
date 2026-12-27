# Orion 10E | How much maintenance can Gamma sustain?

L1 review • 22 December 2026 • [10D #359](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/359) at 7b731d8d4afc6dbab76ae50beacc3d7e74e940e1 • [Analysis](../tools/ORION__ANALYSIS__ROBOTIC_WORKFORCE__v1.0__2026-12-22.py) • [Results](../catalog/ORION__RESULTS__ROBOTIC_WORKFORCE__v1.0__2026-12-22.json)

**Keep 18 as a historical planning case. Reserve design space for servicing a rotating six-unit team.** Do not order expansion or reduce human watches on this evidence. The controlling unknown is how many hours of simultaneous exterior work Orion actually needs while its host ships are away.

## 1. Inventory through time

The [equipment addendum, lines 93–194](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/reference_sources/orion_station_technical_addendum_equipment_and_personnel.md#L93-L194) describes Gen 3.2 manufacture in 2023–24 at OMC-7, testing in twelve-unit groups and 18 operational units costing $57.6 million at $3.2 million each. The arithmetic supports that historical count. The [manifest](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/reference_sources/ORION_STATION_CREW_MANIFEST.md#L409-L416) describes twelve and records eighteen deployed with Archimedes. A possible reconciliation is a twelve-unit formation drawn from eighteen airframes. No serial ledger proves that interpretation.

The [ORD design](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/fleet/ORD_SERIES.json) records twelve on Pioneer repair 089 (14 June 2025), six on Constancy array maintenance 412 (3 September) and three assigned to the vessel Liora in a November snapshot. These assignments cannot be added. The 10D CloudBank projection returns identity only and unresolved location. Current aboard, deployed, charging and spare counts remain unknown. The design header claims 16 individual ORD drones while its four entries sum to 15, consistent with the manifest total. Do not create a missing drone.

## 2. Individual construction

The baseline unit has a 0.90 × 0.60 × 0.40 m coated titanium body, mass 40 kg and arm reach 1.2 m. Twelve bodies total 480 kg, eighteen 720 kg and twenty-four 960 kg before spares, pads and enclosures. Ultrasonic, infrared, strain and debris sensing support inspection. A diagnostic probe, patch dispenser, sample collector and spot welder support intervention. Six magnetic grips require compatible attachment surfaces. Do not assume the composite exterior provides them. Preserve keyed service points for review. The archive even names Flicker, Patchwork and Steady, useful identifiers pending actual serial reconciliation.

## 3. Battery and charging

The 2.4 kWh pack at 120 W gives 20 ideal hours. A 36-hour mission requires average input at most 66.7 W. Eighteen hours at half-pack depletion gives the same ceiling. A four-hour block draws 0.48 kWh per unit. Ten minutes of additive 2 kW electrical load raises that to 0.813 kWh. This is a sensitivity, since tool output, conversion loss and cooling are unspecified. At continuous six-unit duty, weekly battery draw rises from 120.96 to 204.96 kWh. Grid demand requires efficiency and standby data. Six empty packs replenished in four hours require at least 3.6 kW average, or 7.2 kW in two hours.

## 4. Deployment and recovery

Trace host pad → isolated exit → exterior transit → secured worksite → return → inspection and charge. The [addendum hatch](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/reference_sources/orion_station_technical_addendum_equipment_and_personnel.md#L634-L639) is 45 cm. A rigid rectangular end face needs 72.1 cm circular clearance before tolerance. The trial 80 cm bore passes that geometry alone. Confirm stowed contours and actual host before changing a drawing.

Eight newtons divided by 40 kg yields 0.20 m/s², substantially below the listed 0.12 g. Using the former and a 3.5 m/s cruise cap, a straight 100 m outbound leg takes 46.1 s before the hatch. Return-inclusive time with two 30 s cycles is 152.1 s, or 237.9 s at 250 m. Distances are probes. The historical 45 s response cannot be promised for these routes. No surveyed collision corridor, simultaneous exit capacity, propellant budget, rotating target capture or disabled-unit retrieval was established. Keep launch blocked. A spinner requires its own relative-motion test.

## 5. Host responsibilities

|Location|Record|Unresolved resource|
|---|---|---|
|[Archimedes](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/fleet/ORS-03_ARCHIMEDES.json)|Primary workshop, inspection, debris removal and welding assist. Capacity 24. Addendum mentions 18 positions.|ORD lists six inductive pads. Verify simultaneous powered slots.|
|[Pioneer](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/fleet/ORS-04_PIONEER.json)|Cargo, crawlspace, hull and docking-sensor work. Limited emergency workshop. Ship record gives 18-place charging capacity.|ORD lists six pads. Both host designs give two-hour charging against four in ORD.|
|Orion|Backup drone bay and supply depot. [Technical readout](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/reference_sources/orion_station_full_technical_readout.md#L129) lists 24 bay positions.|Independent charging, containment, handling and retrieval remain unverified.|

Do not pool remote hosts automatically. Reserve an isolated return and inspection area, tool stores, clear access for technicians and separate charging and ready queues. Preserve Delta Scout space. No new installation is approved.

## 6. Authority and work

Engineering scopes work. The addendum identifies Marcus Chen and Carmen Rivas as maintenance leads. Rivas is a Gamma specialist across dated assignments, without implied current availability. Shepard confirms roster release. Oppy allocates tasks and coordinates movement. Janus checks scope and proximity. The ORD record specifies 2 m for diagnostics, 5 m for welding and 10 m during airlock operations. Check actual geometry before work. Aurora supports oversight and validation. Archimedes construction orders also require their own structural and ethics review. Preserve existing human recall and confirmation gates. Pioneer routine autonomy does not transfer permission to Orion.

Daily self-checks still leave weekly supervised drills, monthly physical servicing, quarterly tool work and teardown. A continuous twelve-unit emergency requirement conflicts with taking one of twelve offline. No robot is credited as an OOW, technician endorsement, clinical response or Meridian repair authority.

## 7. Conditional fleet size

Seven days, initially full packs, six working per requested four-hour block, six pads, four-hour occupancy after each sortie. Use least-used fully charged units first. Charging, queued, offline and working units are excluded from the proposed independent twelve-unit emergency reserve. Return and tool use must fit inside the block. No simultaneous emergency is flown. An unserved request expires. These are stress loads, not a prediction of routine demand.

|Available inventory and change|Blocks served / requested|Minimum free|
|---|---:|---:|
|12, no independent reserve|42/42|0|
|12, strict reserve|0/42|12|
|18, one block daily|7/7|12|
|18, alternating blocks|21/21|12|
|18, continuous requests|21/42|12|
|24, continuous|42/42|12|
|24, one offline|21/42|17|
|25, one offline|42/42|12|
|24, three pads|22/42|12|
|24, three two-hour pads|42/42|12|
|24, no host charging|2/42|12|

The strict reserve makes the threshold discontinuous. With 23 available, six returning to charge leave 17 ready, one short of starting another six while protecting twelve. Immediate partial top-up, smaller teams or interruptible work could change this. The study holds a full cycle even after shallow discharge. A zero-pad run borrows initial energy and cannot repeat indefinitely.

The addendum also lists 15 years and 20,000 operating hours. If both apply, six continuously active require 788,400 unit-hours over 15 years or **40 airframe lifetimes**, allowing replacements and perfect use pooling. With 24 equal-use units that work consumes 20,000 hours each in about 9.1 years. At twelve hours per day the lifetime minimum is 20. Clarify how powered standby and calendar aging count before budgeting replacements. Historical maintenance frequency does not establish continuous demand.

## 8. Wider workforce

The ORD record separates Delta Scout survey, Shadowfax independent audit and Wisp courier service. Keep Shadowfax observable only. Archimedes has four external manipulators with lockout controls and robotic fabrication equipment. Pioneer has Oppy-controlled cargo arms. [ORS-02 Liora](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/fleet/ORS-02_LIORA.json) provides a drone traversal spine. The [Alpha Surveyor](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/fleet/ORP-1_ALPHA_SURVEYOR.json) and [Beta Array](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/fleet/ORP-2_BETA_ARRAY.json) provide remote survey and telemetry functions. No general-purpose station repair pool follows from those capabilities.

## Handoff

FleetOps should reconcile serials and host departures. Engineering needs actual task hours, pad curves and hatch drawings. The Pilot owns the independent reserve policy. Next compare a representative work-order ledger against the 18-unit case with a host absent, medical priority traffic and delayed lane reopening. No canon change, live dispatch or independent actor trial.

Use Python with 10D dependencies, CanonRec 8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36 and CloudBank 2b0a7a2dfac44d4bcb33328d814efdaea6488e08. Set CANONREC and CLOUDBANK to the checkouts. Results contain first-day slot indices only as anonymous fixtures and weekly totals.

    python tools/ORION__ANALYSIS__ROBOTIC_WORKFORCE__v1.0__2026-12-22.py
    python tests/ORION__TEST__ROBOTIC_WORKFORCE__v1.0__2026-12-22.py
