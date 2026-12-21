# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-05-21T13:04:36.790421-04:00`
- Generated at (UTC): `2026-05-21T17:04:36.790421+00:00`
- Seed: `42`
- Previous turn: `122`
- Current turn: `123`
- Snapshot path: `/sessions/sharp-elegant-cannon/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/sessions/sharp-elegant-cannon/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `4411`
- Ledger checkpoint hash: `sha256:56b9c048644747f2578d13f2438ffcedac2d85837a186cffb585031e0ddc6f9e`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/sessions/sharp-elegant-cannon/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260521T170436Z_turn_0123.evidence.json`
- Latest evidence JSON path: `/sessions/sharp-elegant-cannon/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 123: stability=0.357, risk=0.652, v3_events=33`
- Stability index: `0.356771`
- Risk index: `0.651830`
- V3 event count: `33`
- Turn event atoms: `33`

## Component Metrics
- Avg population stability: `0.090289`
- Avg leader legitimacy: `0.309952`
- Avg trust: `0.528739`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `-0.001229`
- 3-turn risk slope: `0.000830`
- 6-turn stability volatility: `0.000614`
- 6-turn risk volatility: `0.000415`
- 6-turn mean event count: `37.000000`

## Alerts
- [high] RISK_HIGH: `Risk index 0.652 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.357 is below threshold 0.480.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`

