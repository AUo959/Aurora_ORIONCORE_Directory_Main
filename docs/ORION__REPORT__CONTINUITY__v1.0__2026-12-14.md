# Orion 7J | What survives an interruption?

14 December 2026 · Design study on 7I c3e5143ab598787a33ab1e37d6e7994140e6fecc · Offline L2 workload, proposed L1 facilities

**Preserve the path as well as the destination.** An investment left a distinct turn record even though the exported world and advanced ledger matched the control at the next checkpoint. A search that reconstructs history from either alone could erase an action. This matters when an observer asks why something happened, or a later branch depends on a prior promise.

## Recovery experiment

The [adapter](../tools/ORION__ANALYSIS__CONTINUITY__v1.0__2026-12-14.py) runs the repository’s GUMASAdvancedEngine, init_scenario, step, inject_event and export_advanced_state. Seed 808, fixed Python hash seed 0, six windows of 240 turns. Each committed manifest names its parent, inputs, compressed typed checkpoint, advanced ledger segment and separate turn history including base events. SHA-256 addresses compressed objects. Wall-clock tick stamps are excluded. Matching bytes may be reused. Only temporary synthetic L2 records enter this trial. L1 conversations and crew records are outside scope.

1. Commit through turn 720, advance once and write half a candidate checkpoint to a temporary file. Kill that child while the file is incomplete.
2. Give a new process the last trusted head. Verify the chain, contiguous turn numbers, object hashes, ledger counts and cumulative digest. Rebuild base and advanced state, RNG and ultimatum counter directly from the committed checkpoint. The partial turn has no committed head.
3. Run turns 721–1440. All six cumulative state and ledger digest pairs match the earlier [7H reference](../catalog/ORION__RESULTS__CORE_OBSERVATORY__v1.0__2026-12-13.json). The exporter’s history depth and ledger count include prior windows through explicit metadata adjustment. One measured verification and restore took 0.418 s. No earlier turns were simulated again.

**Recovery boundary.** Up to 239 completed turns between commits can require replay, plus a turn whose commit failed. Persist external inputs independently before acknowledgement for any stronger guarantee. Verification reads the entire prefix even though resumption skips its computation. Memory for retained turn detail is bounded by the window, while world state and the manifest list may grow. Temporary objects disappear after the trial. The [results](../catalog/ORION__RESULTS__CONTINUITY__v1.0__2026-12-14.json) contain measurements and hashes only.

The adapter accesses private fields and accepts the pinned advanced engine without an ethics callback. Its engine hash covers one file. Deployment would require a full dependency and schema manifest, authenticated durable head, directory durability, independent replicas and a tested migration contract. The interrupted file is a staged fault, with no test of whole-station power loss. A digest detects damage given a trusted reference. It cannot establish the authority of that reference.

