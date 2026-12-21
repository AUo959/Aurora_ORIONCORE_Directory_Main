# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-16T22:00:50.956550-04:00`
- Generated at (UTC): `2026-03-17T02:00:50.956550+00:00`
- Seed: `99`
- Previous turn: `0`
- Current turn: `125`
- Snapshot path: `/tmp/seed99_snap_t0125.json`
- Event ledger path: `/tmp/advanced_event_ledger.ndjson`
- Event ledger records: `4508`
- Ledger checkpoint hash: `sha256:a8dd880dd5fab850309947ace08a43f07eea86ec9cfad86fe00b3da4f6476d80`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/sessions/admiring-practical-archimedes/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS_SEED99/hourly_retrospectives/retrospective_20260317T020050Z_turn_0125.evidence.json`
- Latest evidence JSON path: `/sessions/admiring-practical-archimedes/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS_SEED99/latest_t0125_evidence.json`

## Current Snapshot
- Summary: `Turn 125: stability=0.356, risk=0.653, v3_events=39`
- Stability index: `0.356451`
- Risk index: `0.652667`
- V3 event count: `39`
- Turn event atoms: `39`

## Component Metrics
- Avg population stability: `0.082578`
- Avg leader legitimacy: `0.305857`
- Avg trust: `0.543166`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `-0.001000`
- 3-turn risk slope: `0.001000`
- 6-turn stability volatility: `0.053773`
- 6-turn risk volatility: `0.039714`
- 6-turn mean event count: `37.666667`

## Alerts
- [high] RISK_HIGH: `Risk index 0.653 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.356 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 39 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`
- [medium] RISK_VOLATILE_6: `6-turn risk volatility 0.0397 exceeds 0.0100.`
- [medium] STABILITY_VOLATILE_6: `6-turn stability volatility 0.0538 exceeds 0.0100.`

## L2 Narrative
The observable turn was dominated by intelligence activity (18 of 39 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Named Operational Context
- Named actors: `none`
- Named organizations: `none`
- Named locations: `none`
- Mobile assets: `none`
- Logistics hotspots: `none`
- Pressure hotspots: `none`

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 125: population accounted for 13/39 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=13 intelligence=18 rebellion=6 technology=2 | event_type_counts POPULATION_MIGRATION=11 REFUGEE_CRISIS=2`
- Event refs: `EVT_0125_population_001_4672e6a1b2 (sha256:4672e6a1b22e94341aa19b9b08b4e0be8cffe38905508147bc0a82b5db31026a) | EVT_0125_population_002_182d610ddc (sha256:182d610ddc4a9e02dbc665f4bda8067ae626e02f50772c973e6201ce373ce186) | EVT_0125_population_005_4d633bca12 (sha256:4d633bca1299c701671c0383fd55fd28d337067dbdc845c74ff031448294029f) | EVT_0125_population_004_7116a5721e (sha256:7116a5721ed71255df7238567e3f03a2b229e0b2fd43eb6ff306ae533810a966) | EVT_0125_population_013_47e1453d74 (sha256:47e1453d74c628d77724cbe10d3dba55954a2630a5667a43db1c014a94c7d2ac)`
- Falsifier: `This claim is false if recomputing turn 125 from ledger checkpoint sha256:a8dd880dd5fab850309947ace08a43f07eea86ec9cfad86fe00b3da4f6476d80 yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, outer_colonies, separatist_confed, velar_imperium.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.363, outer_colonies territory=0.800 support=0.423, separatist_confed territory=0.800 support=0.392, velar_imperium territory=0.800 support=0.428 | event_type_counts CIVIL_WAR_ONSET=3 STATE_FRAGMENTATION=2`
- Event refs: `EVT_0125_rebellion_005_bea758427b (sha256:bea758427ba442d8aa765fe4561b02f6ccb518529884cd2426da029135e04c0b) | EVT_0125_rebellion_003_b187c9c3bf (sha256:b187c9c3bff405846c284d65344b3dcd1c04689cb362655f057b623d0b414011) | EVT_0125_rebellion_001_0cd69fb37c (sha256:0cd69fb37cadfd9e8b248d01f794492a687e2e75a6afdbeff69a45ff28025462) | EVT_0125_rebellion_004_3b76f9df40 (sha256:3b76f9df405bdd02ceb471111abafb08723c36f0e7aad533b933310d8f26ba9c) | EVT_0125_rebellion_002_1e5abf7e5c (sha256:1e5abf7e5c26b4f5fa0e9de1a013ac764ee22c5a6d0fb562767948be78e2ffc8)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 15 compromise events touching 9 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=18 | defending_factions=crimson_pact, elari_ascendancy, kaelar_orders, pmc_syndicate, separatist_confed, tharaxian_nomads, velar_imperium, vorran_clans, zyphari_compact | event_type_counts INTELLIGENCE_COMPROMISE=15 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0125_intelligence_008_d5a01e53c9 (sha256:d5a01e53c979f85d61ac23a549ec3449995d5e8c85401449c1476456d306756d) | EVT_0125_intelligence_006_1877b462ba (sha256:1877b462ba11745ef14fde0a70dd94914626ce07a999c5c5b5b3f286e7e99a83) | EVT_0125_intelligence_011_6fe5255404 (sha256:6fe525540481f65b35b486ddcf50085785186465bea8e5b389105d7ce6bd176d) | EVT_0125_intelligence_009_6d67c97d45 (sha256:6d67c97d4545a523265c49c3653c7e5f296a39a9e28c6494b704c44e26274a30) | EVT_0125_intelligence_007_025def3597 (sha256:025def35975b270c7e457a1b94f01159dd3576b67605bfdd78a47184de6269c4)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 2 diffusion events against 37 non-technology events.`
- Evidence: `phase_count technology=2 | event_type_count TECH_DIFFUSION=2`
- Event refs: `EVT_0125_technology_001_429273b0a8 (sha256:429273b0a8be028053f5a7591ac08330c87883cba083a14a4c23962e3d0d8806) | EVT_0125_technology_002_62c9406b07 (sha256:62c9406b076f2e543b7bbf90f36b2f7f08283147f4c2bde79b206c88ab884538)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0125_rebellion_005_bea758427b` separatist_confed civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:bea758427ba442d8aa765fe4561b02f6ccb518529884cd2426da029135e04c0b)
- `EVT_0125_rebellion_003_b187c9c3bf` outer_colonies civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:b187c9c3bff405846c284d65344b3dcd1c04689cb362655f057b623d0b414011)
- `EVT_0125_rebellion_001_0cd69fb37c` ai_warlord civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:0cd69fb37cadfd9e8b248d01f794492a687e2e75a6afdbeff69a45ff28025462)
- `EVT_0125_rebellion_004_3b76f9df40` outer_colonies fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:3b76f9df405bdd02ceb471111abafb08723c36f0e7aad533b933310d8f26ba9c)
- `EVT_0125_rebellion_002_1e5abf7e5c` ai_warlord fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:1e5abf7e5c26b4f5fa0e9de1a013ac764ee22c5a6d0fb562767948be78e2ffc8)

## Deterministic Samples
- `EVT_0125_intelligence_009_6d67c97d45` vorran_clans compromised by ai_warlord ci_strength=0.214 (type=INTELLIGENCE_COMPROMISE, payload=sha256:6d67c97d4545a523265c49c3653c7e5f296a39a9e28c6494b704c44e26274a30)
- `EVT_0125_intelligence_002_9919aac7c9` zyphari_compact compromised by outer_colonies ci_strength=0.216 (type=INTELLIGENCE_COMPROMISE, payload=sha256:9919aac7c9faecbef3a27fa4a859fba23b0f76b53c40f9d197ac2733bb61c7fb)
- `EVT_0125_rebellion_006_1dc172a047` outer_colonies mass conscription trigger=internal_conflict active_insurgencies=1 (type=MASS_CONSCRIPTION, payload=sha256:1dc172a0476562d3c39e666d35d7f4e66ad1478b99a1866832875d0f46d063b1)

## Drift From Prior Run
- Baseline run: `true`
- Drift note: `No prior snapshot was available; this report establishes the baseline.`

## Next Step
- Next automation run should resume from turn `125` and advance one additional turn.
