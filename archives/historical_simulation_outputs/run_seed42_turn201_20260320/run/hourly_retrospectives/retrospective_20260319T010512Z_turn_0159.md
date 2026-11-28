# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-18T21:05:12.230193-04:00`
- Generated at (UTC): `2026-03-19T01:05:12.230193+00:00`
- Seed: `42`
- Previous turn: `158`
- Current turn: `159`
- Snapshot path: `/sessions/great-pensive-curie/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/sessions/great-pensive-curie/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `5856`
- Ledger checkpoint hash: `sha256:a9c307a7ff3fcf3460c9823d7318fd5d46f42753146682c28ea7074fef254bda`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/sessions/great-pensive-curie/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260319T010512Z_turn_0159.evidence.json`
- Latest evidence JSON path: `/sessions/great-pensive-curie/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 159: stability=0.358, risk=0.651, v3_events=42`
- Stability index: `0.357536`
- Risk index: `0.650670`
- V3 event count: `42`
- Turn event atoms: `42`

## Component Metrics
- Avg population stability: `0.099162`
- Avg leader legitimacy: `0.302714`
- Avg trust: `0.528059`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `0.000768`
- 3-turn risk slope: `-0.000665`
- 6-turn stability volatility: `0.001227`
- 6-turn risk volatility: `0.001164`
- 6-turn mean event count: `39.166667`

## Alerts
- [high] RISK_HIGH: `Risk index 0.651 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.358 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 42 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`

