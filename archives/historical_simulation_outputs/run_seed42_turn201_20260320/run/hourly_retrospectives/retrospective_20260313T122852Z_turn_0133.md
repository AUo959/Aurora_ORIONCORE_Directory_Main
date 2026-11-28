# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-13T08:28:52.152085-04:00`
- Generated at (UTC): `2026-03-13T12:28:52.152085+00:00`
- Seed: `42`
- Previous turn: `132`
- Current turn: `133`
- Snapshot path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `4834`
- Ledger checkpoint hash: `sha256:47fbee217886714a6f365ea4d5b70f0b84eaf1ff5e8d585e286fad30ab92d95c`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260313T122852Z_turn_0133.evidence.json`
- Latest evidence JSON path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 133: stability=0.345, risk=0.664, v3_events=44`
- Stability index: `0.344658`
- Risk index: `0.663766`
- V3 event count: `44`
- Turn event atoms: `44`

## Component Metrics
- Avg population stability: `0.059741`
- Avg leader legitimacy: `0.299286`
- Avg trust: `0.535851`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `-0.002671`
- 3-turn risk slope: `0.002383`
- 6-turn stability volatility: `0.002006`
- 6-turn risk volatility: `0.001723`
- 6-turn mean event count: `42.166667`

## Alerts
- [high] RISK_HIGH: `Risk index 0.664 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.345 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 44 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`
- [medium] STABILITY_DOWNTREND_3: `3-turn stability slope -0.0027 is below -0.0025.`

