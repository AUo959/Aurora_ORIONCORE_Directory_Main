# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-19T21:05:16.381163-04:00`
- Generated at (UTC): `2026-03-20T01:05:16.381163+00:00`
- Seed: `42`
- Previous turn: `183`
- Current turn: `184`
- Snapshot path: `/sessions/awesome-gallant-rubin/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/sessions/awesome-gallant-rubin/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `6816`
- Ledger checkpoint hash: `sha256:91269cf9246872b3895ea9d94cad84e11f0cca59de5bf3aaf220bb660233afa1`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/sessions/awesome-gallant-rubin/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260320T010516Z_turn_0184.evidence.json`
- Latest evidence JSON path: `/sessions/awesome-gallant-rubin/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 184: stability=0.358, risk=0.650, v3_events=29`
- Stability index: `0.358186`
- Risk index: `0.650430`
- V3 event count: `29`
- Turn event atoms: `29`

## Component Metrics
- Avg population stability: `0.093675`
- Avg leader legitimacy: `0.313000`
- Avg trust: `0.525999`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `0.000593`
- 3-turn risk slope: `-0.000285`
- 6-turn stability volatility: `0.001948`
- 6-turn risk volatility: `0.001785`
- 6-turn mean event count: `35.833333`

## Alerts
- [high] RISK_HIGH: `Risk index 0.650 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.358 is below threshold 0.480.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`

