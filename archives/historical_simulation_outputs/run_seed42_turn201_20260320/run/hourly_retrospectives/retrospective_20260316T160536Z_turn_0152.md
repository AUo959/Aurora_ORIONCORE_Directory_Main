# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-16T12:05:36.510003-04:00`
- Generated at (UTC): `2026-03-16T16:05:36.510003+00:00`
- Seed: `42`
- Previous turn: `151`
- Current turn: `152`
- Snapshot path: `/sessions/friendly-adoring-bohr/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/sessions/friendly-adoring-bohr/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `5584`
- Ledger checkpoint hash: `sha256:c466b6e3e455bd0e9907b279bfa81b832cc4612d212ffd9ee16b6105ba921bbf`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/sessions/friendly-adoring-bohr/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260316T160536Z_turn_0152.evidence.json`
- Latest evidence JSON path: `/sessions/friendly-adoring-bohr/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 152: stability=0.358, risk=0.651, v3_events=33`
- Stability index: `0.358030`
- Risk index: `0.650626`
- V3 event count: `33`
- Turn event atoms: `33`

## Component Metrics
- Avg population stability: `0.093097`
- Avg leader legitimacy: `0.309952`
- Avg trust: `0.529842`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `-0.000485`
- 3-turn risk slope: `0.000813`
- 6-turn stability volatility: `0.000743`
- 6-turn risk volatility: `0.000908`
- 6-turn mean event count: `35.666667`

## Alerts
- [high] RISK_HIGH: `Risk index 0.651 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.358 is below threshold 0.480.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`

