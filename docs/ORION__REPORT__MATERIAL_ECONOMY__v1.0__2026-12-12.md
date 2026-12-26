# Orion P4 | Five years of crew life and material demand

**Finding.** The three quantified working stocks can cover 1,825 days in a buffered scenario. They fail under the literal 90-day food case and the protected-water case. The evidence cannot certify overall survival or the stated 87% self-sufficiency. Read the companion human transit design for the separate problem of returning people to Earth.

## Basis and accounting

P0–P2 supply pinned references, cargo timing, scenario verification and site geometry. P3 distinguishes industrial transfer from consumption. No construction tonnage becomes operating stock. The P4 register adds 17 records and file hashes. CloudBank at 2b0a7a2dfac44d4bcb33328d814efdaea6488e08 is retained for reproducibility. Its baseline leaves current human complement null. Do not turn 35 identified humans or the number of available biographies into a census.

The November 2025 readout places 48 on station and lists 78 active across operations. The underlying location counts do not reconcile. Run 48 as a residence illustration and 78 and 150 as stress cases. The historical 150-place design would fail a 154-person overlap. The runtime builder's separate 250 figure is unconfirmed. No new crew identities were created.

- Use 24-hour days as in crew_life_model.json, not the unreconciled 22.1-hour datum. Four relief passengers overlap for three days per 180 in the primary case. Agency, departures and individual work assignments are outside this aggregate test. The eight transport operators draw from the separate carrier ledger.
- Use [NASA life support reference](https://ntrs.nasa.gov/citations/20160005782) rates of 0.62 kg food solids, 0.84 kg oxygen throughput and 1 kg carbon dioxide per person-day as planning proxies. Crew Life counts meal portions and awake oxygen. Adding its partial counters would double count. This is no nutritional or medical certification.
- Charge 4 L drinking and 20 L hygiene per person-day, including showers, at 98% recovery. Cooking, industrial water, losses during maintenance and chemical inputs remain unpriced. Do not add recycled mass to imported stock. Water density approximated as 1 kg/L.
- Treat the archive's 40 kg/month titanium example as 40 kg per 30 days. No station-wide demand curve is established. Count 12 kg fresh hydroponic produce weekly separately. Its water, nutrient and dry energy content are unknown. Do not subtract fresh mass from dry food demand.
- Day 0 is immediately after a receipt. Assume dispatches every 180 days, transit independently uniform over integer 45–70 days and arrivals shifted relative to the initial shipment's sampled transit. Receipt days denote usable stock. No queue or additional unloading delay is included in the baseline. Manifests cover one interval, without automatic backfill. The late case delays the first receipt 60 days. The cancellation removes it entirely.
- Opening working stocks are scenario inputs in average days of demand. They do not establish storage capacity. Receipt precedes consumption. For each account, opening + received = issued + closing. Unmet demand is recorded permanently, then the model continues counting hypothetical demand. Day indices start at zero.

## Seed 42, 48 residents, 210 working days at start

| Account | Opening | Per shipment | Issued over five years | Closing |
|---|---:|---:|---:|---:|
| Food solids, kg | 6,258.28 | 5,364.24 | 54,386.40 | 5,514.28 |
| Water makeup, L | 4,845.12 | 4,152.96 | 42,105.60 | 4,269.12 |
| Titanium, kg | 280 | 240 | 2,433.33 | 246.67 |

Ten receipts and 87,720 resident person-days including handovers. The three streams need 9,757.20 kg per 45,000 kg shipment. The remainder of 35,242.80 kg is **unallocated**. No allowance was subtracted for packaging, medical freight, reactor or propulsion fuel, electronics, manufacturing inputs beyond titanium or other fleet destinations.

The 48-person example circulates 2,105,280 L and recovers 2,063,174.4 L. It processes 73,684.8 kg oxygen and 87,720 kg CO₂. At a nameplate 140% of the 48-person load, nominal oxygen margin at 52 people is 12.768 kg/day. This says nothing about scrubber downtime, generator reactants, energy or atmospheric leakage. Hydroponics contributes approximately 3,129 kg fresh produce.

## How the scenarios break

| Scenario | Outcome |
|---|---|
| 90 working days | First unmet food demand on day 89, during the 90th day. First receipt is day 163. |
| Protect 14,200 L inside a 16,200 L opening | Only 2,000 L working. First unmet water on day 86. A 2,000 L refill cap leaves 21,552.64 L unmet over five years. |
| Preserve emergency water plus buffered operations | Peak working inventory is 5,305.92 L. Simultaneous total required in this run is 19,505.92 L. Verify tank capacity or split deliveries. The snapshot is not a tank rating. |
| First receipt late or cancelled | First unmet demand on day 210 in either case. The seed's late arrival lands on day 223. |
| Recovery falls to 95% | With larger opening stock and increased manifests, 29,013.36 kg remains unallocated per shipment. No claim of spare tank volume. |
| Recovery falls to 80% | The three streams alone exceed the shipment by 2,133.84 kg. |
| 30-day crew exchanges | 88,308 person-days, 5,401.44 kg dry food and 4,181.76 L water per cargo interval. This requires a larger flight operation. |
| Extra 30 days at each handover | Four people remain aboard longer. Each planned shipment grows by 132 kg combined food and water. An unexpected hold must instead draw from working stocks. |

Over seeds 0–99, the number of five-year runs covering the three streams was 0, 6, 86 and 100 respectively for 90, 180, 200 and 210 starting days. Frequencies are conditional on the stated bounded delay model. No lost shipment is sampled in that sweep. No emergency stores are silently stacked on top of working days.

## What still prevents a survival finding

| Account | What the current record allows | Evidence needed |
|---|---|---|
| Pharmacy | No stock credit | Lot, expiry, cold-chain capacity, aggregate use and emergency floor |
| Electronics and parts | 2,400 critical units pooled would permit 1.315 uses/day for five years without receipts | Part-specific failure, substitution, onboard repair yield and lead time. One missing type can halt a system. |
| Reactor | At 78% fill, a zero-reserve, no-refill upper budget is 0.04274 percentage points of full capacity/day | Usable fuel mass, efficiency, power history and reserve minimum |
| Propulsion | P2 routes and a separate flagship requirement only | Station-keeping, tanker or depot access, actual exhaust performance and refueling losses |
| Waste and feedstock | Store solids pending verified disposition. The 94% manufacturing recovery reference cannot be applied to every waste stream. | Mass by stream, eligible scrap, recycling yield, storage limit and disposal receipts |
| Food and atmosphere | Daily flows only | Dietary composition, process energy, recoverable gases, crop inputs and contingency redundancy |

The 87% figure has no defined denominator. For future audits state commodity, period, system boundary and whether gross circulation or net new supply is being measured. Repeated water circulation can dominate a gross-mass ratio without supplying a single missing semiconductor.

## Replay

Based on PR #203 at 516d140bb165226ce448ce046cc2c6a32875efb1. Use the P2 environment and pinned sibling checkouts. The script emits JSON. No fleet, personnel, ledger, canon or observer writes.

    python3 tools/ORION__ANALYSIS__MATERIAL_ECONOMY_AND_CREW_TRANSIT__v1.0__2026-12-12.py ../canon ../aurora-cloudbank-symbolic
    CANONREC=../canon CLOUDBANK=../aurora-cloudbank-symbolic python3 tests/ORION__TEST__MATERIAL_ECONOMY_AND_CREW_TRANSIT__v1.0__2026-12-12.py

Stock coverage, historical capacity, flight cadence and full station survival are distinct results. A covered ledger does not grant permission to dispatch a vessel.