## L2 Narrative
The observable turn was dominated by intelligence activity (14 of 29 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Named Operational Context
- Named actors: `Admiral Selene Arcturus, Captain Alric Tann, Chancellor Zylox, Chief Engineer Rhen Kailo, Chief Marshal Vael Saros`
- Named organizations: `Galactic Union, Interceptor Squads, Office of Strategic Diplomacy, Tactical Enforcement Officers, The Black Hand`
- Named locations: `GU-CORE-01, GU-FRONT-01, GU-LOG-01`
- Mobile assets: `G.U.S. Judicator Prime, G.U.S. Umbra Stalker, G.U.S. Iron Vow, G.U.S. Resolute Bastion, G.U.S. Ordinance Swift`
- Logistics hotspots: `GU-FRONT-01, GU-LOG-01`
- Pressure hotspots: `GU-FRONT-01`

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 184: population accounted for 9/29 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=9 intelligence=14 rebellion=5 technology=1 | event_type_counts POPULATION_MIGRATION=8 REFUGEE_CRISIS=1`
- Event refs: `EVT_0184_population_001_23a7099121 (sha256:23a7099121fd106f1854c1f2c3b94a41861f24b65053e1c1184607f0452ddb07) | EVT_0184_population_008_4ac3e7767c (sha256:4ac3e7767c9a90df074710d97ae6465658fab3d9f75f0f662c9a543997e6a17e) | EVT_0184_population_007_5cf84305f6 (sha256:5cf84305f60ac3981c77279276ed15e4294dc33bdddaa4bb960e611c6424f3af) | EVT_0184_population_004_6e0894aace (sha256:6e0894aacec03514b51f51874c7defa9a2f03fdfee5eebda59f2acb3aa50d215) | EVT_0184_population_002_c75d544a3b (sha256:c75d544a3b7a71e223181700305319362bb8bf8fe225fc6a4b0adcb5ebd3b946)`
- Falsifier: `This claim is false if recomputing turn 184 from ledger checkpoint sha256:91269cf9246872b3895ea9d94cad84e11f0cca59de5bf3aaf220bb660233afa1 yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, galactic_union, kaelar_orders, separatist_confed.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.420, galactic_union territory=0.800 support=0.408, kaelar_orders territory=0.800 support=0.424, separatist_confed territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=3 STATE_FRAGMENTATION=2`
- Event refs: `EVT_0184_rebellion_005_65e2aae5cc (sha256:65e2aae5cc8e75ae65de245d2185990c1be94933ad1bc8dd4695a19ac5ebeaf3) | EVT_0184_rebellion_003_ba082d1af3 (sha256:ba082d1af3d0e44a477616de3a848330e86437085bd17187f0d01b0f3f401de1) | EVT_0184_rebellion_001_6a7d1c0642 (sha256:6a7d1c06427ba88e61d7511aaaa5a3cf54ddc0ca72ee1c5c0fa8409e40806752) | EVT_0184_rebellion_004_9a07ae9fa1 (sha256:9a07ae9fa1c1f3547c14b5673fa5fced38c15981bdf279450e88bc07a7e978b8) | EVT_0184_rebellion_002_cf2413c2a2 (sha256:cf2413c2a22fd70e3df4fdefe176ce26548a7547dce3f7886be94af7e0b5ed6b)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 11 compromise events touching 7 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=14 | defending_factions=galactic_union, outer_colonies, pmc_syndicate, prime_construct, separatist_confed, velar_imperium, vorran_clans | event_type_counts INTELLIGENCE_COMPROMISE=11 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0184_intelligence_008_4c40229777 (sha256:4c40229777d3882a915e55d567c5375ca617199554f1f3378538d1fa98cd6e33) | EVT_0184_intelligence_003_365efe1586 (sha256:365efe158691d24b6431f26865074251a33624b96903469a3e898429b03b9ac0) | EVT_0184_intelligence_004_85d9d7fbe5 (sha256:85d9d7fbe50b8efa1b29ef2489eeaaad036c433855be1b4480fda3110dadc421) | EVT_0184_intelligence_006_e483dfc354 (sha256:e483dfc3541a07e319071c30b9baae3cfc53b9d9733fb12e7b93353e4663c47d) | EVT_0184_intelligence_002_de1dcb414e (sha256:de1dcb414e7f7193a61513de8394528c4f1e434462ed8ff4905ed3e4da222875)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 1 diffusion events against 28 non-technology events.`
- Evidence: `phase_count technology=1 | event_type_count TECH_DIFFUSION=1`
- Event refs: `EVT_0184_technology_001_9e0d5a45ec (sha256:9e0d5a45ec80b31055dd1e6c12b5c261287f3e9db892d69a587644f7f193de3a)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0184_population_001_23a7099121` galactic_union refugee stress=0.579 refugee_population=1.513 (type=REFUGEE_CRISIS, payload=sha256:23a7099121fd106f1854c1f2c3b94a41861f24b65053e1c1184607f0452ddb07)
- `EVT_0184_rebellion_005_65e2aae5cc` kaelar_orders civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:65e2aae5cc8e75ae65de245d2185990c1be94933ad1bc8dd4695a19ac5ebeaf3)
- `EVT_0184_rebellion_003_ba082d1af3` ai_warlord civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:ba082d1af3d0e44a477616de3a848330e86437085bd17187f0d01b0f3f401de1)
- `EVT_0184_rebellion_001_6a7d1c0642` galactic_union civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:6a7d1c06427ba88e61d7511aaaa5a3cf54ddc0ca72ee1c5c0fa8409e40806752)
- `EVT_0184_rebellion_004_9a07ae9fa1` ai_warlord fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:9a07ae9fa1c1f3547c14b5673fa5fced38c15981bdf279450e88bc07a7e978b8)

## Deterministic Samples
- `EVT_0184_intelligence_004_85d9d7fbe5` outer_colonies compromised by tharaxian_nomads ci_strength=0.212 (type=INTELLIGENCE_COMPROMISE, payload=sha256:85d9d7fbe50b8efa1b29ef2489eeaaad036c433855be1b4480fda3110dadc421)
- `EVT_0184_population_007_5cf84305f6` pmc_syndicate -> elari_ascendancy migration magnitude=0.0128 (type=POPULATION_MIGRATION, payload=sha256:5cf84305f60ac3981c77279276ed15e4294dc33bdddaa4bb960e611c6424f3af)
- `EVT_0184_population_002_c75d544a3b` outer_colonies -> galactic_union migration magnitude=0.0100 (type=POPULATION_MIGRATION, payload=sha256:c75d544a3b7a71e223181700305319362bb8bf8fe225fc6a4b0adcb5ebd3b946)

## Drift From Prior Run
- Stability delta: `+0.001251`
- Risk delta: `-0.001131`
- Prior summary: `Turn 183: stability=0.357, risk=0.652, v3_events=35`

## Next Step
- Next automation run should resume from turn `184` and advance one additional turn.
