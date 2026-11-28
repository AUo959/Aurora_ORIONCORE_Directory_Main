# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-13T22:42:54.751788-04:00`
- Generated at (UTC): `2026-03-14T02:42:54.751788+00:00`
- Seed: `42`
- Previous turn: `143`
- Current turn: `144`
- Snapshot path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `5290`
- Ledger checkpoint hash: `sha256:3a9b26a5236900f5ea6933cb2ef90aee47504197fb98a3d648ac7792240bb20f`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260314T024254Z_turn_0144.evidence.json`
- Latest evidence JSON path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 144: stability=0.350, risk=0.658, v3_events=29`
- Stability index: `0.350365`
- Risk index: `0.658128`
- V3 event count: `29`
- Turn event atoms: `29`

## Component Metrics
- Avg population stability: `0.074959`
- Avg leader legitimacy: `0.299952`
- Avg trust: `0.536574`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `-0.003818`
- 3-turn risk slope: `0.003564`
- 6-turn stability volatility: `0.003113`
- 6-turn risk volatility: `0.002775`
- 6-turn mean event count: `44.500000`

## Alerts
- [high] RISK_HIGH: `Risk index 0.658 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.350 is below threshold 0.480.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`
- [medium] RISK_UPTREND_3: `3-turn risk slope +0.0036 exceeds +0.0025.`
- [medium] STABILITY_DOWNTREND_3: `3-turn stability slope -0.0038 is below -0.0025.`

## L2 Narrative
The observable turn was dominated by intelligence activity (15 of 29 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress.

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 144: population accounted for 8/29 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=8 intelligence=15 rebellion=6 technology=0 | event_type_counts POPULATION_MIGRATION=6 REFUGEE_CRISIS=2`
- Event refs: `EVT_0144_population_002_f52a65e7ac (sha256:f52a65e7aca6e9d863ee4d97c4257b48c9f59c72fbf8c180f7d5276d785acffe) | EVT_0144_population_001_cb46aa5c0b (sha256:cb46aa5c0be6bf7c30dfbf7592d416a7eef69de6480367a6dca0faa045ca55a7) | EVT_0144_population_003_0ad0a99487 (sha256:0ad0a99487d0421df2fd1b7e029f7268066d6f82d104909474343a9c97238bd5) | EVT_0144_population_007_c26f6ed4a3 (sha256:c26f6ed4a35bb25b885bf12ba980481d7a584a42962bc9ef5c52ba339dc4cbe5) | EVT_0144_population_004_77a8987f7a (sha256:77a8987f7aae4e83c5323e4dc23ae8679a42038bcf37ed1fb82ee1f708ee8489)`
- Falsifier: `This claim is false if recomputing turn 144 from ledger checkpoint sha256:3a9b26a5236900f5ea6933cb2ef90aee47504197fb98a3d648ac7792240bb20f yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, elari_ascendancy, galactic_union, outer_colonies.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.432, elari_ascendancy territory=0.800 support=0.359, galactic_union territory=0.800 support=0.358, outer_colonies territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=1 STATE_FRAGMENTATION=4`
- Event refs: `EVT_0144_rebellion_003_cc2e2421da (sha256:cc2e2421da71fe66c32257d42cfbeafe359915e74deb87088e071382d84ebdcd) | EVT_0144_rebellion_005_70d96bb9b6 (sha256:70d96bb9b653f14151182de4af9d5b9dabcaf60f8c2a8a9519b6dba542fa11a3) | EVT_0144_rebellion_004_37ee42adf3 (sha256:37ee42adf39b695e0852cd73ca411d257143c3fa1f57ff30a8f15842140524bc) | EVT_0144_rebellion_002_2c667a1498 (sha256:2c667a149871fe1a03dcc499e4580795b9c51931026bd58dda8938e70e9a9ec2) | EVT_0144_rebellion_001_7021bec382 (sha256:7021bec382b109d0b6935fe6db056c23ce0e9b05836ee2755d8ce01f7c25174d)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 12 compromise events touching 8 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=15 | defending_factions=crimson_pact, kaelar_orders, outer_colonies, pmc_syndicate, separatist_confed, velar_imperium, vorran_clans, zyphari_compact | event_type_counts INTELLIGENCE_COMPROMISE=12 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0144_intelligence_007_c3b8cc02f2 (sha256:c3b8cc02f2dcdacb9e9a62ff21bd3c34e7ad00166c5546b0b3980fe48f175477) | EVT_0144_intelligence_012_346a7fcbf8 (sha256:346a7fcbf8124791e3942988132f2822aec006d5f00b8d37e202de779233adc6) | EVT_0144_intelligence_005_2e8d0f947e (sha256:2e8d0f947e40e09cfe629aee65bae1a7b353f42f852cbffc66a8fc59ec5f19e9) | EVT_0144_intelligence_002_4f011a9407 (sha256:4f011a9407c450ca7fcb2b5e2966a09e15c728e011e251b2598532366cd51331) | EVT_0144_intelligence_008_a82c44c318 (sha256:a82c44c318e9bfb4d7e62355fcdf1d50a9bdbe5125ed06763be87ac138783e50)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`

## Event Spotlights
- `EVT_0144_rebellion_003_cc2e2421da` elari_ascendancy civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:cc2e2421da71fe66c32257d42cfbeafe359915e74deb87088e071382d84ebdcd)
- `EVT_0144_rebellion_005_70d96bb9b6` outer_colonies fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:70d96bb9b653f14151182de4af9d5b9dabcaf60f8c2a8a9519b6dba542fa11a3)
- `EVT_0144_rebellion_004_37ee42adf3` elari_ascendancy fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:37ee42adf39b695e0852cd73ca411d257143c3fa1f57ff30a8f15842140524bc)
- `EVT_0144_rebellion_002_2c667a1498` galactic_union fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:2c667a149871fe1a03dcc499e4580795b9c51931026bd58dda8938e70e9a9ec2)
- `EVT_0144_rebellion_001_7021bec382` ai_warlord fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:7021bec382b109d0b6935fe6db056c23ce0e9b05836ee2755d8ce01f7c25174d)

## Deterministic Samples
- `EVT_0144_intelligence_011_bc86da47ee` pmc_syndicate compromised by prime_construct ci_strength=0.218 (type=INTELLIGENCE_COMPROMISE, payload=sha256:bc86da47ee4d1339aa7d24290dc09fd0b5841f748d143940fb16121b8dd86128)
- `EVT_0144_population_008_1890529ec2` pmc_syndicate -> prime_construct migration magnitude=0.0089 (type=POPULATION_MIGRATION, payload=sha256:1890529ec270b272edaea5f594b8679230160fc31c65d72e64d120ac4fcc1112)
- `EVT_0144_intelligence_013_3a7d990252` velar_imperium surveillance=authoritarian legitimacy_penalty=-0.012 (type=SURVEILLANCE_EXPANSION, payload=sha256:3a7d9902521779d3d0d1d90b1376e19f2c16f092615b7dad1f6bec2ddfffd874)

## Drift From Prior Run
- Stability delta: `-0.003167`
- Risk delta: `+0.003094`
- Prior summary: `Turn 143: stability=0.354, risk=0.655, v3_events=43`

## Next Step
- Next automation run should resume from turn `144` and advance one additional turn.
