# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-16T22:00:50.677273-04:00`
- Generated at (UTC): `2026-03-17T02:00:50.677273+00:00`
- Seed: `99`
- Previous turn: `0`
- Current turn: `100`
- Snapshot path: `/tmp/seed99_snap_t0100.json`
- Event ledger path: `/tmp/advanced_event_ledger.ndjson`
- Event ledger records: `3559`
- Ledger checkpoint hash: `sha256:cea28fa0024f23dd67618f258d1f99b4ff65436d7398ba8bb2875fb0cce5668c`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/sessions/admiring-practical-archimedes/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS_SEED99/hourly_retrospectives/retrospective_20260317T020050Z_turn_0100.evidence.json`
- Latest evidence JSON path: `/sessions/admiring-practical-archimedes/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS_SEED99/latest_t0100_evidence.json`

## Current Snapshot
- Summary: `Turn 100: stability=0.360, risk=0.649, v3_events=42`
- Stability index: `0.359647`
- Risk index: `0.649314`
- V3 event count: `42`
- Turn event atoms: `42`

## Component Metrics
- Avg population stability: `0.094592`
- Avg leader legitimacy: `0.301381`
- Avg trust: `0.544501`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `-0.012000`
- 3-turn risk slope: `0.003500`
- 6-turn stability volatility: `0.067167`
- 6-turn risk volatility: `0.061568`
- 6-turn mean event count: `35.666667`

## Alerts
- [high] RISK_HIGH: `Risk index 0.649 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.360 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 42 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`
- [medium] RISK_UPTREND_3: `3-turn risk slope +0.0035 exceeds +0.0025.`
- [medium] STABILITY_DOWNTREND_3: `3-turn stability slope -0.0120 is below -0.0025.`
- [medium] RISK_VOLATILE_6: `6-turn risk volatility 0.0616 exceeds 0.0100.`
- [medium] STABILITY_VOLATILE_6: `6-turn stability volatility 0.0672 exceeds 0.0100.`

## L2 Narrative
The observable turn was dominated by intelligence activity (17 of 42 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress.

## Named Operational Context
- Named actors: `none`
- Named organizations: `none`
- Named locations: `none`
- Mobile assets: `none`
- Logistics hotspots: `none`
- Pressure hotspots: `none`

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 100: population accounted for 16/42 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=16 intelligence=17 rebellion=9 technology=0 | event_type_counts POPULATION_MIGRATION=12 REFUGEE_CRISIS=4`
- Event refs: `EVT_0100_population_001_961b94b3ad (sha256:961b94b3ad1d446fec141a54c2bc9071c8ef84f6143b055b577b320377ea8464) | EVT_0100_population_003_cb2287f762 (sha256:cb2287f7623dba18f6f4237e6d3cd63be471217c8127339c458a77ecf4d7edd3) | EVT_0100_population_002_26662f5938 (sha256:26662f5938f51eb99e4a36fc2e07abf307f8e56eeacac65f2500f0bf94ab50ee) | EVT_0100_population_004_64abc4fdbb (sha256:64abc4fdbb010dc8fbe54f5b5d99de47a0fd190fef8ad9f7de87d18b52b6fe52) | EVT_0100_population_008_eec1b1efd0 (sha256:eec1b1efd058f277de9397bbb24ce1dea2b7da20f5451a017f5361ebc9afbc95)`
- Falsifier: `This claim is false if recomputing turn 100 from ledger checkpoint sha256:cea28fa0024f23dd67618f258d1f99b4ff65436d7398ba8bb2875fb0cce5668c yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, outer_colonies, separatist_confed, velar_imperium.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.363, outer_colonies territory=0.800 support=0.423, separatist_confed territory=0.800 support=0.392, velar_imperium territory=0.800 support=0.428 | event_type_counts CIVIL_WAR_ONSET=2 STATE_FRAGMENTATION=4`
- Event refs: `EVT_0100_rebellion_005_8a972dd42b (sha256:8a972dd42beb0d2f85f44933eb0a4056a784494216a64dcb948b0437da4041cf) | EVT_0100_rebellion_002_25a3edaf70 (sha256:25a3edaf70503b86a188141daa28e4e9578025ad6a3473f99968964ccf46ed03) | EVT_0100_rebellion_006_b63d7ede36 (sha256:b63d7ede36b4f4f662062f384e2fe30194d6359eaec53147fe807ee2e7957c45) | EVT_0100_rebellion_004_d24a5a970e (sha256:d24a5a970e9f7ea3398444798e2841bec30eb612b75d83e632310557f6caa79c) | EVT_0100_rebellion_003_27a85f375b (sha256:27a85f375bdccece3965df5f3d2c2db5ab559b4df2e4dbf2a22e1e58f3657a62)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 14 compromise events touching 10 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=17 | defending_factions=ai_warlord, crimson_pact, elari_ascendancy, galactic_union, kaelar_orders, outer_colonies, pmc_syndicate, velar_imperium, vorran_clans, zyphari_compact | event_type_counts INTELLIGENCE_COMPROMISE=14 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0100_intelligence_001_24925c4e9a (sha256:24925c4e9a14bf3067b758ba33cd5f1df7cb154159f066a648286903447d610c) | EVT_0100_intelligence_010_ecac60efe0 (sha256:ecac60efe07a4a26aa61a55b986bb382d2f3de5c40b2849d3e3a3a1d799b2998) | EVT_0100_intelligence_009_8de0f06cbb (sha256:8de0f06cbbee9c725b69c46669c668830d4430ad2ae7fd629f3da9da666e665d) | EVT_0100_intelligence_002_09541f167e (sha256:09541f167e84eca479f4593f1929666d102f391f50906a97306405847d4dbfd6) | EVT_0100_intelligence_008_233e6e19d2 (sha256:233e6e19d2562b558770fc4fa86507d360712fb1b65e4b2badb32f5daec0556b)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`