The pending-event test checks byte equality immediately upon restore. For four subsequent steps it normalizes only numeric report ID suffixes in the comparison. [FORGE](../GUMAS_SIM_2.5/FORGE__GUMAS_v3.0__2026-02-19/intelligence.py#L318) uses id(rng). The same pair can reuse a suffix within a process and acquire a new one after recovery. Raw objects retain their original values. Engine maintainers should define stable report identities and compatibility before any cross-run joins. Export equality does not establish identical internal identifiers.

## Forking at 720

| Continuation | End | Observation |
|---|---:|---|
| Original | 1440 | Direct restart matches reference |
| Galactic Union infrastructure investment at 721 | 960 | Different history, equal exported state and advanced ledger at 960 |
| Zyphari Compact and Galactic Union trade agreement at 721 | 960 | Different history and exported state at 960 |

Both monitored Union values, economic strength and population stability, were 0.05 at the first turn end in the investment and original runs. Neither probe differed at any of the 240 sampled turn ends. Intra-turn changes remain possible. These are injected test inputs, with no claim of autonomous diplomatic choices.

Three separate archives totalled 19,583,813 bytes. The shared store required 10,516,700 bytes, **46.3% less**. The common prefix accounted for 4,231,405 bytes per copy. Two avoided duplicates save 8,462,810 bytes, with an additional 604,303 bytes from identical objects afterward. Counts cover referenced compressed objects and manifests, excluding filesystem overhead. Object sizes vary with process-local identifiers. Physical replicas must own separate copies of every shared ancestor. These savings depend on where the histories fork.

## Detail without retroactive invention

The first seed-808 migration supplies an event namespace only. The engine describes aggregate population. There is no basis for inferring a headcount or biographies. A synthetic fixture assigns 64 stable slots one entitlement each, with a deterministic early or late date. A pair of bitmaps retains due group and paid status. Eight slots expand at turn 2, collapse at 3 and return at 4–5. Each turn serializes and reloads the compact record and compares both new and cumulative receipts by identity against a continuously expanded schedule.

27 receipts arrived at turn 3 and 37 at turn 5. All 64 settled exactly once. The persisted representation used 61–80 bytes versus 798–862 bytes in explicit JSON, excluding transient detail and shared code. This tests a two-date obligation with retained membership. It gives no evidence that autonomous reasoning, memories or unrestricted contracts compress equally well. If a cohort lacks identity keys, keep the history aggregate. New individuals may be introduced prospectively with an explicit origin.

## Physical consequences for the Observatory

Carry forward the [7I sensitivity](ORION__REPORT__COMPUTATIONAL_SCALE__v1.0__2026-12-13.md) without applying the measured fork savings. At one billion entities and 1% detail, 79.25 TB per 22.1-hour station day gives 14.265 PB over 180 days. Each of two independent sites needs five hypothetical 4 PB cabinets at 80% usable allocation. Each has 1.735 PB remaining within that allocation. Longer retention needs a separate policy. Expiry cannot remove ancestors still referenced by surviving branches.

**Candidate layout.** Move all four existing storage cabinets out of the [7H Core room](ORION__REPORT__STATION_3D__v1.2__2026-12-13.md) and add six. Reserve two separate stationary compartments outside observation paths, docking circulation and rotating transfer interfaces. Keep the four vacated Core positions clear until local working storage and latency are accounted for.

| Quantity | Per vault | Change across station |
|---|---:|---:|
| Clear interior | 9 × 4 × 3 m | 216 m³ reserved |
| Cabinet mass | 7 t | +8.4 t |
| Cabinet heat | 200 kW | +240 kW |
| Coolant at 4 kJ/kg/K and 10 K rise | 5 kg/s | +6 kg/s net |

Five 1.2 m pitches plus two 1.5 m ends give 9 m. A 1.2 m deep row between two 1.4 m aisles gives 4 m. The 2.2 m cabinet leaves 0.8 m overhead. Walls, shielding, manifolds, removal turns, conversion losses and pumps remain unpriced. Core falls from 2.26 to 2.10 MW before new local equipment. Total heat increases even though Core cools. No spare radiator capacity is assumed.

Each copy needs 7.97 Gbit/s average payload before overhead. A 10 Gbit/s usable path carrying live writes would leave roughly 2.03 Gbit/s for rebuilding a lost 14.265 PB copy, about 707 station days. To rebuild in 30 station days while ingest continues requires about 55.8 Gbit/s payload to the replacement site. The source must sustain that read traffic alongside observation operations. This recovery target is a design variable.

**Next test.** Station designers should trace two service routes through actual 3D geometry, including the loss of a common power or cooling junction. Observatory operations should set the tolerable recovery interval and measure contention during acquisition. Until those tests pass, neither independence nor a room location is established. No live integration, change to canon or deployment.

[Physical register](ORION__REGISTER__PHYSICAL_DESIGN__v2.4__2026-12-14.md) · [Operating requirements](ORION__REGISTER__WHAT_MUST_BE_TRUE__v2.4__2026-12-14.md) · [Tests](../tests/ORION__TEST__CONTINUITY__v1.0__2026-12-14.py)

Run from repository root on Linux with the 7I Python environment.

```sh
PYTHONHASHSEED=0 python tools/ORION__ANALYSIS__CONTINUITY__v1.0__2026-12-14.py
PYTHONHASHSEED=0 python tests/ORION__TEST__CONTINUITY__v1.0__2026-12-14.py
```
