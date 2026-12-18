# 8S · One berth at Vel‑Surak

[Compare the cases](./ORION__MODEL__BERTH_ALLOCATION__v1.0__2026-12-17.html) · [Evidence](../catalog/ORION__RESULTS__BERTH_ALLOCATION__v1.0__2026-12-17.json) · [Study](../tools/ORION__ANALYSIS__BERTH_ALLOCATION__v1.0__2026-12-17.py) · [Tests](../tests/ORION__TEST__BERTH_ALLOCATION__v1.0__2026-12-17.py)

**The last useful moment for a message depends on the decision it can still change.** A verified priority report one tick late can arrive before unloading finishes and still have no effect. The berth has already been committed. With enough power for only one load, this timing difference determines which shipment remains offshore at the end of the study.

## Evidence and limits

The [Union map §8.7](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L2/map/gumas_l_2_galactic_map_source_of_truth.md) places the economic capital and Trade Coalition headquarters at Vel‑Surak. The 8R temporary L2 logistics lookup resolves both endpoints. A headquarters does not establish jurisdiction over berths. No local dispatch rule, tie-breaker, handling capacity, transit schedule or named freighter was verified. Carrier berths on Judicator Prime are a separate context.

This offline sensitivity study supplies two hypothetical independent 8R manifests. It introduces no canonical ship, route, commercial law, political response or authority. No L1 command role chooses an L2 winner. A verified report is an input flag. The exercise does not simulate authentication or independent captains making decisions.

## The experiment

Both vessels leave GU-LOG-01 at tick 2 and reach the holding point at tick 12. The 8R approach ledger determines arrival and transit burn. Its delivery event ends the transit leg here. Only the new unloading ledger credits stock. The two departures have separate origin budgets. No shared factory capacity is assumed.

Each ship carries 24 units and six anonymous passengers. Equipment requests service at tick 5 and supplies at 6. The port sees the urgency report at tick 12, at 13 or never. It checks messages and physical presence before allocating. No choice depends on the input list order. The model tracks the port's knowledge only. It gives neither ship access to the other's manifest.

One berth handles six units per tick for two energy units. Service requires eight units available at admission and runs four consecutive ticks. No partial service, replenishment, preemption or mid-tick turnover. The next ship can start the following tick. Waiting consumes one ship energy unit per tick after arrival including the first tick if denied service. Passengers disembark on completion. No occupancy beyond tick 24 or indefinite endurance is assumed.

Supplies replenish the 8R destination inventory before consumption each tick. Demand is two per tick, initial inventory twelve. Unmet demand expires. The equipment measure counts ticks from 12 through 24 ending without a full equipment load. It is a proxy for delay, with no assumed exchange rate against supplies, monetary losses or casualties.

## Information and policy

- **Request order** selects the earliest received eligible request.
- **Verified priority** first considers urgent reports actually received, then request order.
- **One-tick review** uses verified priority but waits at 12 when both ships are present and neither priority is verified. It releases the hold at 13 regardless of whether another message arrives.

Equal eligible request times without precedence leave the decision open. A later verified report can break that tie. In the late-ship control the port cannot serve an absent ship, even with advance verification.

| Energy 16, through tick 24 | First service | Supplies missed | Equipment delay | Passengers ashore |
|---|---|---:|---:|---:|
| Request order | Equipment at 12 | 18 | 3 | 12 |
| Verified at 12 | Supplies at 12 | 12 | 7 | 12 |
| Verified at 13, immediate allocation | Equipment at 12 | 18 | 3 | 12 |
| Verified at 13, one-tick review | Supplies at 13 | 12 | 8 | 12 |
| No report, one-tick review | Equipment at 13 | 20 | 4 | 12 |

With a report at 13 the review saves six units of missed demand but adds five equipment-delay ticks relative to immediate allocation. Without a report it adds two missed units and one equipment-delay tick. The thresholds depend on the assumed service contract. A different policy allowing partial unloading could change both results.

## Energy and the unresolved choice

Seven energy units leave the berth idle. Eight and twelve both allow just one complete load. With twelve, four units remain stranded. At eight or twelve, serving equipment first leaves 36 supply units unmet. Serving supplies first at tick 12 leaves twelve unmet and the equipment unfinished. Sixteen allows both loads to complete. Power alone does not erase missed demand.

The 36 primary cases cross three rules, three message times and four budgets. The JSON stores repeated frames once using content keys. Tests cover all receipt permutations for the primary tie-free request set, retransmission, conflicting timestamps, equal precedence, delayed arrival, balances and offline desktop and narrow views. These are controlled comparisons, not likelihoods.

## Reproduction and next decision

Parent 9e2a11868c6c2dd86acd9588764dff8fd2ec33af. Use the 8R checkout layout and run the study and tests with Python. Set ORION_7X_BROWSER to Chromium for the interactive checks. No production manifest edits, deployment or canon changes.

Next isolate the cost of the full-load rule. Under twelve energy units compare reserving a complete load against unloading a transferable partial supply lot. Track who retains custody of unfinished cargo and whether the berth can actually be cleared. Treat both as proposals until handling constraints are established.
