# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-16T22:00:50.238788-04:00`
- Generated at (UTC): `2026-03-17T02:00:50.238788+00:00`
- Seed: `99`
- Previous turn: `0`
- Current turn: `50`
- Snapshot path: `/tmp/seed99_snap_t0050.json`
- Event ledger path: `/tmp/advanced_event_ledger.ndjson`
- Event ledger records: `1702`
- Ledger checkpoint hash: `sha256:ff08256eb5fbf4483565e7d51d1239b4653e4f1f9b50eeab9ee07f01eb1f3040`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/sessions/admiring-practical-archimedes/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS_SEED99/hourly_retrospectives/retrospective_20260317T020050Z_turn_0050.evidence.json`
- Latest evidence JSON path: `/sessions/admiring-practical-archimedes/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS_SEED99/latest_t0050_evidence.json`

## Current Snapshot
- Summary: `Turn 50: stability=0.431, risk=0.611, v3_events=39`
- Stability index: `0.431037`
- Risk index: `0.611304`
- V3 event count: `39`
- Turn event atoms: `39`

## Component Metrics
- Avg population stability: `0.296624`
- Avg leader legitimacy: `0.310286`
- Avg trust: `0.536529`
- Conflict pressure: `0.000000`
- Insurgency pressure: `1.000000`

## Trend Metrics
- 3-turn stability slope: `-0.073000`
- 3-turn risk slope: `0.054500`
- 6-turn stability volatility: `0.078489`
- 6-turn risk volatility: `0.098766`
- 6-turn mean event count: `34.666667`

## Alerts
- [high] RISK_HIGH: `Risk index 0.611 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.431 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 39 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 1.000 exceeds 0.500.`
- [medium] RISK_UPTREND_3: `3-turn risk slope +0.0545 exceeds +0.0025.`
- [medium] STABILITY_DOWNTREND_3: `3-turn stability slope -0.0730 is below -0.0025.`
- [medium] RISK_VOLATILE_6: `6-turn risk volatility 0.0988 exceeds 0.0100.`
- [medium] STABILITY_VOLATILE_6: `6-turn stability volatility 0.0785 exceeds 0.0100.`

## L2 Narrative
The observable turn was dominated by population activity (16 of 39 event atoms). Civil-war state persisted across 5 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Named Operational Context
- Named actors: `none`
- Named organizations: `none`
- Named locations: `none`
- Mobile assets: `none`
- Logistics hotspots: `none`
- Pressure hotspots: `none`

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 50: population accounted for 16/39 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 1.000.`
- Evidence: `phase_counts population=16 intelligence=15 rebellion=6 technology=2 | event_type_counts POPULATION_MIGRATION=14 REFUGEE_CRISIS=2`
- Event refs: `EVT_0050_population_001_b66abceb4f (sha256:b66abceb4f8ead1950db8ea13ca5b42a2654ff2fb961ddb34e3ffc89ed83f962) | EVT_0050_population_002_c5a509f6fb (sha256:c5a509f6fbb4356373f521ea25052a277acecc3009e5dc043871add9fc928221) | EVT_0050_population_008_79b7fe193d (sha256:79b7fe193d2d9616255fde6f731e4622b26ca12aeb1a68dc3bce558a9a299ddb) | EVT_0050_population_012_cd6f2a72b6 (sha256:cd6f2a72b6b98e2475a0ddfe34034a1ac72162346587d21148af976e64be3e75) | EVT_0050_population_010_b72c970ec3 (sha256:b72c970ec3db3cce702a22e03030e7e4f8b162b93310b6070e51cfa568967530)`
- Falsifier: `This claim is false if recomputing turn 50 from ledger checkpoint sha256:ff08256eb5fbf4483565e7d51d1239b4653e4f1f9b50eeab9ee07f01eb1f3040 yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 5 factions: ai_warlord, elari_ascendancy, outer_colonies, separatist_confed, velar_imperium.`
- Evidence: `active_insurgency_count=6 | civil_war_factions=ai_warlord territory=0.402 support=0.363, elari_ascendancy territory=0.155 support=0.390, outer_colonies territory=0.398 support=0.423, separatist_confed territory=0.336 support=0.392, velar_imperium territory=0.485 support=0.428 | event_type_counts CIVIL_WAR_ONSET=2 STATE_FRAGMENTATION=3`
- Event refs: `EVT_0050_rebellion_005_2a9815a2c6 (sha256:2a9815a2c68d3e87942672076b4dd3453c35351717521ab77ee42ef5c5836c84) | EVT_0050_rebellion_003_dab29015fb (sha256:dab29015fb3b71d70dfd0f34ceb3c8881b24098084f7b7de05c7d836aa1eb8bb) | EVT_0050_rebellion_001_cca17da590 (sha256:cca17da590866e1fdb11a3eab05339ef687391ae3a1a2524f7b260590bbfbdff) | EVT_0050_rebellion_002_50b6435fc1 (sha256:50b6435fc198b776be7ce4a91926c623788205d13ab066110ed71e36210e9bde) | EVT_0050_rebellion_004_77ef4cdf61 (sha256:77ef4cdf615e3332fdbd35a0465e0fb9080c4b87962dfca5a4ff133408c4bb61)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 12 compromise events touching 9 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=15 | defending_factions=crimson_pact, galactic_union, kaelar_orders, outer_colonies, pmc_syndicate, separatist_confed, velar_imperium, vorran_clans, zyphari_compact | event_type_counts INTELLIGENCE_COMPROMISE=12 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0050_intelligence_007_f7fe22d29f (sha256:f7fe22d29fc8c1b979c18626ac06867c02e700ca242dbbe1d88a7af722046018) | EVT_0050_intelligence_010_c6374eba23 (sha256:c6374eba231759d54d11bb98aa10a8532466089b93fdb0f77df29b2a60022563) | EVT_0050_intelligence_011_3e15489d0c (sha256:3e15489d0c2907126747d23f1c20c6dcdf2bbd18806f9275ec5313a6aaf87151) | EVT_0050_intelligence_008_9413e407e0 (sha256:9413e407e03774b2fcce78a15a2852d537338ce123562d50c9dd27876792082a) | EVT_0050_intelligence_005_3372fa6f38 (sha256:3372fa6f38096424f6a915ec52e982f0bed6db883c8f5f3e69c4782da54e4932)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 2 diffusion events against 37 non-technology events.`
- Evidence: `phase_count technology=2 | event_type_count TECH_DIFFUSION=2`
- Event refs: `EVT_0050_technology_002_c0b3ca509c (sha256:c0b3ca509c0d96e9f07ce8934a3d2c0c27a5507ca36e55d3fa56f3ee54a8fc3e) | EVT_0050_technology_001_c6719544b9 (sha256:c6719544b9df344ad340991fe0aa1b8c4d94eac6760b70bc8e7d95087bf2e1ab)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0050_rebellion_005_2a9815a2c6` separatist_confed civil war onset insurgent_strength=1.000 territory=0.336 (type=CIVIL_WAR_ONSET, payload=sha256:2a9815a2c68d3e87942672076b4dd3453c35351717521ab77ee42ef5c5836c84)
- `EVT_0050_rebellion_003_dab29015fb` outer_colonies civil war onset insurgent_strength=1.000 territory=0.398 (type=CIVIL_WAR_ONSET, payload=sha256:dab29015fb3b71d70dfd0f34ceb3c8881b24098084f7b7de05c7d836aa1eb8bb)
- `EVT_0050_population_001_b66abceb4f` galactic_union refugee stress=0.544 refugee_population=0.862 (type=REFUGEE_CRISIS, payload=sha256:b66abceb4f8ead1950db8ea13ca5b42a2654ff2fb961ddb34e3ffc89ed83f962)
- `EVT_0050_intelligence_007_f7fe22d29f` vorran_clans compromised by elari_ascendancy ci_strength=0.207 (type=INTELLIGENCE_COMPROMISE, payload=sha256:f7fe22d29fc8c1b979c18626ac06867c02e700ca242dbbe1d88a7af722046018)
- `EVT_0050_intelligence_010_c6374eba23` pmc_syndicate compromised by zyphari_compact ci_strength=0.208 (type=INTELLIGENCE_COMPROMISE, payload=sha256:c6374eba231759d54d11bb98aa10a8532466089b93fdb0f77df29b2a60022563)

## Deterministic Samples
- `EVT_0050_population_016_cda43ae64a` crimson_pact -> ai_warlord migration magnitude=0.0105 (type=POPULATION_MIGRATION, payload=sha256:cda43ae64ab7c695298ad89af78991cc4661a8c8cf0c4175a48cd9b9d602e8a9)
- `EVT_0050_intelligence_008_9413e407e0` kaelar_orders compromised by zyphari_compact ci_strength=0.217 (type=INTELLIGENCE_COMPROMISE, payload=sha256:9413e407e03774b2fcce78a15a2852d537338ce123562d50c9dd27876792082a)
- `EVT_0050_population_001_b66abceb4f` galactic_union refugee stress=0.544 refugee_population=0.862 (type=REFUGEE_CRISIS, payload=sha256:b66abceb4f8ead1950db8ea13ca5b42a2654ff2fb961ddb34e3ffc89ed83f962)

## Drift From Prior Run
- Baseline run: `true`
- Drift note: `No prior snapshot was available; this report establishes the baseline.`

## Next Step
- Next automation run should resume from turn `50` and advance one additional turn.
