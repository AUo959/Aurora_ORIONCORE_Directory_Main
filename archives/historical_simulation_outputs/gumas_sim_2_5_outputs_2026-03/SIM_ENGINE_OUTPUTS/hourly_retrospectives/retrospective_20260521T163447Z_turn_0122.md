# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-05-21T12:34:47.226471-04:00`
- Generated at (UTC): `2026-05-21T16:34:47.226471+00:00`
- Seed: `42`
- Previous turn: `121`
- Current turn: `122`
- Snapshot path: `/sessions/beautiful-awesome-knuth/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/sessions/beautiful-awesome-knuth/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `4378`
- Ledger checkpoint hash: `sha256:918f2d974accedda4a25215538b56e7ed2e1c2cb2735a417d6a1e3e87d33b421`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/sessions/beautiful-awesome-knuth/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260521T163447Z_turn_0122.evidence.json`
- Latest evidence JSON path: `/sessions/beautiful-awesome-knuth/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 122: stability=0.358, risk=0.651, v3_events=41`
- Stability index: `0.357610`
- Risk index: `0.650970`
- V3 event count: `41`
- Turn event atoms: `41`

## Component Metrics
- Avg population stability: `0.093040`
- Avg leader legitimacy: `0.309524`
- Avg trust: `0.528757`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `0.000305`
- 3-turn risk slope: `-0.000015`
- 6-turn stability volatility: `0.002437`
- 6-turn risk volatility: `0.002271`
- 6-turn mean event count: `38.333333`

## Alerts
- [high] RISK_HIGH: `Risk index 0.651 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.358 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 41 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`

