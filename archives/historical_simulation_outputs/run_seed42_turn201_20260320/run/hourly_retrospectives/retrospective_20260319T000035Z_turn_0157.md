# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-18T20:00:35.448596-04:00`
- Generated at (UTC): `2026-03-19T00:00:35.448596+00:00`
- Seed: `42`
- Previous turn: `156`
- Current turn: `157`
- Snapshot path: `/sessions/busy-confident-noether/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/sessions/busy-confident-noether/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `5777`
- Ledger checkpoint hash: `sha256:4d7625f5a695865cdc7c5172c21f9040a621b7721640e6a6fa625e9bb24a75f9`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/sessions/busy-confident-noether/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260319T000035Z_turn_0157.evidence.json`
- Latest evidence JSON path: `/sessions/busy-confident-noether/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 157: stability=0.356, risk=0.652, v3_events=49`
- Stability index: `0.356138`
- Risk index: `0.651995`
- V3 event count: `49`
- Turn event atoms: `49`

## Component Metrics
- Avg population stability: `0.096415`
- Avg leader legitimacy: `0.301238`
- Avg trust: `0.528083`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `0.000569`
- 3-turn risk slope: `-0.001002`
- 6-turn stability volatility: `0.001348`
- 6-turn risk volatility: `0.001259`
- 6-turn mean event count: `37.666667`

## Alerts
- [high] RISK_HIGH: `Risk index 0.652 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.356 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 49 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`