## L2 Narrative
The observable turn was dominated by population activity (13 of 33 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress.

## Named Operational Context
- Named actors: `none`
- Named organizations: `none`
- Named locations: `none`
- Mobile assets: `none`
- Logistics hotspots: `none`
- Pressure hotspots: `none`

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 152: population accounted for 13/33 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=13 intelligence=12 rebellion=8 technology=0 | event_type_counts POPULATION_MIGRATION=10 REFUGEE_CRISIS=3`
- Event refs: `EVT_0152_population_001_8565a659bd (sha256:8565a659bdcb793cb65a9573ba23b819240b02d4d10c03c476089e9a75966f30) | EVT_0152_population_003_27473d094c (sha256:27473d094cc16c993668956b5b7e0aef1edad24a3fe3b5f99ebf5fc10e346223) | EVT_0152_population_002_2fd8a25620 (sha256:2fd8a256205bb181f3d53ee81e937d2bc7c7228af9e9ec0e1b0579b4ae3b03f7) | EVT_0152_population_005_c0c90954c7 (sha256:c0c90954c776b6b2fae2557e7e1bd96b0b805d2b14f7b058ae3db23e9ee136a7) | EVT_0152_population_007_4ebc8adea4 (sha256:4ebc8adea474782faf19b27d0269e5931ee3abef1c47cf9678a654f13034e868)`
- Falsifier: `This claim is false if recomputing turn 152 from ledger checkpoint sha256:c466b6e3e455bd0e9907b279bfa81b832cc4612d212ffd9ee16b6105ba921bbf yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, galactic_union, kaelar_orders, separatist_confed.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.420, galactic_union territory=0.800 support=0.408, kaelar_orders territory=0.800 support=0.424, separatist_confed territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=2 STATE_FRAGMENTATION=3`
- Event refs: `EVT_0152_rebellion_005_9a5e46ee3d (sha256:9a5e46ee3d0ee5fc7ad7da0941017fefb32e443027c8f01f81936c37c8bb5b2d) | EVT_0152_rebellion_001_4c3b9a7b89 (sha256:4c3b9a7b89408e2517913059045cc79f18d25e90d8b8d183f28e28df2772640c) | EVT_0152_rebellion_006_6b9cb5c66f (sha256:6b9cb5c66f9f9a01cfb5456d3011e662b407f63c7d4e4c2844a48c7ed6451381) | EVT_0152_rebellion_003_95aa24ea43 (sha256:95aa24ea4377f05230016c6b3f73eee807a7e6dfa1d9fdc4973fd117aee8d6c1) | EVT_0152_rebellion_002_1086362548 (sha256:108636254844b4354c399aa520a17ec4a5435ba1901019e8b4ec176b88515436)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 9 compromise events touching 8 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=12 | defending_factions=crimson_pact, outer_colonies, prime_construct, separatist_confed, tharaxian_nomads, velar_imperium, vorran_clans, zyphari_compact | event_type_counts INTELLIGENCE_COMPROMISE=9 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0152_intelligence_005_aadf0c28be (sha256:aadf0c28be7975879d2b3289b472b5fa28641bb8ed389aa85cd5ea767dd5db15) | EVT_0152_intelligence_002_7c60efbb96 (sha256:7c60efbb962b0836c16dcc25f78aabfbd0d8d10e452fa5f6c3ee7d87f3c372c6) | EVT_0152_intelligence_001_f61ceb2b5a (sha256:f61ceb2b5a3bbdf2d8b5eef97c7a35c7ec341707d2dcc377e40083225369c888) | EVT_0152_intelligence_007_cb977779ae (sha256:cb977779ae7b9fcf41ad17e07888a825582638c32dd00a3aee1eaf7f1252211b) | EVT_0152_intelligence_003_3364c86443 (sha256:3364c86443df848ad14f060d187f2088ac5c82440475f0b6ca72421873550424)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`

## Event Spotlights
- `EVT_0152_rebellion_004_59cec5514e` SEPARATIST_DECLARATION (type=SEPARATIST_DECLARATION, payload=sha256:59cec5514ea9d9926d01360b9c4d9eac570ec5e5d82243e49e499dfc83958d08)
- `EVT_0152_population_001_8565a659bd` galactic_union refugee stress=0.555 refugee_population=1.513 (type=REFUGEE_CRISIS, payload=sha256:8565a659bdcb793cb65a9573ba23b819240b02d4d10c03c476089e9a75966f30)
- `EVT_0152_rebellion_005_9a5e46ee3d` kaelar_orders civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:9a5e46ee3d0ee5fc7ad7da0941017fefb32e443027c8f01f81936c37c8bb5b2d)
- `EVT_0152_rebellion_001_4c3b9a7b89` galactic_union civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:4c3b9a7b89408e2517913059045cc79f18d25e90d8b8d183f28e28df2772640c)
- `EVT_0152_rebellion_006_6b9cb5c66f` kaelar_orders fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:6b9cb5c66f9f9a01cfb5456d3011e662b407f63c7d4e4c2844a48c7ed6451381)

## Deterministic Samples
- `EVT_0152_population_001_8565a659bd` galactic_union refugee stress=0.555 refugee_population=1.513 (type=REFUGEE_CRISIS, payload=sha256:8565a659bdcb793cb65a9573ba23b819240b02d4d10c03c476089e9a75966f30)
- `EVT_0152_intelligence_004_19b073275d` vorran_clans compromised by zyphari_compact ci_strength=0.218 (type=INTELLIGENCE_COMPROMISE, payload=sha256:19b073275d5cecb3a15fa84279bc8d9d74c81e01112c22ba6a42fe7dc123b3bb)
- `EVT_0152_intelligence_011_e6f35a5b98` prime_construct surveillance=totalitarian legitimacy_penalty=-0.025 (type=SURVEILLANCE_EXPANSION, payload=sha256:e6f35a5b9875c539c32f05a113afecba08486d0205f21406470ba61260715aa7)

## Drift From Prior Run
- Stability delta: `-0.000217`
- Risk delta: `+0.000132`
- Prior summary: `Turn 151: stability=0.358, risk=0.650, v3_events=48`

## Next Step
- Next automation run should resume from turn `152` and advance one additional turn.
