# 8T · When should Vel-Surak reconsider the berth rule?

[Interactive comparison](./ORION__MODEL__INSTITUTIONAL_ADAPTATION__v1.0__2026-12-17.html) · [Results](../catalog/ORION__RESULTS__INSTITUTIONAL_ADAPTATION__v1.0__2026-12-17.json) · [Study](../tools/ORION__ANALYSIS__INSTITUTIONAL_ADAPTATION__v1.0__2026-12-17.py) · [Checks](../tests/ORION__TEST__INSTITUTIONAL_ADAPTATION__v1.0__2026-12-17.py)

**Timing changed the character of scarcity.** Allowing half loads from the outset reduced missed demand from 96 to 76 units. Shortages occurred in nine periods instead of four. The worst shortage fell from 24 to 12. A resident who needs predictable service and an administrator minimizing losses could reasonably assess this change differently. Neither reaction was assigned to an actor.

## Twelve arrival periods

The mixed test repeats four urgency-message conditions three times. Reports arrive one tick late, never, on time and one tick late. These are inputs for comparison without a probability model. Each program sees the same arrivals. Counts are cumulative except outstanding cargo at close.

| Policy | Missed units | Affected periods | Equipment / supplies aboard | Ships withdrawn | People ashore |
|---|---:|---:|---:|---:|---:|
| Full loads, including review alone | 96 | 4 | 192 / 96 | 10 | 72 |
| Half loads | 76 | 9 | 72 / 72 | 5 | 108 |
| Half loads plus one-tick urgency hold | 74 | 7 | 72 / 72 | 5 | 108 |
| Half loads plus second berth | 84 | 5 | 60 / 84 | 7 | 90 |
| Store unused energy | 80 | 6 | 72 / 72 | 5 | 108 |
| Invest immediately, full loads | 32 | 2 | 24 / 24 | 2 | 132 |
| Adopt half loads after review | 76 | 8 | 96 / 72 | 6 | 102 |
| Adopt half loads and invest after review | 56 | 3 | 48 / 48 | 4 | 120 |

The half-load, urgency-hold, second-berth and storage cases each spend 144 handling energy and land 432 cargo units. The second berth makes concurrent service possible but competes for the same power. The full-load baseline spends 96 and strands 48 energy units. Sixteen units per period are needed to match sixteen units of incoming work. With twelve there is no purely procedural route to clearing every shipment indefinitely.

## How a change becomes possible

One stressed period means missed supply demand or growth in total cargo aboard, including withdrawn ships. Two consecutive stressed periods request a review. This threshold is a test assumption. The first two mixed periods qualify even though the second has no shortage. A review leaves service unchanged unless the trial explicitly grants advance authority to change it. The adaptive cases use only completed history, begin in period three and never rewrite the earlier decisions. The abundant control with prompt verification and sixteen energy units needs no reform.

For the investment case, the port diverts two energy units in each of two construction periods. A hypothetical external source then adds four per period. Immediate investment receives 40 additional energy units and post-review investment receives 32. The source, industrial cost and political permission are unresolved. Matching incoming demand does not automatically clear past losses. The second berth and storage cases assume available hardware without pricing it.

In the mixed adaptive investment run, thresholds from one through four stressed periods all leave 56 missed units. People ashore fall from 126 to 108 across those settings. Waiting for five or six gives 80 missed units. This result depends on the message sequence, construction lead time and end date. It is not a universal optimum.

## What the model remembers

The study reuses [MECH-SOC-001](../tools/mech_gov_001.py) in an isolated fixture. One memory tick per period, hardship importance from one to five proportional to missed demand with a floor of one, and a relief entry of 2.5 on the first fully supplied period after shortage. The resulting pressure is illustrative. It omits industrial losses and displaced passengers. It never orders reform or writes to a live faction. No electorate, political coalition or constitutional process is modeled. The four timing regimes and nine policy settings are controlled counterfactuals.

## Custody and limits

- Use 8R's approach energy and L2 endpoint lookup, 8S's message reader, service rate, priority and per-lot cost. Two fresh 24-unit freighters arrive every twelve ticks, each with six anonymous passengers. Each approach is independently provisioned. Day, calendar and galactic time conversions remain open.
- Start the comparison at 8S tick 12 with the twelve starting units exhausted. The first ten pre-arrival missed units are excluded once. Stocks and queues then persist. Demand is two per tick and expires. Service precedes consumption.
- Verified requests precede unverified ones, then older arrival periods and earlier request receipts. Equal ranks leave the berth open. In the hold trial, pause new admissions for one tick when both new arrivals compete without verified supply urgency. This can also affect older waiting ships.
- A full load takes four ticks and eight energy. A twelve-unit lot takes two ticks and four energy when a full service cannot fit. Released supplies are usable on transfer. At lot completion the remainder stays on the ship, which may queue again. Instant berth clearance between lots is an optimistic fixture. No inter-ship transshipment, offsite storage or automatic passenger release is inferred.
- Waiting costs one ship energy per tick. At sixteen waiting ticks a ship leaves the local queue with four energy units, its remaining cargo and all passengers. Its subsequent fate is unresolved. The withdrawal rule prevents indefinite free waiting. It cannot establish safe onward range. The bank stores at most four port energy units across a period boundary without loss.

## Recommendation

Evaluate shortage magnitude, frequency and stranded manifests together. Investigate the physical feasibility of unloading and clearing partial lots before recommending a capacity project. Test slower unberthing, warehouse limits and passenger transfer independently. The simulation owner still needs to decide who can propose, authorize, veto and reverse a local policy.

Parent a8725c48b8e585d1f7887e498a01753707246339. Use the 8S checkout and Python environment. Run the linked study then its tests, with ORION_7X_BROWSER for Chromium. No new canonical institution, deployment or live actor behavior.
