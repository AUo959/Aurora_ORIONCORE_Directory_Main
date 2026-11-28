# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-19T11:05:11.207742-04:00`
- Generated at (UTC): `2026-03-19T15:05:11.207742+00:00`
- Seed: `42`
- Previous turn: `172`
- Current turn: `173`
- Snapshot path: `/sessions/vigilant-nice-dijkstra/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/sessions/vigilant-nice-dijkstra/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `6402`
- Ledger checkpoint hash: `sha256:b980c3677c80a28db42a1aaad4f44266bec8ae5b38161b10e22fac5415c16f9d`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/sessions/vigilant-nice-dijkstra/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260319T150511Z_turn_0173.evidence.json`
- Latest evidence JSON path: `/sessions/vigilant-nice-dijkstra/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 173: stability=0.351, risk=0.657, v3_events=36`
- Stability index: `0.351136`
- Risk index: `0.657112`
- V3 event count: `36`
- Turn event atoms: `36`

## Component Metrics
- Avg population stability: `0.079685`
- Avg leader legitimacy: `0.306857`
- Avg trust: `0.524755`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `-0.000932`
- 3-turn risk slope: `0.001056`
- 6-turn stability volatility: `0.003065`
- 6-turn risk volatility: `0.002952`
- 6-turn mean event count: `38.666667`

## Alerts
- [high] RISK_HIGH: `Risk index 0.657 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.351 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 36 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`

