# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-19T10:05:31.906764-04:00`
- Generated at (UTC): `2026-03-19T14:05:31.906764+00:00`
- Seed: `42`
- Previous turn: `171`
- Current turn: `172`
- Snapshot path: `/sessions/laughing-bold-curie/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/sessions/laughing-bold-curie/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `6366`
- Ledger checkpoint hash: `sha256:c72963d204bb65860fc739ca1304785cc1ae31ab546ffb498c51e48ef39b8cdc`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/sessions/laughing-bold-curie/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260319T140531Z_turn_0172.evidence.json`
- Latest evidence JSON path: `/sessions/laughing-bold-curie/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 172: stability=0.351, risk=0.657, v3_events=45`
- Stability index: `0.351354`
- Risk index: `0.656657`
- V3 event count: `45`
- Turn event atoms: `45`

## Component Metrics
- Avg population stability: `0.084462`
- Avg leader legitimacy: `0.301381`
- Avg trust: `0.525514`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `-0.003323`
- 3-turn risk slope: `0.003329`
- 6-turn stability volatility: `0.002530`
- 6-turn risk volatility: `0.002396`
- 6-turn mean event count: `38.333333`

## Alerts
- [high] RISK_HIGH: `Risk index 0.657 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.351 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 45 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`
- [medium] RISK_UPTREND_3: `3-turn risk slope +0.0033 exceeds +0.0025.`
- [medium] STABILITY_DOWNTREND_3: `3-turn stability slope -0.0033 is below -0.0025.`