## Event Spotlights
- `EVT_0100_rebellion_005_8a972dd42b` separatist_confed civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:8a972dd42beb0d2f85f44933eb0a4056a784494216a64dcb948b0437da4041cf)
- `EVT_0100_rebellion_002_25a3edaf70` ai_warlord civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:25a3edaf70503b86a188141daa28e4e9578025ad6a3473f99968964ccf46ed03)
- `EVT_0100_population_001_961b94b3ad` galactic_union refugee stress=0.510 refugee_population=0.862 (type=REFUGEE_CRISIS, payload=sha256:961b94b3ad1d446fec141a54c2bc9071c8ef84f6143b055b577b320377ea8464)
- `EVT_0100_rebellion_006_b63d7ede36` separatist_confed fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:b63d7ede36b4f4f662062f384e2fe30194d6359eaec53147fe807ee2e7957c45)
- `EVT_0100_rebellion_004_d24a5a970e` outer_colonies fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:d24a5a970e9f7ea3398444798e2841bec30eb612b75d83e632310557f6caa79c)

## Deterministic Samples
- `EVT_0100_population_001_961b94b3ad` galactic_union refugee stress=0.510 refugee_population=0.862 (type=REFUGEE_CRISIS, payload=sha256:961b94b3ad1d446fec141a54c2bc9071c8ef84f6143b055b577b320377ea8464)
- `EVT_0100_rebellion_001_243ba18789` velar_imperium fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:243ba18789d3c0b0c4a8bbe6902098b10a5da97ca399b30f673c9266fdba74b6)
- `EVT_0100_intelligence_002_09541f167e` velar_imperium compromised by outer_colonies ci_strength=0.213 (type=INTELLIGENCE_COMPROMISE, payload=sha256:09541f167e84eca479f4593f1929666d102f391f50906a97306405847d4dbfd6)

## Drift From Prior Run
- Baseline run: `true`
- Drift note: `No prior snapshot was available; this report establishes the baseline.`

## Next Step
- Next automation run should resume from turn `100` and advance one additional turn.
