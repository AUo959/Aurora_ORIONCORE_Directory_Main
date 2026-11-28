# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-19T19:05:04.376254-04:00`
- Generated at (UTC): `2026-03-19T23:05:04.376254+00:00`
- Seed: `42`
- Previous turn: `180`
- Current turn: `181`
- Snapshot path: `/sessions/inspiring-tender-galileo/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/sessions/inspiring-tender-galileo/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `6713`
- Ledger checkpoint hash: `sha256:40cd63bca435b0165cbc49be2406c0fc679e997757fa524e05de3aeae66d10d3`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/sessions/inspiring-tender-galileo/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260319T230504Z_turn_0181.evidence.json`
- Latest evidence JSON path: `/sessions/inspiring-tender-galileo/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 181: stability=0.356, risk=0.652, v3_events=37`
- Stability index: `0.355708`
- Risk index: `0.652474`
- V3 event count: `37`
- Turn event atoms: `37`

## Component Metrics
- Avg population stability: `0.093967`
- Avg leader legitimacy: `0.304857`
- Avg trust: `0.525448`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `0.001854`
- 3-turn risk slope: `-0.001763`
- 6-turn stability volatility: `0.002107`
- 6-turn risk volatility: `0.001838`
- 6-turn mean event count: `38.666667`

## Alerts
- [high] RISK_HIGH: `Risk index 0.652 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.356 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 37 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`

## L2 Narrative
The observable turn was dominated by intelligence activity (16 of 37 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress.

## Named Operational Context
- Named actors: `none`
- Named organizations: `none`
- Named locations: `none`
- Mobile assets: `none`
- Logistics hotspots: `none`
- Pressure hotspots: `none`

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 181: population accounted for 15/37 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=15 intelligence=16 rebellion=6 technology=0 | event_type_counts POPULATION_MIGRATION=12 REFUGEE_CRISIS=3`
- Event refs: `EVT_0181_population_001_3c5682f716 (sha256:3c5682f716f9d69a61407ed8fe69a79e6cffd9111e03387d16f2840ecfd68ca9) | EVT_0181_population_002_2a6628a68e (sha256:2a6628a68e233004dd2df2ece75880832e1264f45e4b87d32c92405948a9968c) | EVT_0181_population_003_8c1c4411f5 (sha256:8c1c4411f564eb93861d4a1ea9f4a6c5380b3a458f97d4075742193c981db8ab) | EVT_0181_population_005_377044c0fa (sha256:377044c0fa5008ad21c27b1f193d31afc1f05e4e58058b9222ee22eb7af4f2d6) | EVT_0181_population_014_f6680356a7 (sha256:f6680356a788c5005ca72a4fa15d823f89e93b8343e6b1eca0548c4a04e2540a)`
- Falsifier: `This claim is false if recomputing turn 181 from ledger checkpoint sha256:40cd63bca435b0165cbc49be2406c0fc679e997757fa524e05de3aeae66d10d3 yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, galactic_union, kaelar_orders, separatist_confed.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.420, galactic_union territory=0.800 support=0.408, kaelar_orders territory=0.800 support=0.424, separatist_confed territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=1 STATE_FRAGMENTATION=3`
- Event refs: `EVT_0181_rebellion_001_4574dbb1e5 (sha256:4574dbb1e5d5f03b61291b75cdce91ff6eafd71793e040b5fd5decc96e18d923) | EVT_0181_rebellion_004_82bf705257 (sha256:82bf705257f41af05b50c878d9562c183ce9ed06ae6a50f0aaa310cd95abfafd) | EVT_0181_rebellion_003_2a89cde9c2 (sha256:2a89cde9c20127604468f2a379d82327cea93a1d8276707278ea7c5c1d7877b7) | EVT_0181_rebellion_002_6ce637c9d1 (sha256:6ce637c9d146a6d69f0ae528948af7dc1e34db65519c70781cf3966dfd084575)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 13 compromise events touching 8 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=16 | defending_factions=ai_warlord, crimson_pact, elari_ascendancy, galactic_union, kaelar_orders, outer_colonies, tharaxian_nomads, vorran_clans | event_type_counts INTELLIGENCE_COMPROMISE=13 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0181_intelligence_006_8c4bf4d19c (sha256:8c4bf4d19c513e9cbdd27bb7b4c00dd2e71419622d4059ec8fa11b881c86a2d3) | EVT_0181_intelligence_003_b031475557 (sha256:b0314755578b0a59d6089206aef4ce02de99c789006b2825f432066c7ee4de94) | EVT_0181_intelligence_005_c85d92c3c0 (sha256:c85d92c3c039aa3782e9150657e5c8dc6ceafb4bf229e9f1a806302695d269ba) | EVT_0181_intelligence_010_3b86fecbf4 (sha256:3b86fecbf43adc8b5cad876926696c9f41f3cc2c6f9aabd17e3e914caa59bec7) | EVT_0181_intelligence_009_475613fc1c (sha256:475613fc1c769a8da8615b7d003d298cc0db12ec395279d38b3a9786eed63b14)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`

## Event Spotlights
- `EVT_0181_population_001_3c5682f716` galactic_union refugee stress=0.578 refugee_population=1.513 (type=REFUGEE_CRISIS, payload=sha256:3c5682f716f9d69a61407ed8fe69a79e6cffd9111e03387d16f2840ecfd68ca9)
- `EVT_0181_rebellion_001_4574dbb1e5` ai_warlord civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:4574dbb1e5d5f03b61291b75cdce91ff6eafd71793e040b5fd5decc96e18d923)
- `EVT_0181_rebellion_004_82bf705257` kaelar_orders fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:82bf705257f41af05b50c878d9562c183ce9ed06ae6a50f0aaa310cd95abfafd)
- `EVT_0181_rebellion_003_2a89cde9c2` separatist_confed fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:2a89cde9c20127604468f2a379d82327cea93a1d8276707278ea7c5c1d7877b7)
- `EVT_0181_rebellion_002_6ce637c9d1` ai_warlord fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:6ce637c9d146a6d69f0ae528948af7dc1e34db65519c70781cf3966dfd084575)

## Deterministic Samples
- `EVT_0181_intelligence_010_3b86fecbf4` tharaxian_nomads compromised by outer_colonies ci_strength=0.214 (type=INTELLIGENCE_COMPROMISE, payload=sha256:3b86fecbf43adc8b5cad876926696c9f41f3cc2c6f9aabd17e3e914caa59bec7)
- `EVT_0181_intelligence_016_1b68afff56` ai_warlord surveillance=totalitarian legitimacy_penalty=-0.025 (type=SURVEILLANCE_EXPANSION, payload=sha256:1b68afff5688332c5d54ddb96139ab747882d0c90f3bf1e333899e54e7df9eda)
- `EVT_0181_intelligence_006_8c4bf4d19c` elari_ascendancy compromised by vorran_clans ci_strength=0.212 (type=INTELLIGENCE_COMPROMISE, payload=sha256:8c4bf4d19c513e9cbdd27bb7b4c00dd2e71419622d4059ec8fa11b881c86a2d3)

## Drift From Prior Run
- Stability delta: `-0.000643`
- Risk delta: `+0.000477`
- Prior summary: `Turn 180: stability=0.356, risk=0.652, v3_events=42`

## Next Step
- Next automation run should resume from turn `181` and advance one additional turn.
