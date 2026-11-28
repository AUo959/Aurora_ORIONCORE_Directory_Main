# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-19T17:05:33.804803-04:00`
- Generated at (UTC): `2026-03-19T21:05:33.804803+00:00`
- Seed: `42`
- Previous turn: `178`
- Current turn: `179`
- Snapshot path: `/sessions/beautiful-great-feynman/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/sessions/beautiful-great-feynman/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `6634`
- Ledger checkpoint hash: `sha256:78f21c5640fce603e87a86dea3570a7441eda6a0a2dfc4456c0bf5f2f5f9384b`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/sessions/beautiful-great-feynman/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260319T210533Z_turn_0179.evidence.json`
- Latest evidence JSON path: `/sessions/beautiful-great-feynman/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 179: stability=0.352, risk=0.656, v3_events=33`
- Stability index: `0.352204`
- Risk index: `0.656007`
- V3 event count: `33`
- Turn event atoms: `33`

## Component Metrics
- Avg population stability: `0.083398`
- Avg leader legitimacy: `0.305857`
- Avg trust: `0.525029`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `-0.000398`
- 3-turn risk slope: `0.000504`
- 6-turn stability volatility: `0.002029`
- 6-turn risk volatility: `0.001864`
- 6-turn mean event count: `38.666667`

## Alerts
- [high] RISK_HIGH: `Risk index 0.656 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.352 is below threshold 0.480.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`

