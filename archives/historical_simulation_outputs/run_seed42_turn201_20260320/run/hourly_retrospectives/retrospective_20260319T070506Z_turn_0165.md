# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-19T03:05:06.708674-04:00`
- Generated at (UTC): `2026-03-19T07:05:06.708674+00:00`
- Seed: `42`
- Previous turn: `164`
- Current turn: `165`
- Snapshot path: `/sessions/cool-nifty-pascal/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/sessions/cool-nifty-pascal/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `6091`
- Ledger checkpoint hash: `sha256:7d6f9c2811dff6c38b8b40ee935d42bb819d09e4e96340f4df6648768a989526`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/sessions/cool-nifty-pascal/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260319T070506Z_turn_0165.evidence.json`
- Latest evidence JSON path: `/sessions/cool-nifty-pascal/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 165: stability=0.351, risk=0.657, v3_events=31`
- Stability index: `0.351186`
- Risk index: `0.656859`
- V3 event count: `31`
- Turn event atoms: `31`

## Component Metrics
- Avg population stability: `0.083524`
- Avg leader legitimacy: `0.301286`
- Avg trust: `0.526266`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `-0.001407`
- 3-turn risk slope: `0.001429`
- 6-turn stability volatility: `0.002383`
- 6-turn risk volatility: `0.002109`
- 6-turn mean event count: `39.166667`

## Alerts
- [high] RISK_HIGH: `Risk index 0.657 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.351 is below threshold 0.480.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`

