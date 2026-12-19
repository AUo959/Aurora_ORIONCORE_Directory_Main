# Orion 9O | Water, food and biological continuity

[Review baseline #311](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/311) at 9c6b1dc1064f45f119c30c581dcd5f1bd4c2cc74 · [Interactive ledger](ORION__MODEL__WATER_AND_FOOD__v1.0__2026-12-19.html) · [Cases](../catalog/ORION__RESULTS__WATER_AND_FOOD__v1.0__2026-12-19.json) · [Analysis](../tools/ORION__ANALYSIS__WATER_AND_FOOD__v1.0__2026-12-19.py) · [Tests](../tests/ORION__TEST__WATER_AND_FOOD__v1.0__2026-12-19.py)

## Decision for the next drawing

Reserve three separate functions in the section drawing. Provide clean working stock, independently accessible emergency water and isolated dirty holding space. Allow replacement of a treatment train without emptying either clean bank. Size for a late outage. Do not assume the proposed arrangement fits.

The [life account](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/reference_sources/orion_station_life_infrastructure.md) explicitly places **14,200 L in shielded emergency tanks**. The [technical readout](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/reference_sources/orion_station_full_technical_readout.md) lists 14,200 L and 16,200 L after resupply. Their relationship is unresolved. Test the shared inventory interpretation first. A second sensitivity gives operations 14,200 L independently of the protected bank. That extra stock has no installation evidence.

## How much must move?

Use the [Phase 4 evidence ledger](../catalog/ORION__EVIDENCE__MATERIAL_ECONOMY_AND_CREW_TRANSIT__v1.0__2026-12-12.json), stock debit function and 0.62 kg food solids per person-day proxy. Debit 4 L drinking and 20 L hygiene including showers. Assume the full flow reaches collection, 98% returns on the same day and 1 L weighs 1 kg. This optimistic minimum omits communal cooking, maintenance, industrial water, plant transpiration losses, process hold-up and intraday buffers. Days start at 1. No deliveries for 180 days is a stress interval, independent of variable transit or a currently observed population.

| People | Flow L/day | Net L/day | First day over 2,000 L | Working L for 180 days | With last 7 days offline, L |
|---:|---:|---:|---:|---:|---:|
|48|1,152|23.04|87|4,147.2|12,049.92|
|78|1,872|37.44|54|6,739.2|19,581.12|
|102|2,448|48.96|41|8,812.8|25,606.08|
|112|2,688|53.76|38|9,676.8|28,116.48|
|150|3,600|72.00|28|12,960.0|37,656.00|

At 78 people, 2,000 L requires at least 99.406% recovery with no downtime or other losses. Even perfect recovery outside a seven-day outage cannot replace the 13,104 L needed during it. A refill of only 2,000 L every 180 days also leaves a recurring 4,739.2 L deficit at 98%. Adding tanks alone would postpone depletion.

## Time matters

For each day add current flow to dirty holding during outage. On other days process current inflow plus up to 50% extra throughput from backlog. Credit recovery only on processed volume. Track the maximum cumulative clean draw and earliest deficit. Continue calculating unmet requirements without assuming water is issued, reserve access or behavioral changes.

At 78 people, losing days 31–37 requires 14,227.2 L peak clean stock. At 2,808 L/day treatment capacity, backlog clears on day 51. Losing days 174–180 requires 19,581.12 L and leaves 13,104 L waiting for recovery. After restart that backlog contains 12,841.92 L recoverable at 98%. Avoid importing it twice. Restart quality, holding stability and actual surge capacity remain unverified.

For the late case, allow 33.78 m³ of clean liquid capacity including the protected 14.2 m³ and 13.10 m³ separate dirty capacity. Their capacity sum is not simultaneous carried water mass. Add ullage, plumbing, service access and treatment vessels separately. The 9N full electrolysis draw sensitivity adds 71.955 L/day at 78 people before any chemical return. This brings normal 180-day demand to 19,691.1 L. It is a gross feed sensitivity. No hydrogen recovery, combined closed-loop efficiency or free oxygen is inferred.

## Physical and operational register

* Retain source-described filtration, biological processing, UV and mineral adjustment. Segregate incoming liquids, condensate, qualified product and suspect batches. A failed quality check keeps product out of potable service. Test restart with held effluent and demonstrated requalification before crediting catch-up.
* Provide local clean access on both sides of the bearing and near independent Medical and Engineering shelters. Isolate rotating-sector lines. Use matched wheel tank pairs, staged transfers and a measured imbalance limit. Neither an installed rotating fluid union nor a verified balance limit is established.
* Shielded tanks do not establish water as the shield. If distributed as a continuous 10 cm layer, 14.2 m³ covers only 142 m² at 10 g/cm². At half inventory the same area averages 5 g/cm². No radiation protection credit follows. Either evaluate the minimum fill or provide independent protection before allocating that water to emergency use. Keep clean and wastewater containment separate.
* Recover humidity through the [9N](ORION__REPORT__ATMOSPHERE_BUDGET__v1.0__2026-12-18.md) condensate path once. Never credit the Observatory vapour inventory as a free water tank. Separate crop nutrients from potable lines and reserve independent lighting, circulation and drainage. Confirm cultivated area, power, nutrient inventory and restart time before sizing racks.
* The life account describes dried, compressed solids. Retain segregated storage pending verified removal. No disposal by assumed wake burn, mass disappearance or nutrient return. Obtain measured dry waste, brine and packaging rates before sizing outbound storage.

## Food and biological continuity

At 78 people the early 90-day assumption supplies 4,352.4 kg food solids against 8,704.8 kg required. A separate 87-day snapshot would leave 93 days uncovered. The general 180-day emergency statement lacks a dedicated food manifest. Do not sum these claims. Preserve dry provision access across compartment failures and verify sealed lots, shelf life and actual person-days with Logistics.

The documented hydroponic mix includes greens, cherry tomatoes, herbs and experimental strawberries. At 12 kg/week it averages 22 g fresh per person-day for 78 people, or about 154 g each per week if evenly distributed. This can support shared fresh meals. No equal distribution or participation is imposed. A 30-day crop-only interruption removes 51.4 kg fresh harvest with immediate restart assumed. Delayed regrowth could increase the loss. Fresh mass offsets no dry food, oxygen or CO₂ demand here.

## Handoff

Engineering should identify actual tank interconnections, recovery boundaries, sustained throughput and independent power. Logistics should reconcile makeup receipts and emergency stores across the interval. Cultivation should supply measured water and edible dry yield per crop cycle. Next compare continuous partial treatment against full outage storage across isolated sectors.

Run `python tools/ORION__ANALYSIS__WATER_AND_FOOD__v1.0__2026-12-19.py` and `python tests/ORION__TEST__WATER_AND_FOOD__v1.0__2026-12-19.py`. The 270 combinations and two controls model demand. No independent actor run, hardware qualification, deployment or canon promotion.
