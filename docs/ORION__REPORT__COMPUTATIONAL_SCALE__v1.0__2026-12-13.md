# Orion 7I | Computational scale and causal continuity

[Offline model v1.3](ORION__MODEL__STATION_3D__v1.3__2026-12-13.html) · [Results](../catalog/ORION__RESULTS__COMPUTATIONAL_SCALE__v1.0__2026-12-13.json) · [Probe](../tools/ORION__ANALYSIS__COMPUTATIONAL_SCALE__v1.0__2026-12-13.py) · [Physical register](ORION__REGISTER__PHYSICAL_DESIGN__v2.3__2026-12-13.md) · [Conditions](ORION__REGISTER__WHAT_MUST_BE_TRUE__v2.3__2026-12-13.md)

13 December 2026 · Base a8a9162618109925e4b171723669e5bde76140bc

**Keep the active engine local. Reserve an independent archive path before increasing the compute floor.** That ordering follows from the illustrative high-detail history policy below. The measurement supports repeatable seed replay on the current scenario. It cannot select a population ceiling or a processor technology.

## Experiment 1 • Remove the running process

The [7H engine](../GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/engine_advanced.py) starts the seed-808 scenario with 13 factions, 21 leaders and 13 faction-level population records. [PopulationEngine](../GUMAS_SIM_2.5/FORGE__GUMAS_v3.0__2026-02-19/population.py) evolves aggregate demographic variables. An index representing a large population is computationally different from a billion independently deciding actors.

| Isolated Linux process | Work performed | Observation |
|---|---|---|
| Interrupted | 720 turns | Parent killed the disposable child with SIGKILL after the third complete export. Exit −9. |
| Recovery | Replay 1–720, then continue through 1,440 | Reached the 720 export in 3.508 s. Compared both files byte for byte against interrupted output before advancing. Total 7.880 s. |
| Uninterrupted | 1–1,440 | 8.087 s including export and verification work. |

All six state and event-ledger SHA-256 pairs for both completed processes matched the [7H baseline](../catalog/ORION__RESULTS__CORE_OBSERVATORY__v1.0__2026-12-13.json). The final ledger contained 49,244 records. Each successive serialized ledger preserved the previous byte prefix. The probe wrote temporary data only. These are 3,600 executed turns including replay, covering one unique 1,440-turn trajectory. Process peaks were about 194 MiB each, including the measurement buffers. Times start after initialization, exclude host provisioning and do not measure full outage duration.

The tested recovery mechanism reconstructs from the original scenario, engine and RNG seed. This requires the same algorithm, data, dependencies, ordered inputs and deterministic random draws. It does not load the exported state into a fresh engine. No partial write, storage failure or changed external command was injected. Hash equality against a local reference demonstrates equality, not independent authenticity. Tests mutate each comparison field to ensure mismatches are rejected. Never release a mismatching result as the official continuation.

## Experiment 2 • Observe now or later

The uninterrupted run projected turn, stability and risk after each 240-turn window. The recovering run deferred all those projections until turn 1,440, then read retained history. The 1,440 projected tuples had identical hashes. This is a narrow observation-independence test. Both processes still simulated every turn and retained full histories. It does not establish that omitting an actor's decisions or coarsening a region preserves causality.

For a future resolution adapter, retain identity, resource balances, pending obligations, message arrival times, decision commitments and randomness provenance outside the visible scene. A trade dispatched before a viewer arrives must debit the sender, remain in transit and arrive only at its established time. When a viewer arrives mid-flight, reconstruct the view from those commitments. Deferred texture or local detail can be generated on demand. A previously unspecified motive stays unknown unless supported by the model. Never fabricate a past decision to supply a satisfying explanation. A materially different history belongs to a separate branch.

Test promotion and demotion on a region crossing a supply boundary. Compare conserved totals, event order, delayed messages and downstream decisions with a fully detailed control. If the compressed state cannot preserve a decision that matters, expand the causal neighborhood or reject that compression. Crew interest alone must not determine whether a consequence happens.

## Experiment 3 • How much fidelity can fit?

Open the downloaded model in a browser. Change the **7I workload trial** controls. The calculator is independent of the static Core rendering. It does not instantiate the selected population. The [7H sizing assumptions](ORION__REPORT__STATION_3D__v1.2__2026-12-13.md) supply 89.6 TB usable active memory, 6.4 PB logical mirrored storage and a trial 331.5 s per step. Charge every branch separately. No compression or shared-prefix credit.

| Per-entity assumption per step | Compact | Detailed |
|---|---:|---:|
| Working state | 4 KiB | 256 KiB |
| Worker time | 5 µs | 10 ms |
| History | 1% chance of 256 B | 32 KiB every step |

