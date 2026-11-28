# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-19T07:05:12.660238-04:00`
- Generated at (UTC): `2026-03-19T11:05:12.660238+00:00`
- Seed: `42`
- Previous turn: `168`
- Current turn: `169`
- Snapshot path: `/sessions/focused-cool-ride/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/sessions/focused-cool-ride/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `6243`
- Ledger checkpoint hash: `sha256:613744c89a1e5c5a04c7e826a89108e63a1b7be86570ef07718f2f55ec9de0f9`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/sessions/focused-cool-ride/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260319T110512Z_turn_0169.evidence.json`
- Latest evidence JSON path: `/sessions/focused-cool-ride/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 169: stability=0.357, risk=0.651, v3_events=41`
- Stability index: `0.357171`
- Risk index: `0.651092`
- V3 event count: `41`
- Turn event atoms: `41`

## Component Metrics
- Avg population stability: `0.096825`
- Avg leader legitimacy: `0.306048`
- Avg trust: `0.525872`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `0.000585`
- 3-turn risk slope: `-0.000454`
- 6-turn stability volatility: `0.003273`
- 6-turn risk volatility: `0.002794`
- 6-turn mean event count: `37.833333`

## Alerts
- [high] RISK_HIGH: `Risk index 0.651 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.357 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 41 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`

