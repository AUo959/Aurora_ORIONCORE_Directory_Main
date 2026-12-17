# 8Q · What must exist beyond the edge of a shared view?

[Interactive experiment](./ORION__MODEL__LOCAL_REALITY__v1.0__2026-12-17.html) · [Results](../catalog/ORION__RESULTS__LOCAL_REALITY__v1.0__2026-12-17.json) · [Reader and fixture](../tools/ORION__ANALYSIS__LOCAL_REALITY__v1.0__2026-12-17.py) · [Tests](../tests/ORION__TEST__LOCAL_REALITY__v1.0__2026-12-17.py)

**A deterministic local rule can defer computation without freezing the unseen region. An aggregate history alone cannot identify a unique local history.** Preserve the distinction on the bridge and the floor. Keep small, tightly coupled fields running together unless measurements justify a different strategy.

## Two different kinds of descent

**Recovering a fact.** In the [8P trace](../catalog/ORION__RESULTS__EXPEDITION__v1.0__2026-12-17.json), a time-bounded query returns zero computing events by turn 2, two by turn 3, 29 by 140, 46 by 172 and 47 by 173. The reader checks the pinned trace digest before returning a record. The breakthrough ID fails lookup at 172 and resolves at 173. No site, participants or geometry appear at either time. This is a read-only review projection, not a solver for the missing location.

**Computing a consequence.** Separately, the 7X terrain fixture supplies paths, circular requests, swept separation, a landmark and a missing tile. A synthetic field overlays 64 × 64 addresses. It starts with 1,024 anonymous marks. Each aligned quadrant has one quarter of the parent's initial count down to one mark per 2 × 2 block. The final cell is a function of branch seed and address. Seeds 42 and 43 agree at every coarse level yet give different fine views. Neither can be selected as historical truth from the counts. The fixture seed is independent of the GUMAS run.

Each tick alternates between two partitions of the grid. Every complete 2 × 2 block rotates its occupancy by the number of occupied cells. Unpaired edge cells stay fixed. No marker can be created or destroyed. This abstract rule exercises local interactions. It is not a population, traffic or physics model. The initial allocations are not enforced again after movement.

The demand reader traces a requested cell backward through all predecessor blocks, including ones no observer saw. It caches each answer under an isolated branch, tick and address. Observer order never enters the rule. The full-field reference instead advances all blocks forward. Both share the fixture rule. Agreement checks the evaluation strategy, not the realism of that rule.

## Results

| Request path | Steps including initial | Full cell states | On demand | Share |
|---|---:|---:|---:|---:|
| Two separate | 17 | 69,632 | 29,836 | 42.8% |
| Two split and return | 31 | 126,976 | 58,665 | 46.2% |
| Three circle the floor | 61 | 249,856 | 219,647 | 87.9% |

All resolved samples matched the full field. Split and return produced 1,430 overlapping cell requests. The viewers agreed throughout. The missing 7X tile stayed masked on 13 steps. The synthetic field exists independently of terrain and supplies no replacement terrain. A crossing path trips the existing physical stop. The demo scrubs precomputed views. Its circles represent data requests, not the limits of human vision or station hardware.

Separate reader instances queried in different orders, revisited past ticks and discarded cached values. Returning to the starting viewpoint after 60 ticks produced a changed field, identical to a fresh calculation at tick 60. Returning to tick zero reproduced the original. The fixture has no persistent edits by visitors.

### Return after an absence

A cold request for 197 central cells at tick 64 needed 206,621 evaluations. Restoring a complete tick-48 snapshot reduced the later work to 17,509. Building the snapshot cost 200,704, for a combined **218,213**. Building it exclusively for that visit cost more than starting cold. Repeated independent cold visits could amortize it. A shared warm cache changes the comparison. The snapshot occupies 4,198 bytes of JSON and needs an independently retained digest. The test round-trips it in memory and rejects the wrong branch, altered data or a request before its time.

### Measured runtime

Median of three local Python trials in milliseconds, alternating evaluation order, including initialization and returning the same resolved dictionaries. Precompute each step's union of 7X windows minus the hole. Time Detail(42).region over those steps with a single cache versus eager(42,end) with the same cells selected from each yielded state. Exclude path planning, HTML and validation.

| Path | Full | On demand |
|---|---:|---:|
| Separate | 35 | 85 |
| Split and return | 42 | 118 |
| Circle | 77 | 534 |

The recursive Python implementation pays for repeated neighbor lookups, sorting and caching. It keeps all evaluated history in memory until discarded. Full evolution can stream successive states. These are small local measurements, not a station throughput or memory projection. The study establishes no galaxy-scale savings.

## Proposed operating rule

1. Pin branch, source revision, rule version and simulation time before opening a shared expedition. Viewer position controls what is requested. It cannot decide what happened.
2. Read stable records first. Recompute only where a sufficient prior state, intervening inputs and dependency rules exist. If a transit, message or resource crosses a boundary, account for it even when its origin is outside every view.
3. If several histories fit, keep the historical view unresolved. Explicitly label any exploratory branch and preserve its choices for revisits. Never write its details back to the source. Character creation and canon decisions remain outside this study.
4. Budget for the union of all requested regions and their dependencies. If those cover most of the active domain, evaluate that domain together. If verified detail cannot arrive in time, retain the last supported view and report the gap.
5. Record reproducible state rather than viewer identities. This fixture saves no real crew paths or personal material. No station installation, live integration, deployment or canon change.

## Reproduce

Parent caf07e224ff9f3d9d2bdcc3cda3e23f87f05a514. Use the 8P checkout layout and PYTHONHASHSEED=0. Run the linked Python analysis and tests with ORION_7X_BROWSER pointing to Chromium for offline desktop and narrow-layout checks. The fixture clock has no mapping to engine turns, station days or Galactic Cycles. See the [staging fabric invariants](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L2/mechanics/FABRIC_INVARIANTS__v0.1__2026-07-21.md).

Next test a real sector boundary with recorded inflows and outflows, a delayed signal and an unavailable upstream record. Compare block-based replay, continuous evolution and checkpoint restore under identical queries. No historical placement should be inferred merely to make that test possible.
