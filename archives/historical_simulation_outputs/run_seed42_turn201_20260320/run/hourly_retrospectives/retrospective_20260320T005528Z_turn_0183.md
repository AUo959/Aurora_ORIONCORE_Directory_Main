# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-19T20:55:28.887534-04:00`
- Generated at (UTC): `2026-03-20T00:55:28.887534+00:00`
- Seed: `42`
- Previous turn: `182`
- Current turn: `183`
- Snapshot path: `/sessions/friendly-awesome-darwin/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/sessions/friendly-awesome-darwin/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `6787`
- Ledger checkpoint hash: `sha256:553908f58d9dce5e9932375b2073e498688569f75dc0ec490f4f159eea7f351f`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/sessions/friendly-awesome-darwin/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260320T005528Z_turn_0183.evidence.json`
- Latest evidence JSON path: `/sessions/friendly-awesome-darwin/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 183: stability=0.357, risk=0.652, v3_events=35`
- Stability index: `0.356935`
- Risk index: `0.651561`
- V3 event count: `35`
- Turn event atoms: `35`

## Component Metrics
- Avg population stability: `0.092129`
- Avg leader legitimacy: `0.310857`
- Avg trust: `0.525731`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `0.000467`
- 3-turn risk slope: `-0.000219`
- 6-turn stability volatility: `0.001941`
- 6-turn risk volatility: `0.001873`
- 6-turn mean event count: `37.666667`

## Alerts
- [high] RISK_HIGH: `Risk index 0.652 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.357 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 35 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`

