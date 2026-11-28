# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-19T08:05:01.986794-04:00`
- Generated at (UTC): `2026-03-19T12:05:01.986794+00:00`
- Seed: `42`
- Previous turn: `169`
- Current turn: `170`
- Snapshot path: `/sessions/elegant-tender-fermat/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/sessions/elegant-tender-fermat/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `6283`
- Ledger checkpoint hash: `sha256:83f77c917f6461f0bf80db3b396d1dad6d0fe8662a6d9539bf2e1b8f1801fdc2`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/sessions/elegant-tender-fermat/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260319T120501Z_turn_0170.evidence.json`
- Latest evidence JSON path: `/sessions/elegant-tender-fermat/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 170: stability=0.358, risk=0.650, v3_events=40`
- Stability index: `0.358390`
- Risk index: `0.650222`
- V3 event count: `40`
- Turn event atoms: `40`

## Component Metrics
- Avg population stability: `0.094282`
- Avg leader legitimacy: `0.313286`
- Avg trust: `0.525622`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `0.000195`
- 3-turn risk slope: `-0.000389`
- 6-turn stability volatility: `0.002471`
- 6-turn risk volatility: `0.002249`
- 6-turn mean event count: `37.166667`

## Alerts
- [high] RISK_HIGH: `Risk index 0.650 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.358 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 40 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`

## L2 Narrative
The observable turn was dominated by intelligence activity (18 of 40 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress.

## Named Operational Context
- Named actors: `none`
- Named organizations: `none`
- Named locations: `none`
- Mobile assets: `none`
- Logistics hotspots: `none`
- Pressure hotspots: `none`

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 170: population accounted for 15/40 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=15 intelligence=18 rebellion=7 technology=0 | event_type_counts POPULATION_MIGRATION=13 REFUGEE_CRISIS=2`
- Event refs: `EVT_0170_population_001_9b7b88e836 (sha256:9b7b88e8365b6e44808f54b8c7e94cd5697961e21d779e77d334596afc04d96f) | EVT_0170_population_002_314c980320 (sha256:314c9803207233236b8461bba52b122039cba0ac4c4536b9bb5e580b4a4333c5) | EVT_0170_population_007_897fd2cacd (sha256:897fd2cacd1621d20cbe42c173e4ae56134d907cdd6671a81a82dcdcd914f881) | EVT_0170_population_004_ecb688804e (sha256:ecb688804ef68df23eaf605f9a7aace2619686b4ec3c65e920c8bad873e07b88) | EVT_0170_population_003_7647800bf0 (sha256:7647800bf09065c884eb6a72955e4347d10d48bcbd47ecd005c125007d702434)`
- Falsifier: `This claim is false if recomputing turn 170 from ledger checkpoint sha256:83f77c917f6461f0bf80db3b396d1dad6d0fe8662a6d9539bf2e1b8f1801fdc2 yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, galactic_union, kaelar_orders, separatist_confed.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.420, galactic_union territory=0.800 support=0.408, kaelar_orders territory=0.800 support=0.424, separatist_confed territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=2 STATE_FRAGMENTATION=4`
- Event refs: `EVT_0170_rebellion_005_e21fad4f24 (sha256:e21fad4f24ec120e7bbbdd42051d91f40393605d7e159d918d48b9841e119589) | EVT_0170_rebellion_002_e24a8aed06 (sha256:e24a8aed06f4d79f4ebaa599ea0dd9e931b7bd772995af24c46f311426b2f8fd) | EVT_0170_rebellion_006_71ee592b91 (sha256:71ee592b9151c64013aa6dd2a48f1cb35b3ecf9bfbc479e1d0414b2ec55d7d15) | EVT_0170_rebellion_004_1674e17924 (sha256:1674e1792418e05fc026d257738a7b4811ffbba2e92ebdea229fdd1b1ad167a4) | EVT_0170_rebellion_003_80fc8955a2 (sha256:80fc8955a248f687d5ada7fc1e69efe2606344b20baf6e82ead527c646532477)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 15 compromise events touching 9 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=18 | defending_factions=ai_warlord, elari_ascendancy, galactic_union, outer_colonies, pmc_syndicate, tharaxian_nomads, velar_imperium, vorran_clans, zyphari_compact | event_type_counts INTELLIGENCE_COMPROMISE=15 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0170_intelligence_007_af03455f96 (sha256:af03455f96f7d6159682f85c8324d588fc735d7ca7f779b7145f8d80a2b002b0) | EVT_0170_intelligence_004_09c5378e8b (sha256:09c5378e8b9c0212d8727cdcd08c40d176adeed20a01a2becd47a12404f0cff4) | EVT_0170_intelligence_009_726f1d13da (sha256:726f1d13da232bab43fba04a9e17113f024eb4119fed9f13a18c6b288e1a5b82) | EVT_0170_intelligence_015_74b84a1510 (sha256:74b84a151065558e6c293e1d294fd52bf77fdd90d8f19d7e925e6ba261bd85cc) | EVT_0170_intelligence_014_be52e52325 (sha256:be52e52325c62ec3a8e40a752f0b639ccb4f506d158245314c5cc4eae3bc4fe6)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`

## Event Spotlights
- `EVT_0170_population_001_9b7b88e836` galactic_union refugee stress=0.574 refugee_population=1.513 (type=REFUGEE_CRISIS, payload=sha256:9b7b88e8365b6e44808f54b8c7e94cd5697961e21d779e77d334596afc04d96f)
- `EVT_0170_rebellion_005_e21fad4f24` kaelar_orders civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:e21fad4f24ec120e7bbbdd42051d91f40393605d7e159d918d48b9841e119589)
- `EVT_0170_rebellion_002_e24a8aed06` ai_warlord civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:e24a8aed06f4d79f4ebaa599ea0dd9e931b7bd772995af24c46f311426b2f8fd)
- `EVT_0170_rebellion_006_71ee592b91` kaelar_orders fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:71ee592b9151c64013aa6dd2a48f1cb35b3ecf9bfbc479e1d0414b2ec55d7d15)
- `EVT_0170_rebellion_004_1674e17924` separatist_confed fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:1674e1792418e05fc026d257738a7b4811ffbba2e92ebdea229fdd1b1ad167a4)

## Deterministic Samples
- `EVT_0170_rebellion_005_e21fad4f24` kaelar_orders civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:e21fad4f24ec120e7bbbdd42051d91f40393605d7e159d918d48b9841e119589)
- `EVT_0170_population_009_d3b871b5e2` elari_ascendancy -> outer_colonies migration magnitude=0.0145 (type=POPULATION_MIGRATION, payload=sha256:d3b871b5e2d6f2bbad004327aa811e6f2cccddee982bda11dc1c1089be05ed27)
- `EVT_0170_rebellion_001_62ceb6ccb4` galactic_union fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:62ceb6ccb4a11a13033d5dfd303b566d4509e478dc8f523b60b5c69e712b3aff)

## Drift From Prior Run
- Stability delta: `+0.001219`
- Risk delta: `-0.000870`
- Prior summary: `Turn 169: stability=0.357, risk=0.651, v3_events=41`

## Next Step
- Next automation run should resume from turn `170` and advance one additional turn.
