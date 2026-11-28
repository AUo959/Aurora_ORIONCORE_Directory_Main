# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-13T23:42:57.210445-04:00`
- Generated at (UTC): `2026-03-14T03:42:57.210445+00:00`
- Seed: `42`
- Previous turn: `144`
- Current turn: `145`
- Snapshot path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `5338`
- Ledger checkpoint hash: `sha256:284c357eee38cd3a168b7e3d245c92bad4c85e92c7c1d15d60a2790fc18346e8`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260314T034257Z_turn_0145.evidence.json`
- Latest evidence JSON path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 145: stability=0.348, risk=0.661, v3_events=48`
- Stability index: `0.347637`
- Risk index: `0.660615`
- V3 event count: `48`
- Turn event atoms: `48`

## Component Metrics
- Avg population stability: `0.071278`
- Avg leader legitimacy: `0.295238`
- Avg trust: `0.536474`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `-0.003181`
- 3-turn risk slope: `0.002808`
- 6-turn stability volatility: `0.003930`
- 6-turn risk volatility: `0.003545`
- 6-turn mean event count: `45.833333`

## Alerts
- [high] RISK_HIGH: `Risk index 0.661 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.348 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 48 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`
- [medium] RISK_UPTREND_3: `3-turn risk slope +0.0028 exceeds +0.0025.`
- [medium] STABILITY_DOWNTREND_3: `3-turn stability slope -0.0032 is below -0.0025.`

## L2 Narrative
The observable turn was dominated by population activity (21 of 48 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress.

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 145: population accounted for 21/48 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=21 intelligence=17 rebellion=10 technology=0 | event_type_counts POPULATION_MIGRATION=18 REFUGEE_CRISIS=3`
- Event refs: `EVT_0145_population_001_0ac10ddd08 (sha256:0ac10ddd0816cc7a325eacd78427f170c3cde36374b19077081e27cfb94d2b02) | EVT_0145_population_002_29ae662ed9 (sha256:29ae662ed96c1377761bc82bed6ece414ba221d05cc1dd3b6bb79b272543c3cf) | EVT_0145_population_003_7b10b32557 (sha256:7b10b325579c2afc9cbf6092d40661e4d466492f0c21991348c95f35152fb14e) | EVT_0145_population_012_5f6e0eadff (sha256:5f6e0eadffdc1c25c89ca475f8461ec459c5fd6ac051dc2eb436a68d280001ea) | EVT_0145_population_011_d73f1b8215 (sha256:d73f1b821510d1aa91fa11808125504f6d334e637b7a0cd3aa9d50baa5b21b9c)`
- Falsifier: `This claim is false if recomputing turn 145 from ledger checkpoint sha256:284c357eee38cd3a168b7e3d245c92bad4c85e92c7c1d15d60a2790fc18346e8 yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, elari_ascendancy, galactic_union, outer_colonies.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.432, elari_ascendancy territory=0.800 support=0.359, galactic_union territory=0.800 support=0.358, outer_colonies territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=2 STATE_FRAGMENTATION=4`
- Event refs: `EVT_0145_rebellion_003_b062154460 (sha256:b062154460131c5eab9c5826a1b91b7dfd336e74968ab65404fcf8004b35fa15) | EVT_0145_rebellion_001_4288e92637 (sha256:4288e9263732b0042140c189830d291e90a7f5aabe87a39ac5c67391506eb2b9) | EVT_0145_rebellion_006_0db9ac3401 (sha256:0db9ac34018c683333f37906eb9460b89b8a3bc17aee9793325f1dc116c5646a) | EVT_0145_rebellion_005_7338a6657e (sha256:7338a6657eadfc8684dbd236f04c578b64331776bd24b8757d6e0af317725d28) | EVT_0145_rebellion_004_19014d841e (sha256:19014d841e486ab4b1c70680ebc9986c2500f5ae234eb2d6470b526cf8b6cf03)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 14 compromise events touching 9 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=17 | defending_factions=crimson_pact, elari_ascendancy, kaelar_orders, outer_colonies, pmc_syndicate, prime_construct, velar_imperium, vorran_clans, zyphari_compact | event_type_counts INTELLIGENCE_COMPROMISE=14 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0145_intelligence_005_95cae4a9f3 (sha256:95cae4a9f307ebad139ccb5a48e96762411d471d4bb9c717d54f2cb96529a6aa) | EVT_0145_intelligence_003_6ecc8153fb (sha256:6ecc8153fb57c3231e28d76bc49a8e6b653db7dcf616114d59c54d8404b6d581) | EVT_0145_intelligence_009_f9bf17033f (sha256:f9bf17033ffcc429e8e2a952e0890a91fa3c0d90082d9b72cbaac445e3647b3c) | EVT_0145_intelligence_012_bb196eb027 (sha256:bb196eb02777ea8468e86af0f39c7b71b0be31766d1525e1eed413e2687862dd) | EVT_0145_intelligence_008_20b2185cd9 (sha256:20b2185cd9fe12f8de1e80694906ecd02353f3be39de1e482798a3830ec609a8)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`

## Event Spotlights
- `EVT_0145_rebellion_003_b062154460` galactic_union civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:b062154460131c5eab9c5826a1b91b7dfd336e74968ab65404fcf8004b35fa15)
- `EVT_0145_rebellion_001_4288e92637` ai_warlord civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:4288e9263732b0042140c189830d291e90a7f5aabe87a39ac5c67391506eb2b9)
- `EVT_0145_population_001_0ac10ddd08` galactic_union refugee stress=0.480 refugee_population=0.894 (type=REFUGEE_CRISIS, payload=sha256:0ac10ddd0816cc7a325eacd78427f170c3cde36374b19077081e27cfb94d2b02)
- `EVT_0145_rebellion_006_0db9ac3401` outer_colonies fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:0db9ac34018c683333f37906eb9460b89b8a3bc17aee9793325f1dc116c5646a)
- `EVT_0145_rebellion_005_7338a6657e` elari_ascendancy fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:7338a6657eadfc8684dbd236f04c578b64331776bd24b8757d6e0af317725d28)

## Deterministic Samples
- `EVT_0145_population_007_42658b6a07` outer_colonies -> velar_imperium migration magnitude=0.0140 (type=POPULATION_MIGRATION, payload=sha256:42658b6a075d83ec4505486e12d470a30f02c9ef30338310d56313c31581d8fa)
- `EVT_0145_intelligence_008_20b2185cd9` kaelar_orders compromised by galactic_union ci_strength=0.216 (type=INTELLIGENCE_COMPROMISE, payload=sha256:20b2185cd9fe12f8de1e80694906ecd02353f3be39de1e482798a3830ec609a8)
- `EVT_0145_population_008_1b0b90c4b2` zyphari_compact -> velar_imperium migration magnitude=0.0111 (type=POPULATION_MIGRATION, payload=sha256:1b0b90c4b2e41df7caeb97e9cde34dc3a682e87fe79eb098abf920d297039fe8)

## Drift From Prior Run
- Stability delta: `-0.002728`
- Risk delta: `+0.002487`
- Prior summary: `Turn 144: stability=0.350, risk=0.658, v3_events=29`

## Next Step
- Next automation run should resume from turn `145` and advance one additional turn.
