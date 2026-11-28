# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-13T14:29:08.315074-04:00`
- Generated at (UTC): `2026-03-13T18:29:08.315074+00:00`
- Seed: `42`
- Previous turn: `138`
- Current turn: `139`
- Snapshot path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `5063`
- Ledger checkpoint hash: `sha256:c438237032868802eb012a9a39b336346e4533905dad314066c90b9c90837ff7`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260313T182908Z_turn_0139.evidence.json`
- Latest evidence JSON path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 139: stability=0.352, risk=0.656, v3_events=40`
- Stability index: `0.352359`
- Risk index: `0.656176`
- V3 event count: `40`
- Turn event atoms: `40`

## Component Metrics
- Avg population stability: `0.079888`
- Avg leader legitimacy: `0.301095`
- Avg trust: `0.536280`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `0.000180`
- 3-turn risk slope: `0.000088`
- 6-turn stability volatility: `0.002751`
- 6-turn risk volatility: `0.002993`
- 6-turn mean event count: `38.166667`

## Alerts
- [high] RISK_HIGH: `Risk index 0.656 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.352 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 40 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`

## L2 Narrative
The observable turn was dominated by population activity (17 of 40 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 139: population accounted for 17/40 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=17 intelligence=15 rebellion=5 technology=3 | event_type_counts POPULATION_MIGRATION=14 REFUGEE_CRISIS=3`
- Event refs: `EVT_0139_population_001_24357d12c1 (sha256:24357d12c103994d16fe049a419a8532ecb1022838b55543f6152138b4141c6e) | EVT_0139_population_003_92a3a7f12a (sha256:92a3a7f12adcf614bb024e5c2f0fa8e6a4e34efb6c2b2ce305fb2f227d701fa7) | EVT_0139_population_002_742562fd59 (sha256:742562fd59f55d32296dd322b22733c95fc9e309a6d02a9b1a2729bdf4faca6f) | EVT_0139_population_011_fe791f85f1 (sha256:fe791f85f1246f2e9b51290409ff047c4b45aa0afcd5fd464962e34b294df1fe) | EVT_0139_population_013_c9aac92823 (sha256:c9aac928238bb69149cdf7a3febaaf9174ab60eb33df0be0e3edfc41157c7049)`
- Falsifier: `This claim is false if recomputing turn 139 from ledger checkpoint sha256:c438237032868802eb012a9a39b336346e4533905dad314066c90b9c90837ff7 yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, elari_ascendancy, galactic_union, outer_colonies.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.432, elari_ascendancy territory=0.800 support=0.359, galactic_union territory=0.800 support=0.358, outer_colonies territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=1 STATE_FRAGMENTATION=4`
- Event refs: `EVT_0139_rebellion_001_d3c92a5d27 (sha256:d3c92a5d2740a60b9596fc747e22f547a11207e2f235a31044145974f540aa94) | EVT_0139_rebellion_005_81389a8750 (sha256:81389a875046f6d2994612053096a142a2bd0b9605be793e63557c7afdfed2fc) | EVT_0139_rebellion_004_b343a15123 (sha256:b343a15123d466a4784adfa76eded949d1d1818e9d30538719e3b0caa71ef092) | EVT_0139_rebellion_003_89e6830589 (sha256:89e6830589d90b1b6e68ef0e271eb977c30b319fbb85d8a3428103a356020a10) | EVT_0139_rebellion_002_df8206d8c3 (sha256:df8206d8c31aec42943517296a522a7d9c39491cdf38af3fe5a5cb25f677234b)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 12 compromise events touching 8 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=15 | defending_factions=crimson_pact, elari_ascendancy, kaelar_orders, outer_colonies, separatist_confed, tharaxian_nomads, velar_imperium, zyphari_compact | event_type_counts INTELLIGENCE_COMPROMISE=12 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0139_intelligence_009_f3904e7b0c (sha256:f3904e7b0c73c0c4bc6e152280ead4e8eea9432c42c8a54c9b80119675a1da11) | EVT_0139_intelligence_002_b237b9add5 (sha256:b237b9add53f4c0dedcae7de014e173e252bd937fa4e40325a78106adb90a42e) | EVT_0139_intelligence_011_bcf64e5453 (sha256:bcf64e5453446c706c64a1a268fe6336795281b8ab771535b2bdff3e60a60cd4) | EVT_0139_intelligence_004_630e481f13 (sha256:630e481f1313cbdf1b1cf6f807878c6d646e4335a626e69ce05161bd01bfc64c) | EVT_0139_intelligence_008_d84f65ce09 (sha256:d84f65ce09c2ef41360006d3ddab5ad43d8167f0a71dc597db0067ae51294b8a)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 3 diffusion events against 37 non-technology events.`
- Evidence: `phase_count technology=3 | event_type_count TECH_DIFFUSION=3`
- Event refs: `EVT_0139_technology_001_cf85cd8ba1 (sha256:cf85cd8ba1f3f5dde6118409de85bf17ca6ed8ef8d30d59b49a1e9586c120303) | EVT_0139_technology_002_e026508548 (sha256:e026508548ec7bdbfa2493f934aecfe36b34a404abf6c40e86bb067ddd39d5a7) | EVT_0139_technology_003_39c5c5828b (sha256:39c5c5828b2e385416aab3dbfd48b35dc5e48675e1f57e35d1c3867ae0dae099)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0139_rebellion_001_d3c92a5d27` ai_warlord civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:d3c92a5d2740a60b9596fc747e22f547a11207e2f235a31044145974f540aa94)
- `EVT_0139_population_001_24357d12c1` galactic_union refugee stress=0.480 refugee_population=0.894 (type=REFUGEE_CRISIS, payload=sha256:24357d12c103994d16fe049a419a8532ecb1022838b55543f6152138b4141c6e)
- `EVT_0139_rebellion_005_81389a8750` outer_colonies fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:81389a875046f6d2994612053096a142a2bd0b9605be793e63557c7afdfed2fc)
- `EVT_0139_rebellion_004_b343a15123` elari_ascendancy fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:b343a15123d466a4784adfa76eded949d1d1818e9d30538719e3b0caa71ef092)
- `EVT_0139_rebellion_003_89e6830589` galactic_union fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:89e6830589d90b1b6e68ef0e271eb977c30b319fbb85d8a3428103a356020a10)

## Deterministic Samples
- `EVT_0139_intelligence_012_845d1cbe75` crimson_pact compromised by separatist_confed ci_strength=0.219 (type=INTELLIGENCE_COMPROMISE, payload=sha256:845d1cbe751138117ac07b2a50ff7294b29135f65f582e5040564f709a3e3213)
- `EVT_0139_population_012_3a478cf628` separatist_confed -> outer_colonies migration magnitude=0.0088 (type=POPULATION_MIGRATION, payload=sha256:3a478cf6287b823eed1b813bbea219ddf7306906d26770aeb8cb6c06d727cc62)
- `EVT_0139_technology_003_39c5c5828b` ai_warlord -> separatist_confed energy amount=0.0179 (type=TECH_DIFFUSION, payload=sha256:39c5c5828b2e385416aab3dbfd48b35dc5e48675e1f57e35d1c3867ae0dae099)

## Drift From Prior Run
- Stability delta: `+0.003689`
- Risk delta: `-0.003574`
- Prior summary: `Turn 138: stability=0.349, risk=0.660, v3_events=42`

## Next Step
- Next automation run should resume from turn `139` and advance one additional turn.
