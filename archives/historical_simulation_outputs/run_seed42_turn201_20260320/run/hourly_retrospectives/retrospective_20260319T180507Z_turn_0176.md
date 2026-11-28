# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-19T14:05:07.400480-04:00`
- Generated at (UTC): `2026-03-19T18:05:07.400480+00:00`
- Seed: `42`
- Previous turn: `175`
- Current turn: `176`
- Snapshot path: `/sessions/upbeat-funny-pasteur/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/sessions/upbeat-funny-pasteur/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `6516`
- Ledger checkpoint hash: `sha256:29d4e88a03989ac3d5efe47713013368c4a66c35ec20ae4fc4dbe5ea287017e6`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/sessions/upbeat-funny-pasteur/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260319T180507Z_turn_0176.evidence.json`
- Latest evidence JSON path: `/sessions/upbeat-funny-pasteur/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 176: stability=0.358, risk=0.651, v3_events=35`
- Stability index: `0.357604`
- Risk index: `0.651269`
- V3 event count: `35`
- Turn event atoms: `35`

## Component Metrics
- Avg population stability: `0.087630`
- Avg leader legitimacy: `0.318095`
- Avg trust: `0.526018`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `0.002802`
- 3-turn risk slope: `-0.002866`
- 6-turn stability volatility: `0.002278`
- 6-turn risk volatility: `0.002044`
- 6-turn mean event count: `38.833333`

## Alerts
- [high] RISK_HIGH: `Risk index 0.651 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.358 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 35 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`

## L2 Narrative
The observable turn was dominated by population activity (19 of 35 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress.

## Named Operational Context
- Named actors: `none`
- Named organizations: `none`
- Named locations: `none`
- Mobile assets: `none`
- Logistics hotspots: `none`
- Pressure hotspots: `none`

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 176: population accounted for 19/35 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=19 intelligence=9 rebellion=7 technology=0 | event_type_counts POPULATION_MIGRATION=17 REFUGEE_CRISIS=2`
- Event refs: `EVT_0176_population_001_1671199055 (sha256:167119905582c6cdb9f062c6a508f2e6851f7154bc24a018497a3504b77e5add) | EVT_0176_population_002_0289ac43d0 (sha256:0289ac43d0a6035a328553404117cb6e94fa755641e1d528fff5f943f18c9158) | EVT_0176_population_003_f710918ab5 (sha256:f710918ab5602dde534a8135ab5d4d07b82239f1a7e2d4ff5bef816f52733a38) | EVT_0176_population_017_3f7e7e2f56 (sha256:3f7e7e2f56e82de6a01b62d1dc958de0fcc820bd456523a8ff9ae469eb3c488d) | EVT_0176_population_008_509eee6938 (sha256:509eee693832a88644c7aaf280700ab75d89f89fa0354f8a75095ffe19dc1050)`
- Falsifier: `This claim is false if recomputing turn 176 from ledger checkpoint sha256:29d4e88a03989ac3d5efe47713013368c4a66c35ec20ae4fc4dbe5ea287017e6 yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, galactic_union, kaelar_orders, separatist_confed.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.420, galactic_union territory=0.800 support=0.408, kaelar_orders territory=0.800 support=0.424, separatist_confed territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=3 STATE_FRAGMENTATION=4`
- Event refs: `EVT_0176_rebellion_006_25555fd493 (sha256:25555fd493a1616829a00f5e2b60f1e090c5817e6fd15d6106f1ec4d1ea4dc1c) | EVT_0176_rebellion_004_f8f3455ad1 (sha256:f8f3455ad1ac9407b8cf5788034d2bdf9a7e8fb533a8920869cecedcb232c2fe) | EVT_0176_rebellion_001_324b177ff7 (sha256:324b177ff72e842f7c04e4f03c2c73824f55f2941dc79d6c8875e29aa9639911) | EVT_0176_rebellion_007_0b9e4600a8 (sha256:0b9e4600a8a864065a98efd845a59d694f18a10a9da7fcc03a60de990d1b29b2) | EVT_0176_rebellion_005_c5f9bb73fa (sha256:c5f9bb73faf220fa0e9d89d6bb7d78392d6c8d595e9f91380bb8896dd2b8b88a)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 6 compromise events touching 4 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=9 | defending_factions=galactic_union, pmc_syndicate, prime_construct, tharaxian_nomads | event_type_counts INTELLIGENCE_COMPROMISE=6 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0176_intelligence_004_45c14fce66 (sha256:45c14fce66022ad4bfe5eff83ed66a7fd95b364d67adda750e937056323f42d4) | EVT_0176_intelligence_003_0f0c34282f (sha256:0f0c34282fb5d91d2759aaea7dd9a801d3e889e97351d284b2b9772df17dac36) | EVT_0176_intelligence_005_8aa0787ce3 (sha256:8aa0787ce3bd8fc77fa5292d3f5f11844da62670254c953f441a073baf33b659) | EVT_0176_intelligence_006_41449519dc (sha256:41449519dc197cdfa447d04a85c2a0a8027453209741f2c3032d65b05bef4b9c) | EVT_0176_intelligence_002_d831c5d53d (sha256:d831c5d53d48119c4cb198e5b3e1de4c7c3257c59a64918e61c9bd14d8cf5bc3)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`

## Event Spotlights
- `EVT_0176_population_001_1671199055` galactic_union refugee stress=0.579 refugee_population=1.513 (type=REFUGEE_CRISIS, payload=sha256:167119905582c6cdb9f062c6a508f2e6851f7154bc24a018497a3504b77e5add)
- `EVT_0176_rebellion_006_25555fd493` kaelar_orders civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:25555fd493a1616829a00f5e2b60f1e090c5817e6fd15d6106f1ec4d1ea4dc1c)
- `EVT_0176_rebellion_004_f8f3455ad1` separatist_confed civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:f8f3455ad1ac9407b8cf5788034d2bdf9a7e8fb533a8920869cecedcb232c2fe)
- `EVT_0176_rebellion_001_324b177ff7` galactic_union civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:324b177ff72e842f7c04e4f03c2c73824f55f2941dc79d6c8875e29aa9639911)
- `EVT_0176_rebellion_007_0b9e4600a8` kaelar_orders fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:0b9e4600a8a864065a98efd845a59d694f18a10a9da7fcc03a60de990d1b29b2)

## Deterministic Samples
- `EVT_0176_rebellion_001_324b177ff7` galactic_union civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:324b177ff72e842f7c04e4f03c2c73824f55f2941dc79d6c8875e29aa9639911)
- `EVT_0176_rebellion_006_25555fd493` kaelar_orders civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:25555fd493a1616829a00f5e2b60f1e090c5817e6fd15d6106f1ec4d1ea4dc1c)
- `EVT_0176_population_008_509eee6938` tharaxian_nomads -> outer_colonies migration magnitude=0.0146 (type=POPULATION_MIGRATION, payload=sha256:509eee693832a88644c7aaf280700ab75d89f89fa0354f8a75095ffe19dc1050)

## Drift From Prior Run
- Stability delta: `+0.004049`
- Risk delta: `-0.003456`
- Prior summary: `Turn 175: stability=0.354, risk=0.655, v3_events=39`

## Next Step
- Next automation run should resume from turn `176` and advance one additional turn.