## L2 Narrative
The observable turn was dominated by intelligence activity (13 of 31 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Named Operational Context
- Named actors: `none`
- Named organizations: `none`
- Named locations: `none`
- Mobile assets: `none`
- Logistics hotspots: `none`
- Pressure hotspots: `none`

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 165: population accounted for 8/31 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=8 intelligence=13 rebellion=8 technology=2 | event_type_counts POPULATION_MIGRATION=5 REFUGEE_CRISIS=3`
- Event refs: `EVT_0165_population_001_d66cd66e0a (sha256:d66cd66e0aaa007161ea4de4fddd152d74594c5febc2e99106d35a52c71f4b5b) | EVT_0165_population_002_898dfe202f (sha256:898dfe202fb35472a5699e656a0ded849aa982d15f97cb98ccfa049b36a0a688) | EVT_0165_population_003_09e2ceaca3 (sha256:09e2ceaca3e797095dd3c7711b9bc232f6ac029fffa78a0c37bf4c8a9f5d2bff) | EVT_0165_population_008_514fbaf770 (sha256:514fbaf7708e607b69f67e7f036813f1b703c86c0912c6331f15ef45750a0589) | EVT_0165_population_007_4b054c29af (sha256:4b054c29afed9c9ee93caa6190812b8a5ddc431d39db2c7ddbc4590eaf4984ca)`
- Falsifier: `This claim is false if recomputing turn 165 from ledger checkpoint sha256:7d6f9c2811dff6c38b8b40ee935d42bb819d09e4e96340f4df6648768a989526 yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, galactic_union, kaelar_orders, separatist_confed.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.420, galactic_union territory=0.800 support=0.408, kaelar_orders territory=0.800 support=0.424, separatist_confed territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=2 STATE_FRAGMENTATION=4`
- Event refs: `EVT_0165_rebellion_006_eb16df94ec (sha256:eb16df94ec399a76070530db4c281380d4814ba8716ac65d66d37bd7009ba1da) | EVT_0165_rebellion_002_7f7f13c192 (sha256:7f7f13c1923310c63ec9f1a8ad76e8a2ec1ff19238e22ee2a0799b1c0c0c5c18) | EVT_0165_rebellion_007_a328db1cd6 (sha256:a328db1cd6a54e6e7ff452c0330efba57253ab3d8b4d6c5952c0820260e8fbf1) | EVT_0165_rebellion_005_712e103c67 (sha256:712e103c67e37c36ef1e6393615156a99fc9a0d7c3c6a924f85c016c4efc1bcf) | EVT_0165_rebellion_003_9c8f796694 (sha256:9c8f7966946d49e4b613d8ddc8604440940de54ab3c44632655cdf7eb964e084)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 10 compromise events touching 8 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=13 | defending_factions=ai_warlord, elari_ascendancy, galactic_union, kaelar_orders, pmc_syndicate, prime_construct, velar_imperium, zyphari_compact | event_type_counts INTELLIGENCE_COMPROMISE=10 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0165_intelligence_009_550bb86d46 (sha256:550bb86d469e5842a5e329575cdac3459ab6dd63abd8b34b428657ad4efb3329) | EVT_0165_intelligence_006_65e80c4253 (sha256:65e80c4253204809a98c896dfee6e9907f736d4ec56c76ebc99dbc6a29d2691e) | EVT_0165_intelligence_003_e31a28ba7c (sha256:e31a28ba7c4c5680b4738731dd4e95b44dbcc1427eab8160a18aab7d5d3b75b2) | EVT_0165_intelligence_004_76a51454d2 (sha256:76a51454d20ff248c45087b69be5058241bbe7d0a59dc7d5e9f11b641111ddb6) | EVT_0165_intelligence_002_2609845a16 (sha256:2609845a16c8ebc72656b3084b6e7bf3132bf77fc0534d7487efaa34791a8ffb)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 2 diffusion events against 29 non-technology events.`
- Evidence: `phase_count technology=2 | event_type_count TECH_DIFFUSION=2`
- Event refs: `EVT_0165_technology_001_e23cad5520 (sha256:e23cad552004aaae1593a2fbff1c281734d6ddb0c32f0d0063cf564c499f7cf1) | EVT_0165_technology_002_59fa8a260a (sha256:59fa8a260aaa384852958c4d612275746a9bbfcec1c856d7b1033804053b0ace)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0165_rebellion_004_1865eca4b5` SEPARATIST_DECLARATION (type=SEPARATIST_DECLARATION, payload=sha256:1865eca4b55e26de781fe0083a2343f21131c40ae2103d69baf619c28501c33c)
- `EVT_0165_population_001_d66cd66e0a` galactic_union refugee stress=0.569 refugee_population=1.513 (type=REFUGEE_CRISIS, payload=sha256:d66cd66e0aaa007161ea4de4fddd152d74594c5febc2e99106d35a52c71f4b5b)
- `EVT_0165_rebellion_006_eb16df94ec` kaelar_orders civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:eb16df94ec399a76070530db4c281380d4814ba8716ac65d66d37bd7009ba1da)
- `EVT_0165_rebellion_002_7f7f13c192` ai_warlord civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:7f7f13c1923310c63ec9f1a8ad76e8a2ec1ff19238e22ee2a0799b1c0c0c5c18)
- `EVT_0165_rebellion_007_a328db1cd6` kaelar_orders fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:a328db1cd6a54e6e7ff452c0330efba57253ab3d8b4d6c5952c0820260e8fbf1)

## Deterministic Samples
- `EVT_0165_population_007_4b054c29af` vorran_clans -> outer_colonies migration magnitude=0.0112 (type=POPULATION_MIGRATION, payload=sha256:4b054c29afed9c9ee93caa6190812b8a5ddc431d39db2c7ddbc4590eaf4984ca)
- `EVT_0165_rebellion_001_622c7e0f54` galactic_union fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:622c7e0f5451b46d08e5a5a3ca7c4892a46c36c4f724f4af9e2fe87be8177fc1)
- `EVT_0165_rebellion_008_920e4178df` ai_warlord mass conscription trigger=internal_conflict active_insurgencies=1 (type=MASS_CONSCRIPTION, payload=sha256:920e4178dffe2d58a288f6520c51e37accf7d22f1d189432947814936f84d920)

## Drift From Prior Run
- Stability delta: `+0.001691`
- Risk delta: `-0.001637`
- Prior summary: `Turn 164: stability=0.349, risk=0.658, v3_events=44`

## Next Step
- Next automation run should resume from turn `165` and advance one additional turn.
