# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-13T12:29:00.559317-04:00`
- Generated at (UTC): `2026-03-13T16:29:00.559317+00:00`
- Seed: `42`
- Previous turn: `136`
- Current turn: `137`
- Snapshot path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `4981`
- Ledger checkpoint hash: `sha256:2667906662fec0cfe08c0c43f5c89e69a4dc8278db36d9c9612ef9484f671a16`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260313T162900Z_turn_0137.evidence.json`
- Latest evidence JSON path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 137: stability=0.352, risk=0.656, v3_events=42`
- Stability index: `0.352407`
- Risk index: `0.656178`
- V3 event count: `42`
- Turn event atoms: `42`

## Component Metrics
- Avg population stability: `0.079141`
- Avg leader legitimacy: `0.302286`
- Avg trust: `0.536088`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `0.001203`
- 3-turn risk slope: `-0.001411`
- 6-turn stability volatility: `0.003065`
- 6-turn risk volatility: `0.003086`
- 6-turn mean event count: `39.666667`

## Alerts
- [high] RISK_HIGH: `Risk index 0.656 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.352 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 42 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`

## L2 Narrative
The observable turn was dominated by intelligence activity (18 of 42 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 137: population accounted for 16/42 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=16 intelligence=18 rebellion=6 technology=2 | event_type_counts POPULATION_MIGRATION=14 REFUGEE_CRISIS=2`
- Event refs: `EVT_0137_population_001_eed17606b5 (sha256:eed17606b51cd842b1b011e7ce5434b312e8a3f44eaf86e08d039a08c18794c3) | EVT_0137_population_002_14ee4a072a (sha256:14ee4a072a7c48d3a7778603a20946233252f0ed101a877b9298e1d964097ba3) | EVT_0137_population_003_a5ff0ae25c (sha256:a5ff0ae25c0ee6e6e13c7b569a58766f903b3b9b88376ae72051d952853f9ef0) | EVT_0137_population_013_9cbaf34437 (sha256:9cbaf34437b6c5ec081343cac584b677a417b267004e2d2a78bb854ebce97d43) | EVT_0137_population_010_27d8f358fa (sha256:27d8f358fa12c0454b823dcbd9d10b631b35b1d894e106b78e1334a818347cae)`
- Falsifier: `This claim is false if recomputing turn 137 from ledger checkpoint sha256:2667906662fec0cfe08c0c43f5c89e69a4dc8278db36d9c9612ef9484f671a16 yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, elari_ascendancy, galactic_union, outer_colonies.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.432, elari_ascendancy territory=0.800 support=0.359, galactic_union territory=0.800 support=0.358, outer_colonies territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=4 STATE_FRAGMENTATION=2`
- Event refs: `EVT_0137_rebellion_005_05fd48f06c (sha256:05fd48f06c5ad721cf80d1bf744e8675c27fb745dd104b0f2225a3c4cb7b855d) | EVT_0137_rebellion_004_43c2b705bd (sha256:43c2b705bde02fb41c4c4105ecfce9fda37ffa6e1b888bce707acd9392252157) | EVT_0137_rebellion_002_209a25469f (sha256:209a25469fbfcfbdb9115799586424e114bb7795e787732f76254e07d132732c) | EVT_0137_rebellion_001_d8c7c9d24e (sha256:d8c7c9d24ea560bbb5e3cebd01940278018eb1d56440fde7b9f7c1c193b68a59) | EVT_0137_rebellion_006_e19c5e8412 (sha256:e19c5e84123e9b406d4e08e661d65e6756d1887b7ff04a5bffc034996a027525)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 15 compromise events touching 11 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=18 | defending_factions=ai_warlord, crimson_pact, elari_ascendancy, galactic_union, kaelar_orders, outer_colonies, separatist_confed, tharaxian_nomads, velar_imperium, vorran_clans, zyphari_compact | event_type_counts INTELLIGENCE_COMPROMISE=15 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0137_intelligence_008_be3b378a1e (sha256:be3b378a1ead0f647b090f81c5298972f4ce9a3db4206be9b5aae0e4e4dd0136) | EVT_0137_intelligence_006_8642796bdc (sha256:8642796bdcea6a90a5734458486b5115a86ed51a6ee2e7d04de2ed811ce40893) | EVT_0137_intelligence_011_7ee043d402 (sha256:7ee043d402d26b88431d1d3ac968b6516bb4479a12cf3cba2e87656fac219047) | EVT_0137_intelligence_009_9a12942d9a (sha256:9a12942d9aa6c194e8c3b67b546392613469c6aeeb87460fcfe194ff1fb6e939) | EVT_0137_intelligence_012_3886e7318e (sha256:3886e7318e2d9be165ac2ea9bcc2b1f3094ad7129247384b707268891376ce7f)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 2 diffusion events against 40 non-technology events.`
- Evidence: `phase_count technology=2 | event_type_count TECH_DIFFUSION=2`
- Event refs: `EVT_0137_technology_001_51adcd6673 (sha256:51adcd6673dc47fe5164cff8ead52bba7bda0fd4d0a17c71ca1943d522ad667a) | EVT_0137_technology_002_3e8f24afdf (sha256:3e8f24afdf9cbbfaa6da06791c4b92c31b005192a8b31459664be0621d15739e)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0137_rebellion_005_05fd48f06c` outer_colonies civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:05fd48f06c5ad721cf80d1bf744e8675c27fb745dd104b0f2225a3c4cb7b855d)
- `EVT_0137_rebellion_004_43c2b705bd` elari_ascendancy civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:43c2b705bde02fb41c4c4105ecfce9fda37ffa6e1b888bce707acd9392252157)
- `EVT_0137_rebellion_002_209a25469f` galactic_union civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:209a25469fbfcfbdb9115799586424e114bb7795e787732f76254e07d132732c)
- `EVT_0137_rebellion_001_d8c7c9d24e` ai_warlord civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:d8c7c9d24ea560bbb5e3cebd01940278018eb1d56440fde7b9f7c1c193b68a59)
- `EVT_0137_population_001_eed17606b5` galactic_union refugee stress=0.477 refugee_population=0.894 (type=REFUGEE_CRISIS, payload=sha256:eed17606b51cd842b1b011e7ce5434b312e8a3f44eaf86e08d039a08c18794c3)

## Deterministic Samples
- `EVT_0137_rebellion_003_5f3372355e` galactic_union fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:5f3372355e9e0a57afbdc4582d9517144a9121347851b6e731ff936d9f01c091)
- `EVT_0137_intelligence_002_68d7b596ce` velar_imperium compromised by prime_construct ci_strength=0.218 (type=INTELLIGENCE_COMPROMISE, payload=sha256:68d7b596ce117b30df84877d293be4ee9ec9113ca7810c8d693e4e1a317354dc)
- `EVT_0137_intelligence_017_a2611d6734` prime_construct surveillance=totalitarian legitimacy_penalty=-0.025 (type=SURVEILLANCE_EXPANSION, payload=sha256:a2611d6734fce0b52ff4f812db82eae062b442b46ac0a42294a10ec3ffbb9d02)

## Drift From Prior Run
- Stability delta: `+0.002381`
- Risk delta: `-0.002397`
- Prior summary: `Turn 136: stability=0.350, risk=0.659, v3_events=40`

## Next Step
- Next automation run should resume from turn `137` and advance one additional turn.
