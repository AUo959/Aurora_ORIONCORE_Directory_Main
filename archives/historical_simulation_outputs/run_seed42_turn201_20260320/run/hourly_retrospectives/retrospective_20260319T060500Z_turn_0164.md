# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-19T02:05:00.506360-04:00`
- Generated at (UTC): `2026-03-19T06:05:00.506360+00:00`
- Seed: `42`
- Previous turn: `163`
- Current turn: `164`
- Snapshot path: `/sessions/kind-pensive-mendel/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/sessions/kind-pensive-mendel/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `6060`
- Ledger checkpoint hash: `sha256:03c8b00c3317e3a6ed96e4eddfae6e573e8dd918a45b26315a40f24d8701b5ed`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/sessions/kind-pensive-mendel/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260319T060500Z_turn_0164.evidence.json`
- Latest evidence JSON path: `/sessions/kind-pensive-mendel/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 164: stability=0.349, risk=0.658, v3_events=44`
- Stability index: `0.349494`
- Risk index: `0.658496`
- V3 event count: `44`
- Turn event atoms: `44`

## Component Metrics
- Avg population stability: `0.079700`
- Avg leader legitimacy: `0.299667`
- Avg trust: `0.526796`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `-0.002753`
- 3-turn risk slope: `0.002748`
- 6-turn stability volatility: `0.002591`
- 6-turn risk volatility: `0.002375`
- 6-turn mean event count: `41.000000`

## Alerts
- [high] RISK_HIGH: `Risk index 0.658 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.349 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 44 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`
- [medium] RISK_UPTREND_3: `3-turn risk slope +0.0027 exceeds +0.0025.`
- [medium] STABILITY_DOWNTREND_3: `3-turn stability slope -0.0028 is below -0.0025.`

