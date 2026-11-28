# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-12T23:28:43.424469-04:00`
- Generated at (UTC): `2026-03-13T03:28:43.424469+00:00`
- Seed: `42`
- Previous turn: `123`
- Current turn: `124`
- Snapshot path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `4442`
- Ledger checkpoint hash: `sha256:519ef94c0355e40d32164cfa65dcf709d7eeb83116b06da7ad13b729b66ce182`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260313T032843Z_turn_0124.evidence.json`
- Latest evidence JSON path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 124: stability=0.353, risk=0.655, v3_events=39`
- Stability index: `0.353234`
- Risk index: `0.655258`
- V3 event count: `39`
- Turn event atoms: `39`

## Component Metrics
- Avg population stability: `0.083200`
- Avg leader legitimacy: `0.299762`
- Avg trust: `0.536741`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `0.001117`
- 3-turn risk slope: `-0.000871`
- 6-turn stability volatility: `0.002100`
- 6-turn risk volatility: `0.002255`
- 6-turn mean event count: `35.666667`

## Alerts
- [high] RISK_HIGH: `Risk index 0.655 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.353 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 39 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`

## L2 Narrative
The observable turn was dominated by intelligence activity (16 of 39 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 124: population accounted for 15/39 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=15 intelligence=16 rebellion=7 technology=1 | event_type_counts POPULATION_MIGRATION=13 REFUGEE_CRISIS=2`
- Event refs: `EVT_0124_population_001_9cba11ee68 (sha256:9cba11ee68c09882b0c48de4ecca2b997b6da1dafe5a5413ae45edc6995d1d08) | EVT_0124_population_002_e1fd1c15fc (sha256:e1fd1c15fcf195eab449211d8903f55c45f3b74e62928e4149eceaf8b06b2dcc) | EVT_0124_population_004_ab267110eb (sha256:ab267110eb0a9eb6e80b39faa03d8acf7debeb4fea7c3baaf98b63a2c63bedc3) | EVT_0124_population_011_ea1cbd9936 (sha256:ea1cbd9936cfb6d9538fd4e499419ab78c5b2259c97f8842c43794e15d075b60) | EVT_0124_population_006_7a494c9418 (sha256:7a494c94182399350b7d0a9fb143e21d71cd718ca4c8c6851278c91b44641eb4)`
- Falsifier: `This claim is false if recomputing turn 124 from ledger checkpoint sha256:519ef94c0355e40d32164cfa65dcf709d7eeb83116b06da7ad13b729b66ce182 yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, elari_ascendancy, galactic_union, outer_colonies.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.432, elari_ascendancy territory=0.800 support=0.359, galactic_union territory=0.800 support=0.358, outer_colonies territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=3 STATE_FRAGMENTATION=3`
- Event refs: `EVT_0124_rebellion_005_4426be6263 (sha256:4426be62636e4c0f4a476c63f7610b8d192e1a24c16d8d498579d478d3a72e14) | EVT_0124_rebellion_002_5d14b510c8 (sha256:5d14b510c8c844bc9b53fddccb3b5fc8b4fd85ce6abf87a3168b7f8fd6ee2c40) | EVT_0124_rebellion_001_dd755d8009 (sha256:dd755d8009e20db492a9b72452b272a7343b2e0f087103ab9cdf364c05da197c) | EVT_0124_rebellion_006_127c02d5d8 (sha256:127c02d5d89a001cd89af3beae62de49f676330581426a5aea6b3928728313b0) | EVT_0124_rebellion_004_94880c38c0 (sha256:94880c38c0fe80c019622d3cfe43289c770642af3b3a364fcfccd30bf24edbb9)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 13 compromise events touching 9 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=16 | defending_factions=ai_warlord, crimson_pact, elari_ascendancy, galactic_union, pmc_syndicate, separatist_confed, velar_imperium, vorran_clans, zyphari_compact | event_type_counts INTELLIGENCE_COMPROMISE=13 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0124_intelligence_010_c41aad11f7 (sha256:c41aad11f7b4a26a8b9f139e15d82eed6d161b7483bbde86acb85ec557bde3fd) | EVT_0124_intelligence_013_597947f9ac (sha256:597947f9ac30a81142bec642603d0a1bc7d3cbbb17457e2c6590f8d69a1498e5) | EVT_0124_intelligence_008_1559dd57b9 (sha256:1559dd57b9766b709d1b92a4cadf5c348355a9e7042ab534437e0d3f30400862) | EVT_0124_intelligence_004_ad73d6ce69 (sha256:ad73d6ce69cbf2a0f40fb8cb6edca00212a712384372e522d734edc220951fb7) | EVT_0124_intelligence_003_49929eabdb (sha256:49929eabdb6921ca74420d9f49c65feb20e86aa80fed26e60492d360e20b44fb)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 1 diffusion events against 38 non-technology events.`
- Evidence: `phase_count technology=1 | event_type_count TECH_DIFFUSION=1`
- Event refs: `EVT_0124_technology_001_2ec934c4fa (sha256:2ec934c4fae1a42747ab2aec463a776d57fae6162035696280af0868a7323130)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0124_rebellion_005_4426be6263` outer_colonies civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:4426be62636e4c0f4a476c63f7610b8d192e1a24c16d8d498579d478d3a72e14)
- `EVT_0124_rebellion_002_5d14b510c8` galactic_union civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:5d14b510c8c844bc9b53fddccb3b5fc8b4fd85ce6abf87a3168b7f8fd6ee2c40)
- `EVT_0124_rebellion_001_dd755d8009` ai_warlord civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:dd755d8009e20db492a9b72452b272a7343b2e0f087103ab9cdf364c05da197c)
- `EVT_0124_population_001_9cba11ee68` galactic_union refugee stress=0.474 refugee_population=0.894 (type=REFUGEE_CRISIS, payload=sha256:9cba11ee68c09882b0c48de4ecca2b997b6da1dafe5a5413ae45edc6995d1d08)
- `EVT_0124_rebellion_006_127c02d5d8` outer_colonies fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:127c02d5d89a001cd89af3beae62de49f676330581426a5aea6b3928728313b0)

## Deterministic Samples
- `EVT_0124_intelligence_002_9fdd84ac50` velar_imperium compromised by elari_ascendancy ci_strength=0.217 (type=INTELLIGENCE_COMPROMISE, payload=sha256:9fdd84ac50a7e073b13eda02fa976ae2aa958f949f3ee987dc8c8a36f15d730d)
- `EVT_0124_population_013_60f9b26e8e` ai_warlord -> prime_construct migration magnitude=0.0056 (type=POPULATION_MIGRATION, payload=sha256:60f9b26e8e2d121f0b628d4c85d0eb3c97003307c790d07ece9fadfe2307da41)
- `EVT_0124_intelligence_005_d7b4621a64` zyphari_compact compromised by kaelar_orders ci_strength=0.219 (type=INTELLIGENCE_COMPROMISE, payload=sha256:d7b4621a6489dfdcba39714c2e4cb75678300884dbc1ebb1a612eb4e177905e3)

## Drift From Prior Run
- Stability delta: `+0.000418`
- Risk delta: `-0.000732`
- Prior summary: `Turn 123: stability=0.353, risk=0.656, v3_events=36`

## Next Step
- Next automation run should resume from turn `124` and advance one additional turn.