These are workload hypotheses, not measurements. For N entities, B branches and fraction f detailed, multiply each weighted average by N × B. Multiply expected history by 240 for one 22.1-hour station day. Divide work seconds by 331.5 for ideal concurrent worker equivalents without scheduling or communication costs. Decimal TB and PB. The ledger budget excludes checkpoints, indexing, audit overhead and telemetry.

| Entities | Detail | Working TB | TB per station day | Ideal workers | Days to fill |
|---:|---:|---:|---:|---:|---:|
| 1 million | 100% | 0.262 | 7.86 | 30.2 | 814 |
| 1 billion | 0% | 4.096 | 0.614 | 15.1 | 10,417 |
| 1 billion | 0.1% | 4.354 | 8.48 | 45.2 | 755 |
| 1 billion | 1% | 6.676 | 79.25 | 316.6 | 80.8 |
| 1 billion | 10% | 29.901 | 786.99 | 3,030 | 8.13 |
| 1 billion | 100% | 262.144 | 7,864.32 | 30,166 | 0.81 |

The 1% case has ten million detailed entities. The rest still incur updates. One read and write of each working record requires about 40.3 GB/s averaged over a step. Sixteen directed neighbor visits per entity cost 48.3 million visits per second. All-pairs directed interaction would require roughly 3 quadrillion visits per second. Neither is a measured throughput. The topology of meaningful contact matters as much as headcount.

Under these assumptions a billion records reach the memory ceiling at 33.13% detailed, but reach the 180-day archive ceiling at only 0.444%. This is a limit on the assumed logging policy. It is not a reason to suppress simulation detail or discard committed events. At 1%, keeping average detailed history below about 14.2 KiB per step would fit the archive before overhead. Test lossless deltas, immutable shared branch prefixes and regeneration of display caches first. Four independent branches at 1% fit memory at 26.71 TB and fill storage in 20.2 days. Sixteen exceed memory at 106.82 TB.

## Architecture decision

| Path | Assignment for the next trial | Evidence required |
|---|---|---|
| Classical | Keep authoritative state, ordering, balances, RNG and replay on a deterministic host. Benchmark sparse updates and segmented logs. | Confirm reproducible restart across workers and hardware. |
| Parallel classical accelerators | Trial batches of independent local calculations and gallery rendering. | Compare transfer, precision, synchronization and total wall time against the host. |
| Quantum or hybrid | Preserve a research interface for a specifically defined subproblem. Return candidate outputs to a classical verifier and journal accepted results. | Require an algorithm, accuracy target, preparation, readout, correction, cryogenic and power costs. No speedup or qubit count is assumed. |

For example, if a candidate kernel occupies 20% of elapsed time, even eliminating its time leaves a 1.25× end-to-end ceiling before overhead. Measure the kernel fraction first. The three research nodes in the early readout supply no performance guarantee. The comparison is architectural and uses no hardware vendor claims.

## Consequences for Orion

At 1% detail and 180 days, one billion entities require 14.265 PB logical history. Two complete copies at 80% utilization take ten hypothetical 4 PB cabinets. Four are in 7H. Six additional cabinets at the same assumptions add 8.4 t, 240 kW and 7.2 m of cabinet pitch before access aisles or cooling. The 4.1 MW allocation would rise to 4.34 MW if all else stayed fixed. The room's one-loop margin of 240 kW would disappear if those units used the same loop. The existing rows are full. Extra units are counted only in the sensitivity pane. They have no assigned site or power authority.

Placing three additional units in each of two existing rows still leaves both copies in the same compartment. To achieve two independent five-cabinet sites, one possible arrangement moves two existing units to a separate vault and splits the additions three and three. Reserve separate power, cooling, custody and restoration paths. At the example rate a second site would need at least 7.97 Gbit/s average payload bandwidth for a complete remote copy, before overhead or catch-up. The [early readout](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/reference_sources/orion_station_full_technical_readout.md#L259-L264) lists 4.2 Gbit/s backup laser. Even exclusive use would fall short. That favors an independent local vault for immediate recovery and a separate remote retention decision. No constellation link is assumed.

## Reproduce and review

Run python tools/ORION__ANALYSIS__COMPUTATIONAL_SCALE__v1.0__2026-12-13.py from ORIONCORE on Linux for new measurements. The parent terminates only its own disposable child. Run python tests/ORION__TEST__COMPUTATIONAL_SCALE__v1.0__2026-12-13.py with Node installed. Set ORION_7I_BROWSER to a Chromium executable and install Playwright for the optional browser check. No live data, private conversations, independent crew sessions, deployment or canonical changes.

Next trial a restartable segmented checkpoint on the existing engine. Include pending queues, RNG streams, branch lineage and ordered external inputs. Interrupt during a write, reject an incomplete segment and compare the next 720 turns with the uninterrupted reference. Verify recovery without retained in-memory history before changing the physical vault allocation.