## L2 Narrative
The observable turn was dominated by intelligence activity (20 of 45 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Named Operational Context
- Named actors: `none`
- Named organizations: `none`
- Named locations: `none`
- Mobile assets: `none`
- Logistics hotspots: `none`
- Pressure hotspots: `none`

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 172: population accounted for 14/45 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=14 intelligence=20 rebellion=8 technology=3 | event_type_counts POPULATION_MIGRATION=11 REFUGEE_CRISIS=3`
- Event refs: `EVT_0172_population_001_fd71cfa52f (sha256:fd71cfa52fecb50de3fd80913a1c8ad5029ae795fbd0c1107fb810ad0d58a07f) | EVT_0172_population_003_8c64b3281e (sha256:8c64b3281ec502e373163d7561e7ad2754bbaaaba76264d15f03396af5e23063) | EVT_0172_population_002_5154af680e (sha256:5154af680ed3a08c982ea1198ac5375e36d0dffaa559ba63c9a0d6412f92156c) | EVT_0172_population_008_42a03a9bfb (sha256:42a03a9bfb44a9ab440d754b5f1131a85c4d344f3f473b39f69e89957de67fce) | EVT_0172_population_009_a077955ad2 (sha256:a077955ad23fef008e89249f54e33b8060aca7d25650ffa7a8b6867267229235)`
- Falsifier: `This claim is false if recomputing turn 172 from ledger checkpoint sha256:c72963d204bb65860fc739ca1304785cc1ae31ab546ffb498c51e48ef39b8cdc yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, galactic_union, kaelar_orders, separatist_confed.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.420, galactic_union territory=0.800 support=0.408, kaelar_orders territory=0.800 support=0.424, separatist_confed territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=2 STATE_FRAGMENTATION=4`
- Event refs: `EVT_0172_rebellion_004_374eb8b183 (sha256:374eb8b183f768e6b12df47eac91eff1f81340ac12d76db9d8053b7fa42d1ddf) | EVT_0172_rebellion_002_f58d15858e (sha256:f58d15858e443c13625db7990468d2583a25d13bee3b563452e2f9dd2c92852f) | EVT_0172_rebellion_006_c6855a6ca2 (sha256:c6855a6ca2e361c3f92aa3fbae97a8b88d87cb0c3139b7400039f711a56ad0d2) | EVT_0172_rebellion_005_b788ad0542 (sha256:b788ad0542e581a5bf5024da655c89dbb6447583d34484fd8c0dad582f215fdf) | EVT_0172_rebellion_003_7f2c6da182 (sha256:7f2c6da182c1f9d7a6d914dd7ad355b089937182bd8e023563db02700d0c56db)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 17 compromise events touching 11 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=20 | defending_factions=ai_warlord, elari_ascendancy, galactic_union, kaelar_orders, outer_colonies, pmc_syndicate, prime_construct, separatist_confed, tharaxian_nomads, velar_imperium, zyphari_compact | event_type_counts INTELLIGENCE_COMPROMISE=17 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0172_intelligence_012_9561085080 (sha256:9561085080ad82673e376e2f9bea6f6a314f6d1404d4b91770141f91538f4fc6) | EVT_0172_intelligence_002_b700b86ce0 (sha256:b700b86ce051fb3836743e423416d4511a5d8d17fd7a5720bdb2158977a10ef0) | EVT_0172_intelligence_014_3117f02c76 (sha256:3117f02c7679c02648077df0e43707d5d8acf9b0fb35aa68d679ae3db8ddeed3) | EVT_0172_intelligence_015_a213185954 (sha256:a21318595496c1f69fb94656d6615c91140fa67019acb8abef26a4970fa66184) | EVT_0172_intelligence_011_8e6cca1e1a (sha256:8e6cca1e1ab85fcd3ce123e1b6bbdd824269db77df4f3bafad87ffadd84b461d)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 1 diffusion events against 42 non-technology events.`
- Evidence: `phase_count technology=3 | event_type_count TECH_DIFFUSION=1`
- Event refs: `EVT_0172_technology_002_5a5cded1db (sha256:5a5cded1db5e357e4c231630da8f0ca7b3b8e59d41a82afac8bedce67f23f276)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0172_population_001_fd71cfa52f` galactic_union refugee stress=0.579 refugee_population=1.513 (type=REFUGEE_CRISIS, payload=sha256:fd71cfa52fecb50de3fd80913a1c8ad5029ae795fbd0c1107fb810ad0d58a07f)
- `EVT_0172_technology_001_05c08d9e9d` TECH_BREAKTHROUGH_ADVANCED (type=TECH_BREAKTHROUGH_ADVANCED, payload=sha256:05c08d9e9d712a9997a207d55b91814ee4009bc073be46550bc126e32143d88e)
- `EVT_0172_rebellion_004_374eb8b183` separatist_confed civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:374eb8b183f768e6b12df47eac91eff1f81340ac12d76db9d8053b7fa42d1ddf)
- `EVT_0172_rebellion_002_f58d15858e` ai_warlord civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:f58d15858e443c13625db7990468d2583a25d13bee3b563452e2f9dd2c92852f)
- `EVT_0172_rebellion_006_c6855a6ca2` kaelar_orders fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:c6855a6ca2e361c3f92aa3fbae97a8b88d87cb0c3139b7400039f711a56ad0d2)

## Deterministic Samples
- `EVT_0172_technology_001_05c08d9e9d` TECH_BREAKTHROUGH_ADVANCED (type=TECH_BREAKTHROUGH_ADVANCED, payload=sha256:05c08d9e9d712a9997a207d55b91814ee4009bc073be46550bc126e32143d88e)
- `EVT_0172_intelligence_008_0eea6e7c6e` elari_ascendancy compromised by zyphari_compact ci_strength=0.217 (type=INTELLIGENCE_COMPROMISE, payload=sha256:0eea6e7c6e279e9a9c6e2cf3c2c11d1a13ef9df0462fbe1d1b3f104ec0c7067a)
- `EVT_0172_intelligence_003_7522194a66` velar_imperium compromised by tharaxian_nomads ci_strength=0.220 (type=INTELLIGENCE_COMPROMISE, payload=sha256:7522194a66336d91f82dfa6a0db2081a4351cca9e2a7abc0eb0d61e9aee00694)

## Drift From Prior Run
- Stability delta: `-0.001788`
- Risk delta: `+0.001365`
- Prior summary: `Turn 171: stability=0.353, risk=0.655, v3_events=38`

## Next Step
- Next automation run should resume from turn `172` and advance one additional turn.