## L2 Narrative
The observable turn was dominated by intelligence activity (19 of 49 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Named Operational Context
- Named actors: `none`
- Named organizations: `none`
- Named locations: `none`
- Mobile assets: `none`
- Logistics hotspots: `none`
- Pressure hotspots: `none`

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 157: population accounted for 17/49 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=17 intelligence=19 rebellion=8 technology=5 | event_type_counts POPULATION_MIGRATION=14 REFUGEE_CRISIS=3`
- Event refs: `EVT_0157_population_001_18b17758cf (sha256:18b17758cfea0b9448e52be2f257b53230d603a5ce9094f55fe31f5e6da50650) | EVT_0157_population_003_1f0bc5d2c7 (sha256:1f0bc5d2c772bc8ed049598fe804e3ad7189ed0a8d7d8b4d38d08c52d53a9ea8) | EVT_0157_population_002_dbb93f949e (sha256:dbb93f949e44db5a1df7551a92ed5adb55ac9838c1e5880a9ba2b1ce28e1fef3) | EVT_0157_population_005_7a34325ee0 (sha256:7a34325ee054fcb5392dbde8546aebc3293c94b00b0eade287e68f043678fe57) | EVT_0157_population_009_8cbe034560 (sha256:8cbe0345608bfcfd12c76604edc3d8bd6022d44a5004639ae7706188b57075a9)`
- Falsifier: `This claim is false if recomputing turn 157 from ledger checkpoint sha256:4d7625f5a695865cdc7c5172c21f9040a621b7721640e6a6fa625e9bb24a75f9 yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, galactic_union, kaelar_orders, separatist_confed.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.420, galactic_union territory=0.800 support=0.408, kaelar_orders territory=0.800 support=0.424, separatist_confed territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=3 STATE_FRAGMENTATION=4`
- Event refs: `EVT_0157_rebellion_005_0af8bf72b9 (sha256:0af8bf72b96d66aea2f079187e6d7d6c815ad6d8f3c9a453114d43f175092e43) | EVT_0157_rebellion_003_26ed23ed5b (sha256:26ed23ed5bcd2eb79444340e4554e9a8de763fc35983233efbdda3bb08d32dad) | EVT_0157_rebellion_001_e8f94b0a82 (sha256:e8f94b0a82f4d8bcadbe7950b8356071036c65580e3541feacca62fcb81ab55d) | EVT_0157_rebellion_007_e599648cd6 (sha256:e599648cd6cfaba081b525ca2b4aecabdd20565fba325d6d3a1ab325cedf4d61) | EVT_0157_rebellion_006_0d4bb49d88 (sha256:0d4bb49d884775a27647dc043251389e892baa188dd5bf08047358c418f72131)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 16 compromise events touching 10 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=19 | defending_factions=ai_warlord, elari_ascendancy, galactic_union, kaelar_orders, outer_colonies, pmc_syndicate, prime_construct, velar_imperium, vorran_clans, zyphari_compact | event_type_counts INTELLIGENCE_COMPROMISE=16 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0157_intelligence_004_dc1ea3b7a0 (sha256:dc1ea3b7a02383aff17f3d98bcd063681daae08485f82b97f8a13f1114352b30) | EVT_0157_intelligence_002_3fcdbe9fa3 (sha256:3fcdbe9fa3704fd4577bcd53def5ccbf29320a094f578d7f3e09cff17882d16b) | EVT_0157_intelligence_014_584f4695ac (sha256:584f4695ac40e3db8ab87224cfe0805105bdf6e4d60bef690d6c632ab6fe604b) | EVT_0157_intelligence_009_073af033b8 (sha256:073af033b88fb64b984989d179eedc0f186abf2a6eb98ec6fd92cc7a2959c63d) | EVT_0157_intelligence_006_90bc6372d2 (sha256:90bc6372d2f7334ed816c077e92d9aac9e1b82086dece4ec6509387dc290a206)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 5 diffusion events against 44 non-technology events.`
- Evidence: `phase_count technology=5 | event_type_count TECH_DIFFUSION=5`
- Event refs: `EVT_0157_technology_003_95dcd1a24d (sha256:95dcd1a24db740e0970ca6c05c00942a8645b030ee4874ccfeea4ec91630bb75) | EVT_0157_technology_002_5601c64a4a (sha256:5601c64a4a956db8d1558bf957961e2140a007a4aeffd7da2ff678aab263a882) | EVT_0157_technology_001_fedc1b9bed (sha256:fedc1b9bed3578778f8802337fdbe1dd958ccf46cf27f4a616ae29e21a1e9bf8) | EVT_0157_technology_005_317d7a5020 (sha256:317d7a50202845e642c67a8302a14faddc50dc71ec53f293937fe8e7feb3ef4f) | EVT_0157_technology_004_403618c953 (sha256:403618c9531f575ae68b449706543f0f6ff2c78f132a6a740fad33b3f7149c3e)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0157_population_001_18b17758cf` galactic_union refugee stress=0.561 refugee_population=1.513 (type=REFUGEE_CRISIS, payload=sha256:18b17758cfea0b9448e52be2f257b53230d603a5ce9094f55fe31f5e6da50650)
- `EVT_0157_rebellion_005_0af8bf72b9` separatist_confed civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:0af8bf72b96d66aea2f079187e6d7d6c815ad6d8f3c9a453114d43f175092e43)
- `EVT_0157_rebellion_003_26ed23ed5b` ai_warlord civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:26ed23ed5bcd2eb79444340e4554e9a8de763fc35983233efbdda3bb08d32dad)
- `EVT_0157_rebellion_001_e8f94b0a82` galactic_union civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:e8f94b0a82f4d8bcadbe7950b8356071036c65580e3541feacca62fcb81ab55d)
- `EVT_0157_rebellion_007_e599648cd6` kaelar_orders fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:e599648cd6cfaba081b525ca2b4aecabdd20565fba325d6d3a1ab325cedf4d61)

## Deterministic Samples
- `EVT_0157_technology_001_fedc1b9bed` prime_construct -> separatist_confed computing amount=0.0162 (type=TECH_DIFFUSION, payload=sha256:fedc1b9bed3578778f8802337fdbe1dd958ccf46cf27f4a616ae29e21a1e9bf8)
- `EVT_0157_intelligence_003_fb7fb947f1` outer_colonies compromised by vorran_clans ci_strength=0.218 (type=INTELLIGENCE_COMPROMISE, payload=sha256:fb7fb947f1c5059477bc1f79bd2e217cb57fb0eee0b20da7e174b0a54f5f4e0f)
- `EVT_0157_technology_005_317d7a5020` ai_warlord -> pmc_syndicate computing amount=0.0157 (type=TECH_DIFFUSION, payload=sha256:317d7a50202845e642c67a8302a14faddc50dc71ec53f293937fe8e7feb3ef4f)

## Drift From Prior Run
- Stability delta: `+0.001909`
- Risk delta: `-0.002135`
- Prior summary: `Turn 156: stability=0.354, risk=0.654, v3_events=36`

## Next Step
- Next automation run should resume from turn `157` and advance one additional turn.