## L2 Narrative
The observable turn was dominated by intelligence activity (13 of 33 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Named Operational Context
- Named actors: `none`
- Named organizations: `none`
- Named locations: `none`
- Mobile assets: `none`
- Logistics hotspots: `none`
- Pressure hotspots: `none`

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 179: population accounted for 11/33 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=11 intelligence=13 rebellion=8 technology=1 | event_type_counts POPULATION_MIGRATION=7 REFUGEE_CRISIS=4`
- Event refs: `EVT_0179_population_001_bcc95a7e00 (sha256:bcc95a7e0088dc8a00a4557bedf460a36c94eb072870e7fc1bc9e83f0e5433c2) | EVT_0179_population_003_1aa57bd625 (sha256:1aa57bd625a5f5736bb9b2d0ced29c1165a69a2089cc21c4abddc04d60f88f45) | EVT_0179_population_002_619e8bacc3 (sha256:619e8bacc3f63ec8a18055e5fcae827bfed17bb177e6cd2af75fd98a6975e639) | EVT_0179_population_004_411b791580 (sha256:411b79158068ae058baa2c1dfc22917dd4e8f6d17897def5e602827469ee058a) | EVT_0179_population_008_ec17fb9c1e (sha256:ec17fb9c1e8e1750e173bdf22c2c3540685077a45035dc7237b61f7c17037c98)`
- Falsifier: `This claim is false if recomputing turn 179 from ledger checkpoint sha256:78f21c5640fce603e87a86dea3570a7441eda6a0a2dfc4456c0bf5f2f5f9384b yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, galactic_union, kaelar_orders, separatist_confed.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.420, galactic_union territory=0.800 support=0.408, kaelar_orders territory=0.800 support=0.424, separatist_confed territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=3 STATE_FRAGMENTATION=4`
- Event refs: `EVT_0179_rebellion_005_8084d75e18 (sha256:8084d75e183d7c690b8f40b4676423ea0f52bc7f92348c6b56633650577bef7e) | EVT_0179_rebellion_003_4e8d4d0886 (sha256:4e8d4d0886930f1a6ae75765e1f2d480f33cffd29d2eb50ca697cf17f190bf1b) | EVT_0179_rebellion_001_a4b5fd1643 (sha256:a4b5fd1643aac5fd925b6b9dbe398586519e8c79690da5caffaa1c6538a89005) | EVT_0179_rebellion_007_2d9ccd489c (sha256:2d9ccd489c502ca4439aa9f6fbb91539a80c013776e8d3fd0fcf0daa9c83d293) | EVT_0179_rebellion_006_af775743dd (sha256:af775743dd999b063c0a5266ba0721ffd2af55468c521f605cf040b80c6146a4)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 10 compromise events touching 8 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=13 | defending_factions=ai_warlord, crimson_pact, elari_ascendancy, pmc_syndicate, prime_construct, tharaxian_nomads, velar_imperium, zyphari_compact | event_type_counts INTELLIGENCE_COMPROMISE=10 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0179_intelligence_004_bb2e155d95 (sha256:bb2e155d9538b24e698d568b12fbee1b6bd98d682f305ef6dd6b088fc675bb96) | EVT_0179_intelligence_003_86d3072563 (sha256:86d30725639924f98dc9859ef8dc33635c5be77f6693f232b64984bfb2fb59e1) | EVT_0179_intelligence_009_8f71bbcd9e (sha256:8f71bbcd9eae13b4ecf87676d5d8b41b2aa1d9560ec319a83333208a3b77bb24) | EVT_0179_intelligence_008_ce90a1188d (sha256:ce90a1188d9458fa13ab9ef6ca7e18d93a19b4ce513dcb246a053f099edea267) | EVT_0179_intelligence_001_b95cc64bfb (sha256:b95cc64bfb07b11841d8545f2813824380a84bd785b900ca4b9012e0b3f96eae)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 1 diffusion events against 32 non-technology events.`
- Evidence: `phase_count technology=1 | event_type_count TECH_DIFFUSION=1`
- Event refs: `EVT_0179_technology_001_c20074bb6a (sha256:c20074bb6aca9f59f54bd757bf1880848240654aaf5c277aa5b5145fdf924492)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0179_population_001_bcc95a7e00` galactic_union refugee stress=0.579 refugee_population=1.513 (type=REFUGEE_CRISIS, payload=sha256:bcc95a7e0088dc8a00a4557bedf460a36c94eb072870e7fc1bc9e83f0e5433c2)
- `EVT_0179_rebellion_005_8084d75e18` separatist_confed civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:8084d75e183d7c690b8f40b4676423ea0f52bc7f92348c6b56633650577bef7e)
- `EVT_0179_rebellion_003_4e8d4d0886` ai_warlord civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:4e8d4d0886930f1a6ae75765e1f2d480f33cffd29d2eb50ca697cf17f190bf1b)
- `EVT_0179_rebellion_001_a4b5fd1643` galactic_union civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:a4b5fd1643aac5fd925b6b9dbe398586519e8c79690da5caffaa1c6538a89005)
- `EVT_0179_rebellion_007_2d9ccd489c` kaelar_orders fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:2d9ccd489c502ca4439aa9f6fbb91539a80c013776e8d3fd0fcf0daa9c83d293)

## Deterministic Samples
- `EVT_0179_population_010_46f5ca20ed` crimson_pact -> elari_ascendancy migration magnitude=0.0054 (type=POPULATION_MIGRATION, payload=sha256:46f5ca20ed2eeb45a3c0322e741db0391fa13cce6d961aaaca0710e415ab149c)
- `EVT_0179_rebellion_008_bda9c6e637` separatist_confed mass conscription trigger=internal_conflict active_insurgencies=1 (type=MASS_CONSCRIPTION, payload=sha256:bda9c6e637df9d7077985782ed61e4da93360da9e1ec7c7b0d02ea0cea39e75d)
- `EVT_0179_intelligence_006_92f79f0f2a` prime_construct compromised by crimson_pact ci_strength=0.220 (type=INTELLIGENCE_COMPROMISE, payload=sha256:92f79f0f2a35343904839f2e4b753a1cf0afaedd1062e1e713852049dfe6ad65)

## Drift From Prior Run
- Stability delta: `-0.001086`
- Risk delta: `+0.001025`
- Prior summary: `Turn 178: stability=0.353, risk=0.655, v3_events=40`

## Next Step
- Next automation run should resume from turn `179` and advance one additional turn.
