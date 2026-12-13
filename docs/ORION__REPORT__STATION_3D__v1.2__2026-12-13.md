# Orion 7H | The engine and the Observatory

[Offline model v1.2](ORION__MODEL__STATION_3D__v1.2__2026-12-13.html) · [Measured runs](../catalog/ORION__RESULTS__CORE_OBSERVATORY__v1.0__2026-12-13.json) · [Physical register](ORION__REGISTER__PHYSICAL_DESIGN__v2.2__2026-12-13.md) · [Operating conditions](ORION__REGISTER__WHAT_MUST_BE_TRUE__v2.2__2026-12-13.md)

13 December 2026 • ORIONCORE base bf60c5c60319721647b1e5856da77e24dcc08fd8

**Keep simulation state on the stationary spine. Send selected views to the Observatory.** A watch team should be able to examine one event from several viewpoints without requiring a new authoritative simulation run for each observer. A new counterfactual needs its own identified branch. The chamber must be able to go dark without silently rewriting engine history.

Open the downloaded HTML locally. Select **Core**, switch from Reference to Row A offline, then try All compute. In **Gallery** the six bars encode actual cumulative event counts from one seed-808 run. Both links lost removes them. Reset restores the 7G starting geometry including the deliberately undersized shield. Nothing connects to live services.

## Evidence and identity