## L2 Narrative
The observable turn was dominated by intelligence activity (20 of 44 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Named Operational Context
- Named actors: `none`
- Named organizations: `none`
- Named locations: `none`
- Mobile assets: `none`
- Logistics hotspots: `none`
- Pressure hotspots: `none`

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 164: population accounted for 14/44 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=14 intelligence=20 rebellion=9 technology=1 | event_type_counts POPULATION_MIGRATION=11 REFUGEE_CRISIS=3`
- Event refs: `EVT_0164_population_001_cae0ef90d7 (sha256:cae0ef90d7437219934fc49eae65b7e7d6e47fc60e0d0e7f872e195b04eefdc2) | EVT_0164_population_002_9f27ac3b5f (sha256:9f27ac3b5f23fa3b0ccb772ba5296ae1fac7592ae6ea2e89752536adbfc6f373) | EVT_0164_population_003_14849a5b1e (sha256:14849a5b1eb7f7f5296b33df21314db904ebfd16d699a0d43047ffaa14a3848f) | EVT_0164_population_004_d94bdcb6d1 (sha256:d94bdcb6d113c97ef1e061ab8d1c5a65f591003a73b77a575e39f1f8237e5d13) | EVT_0164_population_010_a7a8fd53ab (sha256:a7a8fd53ab186f53e8317795c1fd5d38d5bf45c5f1e5ca54e419252ff66de2f2)`
- Falsifier: `This claim is false if recomputing turn 164 from ledger checkpoint sha256:03c8b00c3317e3a6ed96e4eddfae6e573e8dd918a45b26315a40f24d8701b5ed yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, galactic_union, kaelar_orders, separatist_confed.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.420, galactic_union territory=0.800 support=0.408, kaelar_orders territory=0.800 support=0.424, separatist_confed territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=3 STATE_FRAGMENTATION=4`
- Event refs: `EVT_0164_rebellion_007_27ec3e20de (sha256:27ec3e20de8ee100e898383ba684cd9323d9a218127e84dcc79a4b4fd457c3fb) | EVT_0164_rebellion_005_77ef665bda (sha256:77ef665bdae48b99a6fadcaff5e586e7dfd77a7f52e028b76bf63508f272de37) | EVT_0164_rebellion_001_609a355572 (sha256:609a35557295b9e08a52a2b6c912d2bbaaf52f3d55be85cb9a801decd88a7eba) | EVT_0164_rebellion_008_c52a0e0a88 (sha256:c52a0e0a884fefe1ec72cc7268c634a3fc41b8effa11efccc39e8b860d48918f) | EVT_0164_rebellion_006_da999f66b5 (sha256:da999f66b5d2cd9a4e7a679e600f201d98a3de826f19daca059aecc1db3f484a)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 17 compromise events touching 10 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=20 | defending_factions=ai_warlord, elari_ascendancy, galactic_union, outer_colonies, pmc_syndicate, separatist_confed, tharaxian_nomads, velar_imperium, vorran_clans, zyphari_compact | event_type_counts INTELLIGENCE_COMPROMISE=17 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0164_intelligence_012_981d245b0c (sha256:981d245b0c65e5c1427b823223d01d1f9f84c3b28e489bb37fcb3f8f234d0286) | EVT_0164_intelligence_003_cbdba31fce (sha256:cbdba31fce346dbc8048c2c7878586dfdab556bba0b3e846c3a8de12ddca68b5) | EVT_0164_intelligence_013_5c1d15fd94 (sha256:5c1d15fd94b7b6fde59cbfd321b0de8575e51a5b7398c0989ec69c0185aeca1f) | EVT_0164_intelligence_001_333a34665a (sha256:333a34665a6d887c7615485857b3dc2f9e5066daf5c253d1b6836f44572221dd) | EVT_0164_intelligence_017_3e96a6335b (sha256:3e96a6335b4ed050e8304ac478c1cc2de33b651446425252a78ff63f0857fca6)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 1 diffusion events against 43 non-technology events.`
- Evidence: `phase_count technology=1 | event_type_count TECH_DIFFUSION=1`
- Event refs: `EVT_0164_technology_001_065a7701fb (sha256:065a7701fb4cfacc6e87854c9a7365ef281098959bc37b0fe6ef9de1fa897acc)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0164_rebellion_003_f0eb664238` SEPARATIST_DECLARATION (type=SEPARATIST_DECLARATION, payload=sha256:f0eb66423821608e52b2211289706bd904db4cfad4085355052dd5e61abe201e)
- `EVT_0164_population_001_cae0ef90d7` galactic_union refugee stress=0.566 refugee_population=1.513 (type=REFUGEE_CRISIS, payload=sha256:cae0ef90d7437219934fc49eae65b7e7d6e47fc60e0d0e7f872e195b04eefdc2)
- `EVT_0164_rebellion_007_27ec3e20de` kaelar_orders civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:27ec3e20de8ee100e898383ba684cd9323d9a218127e84dcc79a4b4fd457c3fb)
- `EVT_0164_rebellion_005_77ef665bda` separatist_confed civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:77ef665bdae48b99a6fadcaff5e586e7dfd77a7f52e028b76bf63508f272de37)
- `EVT_0164_rebellion_001_609a355572` galactic_union civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:609a35557295b9e08a52a2b6c912d2bbaaf52f3d55be85cb9a801decd88a7eba)

## Deterministic Samples
- `EVT_0164_technology_001_065a7701fb` prime_construct -> separatist_confed computing amount=0.0146 (type=TECH_DIFFUSION, payload=sha256:065a7701fb4cfacc6e87854c9a7365ef281098959bc37b0fe6ef9de1fa897acc)
- `EVT_0164_intelligence_011_8115281029` vorran_clans compromised by crimson_pact ci_strength=0.218 (type=INTELLIGENCE_COMPROMISE, payload=sha256:8115281029ed2ff5fb77e99ee100504e4ab06f22560bbe48b5733151cb29638f)
- `EVT_0164_population_005_bfea349303` zyphari_compact -> galactic_union migration magnitude=0.0112 (type=POPULATION_MIGRATION, payload=sha256:bfea349303ea4b798acd9c421d8e7137b40260903387f4714352e562341d9559)

## Drift From Prior Run
- Stability delta: `-0.004573`
- Risk delta: `+0.004467`
- Prior summary: `Turn 163: stability=0.354, risk=0.654, v3_events=38`

## Next Step
- Next automation run should resume from turn `164` and advance one additional turn.