## L2 Narrative
The observable turn was dominated by population activity (13 of 33 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Named Operational Context
- Named actors: `none`
- Named organizations: `none`
- Named locations: `none`
- Mobile assets: `none`
- Logistics hotspots: `none`
- Pressure hotspots: `none`

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 123: population accounted for 13/33 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=13 intelligence=10 rebellion=7 technology=3 | event_type_counts POPULATION_MIGRATION=11 REFUGEE_CRISIS=2`
- Event refs: `EVT_0123_population_002_ada9448b23 (sha256:ada9448b2396ba6a92d54a62e683f4d2e1f16f85d3bc1bfd05803e3895117711) | EVT_0123_population_001_34f55d6770 (sha256:34f55d6770b98f7e58b3504367dc32b8a6e6e749257a41bbdbdb55b74f956eee) | EVT_0123_population_004_3f20dfda19 (sha256:3f20dfda19ae29c43dd0f760b7d258e90154d50436143f5185173112a81e5674) | EVT_0123_population_010_5880706a77 (sha256:5880706a7734a99c53dabbd3eebf06ed7bc4ed3159be669dda5dfec320f9e33e) | EVT_0123_population_005_dbb575c2c5 (sha256:dbb575c2c5a58f93e1a121d3c74078923c617bc3681a99627e5e9fc9e0065606)`
- Falsifier: `This claim is false if recomputing turn 123 from ledger checkpoint sha256:56b9c048644747f2578d13f2438ffcedac2d85837a186cffb585031e0ddc6f9e yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, galactic_union, kaelar_orders, separatist_confed.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.420, galactic_union territory=0.800 support=0.408, kaelar_orders territory=0.800 support=0.424, separatist_confed territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=2 STATE_FRAGMENTATION=3`
- Event refs: `EVT_0123_rebellion_004_7eb862ea51 (sha256:7eb862ea51da687edbf8f7ef88d1188925e788d3478881e8bbcc0a502955b3f5) | EVT_0123_rebellion_001_10c72953fb (sha256:10c72953fba899e84fe12a8ce393860f5b0b18315019d5f8e0bb3f6f09803161) | EVT_0123_rebellion_005_9ad5dbccfb (sha256:9ad5dbccfb32b3cb71f1b9784719695b20214cc9169ca6fd90128300d4334a8f) | EVT_0123_rebellion_003_9d50c3b87a (sha256:9d50c3b87acae71e0ee0e0806aa5339de094dfc3d07ee8fe42075b011b99dc47) | EVT_0123_rebellion_002_0d6487a1bb (sha256:0d6487a1bbc91eda7fa4216f834986d8a2c8a1ea68cd712d1d4351fa8768973d)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 7 compromise events touching 5 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=10 | defending_factions=ai_warlord, crimson_pact, separatist_confed, velar_imperium, vorran_clans | event_type_counts INTELLIGENCE_COMPROMISE=7 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0123_intelligence_003_365c2967f9 (sha256:365c2967f9adedc6b5ddddc8f8a0271b3404de8a0e8ffd3640dd1ced726d205b) | EVT_0123_intelligence_002_a0556b1099 (sha256:a0556b10991a1299278cb5247a5532f60ddf24766c4a96de2130b4013f220015) | EVT_0123_intelligence_006_13cb03eadb (sha256:13cb03eadb477de137bd7a068c1a48a1e6789a97296b6de40822ee148a71aae1) | EVT_0123_intelligence_001_89edaec927 (sha256:89edaec927feeda34b7f148c215ee164d8e1c6eab3dce071c8b5f7b71bb9cd43) | EVT_0123_intelligence_007_9abcc8c701 (sha256:9abcc8c701dc4f1b8374c25b6bd0cb9f27d966a8dbc6eb6f37729d7eeb4422e7)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 3 diffusion events against 30 non-technology events.`
- Evidence: `phase_count technology=3 | event_type_count TECH_DIFFUSION=3`
- Event refs: `EVT_0123_technology_001_605b277615 (sha256:605b277615a0a5f5a5954ff97a949d5833272cb661bbb6c10640f75c1b67d895) | EVT_0123_technology_003_78bbfc66b5 (sha256:78bbfc66b5dc512cb3f852e2f89302562a5c84dace501efb5406747d52c02276) | EVT_0123_technology_002_e6185a8104 (sha256:e6185a8104301955abe4b98bc4a68312a976a945f113f80405e541d9995b7999)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0123_rebellion_004_7eb862ea51` kaelar_orders civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:7eb862ea51da687edbf8f7ef88d1188925e788d3478881e8bbcc0a502955b3f5)
- `EVT_0123_rebellion_001_10c72953fb` ai_warlord civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:10c72953fba899e84fe12a8ce393860f5b0b18315019d5f8e0bb3f6f09803161)
- `EVT_0123_rebellion_005_9ad5dbccfb` kaelar_orders fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:9ad5dbccfb32b3cb71f1b9784719695b20214cc9169ca6fd90128300d4334a8f)
- `EVT_0123_rebellion_003_9d50c3b87a` separatist_confed fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:9d50c3b87acae71e0ee0e0806aa5339de094dfc3d07ee8fe42075b011b99dc47)
- `EVT_0123_rebellion_002_0d6487a1bb` ai_warlord fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:0d6487a1bbc91eda7fa4216f834986d8a2c8a1ea68cd712d1d4351fa8768973d)

## Deterministic Samples
- `EVT_0123_population_006_2310bf268d` kaelar_orders -> zyphari_compact migration magnitude=0.0098 (type=POPULATION_MIGRATION, payload=sha256:2310bf268dbff58c8b2a27efc9fbbcb125c415f5d6702fce41237d1c06b5e362)
- `EVT_0123_intelligence_005_11edbbda52` separatist_confed compromised by pmc_syndicate ci_strength=0.219 (type=INTELLIGENCE_COMPROMISE, payload=sha256:11edbbda5206bfdd65ff2766e371a25e63a391b4f77af8ebe702c3affbd2c9de)
- `EVT_0123_population_009_75109b13fb` pmc_syndicate -> elari_ascendancy migration magnitude=0.0128 (type=POPULATION_MIGRATION, payload=sha256:75109b13fbcc261f3c3f833ed4f8ae98146fabb547600daa4776a7454dfa92a5)

## Drift From Prior Run
- Stability delta: `-0.000839`
- Risk delta: `+0.000859`
- Prior summary: `Turn 122: stability=0.358, risk=0.651, v3_events=41`

## Next Step
- Next automation run should resume from turn `123` and advance one additional turn.