## L2 Narrative
The observable turn was dominated by intelligence activity (13 of 36 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Named Operational Context
- Named actors: `none`
- Named organizations: `none`
- Named locations: `none`
- Mobile assets: `none`
- Logistics hotspots: `none`
- Pressure hotspots: `none`

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 173: population accounted for 12/36 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=12 intelligence=13 rebellion=9 technology=2 | event_type_counts POPULATION_MIGRATION=10 REFUGEE_CRISIS=2`
- Event refs: `EVT_0173_population_001_a7fc7d2931 (sha256:a7fc7d293175e28ff9d89e74a92bd2cf83d374c9d380ce8138eefbb847e55f86) | EVT_0173_population_002_0cdc7ca002 (sha256:0cdc7ca0027e144e4b92c6d73798824a4073c7ee8a889ca99290d55d82fd0e5d) | EVT_0173_population_004_cf03ea0cb6 (sha256:cf03ea0cb67b847a999c6fef7697a62520b92a9e2e88383415a5cc47da612293) | EVT_0173_population_003_3d340b134e (sha256:3d340b134e8734bfb3ab16c95725d3aebd28ff36721c904d688521122f6fafec) | EVT_0173_population_007_cc56ead03b (sha256:cc56ead03bf3da045379f891734dde43e85f12a701345a576f8c705003fea3c6)`
- Falsifier: `This claim is false if recomputing turn 173 from ledger checkpoint sha256:b980c3677c80a28db42a1aaad4f44266bec8ae5b38161b10e22fac5415c16f9d yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, galactic_union, kaelar_orders, separatist_confed.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.420, galactic_union territory=0.800 support=0.408, kaelar_orders territory=0.800 support=0.424, separatist_confed territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=3 STATE_FRAGMENTATION=4`
- Event refs: `EVT_0173_rebellion_007_882ce19746 (sha256:882ce19746a43953584e54bb2aaca18201879c2fcb9b9ea1648f48bcee5230b4) | EVT_0173_rebellion_005_7e93d5b481 (sha256:7e93d5b48174d375ef25b7f3f963aead08071ff650339f758ada59a0a0c89fe5) | EVT_0173_rebellion_003_0ec47a454f (sha256:0ec47a454ff4890215cd0fcc36a3b7809ca94935f944108f4f0705605b9f289c) | EVT_0173_rebellion_008_0ad4966a91 (sha256:0ad4966a919cd56956fe84a5653b6141b204c91b9d2792f0ae6b95a806d317b3) | EVT_0173_rebellion_006_894bcd5311 (sha256:894bcd5311382d1e1caea6d0c27c70749d6bcf85ac4790e3945bdcffee743bdd)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 10 compromise events touching 7 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=13 | defending_factions=ai_warlord, elari_ascendancy, galactic_union, kaelar_orders, prime_construct, velar_imperium, zyphari_compact | event_type_counts INTELLIGENCE_COMPROMISE=10 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0173_intelligence_005_aeb1cbfe4e (sha256:aeb1cbfe4ef74e19ec3656517224467458775da9d8e5293c9211cc154b9117dd) | EVT_0173_intelligence_006_e74b83ca80 (sha256:e74b83ca8052ad2b7d4b6594f38b5769f0c6eb2162c58be0dae5dbf1712c4c66) | EVT_0173_intelligence_004_6c0fdb840e (sha256:6c0fdb840edbc5e251a1bbe938b6dfce0ff8852265178c912e378b2e7cdffe51) | EVT_0173_intelligence_007_d7f9c6474e (sha256:d7f9c6474efbadaa7d2a2b0823115002bccb4775482a22fca1668520a9c322e6) | EVT_0173_intelligence_002_7e1b1c74b4 (sha256:7e1b1c74b4796da09810dd9d4e284879d694af473ad24d8b08ac03e847669c88)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 2 diffusion events against 34 non-technology events.`
- Evidence: `phase_count technology=2 | event_type_count TECH_DIFFUSION=2`
- Event refs: `EVT_0173_technology_001_a829de9ad8 (sha256:a829de9ad81a0f8bca39a7fbaa046587d2f5ea118a80d830719120d17e7d3e82) | EVT_0173_technology_002_dfa03a6b41 (sha256:dfa03a6b414bfa455b9b8b2e2a7f83de91ccab9619ccd5cc767769b41e1f93bd)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0173_rebellion_002_1efc5d7eb8` SEPARATIST_DECLARATION (type=SEPARATIST_DECLARATION, payload=sha256:1efc5d7eb82071e1a80fe02d67ef50d0ec42306eda52ee747d72e2efbac3293b)
- `EVT_0173_population_001_a7fc7d2931` galactic_union refugee stress=0.579 refugee_population=1.513 (type=REFUGEE_CRISIS, payload=sha256:a7fc7d293175e28ff9d89e74a92bd2cf83d374c9d380ce8138eefbb847e55f86)
- `EVT_0173_rebellion_007_882ce19746` kaelar_orders civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:882ce19746a43953584e54bb2aaca18201879c2fcb9b9ea1648f48bcee5230b4)
- `EVT_0173_rebellion_005_7e93d5b481` separatist_confed civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:7e93d5b48174d375ef25b7f3f963aead08071ff650339f758ada59a0a0c89fe5)
- `EVT_0173_rebellion_003_0ec47a454f` ai_warlord civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:0ec47a454ff4890215cd0fcc36a3b7809ca94935f944108f4f0705605b9f289c)

## Deterministic Samples
- `EVT_0173_rebellion_005_7e93d5b481` separatist_confed civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:7e93d5b48174d375ef25b7f3f963aead08071ff650339f758ada59a0a0c89fe5)
- `EVT_0173_intelligence_005_aeb1cbfe4e` zyphari_compact compromised by pmc_syndicate ci_strength=0.213 (type=INTELLIGENCE_COMPROMISE, payload=sha256:aeb1cbfe4ef74e19ec3656517224467458775da9d8e5293c9211cc154b9117dd)
- `EVT_0173_rebellion_007_882ce19746` kaelar_orders civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:882ce19746a43953584e54bb2aaca18201879c2fcb9b9ea1648f48bcee5230b4)

## Drift From Prior Run
- Stability delta: `-0.000219`
- Risk delta: `+0.000455`
- Prior summary: `Turn 172: stability=0.351, risk=0.657, v3_events=45`

## Next Step
- Next automation run should resume from turn `173` and advance one additional turn.