The [station purpose ruling](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/STATION_PURPOSE_DEFINITION.md#L17-L40) specifies 240 reference steps and a 22.1-hour station day. An evenly distributed one-to-one day trial gives 331.5 seconds per step. It does not establish that every step takes that time, or that the prior 7B receipt schedule is the engine clock.

The [early readout](https://github.com/AUo959/CanonRec/blob/8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36/canon/L1/station/reference_sources/orion_station_full_technical_readout.md) assigns 4.1 MW to computing and AI, describes Aurora Core as quantum-symbolic with a 56K memory figure, and lists three quantum research nodes and two full-immersion chambers. No unit conversion from 56K to bytes or qubits is supported. The [dossier](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/ORION_STATION_MASTER_DOSSIER_v2.6.md#L263-L271) identifies an Aurora Core Chamber, Noor Chamber, vaults and security functions on Deck B. Orion Core denotes the physical host in this study. Aurora retains its control-plane role. No research node is requisitioned, and the second immersion facility remains unplaced.

## Measured GUMAS workload

Three fresh Linux processes used [GUMASAdvancedEngine](../GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/engine_advanced.py), init_scenario, six consecutive 240-turn calls and replay exports after each batch. The [probe](../tools/ORION__ANALYSIS__CORE_OBSERVATORY__v1.0__2026-12-13.py) records only aggregate sizes, timings and hashes. State omits history. Each ledger export contains the cumulative record stream. Timing covers run calls only. Peak resident memory includes interpreter, retained histories and export measurement. No accelerator counters or power meter were available.

| Run | Turns | Run time, seconds | Final state, bytes | Ledger, bytes | Records | Peak MiB |
|---|---:|---:|---:|---:|---:|---:|
| 808 A | 1,440 | 7.008 | 113,879 | 35,589,858 | 49,244 | 188.27 |
| 808 B | 1,440 | 6.634 | 113,879 | 35,589,858 | 49,244 | 188.23 |
| 42 | 1,440 | 6.329 | 123,668 | 38,283,945 | 53,137 | 199.12 |

The two seed-808 runs matched both export hashes at all six boundaries. This demonstrates repeatable generation for these inputs. No interrupted engine was restored. The 42 run had different event counts. Its peak rose from 41.7 to 199.1 MiB across six windows. Summing the six ledger file sizes would count about 3.51 times the final unique file length. Test sealed incremental segments, a bounded in-memory history and periodic restart checkpoints before extrapolating to continuous operations. Check prefix stability before assuming append-only accounting.

At this sample's upper observed average, one 240-turn interval generated about 6.38 MB of ledger. A thousand such independent runs would produce about 6.38 GB per interval if growth stayed proportional. Rendering is excluded. The benchmark cannot establish a galaxy's fidelity, required FLOPS, number of residents, quantum advantage or clock budget. Obtain representative high-detail workloads, simultaneous branches and measured restart state before sizing production capacity.

## Deck B trial

Keep the [7E room](ORION__REPORT__PHYSICAL_STATION__v1.0__2026-12-13.md) at x = +5 to +20 m. Two rows of ten positions use 1.2 m pitch over 12 m with 1.5 m end margins. Each nominal cabinet is 1.05 × 1.2 × 2.2 m. Depth across the 8 m room is 1.4 + 1.2 + 2.8 + 1.2 + 1.4 m. Overhead clearance is 0.8 m. Secure replaceable modules to rails in zero gravity. Keep plugs, fluid couplings and temporary service restraints out of the refuge bypass. Whole-cabinet transport through existing openings remains unverified.

Each row carries seven working compute positions, one substitute and two storage positions. With an assumed 8 TB of memory per active cabinet, reference memory is 112 TB. Keeping 20% free leaves 89.6 TB for the working set before application replication. Four hypothetical 4 PB storage cabinets yield 16 PB raw, 8 PB mirrored, 6.4 PB usable at 20% reserve. Decimal units. These are trial capacities to expose constraints. They are not inferred requirements. Two rows share one pressure compartment. Assign one independently powered vault outside that failure zone before claiming disaster recovery.

### Power and heat

| Shared electrical allocation | kW |
|---|---:|
| Fourteen compute cabinets at 125 kW | 1,750 |
| Four storage cabinets at 40 kW | 160 |
| Room pumps, conversion, control and standby allowance | 350 |
| Other station computing and AI | 1,000 |
| Observatory rendering | 600 |
| Gallery presentation and instrumentation | 240 |
| **Total** | **4,100** |

The split is proposed inside the early 18 MW station case. Never add the same computing load again. The 350 kW allowance must include dormant equipment and actual conversion losses. A 2.26 MW room at 120 m² averages 18.83 kW/m². At assumed specific heat 4 kJ/kg/K and 10 K rise the coolant flow is 56.5 kg/s. Each of two proposed 2.5 MW loops and feeds must handle the room alone via dual connections. Each surviving branch has 240 kW nominal margin. Neither can cool the rest of the station by itself. Reject the full load through the station thermal model, including the 840 kW presentation allocation wherever dissipated. Coolant temperature, pressure drop, pipe routing, pump transients and residual heat are open.

| Case | Consequence |
|---|---|
| All compute | 16 active raises total to 4.35 MW. The room alone reaches 2.51 MW, 10 kW over one branch. Require a power decision. |
| Row A offline | Eight available compute cabinets instead of fourteen, 64 TB active, one surviving archive copy. Do not assume unchanged cadence. |
| One loop | 2.26 MW fits a surviving 2.5 MW branch in arithmetic only. No independent physical routing demonstrated. |
| Both links lost | Withdraw the displayed trace. Hold assigned power fixed. Model state makes no claim about continuing engine authority. |

The equipment mass sensitivity adds 16 compute cabinets at 1.8 t, four storage units at 1.4 t, two distribution packages at 3 t, twelve optical modules at 0.65 t and two render packages at 1.5 t. Total **51.2 t** beyond the [7G partial baseline](ORION__REPORT__STATION_3D__v1.1__2026-12-13.md), or about **7,500 t** together at the middle assumptions. The inventory has no vendor basis. Distribution and rendering packages are not yet placed. Excludes quantum plant, field apparatus, cable and fluid inventories, structural reinforcement and independent vaults. No revision to the early 84,000 t comparator follows.

## How an event reaches a person

1. GUMAS produces an L2 state and event history. A proposed read-only publisher identifies branch, turn, provenance, units, frame and time scale. A governance decision precedes release. Neither an image nor an observer's reaction writes back to L1 or L2.
2. Independent render paths deliver a selected scene to local buffers. Discard incomplete frames and identify stale data. A comparison view must retain its own branch label. Control proposals go through the existing human and Triplex boundary. Two drawn lines do not establish independent cable routes.
3. A physically testable first stage uses a fixed, calibrated directional display around the occupied gallery. Emit view-dependent rays into a bounded volume and render remote scale by changing the camera transform. Occlusion, eye boxes, tube openings and reflections limit coverage. A synthetic test with twelve 2048² RGB views, 24 bits per pixel and 60 Hz requires 72.48 Gbit/s uncompressed per complete feed. This is an illustrative local raster budget. It is independent of the number of sensory channels. Distribute scene updates and render near the gallery to avoid streaming all views across the spine.
4. The [main chamber register](https://github.com/AUo959/aurora-cloudbank-symbolic/blob/2b0a7a2dfac44d4bcb33328d814efdaea6488e08/simulation/ORION_STATION_TECHNICAL_REGISTER_v2.6.json#L587-L615) records holophotonics, Nullplane, Sentari, variable scale and gravity, and the central dais. Twelve trial modules show a placement hypothesis. The display study does not implement the twelve senses, a kinetic floor, full-volume immersion or local gravity. The 120 m sphere's remaining interior needs instrument, support and sightline evidence. Keep the Deck A Observation Dome and the residential lounge separate in the design ledger.

## Verification

Run python tools/ORION__ANALYSIS__CORE_OBSERVATORY__v1.0__2026-12-13.py for new measurements. Times and process peaks will vary. Run python tests/ORION__TEST__STATION_3D__v1.2__2026-12-13.py with Node installed. Enable Chromium checks with Python Playwright and ORION_7H_BROWSER set to a Chromium executable. The standalone viewer embeds only six aggregate counts from the measured run. No live link, crew sessions, authority changes or deployment.

Next test a deliberate interruption after turn 720 and compare resumed results with uninterrupted output through 1,440. Require matching subsequent state and ledger content, resource accounting and a visible stale-display condition before treating the proposed vault as a recovery system.