## L2 Narrative
The observable turn was dominated by intelligence activity (18 of 41 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Named Operational Context
- Named actors: `none`
- Named organizations: `none`
- Named locations: `none`
- Mobile assets: `none`
- Logistics hotspots: `none`
- Pressure hotspots: `none`

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 169: population accounted for 14/41 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=14 intelligence=18 rebellion=6 technology=3 | event_type_counts POPULATION_MIGRATION=11 REFUGEE_CRISIS=3`
- Event refs: `EVT_0169_population_001_4e908de403 (sha256:4e908de403a0af5aa4683a35c5d5585168cfc189b61e44e0e5e799adaf1f0187) | EVT_0169_population_002_0cddf6e58b (sha256:0cddf6e58b71adb7f9cb61e7b87f8dc8360b70b786e0d75f12fb397b9648afde) | EVT_0169_population_003_5529ede946 (sha256:5529ede946a1d4345a24a3bb50e3e57a4134202c154eccb6c177d42b074292ad) | EVT_0169_population_010_de5aaf5feb (sha256:de5aaf5febc2687f8cbf2e24c46182b76b62847b602c5552005c12160461e9e8) | EVT_0169_population_007_da872bd1b0 (sha256:da872bd1b06c91894680452d74289b4a4ffc99b2b6f3e03526388e6ba5d34fe0)`
- Falsifier: `This claim is false if recomputing turn 169 from ledger checkpoint sha256:613744c89a1e5c5a04c7e826a89108e63a1b7be86570ef07718f2f55ec9de0f9 yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, galactic_union, kaelar_orders, separatist_confed.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.420, galactic_union territory=0.800 support=0.408, kaelar_orders territory=0.800 support=0.424, separatist_confed territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=3 STATE_FRAGMENTATION=3`
- Event refs: `EVT_0169_rebellion_005_41bef7cd5f (sha256:41bef7cd5f85ad802e39644223c4e7d2f3256af166dc34693d1af7da3674b9d0) | EVT_0169_rebellion_003_b57cc3f436 (sha256:b57cc3f4369f8b4603a4c60f0c2839c4950f17fb4d5cb848b1733a76e345be7a) | EVT_0169_rebellion_001_f50e414e54 (sha256:f50e414e54efdf01486505176c164189138aa1978623bb64db8ab72fbdca1468) | EVT_0169_rebellion_006_c03e6b9a17 (sha256:c03e6b9a178b4c1058dff516af84076bf032154613898f6163cddf831229e1a2) | EVT_0169_rebellion_004_98ca50c88f (sha256:98ca50c88f6c3b97f43eb5767177d626b7e057721269497993673adced55dc9c)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 15 compromise events touching 9 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=18 | defending_factions=crimson_pact, elari_ascendancy, kaelar_orders, pmc_syndicate, prime_construct, separatist_confed, tharaxian_nomads, velar_imperium, vorran_clans | event_type_counts INTELLIGENCE_COMPROMISE=15 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0169_intelligence_014_9144e24d30 (sha256:9144e24d30fc390346953e5317d08404b6549cf08555915d054a6e52849a6400) | EVT_0169_intelligence_003_3f4a813626 (sha256:3f4a8136265aee0854e3940aa683f664d3cf293be1cf2ae305cade4daec148a5) | EVT_0169_intelligence_011_af151c8af6 (sha256:af151c8af6c314546fcfa828e8155df4c41698607fa7fdd82f360c1da42a031f) | EVT_0169_intelligence_008_c1b0b26744 (sha256:c1b0b267448d34e84dadb689b648e02ee442212354d4d015aa04ddd6920ca67d) | EVT_0169_intelligence_007_af2e6e05e5 (sha256:af2e6e05e57c8d127a6e8c21812dfd669c6834cc366a53caf5c6410e87185a0e)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 3 diffusion events against 38 non-technology events.`
- Evidence: `phase_count technology=3 | event_type_count TECH_DIFFUSION=3`
- Event refs: `EVT_0169_technology_002_148760d95e (sha256:148760d95ea5b3a9adc7dea33adbf12f3b9a28044cc592ba05d85fd2e736e080) | EVT_0169_technology_001_d70e17f29c (sha256:d70e17f29c93e38b6efdd0f05733900a13f18f9e477caaa69d375ec9e38d5c9c) | EVT_0169_technology_003_1559faac8e (sha256:1559faac8efe29627f59c2a7fe3b8677271a426a43b57132e2bb3bc68d5b4251)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0169_population_001_4e908de403` galactic_union refugee stress=0.575 refugee_population=1.513 (type=REFUGEE_CRISIS, payload=sha256:4e908de403a0af5aa4683a35c5d5585168cfc189b61e44e0e5e799adaf1f0187)
- `EVT_0169_rebellion_005_41bef7cd5f` separatist_confed civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:41bef7cd5f85ad802e39644223c4e7d2f3256af166dc34693d1af7da3674b9d0)
- `EVT_0169_rebellion_003_b57cc3f436` ai_warlord civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:b57cc3f4369f8b4603a4c60f0c2839c4950f17fb4d5cb848b1733a76e345be7a)
- `EVT_0169_rebellion_001_f50e414e54` galactic_union civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:f50e414e54efdf01486505176c164189138aa1978623bb64db8ab72fbdca1468)
- `EVT_0169_rebellion_006_c03e6b9a17` kaelar_orders fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:c03e6b9a178b4c1058dff516af84076bf032154613898f6163cddf831229e1a2)

## Deterministic Samples
- `EVT_0169_rebellion_005_41bef7cd5f` separatist_confed civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:41bef7cd5f85ad802e39644223c4e7d2f3256af166dc34693d1af7da3674b9d0)
- `EVT_0169_rebellion_004_98ca50c88f` ai_warlord fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:98ca50c88f6c3b97f43eb5767177d626b7e057721269497993673adced55dc9c)
- `EVT_0169_technology_001_d70e17f29c` prime_construct -> separatist_confed computing amount=0.0139 (type=TECH_DIFFUSION, payload=sha256:d70e17f29c93e38b6efdd0f05733900a13f18f9e477caaa69d375ec9e38d5c9c)

## Drift From Prior Run
- Stability delta: `-0.000698`
- Risk delta: `+0.000349`
- Prior summary: `Turn 168: stability=0.358, risk=0.651, v3_events=32`

## Next Step
- Next automation run should resume from turn `169` and advance one additional turn.
