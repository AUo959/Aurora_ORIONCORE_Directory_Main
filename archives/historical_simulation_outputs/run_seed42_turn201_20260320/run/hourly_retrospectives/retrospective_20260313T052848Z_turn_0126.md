# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-13T01:28:48.951962-04:00`
- Generated at (UTC): `2026-03-13T05:28:48.951962+00:00`
- Seed: `42`
- Previous turn: `125`
- Current turn: `126`
- Snapshot path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `4538`
- Ledger checkpoint hash: `sha256:5c89e9e5c61316b480b7cecb1b89ff8fd8c317a22a877412b566bc8370e2c81f`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260313T052848Z_turn_0126.evidence.json`
- Latest evidence JSON path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 126: stability=0.351, risk=0.658, v3_events=59`
- Stability index: `0.350752`
- Risk index: `0.657617`
- V3 event count: `59`
- Turn event atoms: `59`

## Component Metrics
- Avg population stability: `0.078399`
- Avg leader legitimacy: `0.296000`
- Avg trust: `0.538051`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `-0.001124`
- 3-turn risk slope: `0.001308`
- 6-turn stability volatility: `0.001817`
- 6-turn risk volatility: `0.002056`
- 6-turn mean event count: `41.000000`

## Alerts
- [high] RISK_HIGH: `Risk index 0.658 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.351 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 59 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`

