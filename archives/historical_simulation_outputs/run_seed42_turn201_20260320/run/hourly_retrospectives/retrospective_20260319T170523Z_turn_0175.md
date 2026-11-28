# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-19T13:05:23.558985-04:00`
- Generated at (UTC): `2026-03-19T17:05:23.558985+00:00`
- Seed: `42`
- Previous turn: `174`
- Current turn: `175`
- Snapshot path: `/sessions/nice-loving-volta/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/sessions/nice-loving-volta/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `6481`
- Ledger checkpoint hash: `sha256:9052043697c16a4223066fda5b3a422fdad9ba9e6460a480c9aab074f5ec811b`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/sessions/nice-loving-volta/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260319T170523Z_turn_0175.evidence.json`
- Latest evidence JSON path: `/sessions/nice-loving-volta/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 175: stability=0.354, risk=0.655, v3_events=39`
- Stability index: `0.353555`
- Risk index: `0.654725`
- V3 event count: `39`
- Turn event atoms: `39`

## Component Metrics
- Avg population stability: `0.086153`
- Avg leader legitimacy: `0.306762`
- Avg trust: `0.525491`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `0.001277`
- 3-turn risk slope: `-0.001138`
- 6-turn stability volatility: `0.002389`
- 6-turn risk volatility: `0.002483`
- 6-turn mean event count: `39.666667`

## Alerts
- [high] RISK_HIGH: `Risk index 0.655 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.354 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 39 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`

## L2 Narrative
The observable turn was dominated by population activity (19 of 39 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress.

## Named Operational Context
- Named actors: `none`
- Named organizations: `none`
- Named locations: `none`
- Mobile assets: `none`
- Logistics hotspots: `none`
- Pressure hotspots: `none`

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 175: population accounted for 19/39 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=19 intelligence=13 rebellion=7 technology=0 | event_type_counts POPULATION_MIGRATION=14 REFUGEE_CRISIS=5`
- Event refs: `EVT_0175_population_001_faf10b3e09 (sha256:faf10b3e095c7eda5a3f899d2a060cb0e482972af9462d1257274e4e383f3b52) | EVT_0175_population_003_5cc80c7416 (sha256:5cc80c74169ee77cf0c0bf864774be4b2b72f7450d1eccefec653c4629beed7c) | EVT_0175_population_004_dc32d94d9d (sha256:dc32d94d9d6efe2192edc3f9b523e50fb3fb662fa06cfafa660071f754efdee6) | EVT_0175_population_002_fc198a39b9 (sha256:fc198a39b924958f6adda2f23e8bc5fe92d855b07b41a9363fe4c8b22e6a0b3f) | EVT_0175_population_005_6239c05c72 (sha256:6239c05c72d0c7aecd9ef5f50eb1f827e7060ca76163db63c3df9776cb461aac)`
- Falsifier: `This claim is false if recomputing turn 175 from ledger checkpoint sha256:9052043697c16a4223066fda5b3a422fdad9ba9e6460a480c9aab074f5ec811b yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, galactic_union, kaelar_orders, separatist_confed.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.420, galactic_union territory=0.800 support=0.408, kaelar_orders territory=0.800 support=0.424, separatist_confed territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=3 STATE_FRAGMENTATION=3`
- Event refs: `EVT_0175_rebellion_005_5e9f6038d2 (sha256:5e9f6038d2856e958fd7d4e4ffeee92424d586500e34675f596faf2568af9e7d) | EVT_0175_rebellion_003_2e880a87bd (sha256:2e880a87bd30c4e9e466613df9eb422467e59e95488e29ba2af9cae69c4cec7f) | EVT_0175_rebellion_002_58d3a78dad (sha256:58d3a78dada3a23fc793aff766b723f6961da9fb8475b6de9d00cb8498754ba7) | EVT_0175_rebellion_006_6698e8b102 (sha256:6698e8b102b6033e1f71ed3fc29fd82cb2627b876339b96d3b7e2bacfc73a1b4) | EVT_0175_rebellion_004_5f36e4b3b8 (sha256:5f36e4b3b88c8ad2ed949983bb6a3bfcc3d9210f038da7ad9fbbaf7cca7c87bd)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 10 compromise events touching 8 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=13 | defending_factions=ai_warlord, crimson_pact, galactic_union, outer_colonies, separatist_confed, tharaxian_nomads, velar_imperium, vorran_clans | event_type_counts INTELLIGENCE_COMPROMISE=10 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0175_intelligence_007_b2aa235b2f (sha256:b2aa235b2f52109b82676c0452f30ffa4f980208f8c411e0c8b3c3358ae72aea) | EVT_0175_intelligence_006_1547dace57 (sha256:1547dace5711398aa6d786d7ef7ca826e71895c5c05802c915dee0dde1c4f9e2) | EVT_0175_intelligence_010_37c0705c27 (sha256:37c0705c27e1650d42f39dd643663ada4394574b1d1217ac239c6b510a360770) | EVT_0175_intelligence_004_3ade054ad8 (sha256:3ade054ad8272bd80516bbcd999034c8305eec73ef69377abbdaf281791557bf) | EVT_0175_intelligence_002_c6366b0f44 (sha256:c6366b0f449becf61670b3775ef2686b9a2e72851108ed3e21bd699ae52ecd2e)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`

## Event Spotlights
- `EVT_0175_population_001_faf10b3e09` galactic_union refugee stress=0.580 refugee_population=1.513 (type=REFUGEE_CRISIS, payload=sha256:faf10b3e095c7eda5a3f899d2a060cb0e482972af9462d1257274e4e383f3b52)
- `EVT_0175_rebellion_005_5e9f6038d2` kaelar_orders civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:5e9f6038d2856e958fd7d4e4ffeee92424d586500e34675f596faf2568af9e7d)
- `EVT_0175_rebellion_003_2e880a87bd` separatist_confed civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:2e880a87bd30c4e9e466613df9eb422467e59e95488e29ba2af9cae69c4cec7f)
- `EVT_0175_rebellion_002_58d3a78dad` ai_warlord civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:58d3a78dada3a23fc793aff766b723f6961da9fb8475b6de9d00cb8498754ba7)
- `EVT_0175_rebellion_006_6698e8b102` kaelar_orders fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:6698e8b102b6033e1f71ed3fc29fd82cb2627b876339b96d3b7e2bacfc73a1b4)

## Deterministic Samples
- `EVT_0175_intelligence_013_b19a456025` ai_warlord surveillance=totalitarian legitimacy_penalty=-0.025 (type=SURVEILLANCE_EXPANSION, payload=sha256:b19a45602505b4b99aac0abd6b894df32e10dcfc45c68326176c5dbb95e93aa6)
- `EVT_0175_intelligence_012_d185152db5` prime_construct surveillance=totalitarian legitimacy_penalty=-0.025 (type=SURVEILLANCE_EXPANSION, payload=sha256:d185152db540d86102597a6ddba71b61fc1febc31895e1a38f7d7c1e6cd675a8)
- `EVT_0175_intelligence_009_bf2f815279` separatist_confed compromised by prime_construct ci_strength=0.217 (type=INTELLIGENCE_COMPROMISE, payload=sha256:bf2f815279b9a85a0cd783a6d9ecd8d9e62f8da27bd3f6c6251a0a4433c548fb)

## Drift From Prior Run
- Stability delta: `+0.001811`
- Risk delta: `-0.001911`
- Prior summary: `Turn 174: stability=0.352, risk=0.657, v3_events=40`

## Next Step
- Next automation run should resume from turn `175` and advance one additional turn.
