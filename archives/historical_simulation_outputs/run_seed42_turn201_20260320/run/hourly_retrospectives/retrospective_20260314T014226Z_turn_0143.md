# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-13T21:42:26.612771-04:00`
- Generated at (UTC): `2026-03-14T01:42:26.612771+00:00`
- Seed: `42`
- Previous turn: `142`
- Current turn: `143`
- Snapshot path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `5261`
- Ledger checkpoint hash: `sha256:9f4129c5a9361945ae80e7ed362a863a64bd8ccdaf92aef483a91275ea49d6fe`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260314T014226Z_turn_0143.evidence.json`
- Latest evidence JSON path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 143: stability=0.354, risk=0.655, v3_events=43`
- Stability index: `0.353532`
- Risk index: `0.655034`
- V3 event count: `43`
- Turn event atoms: `43`

## Component Metrics
- Avg population stability: `0.082780`
- Avg leader legitimacy: `0.301238`
- Avg trust: `0.536749`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `-0.002234`
- 3-turn risk slope: `0.002017`
- 6-turn stability volatility: `0.003396`
- 6-turn risk volatility: `0.003215`
- 6-turn mean event count: `46.666667`

## Alerts
- [high] RISK_HIGH: `Risk index 0.655 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.354 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 43 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`

## L2 Narrative
The observable turn was dominated by population activity (12 of 43 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 143: population accounted for 12/43 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=12 intelligence=11 rebellion=8 technology=12 | event_type_counts POPULATION_MIGRATION=8 REFUGEE_CRISIS=4`
- Event refs: `EVT_0143_population_001_5d72619a19 (sha256:5d72619a19281c6f0d67ce7837a4f9d5d49b3e2fef5d55b18e6879ba0b3c48e9) | EVT_0143_population_002_34627df75d (sha256:34627df75d7b6be40bebfb369d03f96645ebc6e1c4252c78d3600890e2cfb38c) | EVT_0143_population_003_3c7fef211e (sha256:3c7fef211eac826430b694e83b56cbd82835847b5955b469ad12b38a55bc45fe) | EVT_0143_population_004_9d5a11ce49 (sha256:9d5a11ce49e351cedecfa47cfd80d3ffcd8d441b306f852d816511f217437c09) | EVT_0143_population_010_b9ff68da2b (sha256:b9ff68da2b6197d96a2af4c4337b77047bb098e7422ea742a1ff4badb033872a)`
- Falsifier: `This claim is false if recomputing turn 143 from ledger checkpoint sha256:9f4129c5a9361945ae80e7ed362a863a64bd8ccdaf92aef483a91275ea49d6fe yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, elari_ascendancy, galactic_union, outer_colonies.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.432, elari_ascendancy territory=0.800 support=0.359, galactic_union territory=0.800 support=0.358, outer_colonies territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=3 STATE_FRAGMENTATION=2`
- Event refs: `EVT_0143_rebellion_005_f10eb2d58b (sha256:f10eb2d58bef39eac12f5b124ceddfb3b6764b91bcb065b83f0472dc6c6d1269) | EVT_0143_rebellion_003_9553228d0b (sha256:9553228d0bf6bd91443f9e18c2ca19e82298ba53eeb1346cf4ae0d82da213f70) | EVT_0143_rebellion_001_cd30d46109 (sha256:cd30d4610978d811ab9737a8cce71304c96440351ea7b2283c9fca62580a736d) | EVT_0143_rebellion_006_3823f60441 (sha256:3823f60441cde2451476eee9cd6566e0d711490056581e409ed50cc85981aec1) | EVT_0143_rebellion_002_5d81a0beed (sha256:5d81a0beed1d5447e87f9f3e2b7b5301f815825fcf335a86a5f9a984c667c64b)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 8 compromise events touching 7 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=11 | defending_factions=crimson_pact, elari_ascendancy, galactic_union, outer_colonies, pmc_syndicate, prime_construct, separatist_confed | event_type_counts INTELLIGENCE_COMPROMISE=8 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0143_intelligence_002_f24bac8f2e (sha256:f24bac8f2e81be0cf1d9c86762db65415232fc2a215b9a1dcedce16d500385d3) | EVT_0143_intelligence_007_0b7f725363 (sha256:0b7f725363159e28fbe482fd89cb38d843705684eb73db91cb5e6609a7c8b899) | EVT_0143_intelligence_005_a966b01454 (sha256:a966b01454d9e039ee58d8688cb1c3e2b6f4a6c8c3c7dcfc214e5ad8bcfb6cc5) | EVT_0143_intelligence_004_b6d88b2bb1 (sha256:b6d88b2bb1d91fb126115a93f343cd8c08fbd2894b1ba304ffaf1969931516c0) | EVT_0143_intelligence_008_0b22495713 (sha256:0b2249571322cfa059d37b2cde48c5c48935e11f4aadb75e59930a350c47c339)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 3 diffusion events against 31 non-technology events.`
- Evidence: `phase_count technology=12 | event_type_count TECH_DIFFUSION=3`
- Event refs: `EVT_0143_technology_012_8f84804fa3 (sha256:8f84804fa3bf23c0f152b12a063e6cc3cd1efd3ff7db39bbf6302a83a8de0099) | EVT_0143_technology_011_d87a5415fd (sha256:d87a5415fd94bf5e390d1f76e0d39c011aba90f7e8098760feeb9d457fbc5b96) | EVT_0143_technology_010_f364a94282 (sha256:f364a94282040426f7c5ca36f6fbee37b64c2fb2ab2e67634b09b084b50a1dca)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0143_technology_009_b010df9d0a` TECH_BREAKTHROUGH_ADVANCED (type=TECH_BREAKTHROUGH_ADVANCED, payload=sha256:b010df9d0aa2d75a769d468d48c4dbb31c0d3a13d71ab574649841f45d29dcbc)
- `EVT_0143_technology_008_d9dca70346` TECH_BREAKTHROUGH_ADVANCED (type=TECH_BREAKTHROUGH_ADVANCED, payload=sha256:d9dca703461169fe33e9564f4bf5ae2c00d7b3c1693549fc6794ceae000f0db3)
- `EVT_0143_technology_007_d0a6875dff` TECH_BREAKTHROUGH_ADVANCED (type=TECH_BREAKTHROUGH_ADVANCED, payload=sha256:d0a6875dff35d84355399aa4f288cf3014d0009ea74eafdf9481cc8fe81b2652)
- `EVT_0143_technology_006_02e90a7cc1` TECH_BREAKTHROUGH_ADVANCED (type=TECH_BREAKTHROUGH_ADVANCED, payload=sha256:02e90a7cc1bab476569abf21b8484a1922efdb239b62042abb018bea101a0f57)
- `EVT_0143_technology_005_9262fad4f8` TECH_BREAKTHROUGH_ADVANCED (type=TECH_BREAKTHROUGH_ADVANCED, payload=sha256:9262fad4f8381a37891b04f781be7d7a872fc5bb84fca281f75a398088584e19)

## Deterministic Samples
- `EVT_0143_technology_005_9262fad4f8` TECH_BREAKTHROUGH_ADVANCED (type=TECH_BREAKTHROUGH_ADVANCED, payload=sha256:9262fad4f8381a37891b04f781be7d7a872fc5bb84fca281f75a398088584e19)
- `EVT_0143_population_005_d53e3a501c` prime_construct -> outer_colonies migration magnitude=0.0117 (type=POPULATION_MIGRATION, payload=sha256:d53e3a501cae727d3d1e0ff4555995795a60f0c4dc42ed945fbbe52c6fefe023)
- `EVT_0143_intelligence_003_f830225e43` outer_colonies compromised by zyphari_compact ci_strength=0.219 (type=INTELLIGENCE_COMPROMISE, payload=sha256:f830225e438397f6d211ce47ec991e6b235d45bbf9e2db68587e8ff156a6b4ca)

## Drift From Prior Run
- Stability delta: `-0.004923`
- Risk delta: `+0.004506`
- Prior summary: `Turn 142: stability=0.358, risk=0.651, v3_events=48`

## Next Step
- Next automation run should resume from turn `143` and advance one additional turn.