## L2 Narrative
The observable turn was dominated by intelligence activity (14 of 35 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Named Operational Context
- Named actors: `Nemesis Prime (AI-Warlord Leviathan Dreadnought), Omega-Veil, Sovereign Nexus, Admiral Selene Arcturus, Captain Alric Tann`
- Named organizations: `Galactic Union, Interceptor Squads, Office of Strategic Diplomacy, Tactical Enforcement Officers, The Black Hand`
- Named locations: `GU-CORE-01, GU-FRONT-01, GU-LOG-01, VEL-BORDER-01, VEL-CORE-01`
- Mobile assets: `Nemesis Prime, G.U.S. Judicator Prime, G.U.S. Umbra Stalker, G.U.S. Iron Vow, G.U.S. Resolute Bastion`
- Logistics hotspots: `GU-FRONT-01, GU-LOG-01, Vel-Surak`
- Pressure hotspots: `GU-FRONT-01`

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 183: population accounted for 13/35 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=13 intelligence=14 rebellion=7 technology=1 | event_type_counts POPULATION_MIGRATION=11 REFUGEE_CRISIS=2`
- Event refs: `EVT_0183_population_001_d8dd232b76 (sha256:d8dd232b76806e8ad3f7de77eab38fbd581aedb1c20f6c92a4ae91ebaab2076b) | EVT_0183_population_002_d4a2799ffe (sha256:d4a2799ffeaba4925ab9a595e8bf7757fe8cdde255df029a9878812850363528) | EVT_0183_population_005_d0603fbaf0 (sha256:d0603fbaf022eed70b810e706f9f0fc81b14d59a5c3b81a57206273afe022a4d) | EVT_0183_population_006_95f963b918 (sha256:95f963b91898ee7f5d77a80110e019eb7f66efeb7d773a8ee49f02369db85797) | EVT_0183_population_012_f30592aaf5 (sha256:f30592aaf5be2eb5208383efc4d3f748cb6f34f93aceaba7384def16cb373d8c)`
- Falsifier: `This claim is false if recomputing turn 183 from ledger checkpoint sha256:553908f58d9dce5e9932375b2073e498688569f75dc0ec490f4f159eea7f351f yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, galactic_union, kaelar_orders, separatist_confed.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.420, galactic_union territory=0.800 support=0.408, kaelar_orders territory=0.800 support=0.424, separatist_confed territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=2 STATE_FRAGMENTATION=3`
- Event refs: `EVT_0183_rebellion_005_013e27af83 (sha256:013e27af83d910f91c853ea5081483b069405f602c65553c3fa7b2fd7f4768c8) | EVT_0183_rebellion_001_0cf234c7c6 (sha256:0cf234c7c69b55d2365ff387cc70172b9bc3fdcca6cfe7aab0ac48c06ae6082c) | EVT_0183_rebellion_004_ecfc22272a (sha256:ecfc22272a89f18dd156550cd25afbbcd29d7548a772bcb31b3ea9830d20b877) | EVT_0183_rebellion_003_53c942d9d8 (sha256:53c942d9d8780486912846118761bb9b8bbd3392183b3ea033218bac5954e50c) | EVT_0183_rebellion_002_dc20755629 (sha256:dc20755629084ded14868e74bebda27670d0b7f0539d7db3d81b397bcde2da75)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 11 compromise events touching 9 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=14 | defending_factions=ai_warlord, crimson_pact, galactic_union, outer_colonies, prime_construct, tharaxian_nomads, velar_imperium, vorran_clans, zyphari_compact | event_type_counts INTELLIGENCE_COMPROMISE=11 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0183_intelligence_004_a0bc959069 (sha256:a0bc959069254dc19b7e597d3a828c38e29c65d4e7fdf52f34f5b24c6f7007dc) | EVT_0183_intelligence_011_b8eafd4d7f (sha256:b8eafd4d7f48009348d7805b8961bf918ccc22315c340c6887d7e9880074c8db) | EVT_0183_intelligence_009_b2b7d8b9b9 (sha256:b2b7d8b9b9f6d5abb88fff680c9bff9125b4af1b7c94c48a0d14ee4aafba6633) | EVT_0183_intelligence_005_95023fb4e1 (sha256:95023fb4e1504207c727fbfb311cb2f09224a06b02c8fda40c435af522d7fcfc) | EVT_0183_intelligence_003_33f7d73ff8 (sha256:33f7d73ff8335d37b02b5584bc1abaa73b684e6ed7615cd3fe3e1187022b18cd)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 1 diffusion events against 34 non-technology events.`
- Evidence: `phase_count technology=1 | event_type_count TECH_DIFFUSION=1`
- Event refs: `EVT_0183_technology_001_d03abf78d4 (sha256:d03abf78d4fbcdd283f88a6b9cded3ae5d000ec85831d33409d2d2f41997b122)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0183_population_001_d8dd232b76` galactic_union refugee stress=0.579 refugee_population=1.513 (type=REFUGEE_CRISIS, payload=sha256:d8dd232b76806e8ad3f7de77eab38fbd581aedb1c20f6c92a4ae91ebaab2076b)
- `EVT_0183_rebellion_005_013e27af83` kaelar_orders civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:013e27af83d910f91c853ea5081483b069405f602c65553c3fa7b2fd7f4768c8)
- `EVT_0183_rebellion_001_0cf234c7c6` galactic_union civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:0cf234c7c69b55d2365ff387cc70172b9bc3fdcca6cfe7aab0ac48c06ae6082c)
- `EVT_0183_rebellion_004_ecfc22272a` separatist_confed fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:ecfc22272a89f18dd156550cd25afbbcd29d7548a772bcb31b3ea9830d20b877)
- `EVT_0183_rebellion_003_53c942d9d8` ai_warlord fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:53c942d9d8780486912846118761bb9b8bbd3392183b3ea033218bac5954e50c)

## Deterministic Samples
- `EVT_0183_intelligence_002_d0ebc68c1f` velar_imperium compromised by zyphari_compact ci_strength=0.218 (type=INTELLIGENCE_COMPROMISE, payload=sha256:d0ebc68c1fdec445aa405732b0b6d9bf5741cbfad64f5e30cb6510a603c908af)
- `EVT_0183_population_008_e57708f4f5` separatist_confed -> zyphari_compact migration magnitude=0.0058 (type=POPULATION_MIGRATION, payload=sha256:e57708f4f5344aad6b7cce7e2b37374384ca92e007e6b8c42d31fd0ed896c6cf)
- `EVT_0183_intelligence_008_2ce118fb4b` tharaxian_nomads compromised by pmc_syndicate ci_strength=0.219 (type=INTELLIGENCE_COMPROMISE, payload=sha256:2ce118fb4b4721366040137fcb732154b4ca990633a4dc2b940ba02fd42b5056)

## Drift From Prior Run
- Stability delta: `-0.000127`
- Risk delta: `+0.000253`
- Prior summary: `Turn 182: stability=0.357, risk=0.651, v3_events=39`

## Next Step
- Next automation run should resume from turn `183` and advance one additional turn.