## L2 Narrative
The observable turn was dominated by intelligence activity (18 of 41 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Named Operational Context
- Named actors: `none`
- Named organizations: `none`
- Named locations: `none`
- Mobile assets: `none`
- Logistics hotspots: `none`
- Pressure hotspots: `none`

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 122: population accounted for 14/41 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=14 intelligence=18 rebellion=7 technology=2 | event_type_counts POPULATION_MIGRATION=13 REFUGEE_CRISIS=1`
- Event refs: `EVT_0122_population_001_cd86b08bdc (sha256:cd86b08bdcae1f8426ff781296f029bceb8ba1ecf14bec0010466aa34f63c388) | EVT_0122_population_011_76ccb64ac0 (sha256:76ccb64ac0a58407dc7695126b18aa4e96ce28b4d271e8665bed72272b9650de) | EVT_0122_population_013_dc4a4ba924 (sha256:dc4a4ba924bc4ecf47b44c2ab7f29a81342bdc8c5d95c1ed6ecd51ba38d9e723) | EVT_0122_population_014_919cd72de2 (sha256:919cd72de24ed49000e272819c11529c6b3185b29ec396c9ce4874d4f8a4574e) | EVT_0122_population_012_d83cb7c712 (sha256:d83cb7c7121c91cd2a7a3c8f0bf14270c597c43ec409b89c62ce5c7acb7a779d)`
- Falsifier: `This claim is false if recomputing turn 122 from ledger checkpoint sha256:918f2d974accedda4a25215538b56e7ed2e1c2cb2735a417d6a1e3e87d33b421 yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, galactic_union, kaelar_orders, separatist_confed.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.420, galactic_union territory=0.800 support=0.408, kaelar_orders territory=0.800 support=0.424, separatist_confed territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=2 STATE_FRAGMENTATION=3`
- Event refs: `EVT_0122_rebellion_004_9cefe70b99 (sha256:9cefe70b99f11626027c4481e16d08fc4f262e0e5d1252cff1d8fe37dd7cf973) | EVT_0122_rebellion_002_a59789e027 (sha256:a59789e0276acf08877bac94f9dd730d0e2c368f9f71d3e2a5fa52365a913542) | EVT_0122_rebellion_005_0b0c5a42a8 (sha256:0b0c5a42a814bc1faf5947640f4da018ffa4fe7ad494a6f6254300bd030f2302) | EVT_0122_rebellion_003_ef847c30cc (sha256:ef847c30cc30d2eac66648293a2a3f0fb9659369f53e0cd32d6e4f0b7e23e63a) | EVT_0122_rebellion_001_6f8103bc88 (sha256:6f8103bc881002d0f1c872d19409ebe7e56e8099a7c10c51154dff08fd6c6d27)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 15 compromise events touching 10 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=18 | defending_factions=ai_warlord, crimson_pact, elari_ascendancy, galactic_union, kaelar_orders, outer_colonies, pmc_syndicate, prime_construct, vorran_clans, zyphari_compact | event_type_counts INTELLIGENCE_COMPROMISE=15 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0122_intelligence_006_b33aded73b (sha256:b33aded73bf90543c5db6a9a88806a35eb783b5fe26bc2325461228ba24dd2fe) | EVT_0122_intelligence_005_ae5858fb55 (sha256:ae5858fb55e81aa9c05abff659b6d14ff13c3e20a2c15249499c9706e0ad08d2) | EVT_0122_intelligence_003_e092c067de (sha256:e092c067dee918ccb7105025d79e7d6c1aa5a3c5c8d7d923e8f680aaa070a621) | EVT_0122_intelligence_001_10e7a4fa43 (sha256:10e7a4fa436ab9dd15185c9aa0339dfb1d3df16fe211b844c349d3fb68e071b1) | EVT_0122_intelligence_014_ed4e971040 (sha256:ed4e97104098d8eacc25fd484f1108e91185fd65e49a9b6ffbbd3b795e711356)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 2 diffusion events against 39 non-technology events.`
- Evidence: `phase_count technology=2 | event_type_count TECH_DIFFUSION=2`
- Event refs: `EVT_0122_technology_001_92e8b2ac50 (sha256:92e8b2ac507b1a256ddaed5fd57e689ba9cbc5f12ee6d3bcb6a983ab093bbcca) | EVT_0122_technology_002_8e3b327a92 (sha256:8e3b327a92727a8afcd07ed7cbb80c6af926eee21b94b915f20fceb592a41487)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0122_rebellion_004_9cefe70b99` kaelar_orders civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:9cefe70b99f11626027c4481e16d08fc4f262e0e5d1252cff1d8fe37dd7cf973)
- `EVT_0122_rebellion_002_a59789e027` separatist_confed civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:a59789e0276acf08877bac94f9dd730d0e2c368f9f71d3e2a5fa52365a913542)
- `EVT_0122_population_001_cd86b08bdc` galactic_union refugee stress=0.500 refugee_population=0.890 (type=REFUGEE_CRISIS, payload=sha256:cd86b08bdcae1f8426ff781296f029bceb8ba1ecf14bec0010466aa34f63c388)
- `EVT_0122_rebellion_005_0b0c5a42a8` kaelar_orders fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:0b0c5a42a814bc1faf5947640f4da018ffa4fe7ad494a6f6254300bd030f2302)
- `EVT_0122_rebellion_003_ef847c30cc` separatist_confed fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:ef847c30cc30d2eac66648293a2a3f0fb9659369f53e0cd32d6e4f0b7e23e63a)

## Deterministic Samples
- `EVT_0122_population_010_9e730a2fdf` crimson_pact -> zyphari_compact migration magnitude=0.0099 (type=POPULATION_MIGRATION, payload=sha256:9e730a2fdf58ae1cfedcfab3149e382f288fc2cb69caf52baadcb96058aab7a0)
- `EVT_0122_rebellion_007_78600573bc` ai_warlord mass conscription trigger=internal_conflict active_insurgencies=1 (type=MASS_CONSCRIPTION, payload=sha256:78600573bca8ddc1aba5b171ba7011291e8c35e4f253e9c5a1f152fa38901602)
- `EVT_0122_rebellion_002_a59789e027` separatist_confed civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:a59789e0276acf08877bac94f9dd730d0e2c368f9f71d3e2a5fa52365a913542)

## Drift From Prior Run
- Stability delta: `-0.001268`
- Risk delta: `+0.001047`
- Prior summary: `Turn 121: stability=0.359, risk=0.650, v3_events=43`

## Next Step
- Next automation run should resume from turn `122` and advance one additional turn.