## L2 Narrative
The observable turn was dominated by intelligence activity (19 of 59 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 126: population accounted for 17/59 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=17 intelligence=19 rebellion=6 technology=17 | event_type_counts POPULATION_MIGRATION=15 REFUGEE_CRISIS=2`
- Event refs: `EVT_0126_population_001_31615bc29c (sha256:31615bc29c6609e5d17ab2ea115bb7918d6ecb4aa94ed49448bed23437901969) | EVT_0126_population_002_886b896cac (sha256:886b896cac8d332cf8b30b8afa84585e3f739cf291b094def655ee6273650b7d) | EVT_0126_population_003_0eed7b6d01 (sha256:0eed7b6d015eddda80f121a923fee5707bdda2b0e966cc1b04b22a7daba5840b) | EVT_0126_population_006_354c1edd6c (sha256:354c1edd6ce7539f9c7d2d303839b2061367ccbb3063528ce291e0edb27a8b8f) | EVT_0126_population_004_00084bb650 (sha256:00084bb650cde8c2bde0ba1ff677f49b2f74c62c3d29b74d754377522e43ace6)`
- Falsifier: `This claim is false if recomputing turn 126 from ledger checkpoint sha256:5c89e9e5c61316b480b7cecb1b89ff8fd8c317a22a877412b566bc8370e2c81f yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, elari_ascendancy, galactic_union, outer_colonies.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.432, elari_ascendancy territory=0.800 support=0.359, galactic_union territory=0.800 support=0.358, outer_colonies territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=1 STATE_FRAGMENTATION=4`
- Event refs: `EVT_0126_rebellion_001_bd0b53935e (sha256:bd0b53935e6e56e2b27d3050ef0a5ac15b9bb2ac5e1db4c0c11029532fe25413) | EVT_0126_rebellion_005_6055267567 (sha256:6055267567e28da272dafa58c68e96f0829b8259af2b2b7ded4c42958f88ddc2) | EVT_0126_rebellion_004_32d9857a5d (sha256:32d9857a5d26192ca29fe60cd71a0818a008d62b6bc3169f9153e283d8a63191) | EVT_0126_rebellion_003_d2bad299d1 (sha256:d2bad299d19c4d5866134dd04a62774bfc3eaf3a68ac60106273216ad8a106f5) | EVT_0126_rebellion_002_47e4ab3ec4 (sha256:47e4ab3ec4379cf58834e81cce887f1b8605a67be8b846d60be737c4334fd47f)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 16 compromise events touching 9 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=19 | defending_factions=crimson_pact, elari_ascendancy, galactic_union, kaelar_orders, outer_colonies, pmc_syndicate, separatist_confed, velar_imperium, zyphari_compact | event_type_counts INTELLIGENCE_COMPROMISE=16 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0126_intelligence_007_323e212fbd (sha256:323e212fbdd5ca234ae0cf0cef6545097f535cf4d9a536b3b3fdf964949ceb88) | EVT_0126_intelligence_014_e45413d49e (sha256:e45413d49eb3ccaa53f708506a34867ef8699e27f10f604c3da09b17f8bc8718) | EVT_0126_intelligence_012_5f0b44ecdf (sha256:5f0b44ecdfc2cdfa7568f2a143086a7a5aa257e70a57a446f70185033f166a4d) | EVT_0126_intelligence_011_2605953bd8 (sha256:2605953bd88a384994d2fb308f047b545018425b46678fe394a6f58bd35fe5f3) | EVT_0126_intelligence_003_acd6c1b191 (sha256:acd6c1b191cd91243dfdb1ae7adc80ce4e20ea0d095c30335392ddbe3a5b76fd)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 1 diffusion events against 42 non-technology events.`
- Evidence: `phase_count technology=17 | event_type_count TECH_DIFFUSION=1`
- Event refs: `EVT_0126_technology_017_96b304ac8b (sha256:96b304ac8b49705a25e035d17ffb9d525a1fcd25a5d30adaf5629b8f78e68aec)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0126_technology_016_10c3c90715` TECH_BREAKTHROUGH_ADVANCED (type=TECH_BREAKTHROUGH_ADVANCED, payload=sha256:10c3c907152efe084503e9259674a69e07f72828a04fa4ccd7bb8c54590f0faa)
- `EVT_0126_technology_015_381a93fcb9` TECH_BREAKTHROUGH_ADVANCED (type=TECH_BREAKTHROUGH_ADVANCED, payload=sha256:381a93fcb985c6278cefc1a6a22cfd2ca5cee85c164c5a544f53a3f1862489df)
- `EVT_0126_technology_014_080a636bf1` TECH_BREAKTHROUGH_ADVANCED (type=TECH_BREAKTHROUGH_ADVANCED, payload=sha256:080a636bf1681279c13e0b6ac15f526bfbb0a980aeba8fd4de5dbc7ec71dde44)
- `EVT_0126_technology_013_d5057d390e` TECH_BREAKTHROUGH_ADVANCED (type=TECH_BREAKTHROUGH_ADVANCED, payload=sha256:d5057d390e03cbcdd74e8cfc0be97b7bdce7495dc3b62e695b143ab3c4278b85)
- `EVT_0126_technology_012_ea61997776` TECH_BREAKTHROUGH_ADVANCED (type=TECH_BREAKTHROUGH_ADVANCED, payload=sha256:ea61997776ffc6e2e59fcb90fd0fcc3c9e9ce2ffff9cdad0f575a019b3a9849b)

## Deterministic Samples
- `EVT_0126_technology_007_d378b4f464` TECH_BREAKTHROUGH_ADVANCED (type=TECH_BREAKTHROUGH_ADVANCED, payload=sha256:d378b4f464c4e487957dc3b0c731f4649ee5f819549f4f8a7ac274abf644b653)
- `EVT_0126_technology_005_d84a497d43` TECH_BREAKTHROUGH_ADVANCED (type=TECH_BREAKTHROUGH_ADVANCED, payload=sha256:d84a497d43262b61824b5dcb6b839f11aea71734e69ea8ca0c810105097f5cd5)
- `EVT_0126_population_017_11da24c3c7` crimson_pact -> tharaxian_nomads migration magnitude=0.0107 (type=POPULATION_MIGRATION, payload=sha256:11da24c3c7387a9398e3832e5cf9af2e598cbd1053a683f4c43d38a151b80298)

## Drift From Prior Run
- Stability delta: `-0.002689`
- Risk delta: `+0.002324`
- Prior summary: `Turn 125: stability=0.353, risk=0.655, v3_events=37`

## Next Step
- Next automation run should resume from turn `126` and advance one additional turn.
