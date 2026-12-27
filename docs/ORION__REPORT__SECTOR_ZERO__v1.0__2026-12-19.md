# Orion 9S | Sector 0 terminal and service section

[9R baseline #315](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/315) at d35c3813e5f84caf33f5f70245ae36d470a56d85 · [Orbit the section](ORION__MODEL__SECTOR_ZERO__v1.0__2026-12-19.html) · [Dimensions](../catalog/ORION__RESULTS__SECTOR_ZERO__v1.0__2026-12-19.json) · [Generator](../tools/ORION__ANALYSIS__SECTOR_ZERO__v1.0__2026-12-19.py) · [Tests](../tests/ORION__TEST__SECTOR_ZERO__v1.0__2026-12-19.py)

**Advance a 14 m local terminal section with a 14.8 m bay along the floor arc. Keep the continuous rim width open.** Offset both carriage axes 0.6 m toward the side opposite the vestibules. This preserves two nominal pedestrian strips beside the terminal without shortening the 2.4 m lock trial. A centred 12 m housing cannot provide both strips in the examined arrangements.

## Geometry and comparison

Use the [9R service blocks](ORION__REPORT__RESIDENTIAL_WHEEL__v1.0__2026-12-19.md), 67.07 m floor radius, 2.5 m interior and half-metre perimeter allowance on each axial face. The [9G moving envelopes](ORION__REPORT__MERIDIAN_HUB__v1.0__2026-12-17.md) are 4.6 m long and 4.4 m in diameter. The rescue envelope assumes the same size as the passenger carriage. Preserve the [9E requirement](ORION__REPORT__MERIDIAN_RESCUE__v1.0__2026-12-17.md) for independent supports, power and a reachable transfer interface. None is qualified here.

| Outer width | Floor bay | Axial shift | Vestibule | Lock side | Opposite | End crossing at ceiling | Strips ≥2 m |
|---:|---:|---:|---:|---:|---:|---:|---:|
|14|12|0.6|2.4|2.2|3.4|0.96|0|
|12|14.8|0.6|2.4|1.2|2.4|2.31|1|
|14|14.8|0|2.4|1.6|4.0|2.31|1|
|14|14.8|0|2.0|2.0|4.0|2.31|2|
|14|14.8|0.6|2.4|2.2|3.4|2.31|2|

All dimensions in metres. Each side spends 0.2 m on guards and partitions. The shifted lock-side strip has only 0.2 m above the target. A centred short lock has no margin. Rotating a stretcher, deploying a hatch, moving a wheelchair or passing a crowd is untested. The two strips share both end crossings. Loss of one crossing can sever both paths. Keep crew passage out of both pressure locks and preserve a protected local waiting position.

The paired slots use 5.2 m floor pitch and 4.8 m arc width each. They reserve 10 m together. At the longer bay each end has 2.4 m floor arc, contracting to 2.31 m overhead. The assumed carriage centre 1.2 m above the deck leaves a 1 m underfloor projection and 0.9 m above the ceiling. Provide a locally deepened cradle with independent load paths around both openings. Verify actual passenger sill elevation. Do not assume the 9Q external radiator, floor shield and cradle can occupy the same radial space.

## Rescue access remains the controlling problem

The carriage centres are approximately 5.11 m apart at the landing. If both tracks keep a fixed angular separation of 5.2 / 67.07 radians, their centre spacing at radius r is 2r sin(5.2 / (2 × 67.07)). Equal-radius envelopes touch at **56.77 m**. At the 13 m hub the centres are only 1.01 m apart. This rules out two simultaneously occupied straight radial guides in that arrangement. It does not demonstrate a collision on a built station.

Compare a parallel offset rescue guide with a guide that diverges in angle toward the hub. Both require independent support, accessible docking at intermediate stops and clearance past the index table. The 0.6 m axial shift must also be carried down the spoke or removed by a verified transition. Do not count an operational rescue route or assume single-car scheduling solves access to a disabled vehicle.

## What moves in the adjoining rooms

Recover 1.4 m at each end of the original terminal on both sides. Shorten linen and untreated holding on entry. Shift the full 12 m shelter and W0 plant on exit, shortening clean storage and the equipment removal pocket. Cabins and the 2 m passage outside the bay stay unchanged.

* **Water.** Two 2.5 × 2 × 1.69 m cells reserve 16.90 m³ clean. Two 2.5 × 2 × 0.656 m cells reserve 6.56 m³ dirty. These gross liquid blocks illustrate the 9R split only. Add tank walls, ullage, baffles and accessible isolation. No new water supply or fixed-side reserve is credited.
* **Treatment.** Three illustrative 3.5 × 2.8 × 2.1 m machinery envelopes face a 1.2 m service strip. The removal pocket shrinks from 4.34 to 2.94 m along the arc. A 2.5 m replacement module fits that length in isolation. A complete 3.5 m bank cannot enter lengthwise. Require removable subassemblies and test withdrawal, door and turn geometry before crediting maintenance.
* **Privacy.** Six 2 m gross hygiene bays divide the existing 12 m allocation. Detailed fixtures, accessible clearances, drainage and stall doors remain open.
* **Shelter.** Retain 54 m² gross. A one-face 100 mm water layer would add 5.4 t at full fill. The shield toggle shows that mass reservation alone. No dose attenuation, all-direction coverage, double use of clean stores or occupancy approval follows.
* **Structure.** The frame toggle marks wall and boundary zones. Keep the terminal cutout clear of continuous deck beams. Resolve independent rescue anchors, pressure skirts, both end crossings and maintenance loads in a structural section. Mirror any local widening at Sector 4 for the next balance trial.

## Review instructions

Open the HTML locally. Compare Landing and Plan while switching width, arc, lock depth and shift. End section shows the depth conflict. Hide the cars to inspect vestibules and circulation. Select any volume to see its reservation. This is a curved gross layout with simplified transparent surfaces, not a structural or pressure simulation.

Run `python tools/ORION__ANALYSIS__SECTOR_ZERO__v1.0__2026-12-19.py` and `python tests/ORION__TEST__SECTOR_ZERO__v1.0__2026-12-19.py` from repository root. All cases are offline engineering fixtures. No changes to the cabin standard, resident assignments, production station or deployment.
