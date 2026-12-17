# 8R · A shipment crossing simulation boundaries

[Interactive timeline](./ORION__MODEL__BOUNDARY_TRANSIT__v1.0__2026-12-17.html) · [Evidence](../catalog/ORION__RESULTS__BOUNDARY_TRANSIT__v1.0__2026-12-17.json) · [Study](../tools/ORION__ANALYSIS__BOUNDARY_TRANSIT__v1.0__2026-12-17.py) · [Tests](../tests/ORION__TEST__BOUNDARY_TRANSIT__v1.0__2026-12-17.py)

**Keep transfers and local knowledge on separate clocks.** A single history can support several honest accounts. The freighter's delay begins at tick 7. Vel‑Surak continues to expect delivery at 12 until the revision arrives at 10. At the same time cut, two read-only expeditions reconstruct the same state if they have the same verified inputs.

## What is grounded

The [L2 map §§8.2 and 8.7](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L2/map/gumas_l_2_galactic_map_source_of_truth.md) places the Union industrial and fleet hub GU-LOG-01 and the economic capital system containing Vel‑Surak in an adjacent hyperlane mesh. The designations are provisional. The [route registry](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L2/map/ROUTE_REGISTRY__v0.1__2026-08-09.md) does not supply a specific route, drive or transit duration for this shipment.

The 8P table digest is checked before a temporary location-only load through the shipped GUMAS L2 registry and logistics builder. Both trade-hub IDs resolve. Only the endpoints are sourced. A score on a node cannot be translated into cargo capacity. We did not assign the voyage to an existing ship, create a route or use an exemption to promote the trip. No effect on the 8P breakthrough or the live economy is claimed.

## Experimental contract

The following invented quantities belong solely to this test. A continuously updated origin starts with 48 units and produces one per tick. The test freighter departs at tick 2 with 24 units, six anonymous passengers and a 40-unit energy budget. Transit costs two energy units per elapsed tick, including holds. No energy is charged to the idle vessel or to production. The receiver begins with 12 units and requests two per tick starting at tick 1. Delivery precedes consumption at the same tick. Missed demand expires. A queued backorder policy would give a different result. No fixture tick maps to a real duration, 8Q step, galactic cycle or engine turn.

| Tick | Global history in delayed case | Destination evidence |
|---:|---|---|
| 2 | Origin releases goods and passengers into transit | No notice |
| 5 | Transit continues | Arrival estimate 12, no inventory credit |
| 7 | Five-tick hold begins | Estimate still 12 |
| 10 | Revised estimate arrives | Estimate 17 |
| 12 | Scheduled comparison case arrives | Delayed case has no delivery |
| 17 | Transfer to destination completes once | Six passengers and 24 units received, two units consumed this tick |

## Economic result at tick 24

| Case | Units used | Unserved demand | End stock | Passengers received | Transit energy spent |
|---|---:|---:|---:|---:|---:|
| On schedule | 36 | 12 | 0 | 6 | 20 |
| Five ticks late | 28 | 20 | 8 | 6 | 30 |
| No dispatch | 12 | 36 | 0 | 0 | 0 |

The first tick of delay has no effect on cumulative unmet demand by tick 24. Arrival at tick 12 provides thirteen consumption opportunities for twelve ticks of cargo. Beyond one tick of slack, each additional tick of delay leaves two more units unused and two more requests unmet. The eleventh tick of delay exceeds the test energy budget and is rejected. No rescue capability is assumed.

## Why the readers agree

The forward reference advances every tick. The sparse reader uses elapsed intervals before and after physical delivery, with no intermediate route geometry. One expedition requests cuts 0–24 and another 24–0 with reversed, duplicated records. A separate receiver sees only notices, revisions and deliveries, and recomputes local demand. All three are checked against the reference for each case. At tick 17 the test permutes all five delayed receipts in 120 orders and retransmits each. It also tests missing, conflicting and cross-case records. The comparison units are fungible and passengers are counts. Identity continuity of individuals was not tested.

The 8Q digest function binds the rule, endpoints, cut and ordered prefix. Pins are supplied by a complete fixture journal independently of the reader. They are checksums, not signatures or proof that a remote journal is complete. With no verified local prefix, the receiver returns unknown. Verified silence can establish no notice yet. The UI is an omniscient review with an explicitly separate local readout. It must not be routed directly to an in-world actor.

## Decision for Orion

Share one verified transfer history across the observatory, indexed by branch, effective time and stable transfer identity. Keep local disclosure tied to receipt time. Recompute dormant destinations from a checkpoint plus all relevant boundary events. If evidence is missing, hold the affected conclusion and preserve the rest of the voyage. In this one-shipment fixture each action occurs once. A production log needs shipment IDs, multiple partial receipts, trusted completeness markers and corrections.

Parent a28bfeaf258a129a0123a26dc17fa68da0c9d558. Use the 8Q checkout and Python environment. Run the linked study then its tests with ORION_7X_BROWSER set to Chromium. No live actors, site deployment, canon edits or production manifest changes.

Next test two shipments competing for one berth and a shared energy reserve. Establish how a tie is resolved in the world before asking the observer to reconstruct it. If precedence is missing, preserve competing outcomes rather than letting reader arrival order decide.