## L2 Narrative
The observable turn was dominated by intelligence activity (20 of 42 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Named Operational Context
- Named actors: `none`
- Named organizations: `none`
- Named locations: `none`
- Mobile assets: `none`
- Logistics hotspots: `none`
- Pressure hotspots: `none`

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 159: population accounted for 15/42 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=15 intelligence=20 rebellion=5 technology=2 | event_type_counts POPULATION_MIGRATION=12 REFUGEE_CRISIS=3`
- Event refs: `EVT_0159_population_001_fbeecba299 (sha256:fbeecba299d435711464a4725770a8af6bdc09af8b776a5cadc30e56db6933e3) | EVT_0159_population_002_e55a1d9cf2 (sha256:e55a1d9cf26e39bb0ba8627835703bd3c6a11613ad338e56d581071ed022b914) | EVT_0159_population_003_70c1b29b26 (sha256:70c1b29b2619587a3a0fbd8a6cd4ceeea3e4404fd6ae07c34a9378fe7436f3f0) | EVT_0159_population_011_8964a15ba9 (sha256:8964a15ba9b8aa6feb792f3e328404170c391ca557327285375dc8af1ca6f9e3) | EVT_0159_population_010_30a22a6901 (sha256:30a22a69018fefcd036373db108bf3518a20c12d735b92890b3c20a165084d60)`
- Falsifier: `This claim is false if recomputing turn 159 from ledger checkpoint sha256:a9c307a7ff3fcf3460c9823d7318fd5d46f42753146682c28ea7074fef254bda yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, galactic_union, kaelar_orders, separatist_confed.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.420, galactic_union territory=0.800 support=0.408, kaelar_orders territory=0.800 support=0.424, separatist_confed territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=1 STATE_FRAGMENTATION=4`
- Event refs: `EVT_0159_rebellion_001_4aa9148b93 (sha256:4aa9148b93b39b5eaa5367cda646c0969951f8291ef379858fdfe3c5bedc48fb) | EVT_0159_rebellion_005_244592d670 (sha256:244592d670514ba3b2545decbbb2f3119b4d603f46fe63d9debc48d531a8f6ac) | EVT_0159_rebellion_004_1cff6fb260 (sha256:1cff6fb260fc461da0580e78d2c1e4a81fe9fd63f7a240c3ac80ca516b9b10ec) | EVT_0159_rebellion_003_3779639187 (sha256:37796391874e4f4782921d3397073e080170077c7f6634c9934dd7298cfb5c55) | EVT_0159_rebellion_002_8bc8cce2b8 (sha256:8bc8cce2b8ab550cf24de7edcefb5bf7ee29e92a23e59f59b2f7495108069926)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 17 compromise events touching 10 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=20 | defending_factions=ai_warlord, crimson_pact, elari_ascendancy, outer_colonies, pmc_syndicate, prime_construct, separatist_confed, velar_imperium, vorran_clans, zyphari_compact | event_type_counts INTELLIGENCE_COMPROMISE=17 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0159_intelligence_009_51cfb57e01 (sha256:51cfb57e0171df24006f480bb42fe4426b48e3408309d0bb3198564183d8714a) | EVT_0159_intelligence_001_59e0205258 (sha256:59e0205258d5a117960955947e98d2b62006ac00a1b28ff662449003e3b5faba) | EVT_0159_intelligence_003_d48ade4f29 (sha256:d48ade4f29c561682fb4796d28411d8b9e182315133ddb1e32f445a858c6a4f7) | EVT_0159_intelligence_015_0ff1b0dab6 (sha256:0ff1b0dab66532cfd105db037a956729abb9b883f17d9236a046adadcbd17ddd) | EVT_0159_intelligence_010_7d9ec355d6 (sha256:7d9ec355d65988b3db00701a1d3ccae50a1833b0f546f895f9071bf35e79543a)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 2 diffusion events against 40 non-technology events.`
- Evidence: `phase_count technology=2 | event_type_count TECH_DIFFUSION=2`
- Event refs: `EVT_0159_technology_002_9b5a22405e (sha256:9b5a22405e127c28bf5fa1501e0c381284af3c2bb656cf2d08a691148c43b700) | EVT_0159_technology_001_53e8dca2fe (sha256:53e8dca2fe3e21fd009a79ac018d12a8ec0d284313ec5bbf21cbcee664f83d47)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0159_population_001_fbeecba299` galactic_union refugee stress=0.561 refugee_population=1.513 (type=REFUGEE_CRISIS, payload=sha256:fbeecba299d435711464a4725770a8af6bdc09af8b776a5cadc30e56db6933e3)
- `EVT_0159_rebellion_001_4aa9148b93` galactic_union civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:4aa9148b93b39b5eaa5367cda646c0969951f8291ef379858fdfe3c5bedc48fb)
- `EVT_0159_rebellion_005_244592d670` kaelar_orders fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:244592d670514ba3b2545decbbb2f3119b4d603f46fe63d9debc48d531a8f6ac)
- `EVT_0159_rebellion_004_1cff6fb260` separatist_confed fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:1cff6fb260fc461da0580e78d2c1e4a81fe9fd63f7a240c3ac80ca516b9b10ec)
- `EVT_0159_rebellion_003_3779639187` ai_warlord fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:37796391874e4f4782921d3397073e080170077c7f6634c9934dd7298cfb5c55)

## Deterministic Samples
- `EVT_0159_population_002_e55a1d9cf2` ai_warlord refugee stress=0.475 refugee_population=0.491 (type=REFUGEE_CRISIS, payload=sha256:e55a1d9cf26e39bb0ba8627835703bd3c6a11613ad338e56d581071ed022b914)
- `EVT_0159_intelligence_015_0ff1b0dab6` separatist_confed compromised by tharaxian_nomads ci_strength=0.216 (type=INTELLIGENCE_COMPROMISE, payload=sha256:0ff1b0dab66532cfd105db037a956729abb9b883f17d9236a046adadcbd17ddd)
- `EVT_0159_intelligence_004_c97f593b21` zyphari_compact compromised by velar_imperium ci_strength=0.217 (type=INTELLIGENCE_COMPROMISE, payload=sha256:c97f593b218d78516cb0793a5bff516775bc38fe079c75923c797a80e4cf2572)

## Drift From Prior Run
- Stability delta: `+0.003077`
- Risk delta: `-0.002818`
- Prior summary: `Turn 158: stability=0.354, risk=0.653, v3_events=37`

## Next Step
- Next automation run should resume from turn `159` and advance one additional turn.
