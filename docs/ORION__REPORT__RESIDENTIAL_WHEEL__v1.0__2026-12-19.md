# Orion 9R | Residential wheel section

[9Q baseline #314](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/314) at 0e171b0cd7b92a05f0610501f0d527abd2592cf4 · [Floor explorer](ORION__MODEL__RESIDENTIAL_WHEEL__v1.0__2026-12-19.html) · [Analysis](../tools/ORION__ANALYSIS__RESIDENTIAL_WHEEL__v1.0__2026-12-19.py) · [Reservations](../catalog/ORION__RESULTS__RESIDENTIAL_WHEEL__v1.0__2026-12-19.json) · [Tests](../tests/ORION__TEST__RESIDENTIAL_WHEEL__v1.0__2026-12-19.py)

**Carry 12 m outside width into a structural section and retain 14 m as a comparison.** Preserve the [CanonRec residential standard](https://github.com/AUo959/CanonRec/blob/786b12c5ac0a00ceb06e621bdd43c6840d999290/canon/L1/station/ORION__STANDARD__RESIDENTIAL_FACILITIES__v1.0__2026-12-15.md) in open PR #31. Its owner-delegated accommodation program supersedes the older 56 pitches. The standard explicitly leaves dimensions provisional. The analysis freezes that revision's JSON plan and compares its radius with 9Q. No occupancy is inferred.

## Section through the inhabited rim

One deck at 67.07 m walking radius, 2 rpm, local down toward the exterior. From aft to forward reserve 0.5 m end-wall zone, 4.5 m A row, 2 m passage, 4.5 m B row and 0.5 m end-wall zone. The half-metre zones are assumptions for structure, insulation and routes. No shielding or pressure rating follows. Maintain 2.5 m interior radial height. Study another 0.5 m inward for ceiling distribution separately from the still unpriced outer floor, protective layers and heat panels.

| Outside width | Space left after the trial section | Decision |
|---|---:|---|
|8 m|−4 m|Reject for this program. Even without walls it lacks 3 m.|
|11 m|−1 m|Useful interior dimension only.|
|12 m|0 m|Start section design. No spare allowance.|
|14 m|2 m|Test if maintenance routes, acoustic treatment or shielding require more depth.|

At 12 m, axial separations to the Observatory pole and 7E shuttle box proxy are 24 and 22.8 m. These scalar gaps do not check spokes, stays, approach lanes or bearing loads. Widen the inhabited rim only. Preserve the narrower hub until transition members and dynamic balance are checked.

Interior annulus volume is 11,372.88 m³. Substitution into 7Z gives 17,997.61 m³ outside the Observatory, leaving just 502.39 m³ against the early 18,500 m³ comparison. That is a partial volume reconciliation. It excludes new external links and cannot establish total air or mass. Each added metre of interior width at this height costs about 1,034 m³.

## A home and its neighbours

Four 45° residential sectors each contain fourteen facing pairs. Every 52.68 m passage has 42 m of doors with 5.34 m left at either end. Quiet seating occupies one end, housekeeping the other. Offset opposite door centres by 1 m. The drawing marks locations only. Specify closable recessed doors, acoustic partitions and indirect entry sightlines. No names or occupancy records attach to doors.

A 3 × 4.5 m gross bay has 13.5 m² at the floor. Circumferential pitch contracts to 2.89 m overhead. Put the sleeping berth along a side partition with storage below, an adjustable desk and personal ledge toward the axial exterior, and a wardrobe near the threshold. Return air through an acoustically treated branch. Reserve resident-controlled lighting and blackout. Verify furniture, turning space, ventilation, wall thickness and door operation in a full-size mock-up before calling any clear dimension usable.

## Service sectors and the carriage conflict

* **0 and 4** each reserve a centred 12 m arc for Meridian. A single 4.6 m axial by 4.4 m circumferential carriage leaves 3.2 m on each axial side before walls. A 2 m passage can bend around either side in gross plan. The 9G split at ±2.8 m would leave only 0.4 m each side. Use a single centred rim arrival per spoke for this drawing. Independent rescue guide, doors, pressure vestibule and swept stretcher turns remain unplaced. Keep the hub scheduling decision separate.
* **0 and 4** each reserve 54 m² gross for an environmental room and 54 m² for shelter. Clean water, untreated holding, laundry, private wash and WC cubicles, stores and removal space have separate blocks. The end buffers keep machinery off cabin walls. Prove equipment extraction without closing the through passage. If 7-day late-outage storage from 9O were split equally here, each side would need 16.89 m³ clean including reserve and 6.55 m³ dirty before packaging. Do not allocate the entire station reserve to the wheel without protecting fixed-side needs.
* **2** reserves 81 m² for the Observation Lounge and 72 m² for dining. Place a recessed guitar rack and optional movie surface away from the passage. Keep quiet seats separate from games and coffee. Study a shuttered axial window in the lounge, subject to sightlines, pressure, dose and thermal checks. No new display permission follows.
* **6** reserves 72 m² gross for cultivation, 63 m² for vibration-isolated exercise and 36 m² for meal pickup. A separate eating area supports off-watch meals. Exercise is separated from the neighbouring bedroom sector by stores. Crop output stays at the documented reference until growing equipment and yield are verified.

Keep the 9Q radiator credit at its original 2,191 m² trial area. Treat the additional axial width as unallocated until masking, solar exposure and shielding are mapped. Route water and services in opposed reserves, isolate each sector and keep wet branches away from cabin electronics. No equipment or seating capacity follows from these rectangles.

## Access and accommodation failures

The graph treats each sector as a through passage with links only to adjacent sectors. Travel never requires entering a social room. Removing any one sector leaves the rest connected to at least one transfer. Losing 0 and 2 isolates the 28 cabins in sector 1. Losing 0 and 4 removes all wheel-to-hub paths. This is a connectivity check without timing, rescue or movement assumptions.

With 78 held rooms and 24 distinct new overnight arrivals, ten rooms remain. A closed row leaves four stays without cabins and a closed residential sector leaves eighteen. Protect held cabins during leave. Stage new stays when rooms are unavailable. At 150 stays the shortfall is 38 even with no closures.

The earlier 19-place shelter assumption yields only 57 places after losing one of four bays. For 112 people distributed across three surviving bays the arithmetic target is 38 per bay, about 1.42 m² gross per person in a 54 m² bay. No endurance or crowding approval follows. The 9P single surviving 60-person plant would also be 52 places short if all 112 were on the wheel. Local peak load, occupancy and accommodation are separate decisions.

## Next design gate

Build a detailed transfer-sector section first. Test the 12 and 14 m rims with rescue guide, double-door vestibule, maintenance extraction, independent bypass, protected shelter, tanks and actual plant envelopes. Recalculate mass, shielding and spoke reactions before fixing the outer width.

Run `python tools/ORION__ANALYSIS__RESIDENTIAL_WHEEL__v1.0__2026-12-19.py` and `python tests/ORION__TEST__RESIDENTIAL_WHEEL__v1.0__2026-12-19.py`. Offline design only. No resident assignments, live simulations or canon changes.
