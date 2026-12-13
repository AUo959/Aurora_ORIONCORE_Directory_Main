# Orion 6D-13 | Maintenance economy and Phase 6 closeout

[Register v1.1](ORION__REGISTER__WHAT_MUST_BE_TRUE__v1.1__2026-12-13.md) • [Results](../catalog/ORION__RESULTS__MAINTENANCE_ECONOMY__v1.0__2026-12-13.json) • [Model](../tools/ORION__ANALYSIS__MAINTENANCE_ECONOMY__v1.0__2026-12-13.py) • base 81d9bcc9cefce0cc1241d7fee5cb26edcacc54b9

**Advance to Phase 7.** Keep the recorded Earth service as a candidate baseline. Preserve an industrial support alternative. Neither the 6B replacement proxy nor this renewal experiment establishes actual supply sufficiency. The next discriminating observation is a stock ledger and work schedule spanning a receipt.

## What changed

[6D-12](ORION__REPORT__INDUSTRIAL_ECOSYSTEM__v1.0__2026-12-13.md) asked what follows if 0.5% of installed station mass and 30 tonnes of fleet spares need replacing annually. Here, give individual serviceable portions their own renewal clocks. This alternative replaces both allowances. Keep the P4 48-resident routine proxy of 9.7572 t per 180 days including titanium, which is reserved for separate uses. The full fleet projection contributes the earlier 30 t annual gross calibration across 15 accounting entries. Neither equal hull sizes nor current deployment follows.

[Gamma records](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/reference_sources/orion_station_technical_addendum_equipment_and_personnel.md#L180-L187) give 15 years and 20,000 operating hours. [Suit records](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/reference_sources/orion_station_technical_addendum_equipment_and_personnel.md#L575-L579) distinguish a 15-year design life, 500-hour servicing and 2,500-hour refurbishment. At an illustrative 500 hours/year the latter two fall at one and five years. The clocks helper conservatively flags the earlier calendar or use review. These examples establish the accounting distinction. They supply no station-wide lifetime distribution.

## Assumption ledger

All rows are synthetic, including the mass split. The first eight sum to 84,000 t. Fleet and personal rows are equivalent service pools outside that sum. Each unit has equal mass within a row. Exchange is the fraction of each unit disturbed at renewal. Repair applies to that fraction. Specialist demand is a fraction of the residual. Recovery applies only to the remaining general material.

| Pool | t | Units | Exchange % | Mean years | Weibull shape | Repair % | Specialist % | Recovery % | Mean Earth t/360 d |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Structure | 48000 | 600 | 1 | 60 | 3 | 85 | 5 | 85 | 0.36 |
| Seals and joints | 1000 | 400 | 7 | 6 | 2 | 30 | 30 | 25 | 6.87 |
| Life support | 2000 | 300 | 12 | 8 | 2 | 60 | 45 | 50 | 9.04 |
| Computing and electronics | 1000 | 500 | 15 | 5 | 1.2 | 45 | 85 | 20 | 16.08 |
| Power | 6000 | 240 | 7 | 15 | 2 | 65 | 60 | 60 | 7.65 |
| Heat rejection | 4000 | 400 | 10 | 12 | 2 | 65 | 25 | 75 | 5.78 |
| Shielding | 18000 | 300 | 2 | 30 | 3 | 80 | 5 | 90 | 0.66 |
| Habitation | 4000 | 400 | 8 | 10 | 2 | 70 | 15 | 65 | 4.79 |
| Fleet | 300 | 150 | 100 | 10 | 1.5 | 70 | 50 | 60 | 6.55 |
| Personal equipment and consumables | 4.8 | 480 | 100 | 2 | 1.5 | 15 | 35 | 20 | 1.80 |

Start from a mature population using a length-biased initial service interval and uniform observation point, then independent Weibull renewals. No shared manufacturing defects, synchronized refit, common accident or extended outage. The reference averages 217.203 t disturbed, 134.939 t repaired and 22.682 t of prior stock reused per 360 days. Remaining imports plus routine supplies average 79.096 t. Of that, 37.454 t is specialist replacement demand. No same-window reuse, cross-category substitution or lunar feed. Reusable general stock goes into a category bank for subsequent windows. The 4 t/month fabrication ceiling is allocated proportionally to eligible requests. Repair labor is unconstrained. The model calculates imports required for continuous service, assuming deficits can be filled. It does not continue to claim operational readiness after an unfilled order.

## The interval matters

Each row uses seeds 0–127 with ten 180-day windows. All-window count means every order fits one 45 t typical lot without banking unused capacity. Total counts compare with 450 t across the entire period. P95 peak is the 95th percentile of each history's largest order. Counts are conditional sensitivities.

| Scenario | Annual Earth t | Total fits /128 | All windows fit /128 | P95 peak t |
|---|---:|---:|---:|---:|
| Reference, empty recovery bank | 79.10 | 128 | 5 | 57.19 |
| One prior window of returns | 76.62 | 128 | 89 | 48.22 |
| No local fabrication from returns | 101.78 | 0 | 0 | 60.35 |
| Half the repair fraction | 126.24 | 0 | 0 | 96.54 |
| 12 t/month fabrication | 79.10 | 128 | 5 | 57.19 |
| Additional 5 t per receipt | 89.10 | 92 | 0 | 62.19 |
| Lifetimes shortened 25% | 98.80 | 0 | 0 | 72.14 |
| Lifetimes extended 50% | 59.29 | 128 | 128 | 42.45 |

The archive crosses three lifetime factors with six supply cases, 2,304 paired histories. Prior returns use an independently funded earlier window with seeds 10000–10127. The reference 95th percentile minimum opening mass is 12.194 t if spare slot capacity can preposition perfectly matched goods. With prior returns it falls to 1.265 t. This optimistic lower bound is the largest positive cumulative excess over scheduled capacity, assuming perfect foresight. No storage volume, expiry, part compatibility within a category or within-window lead time is guaranteed. Unquantified medical goods, upgrades, personal cargo and packaging compete for the same margin.

## Phase 7 handoff

Integrate one ordinary 180-day operating interval and its next receipt using existing L1 watch and logistics interfaces. Carry both demand cases, cross empty versus documented opening stock and vary arrival timing independently. Track one specialist order, one locally recoverable assembly and an ordinary consumable from request through delivery and acceptance. Preserve rest, handover and independent crew choices. Report missed work and depleted reserves even when no operation stops. Keep timing, site and staffing unresolved where evidence is absent. Do not assign another facility or adopt a new schedule by inference.

For replay use Python 3.12, NumPy and SciPy with CANONREC and CLOUDBANK set to the checkouts pinned in the result basis. The prior phase verifies input hashes. No live station, independent crew sessions, deployment or canon writes.

```sh
python tools/ORION__ANALYSIS__MAINTENANCE_ECONOMY__v1.0__2026-12-13.py
python tests/ORION__TEST__MAINTENANCE_ECONOMY__v1.0__2026-12-13.py
```