## L2 Narrative
The observable turn was dominated by population activity (17 of 44 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 133: population accounted for 17/44 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=17 intelligence=17 rebellion=7 technology=3 | event_type_counts POPULATION_MIGRATION=13 REFUGEE_CRISIS=4`
- Event refs: `EVT_0133_population_001_ee3f3261cb (sha256:ee3f3261cb4a76510bd92d2839fc06b3392dc3566902076ad51ef9379ccd8a00) | EVT_0133_population_002_7839a235a8 (sha256:7839a235a81d7b52e3b2d6305b20b70ab789cb4a3f34164f86cf521021b52958) | EVT_0133_population_003_f140d33fad (sha256:f140d33fad7df79b801465118aee2139a3f5aea40b05f80f68f43ff4cad05fd7) | EVT_0133_population_004_eb511fef14 (sha256:eb511fef14ed8e5ef375ea6018cfb71d2cde09162695557475b4a7ba13a3a0de) | EVT_0133_population_007_2fe232717b (sha256:2fe232717b33091a732450ed8f711b413e43e4f73fd75c62af385517d4797872)`
- Falsifier: `This claim is false if recomputing turn 133 from ledger checkpoint sha256:47fbee217886714a6f365ea4d5b70f0b84eaf1ff5e8d585e286fad30ab92d95c yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, elari_ascendancy, galactic_union, outer_colonies.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.432, elari_ascendancy territory=0.800 support=0.359, galactic_union territory=0.800 support=0.358, outer_colonies territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=2 STATE_FRAGMENTATION=3`
- Event refs: `EVT_0133_rebellion_005_5cd672130e (sha256:5cd672130e17b1c6579336737bd00c2cabf5cfe266d935a11e5a04a6991639af) | EVT_0133_rebellion_002_2754677471 (sha256:2754677471ccdcaea607b703a10f34ca176daef2244b892f6213a8f6102b9716) | EVT_0133_rebellion_006_b11b48040a (sha256:b11b48040aa37f7a71fe0a77b8e98493038225bde7e5f23b1de4855674fc0bf4) | EVT_0133_rebellion_003_1b044a0a7f (sha256:1b044a0a7f74ec5cc74b2c520eacc42b441bb472c117faf177c5d2aae8eff0c1) | EVT_0133_rebellion_001_3066999232 (sha256:3066999232af269846eb07369d32798e815081dfe1f30a9f16bb4ba3949ca66f)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 14 compromise events touching 10 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=17 | defending_factions=ai_warlord, crimson_pact, elari_ascendancy, galactic_union, kaelar_orders, prime_construct, separatist_confed, tharaxian_nomads, velar_imperium, vorran_clans | event_type_counts INTELLIGENCE_COMPROMISE=14 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0133_intelligence_010_093337665b (sha256:093337665b784014a96cc1ac841f3e39e2ba127d90d846d5be58488d32230aec) | EVT_0133_intelligence_013_405b6c7fc4 (sha256:405b6c7fc4395101b223dcfada5f2bdc29b3e0890ea12230cdbe54f0c223ac89) | EVT_0133_intelligence_014_baab60de8c (sha256:baab60de8cd05e6eafa29ad0f0ef0c14988e9b2609cf30bf7d5ba1e04297f0a4) | EVT_0133_intelligence_009_ef2b17689b (sha256:ef2b17689b494a569ce5e306b5f0d7e87132dfa0e62288cf5b60d11793044e21) | EVT_0133_intelligence_007_f99801e235 (sha256:f99801e235ff249ce12ed74bc0cd5c8c5b99e6b944945a2613398c2f6e8e7e38)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 3 diffusion events against 41 non-technology events.`
- Evidence: `phase_count technology=3 | event_type_count TECH_DIFFUSION=3`
- Event refs: `EVT_0133_technology_003_2cb86a5de6 (sha256:2cb86a5de67844fe3473aa7649af259e44d8a6a0abc78d8c6672084118bf51bb) | EVT_0133_technology_002_9731e2d484 (sha256:9731e2d4843189bd601f6e34065d8fa2a8f609affa60053c88b3cd298ec1bb75) | EVT_0133_technology_001_603880b794 (sha256:603880b794f16cb5c1c086b1f9484597a5702bc9b6221bb7718773fdcbaeea08)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0133_rebellion_004_a51da13943` SEPARATIST_DECLARATION (type=SEPARATIST_DECLARATION, payload=sha256:a51da139436fed0219aa6c03dc46565fdbc571fc037444501ddb4e32750376ce)
- `EVT_0133_rebellion_005_5cd672130e` elari_ascendancy civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:5cd672130e17b1c6579336737bd00c2cabf5cfe266d935a11e5a04a6991639af)
- `EVT_0133_rebellion_002_2754677471` galactic_union civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:2754677471ccdcaea607b703a10f34ca176daef2244b892f6213a8f6102b9716)
- `EVT_0133_population_001_ee3f3261cb` galactic_union refugee stress=0.477 refugee_population=0.894 (type=REFUGEE_CRISIS, payload=sha256:ee3f3261cb4a76510bd92d2839fc06b3392dc3566902076ad51ef9379ccd8a00)
- `EVT_0133_rebellion_006_b11b48040a` elari_ascendancy fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:b11b48040aa37f7a71fe0a77b8e98493038225bde7e5f23b1de4855674fc0bf4)

## Deterministic Samples
- `EVT_0133_intelligence_002_894f7f71f2` velar_imperium compromised by prime_construct ci_strength=0.218 (type=INTELLIGENCE_COMPROMISE, payload=sha256:894f7f71f25db88b56745232a57db8df61e7a452a5e5c5e90108e6e77e27129b)
- `EVT_0133_intelligence_017_98ea4aaf4e` ai_warlord surveillance=totalitarian legitimacy_penalty=-0.025 (type=SURVEILLANCE_EXPANSION, payload=sha256:98ea4aaf4e810cf1f7aea7b143e1d6629ade53fbd39396ce6deacac81b51be46)
- `EVT_0133_intelligence_008_23e0e14300` tharaxian_nomads compromised by velar_imperium ci_strength=0.219 (type=INTELLIGENCE_COMPROMISE, payload=sha256:23e0e14300660ba84a2fe26f897f56bd4be93ce90ac6c9bf76d3f3f488d21147)

## Drift From Prior Run
- Stability delta: `-0.001683`
- Risk delta: `+0.001808`
- Prior summary: `Turn 132: stability=0.346, risk=0.662, v3_events=47`

## Next Step
- Next automation run should resume from turn `133` and advance one additional turn.
