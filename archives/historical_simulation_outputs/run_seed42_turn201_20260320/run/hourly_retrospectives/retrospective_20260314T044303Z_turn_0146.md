# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-14T00:43:03.797836-04:00`
- Generated at (UTC): `2026-03-14T04:43:03.797836+00:00`
- Seed: `42`
- Previous turn: `145`
- Current turn: `146`
- Snapshot path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `5372`
- Ledger checkpoint hash: `sha256:5d178fc1ee46aa594516ca8711992c6067bd607e969f7f7fb37a2d279855b864`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260314T044303Z_turn_0146.evidence.json`
- Latest evidence JSON path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 146: stability=0.349, risk=0.659, v3_events=34`
- Stability index: `0.349003`
- Risk index: `0.659219`
- V3 event count: `34`
- Turn event atoms: `34`

## Component Metrics
- Avg population stability: `0.075639`
- Avg leader legitimacy: `0.295000`
- Avg trust: `0.536119`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `-0.000498`
- 3-turn risk slope: `0.000610`
- 6-turn stability volatility: `0.004099`
- 6-turn risk volatility: `0.003879`
- 6-turn mean event count: `38.666667`

## Alerts
- [high] RISK_HIGH: `Risk index 0.659 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.349 is below threshold 0.480.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`

## L2 Narrative
The observable turn was dominated by intelligence activity (13 of 34 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress.

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 146: population accounted for 12/34 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=12 intelligence=13 rebellion=9 technology=0 | event_type_counts POPULATION_MIGRATION=10 REFUGEE_CRISIS=2`
- Event refs: `EVT_0146_population_001_5eb0166aff (sha256:5eb0166aff0d3c523e9d7219184a04369740b059f4802d3f5624cb3f4e287823) | EVT_0146_population_002_a133acd642 (sha256:a133acd6429b5cd96a707b3b1a0592fffaad77b97d0017e1dfd4c497df8477ef) | EVT_0146_population_003_813dc8aae9 (sha256:813dc8aae975a2874579730b92d6b2fb4127b8fc684f0b2f827d44d6b0494c19) | EVT_0146_population_012_e9fac6438c (sha256:e9fac6438c58635afe18ac0082b08babc9b5b8547dbdba733603a6fc370d6752) | EVT_0146_population_011_ec71b40868 (sha256:ec71b40868a6df8ec7f474bb42559979f14132fe2ce4273397f8eddf701b0294)`
- Falsifier: `This claim is false if recomputing turn 146 from ledger checkpoint sha256:5d178fc1ee46aa594516ca8711992c6067bd607e969f7f7fb37a2d279855b864 yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, elari_ascendancy, galactic_union, outer_colonies.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.432, elari_ascendancy territory=0.800 support=0.359, galactic_union territory=0.800 support=0.358, outer_colonies territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=3 STATE_FRAGMENTATION=4`
- Event refs: `EVT_0146_rebellion_005_9424b0e9c5 (sha256:9424b0e9c553d7bec9ab1f36550f95c1bfed8f86e289e5458edc1b522c0b7976) | EVT_0146_rebellion_003_691970bf99 (sha256:691970bf99709cd36cd53bae224158102226e55b6b9b74db3de5767636192449) | EVT_0146_rebellion_001_ad31b00b23 (sha256:ad31b00b234a67da701a73e19e37b0cc13e65a15cc35bcf5ab284390ec5b98af) | EVT_0146_rebellion_007_9a55be9111 (sha256:9a55be91117c233eb09f4be6921e996c995c1c46e8f4a71ac41011c3a54ee045) | EVT_0146_rebellion_006_e63ed98b49 (sha256:e63ed98b49c885a8072c1f51265c7bff285898ac35474ab1e9728a6d41cdb9f7)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 10 compromise events touching 7 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=13 | defending_factions=elari_ascendancy, galactic_union, kaelar_orders, outer_colonies, prime_construct, velar_imperium, vorran_clans | event_type_counts INTELLIGENCE_COMPROMISE=10 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0146_intelligence_001_bb85ec7d42 (sha256:bb85ec7d4231cd0d3d653295df2cfdbe93fdd56f03dcb15e3a228552654cfd99) | EVT_0146_intelligence_009_fc2c4e6331 (sha256:fc2c4e6331e8daf819d93792c98f7430bfab4e6abf0431814023e6742b9d353a) | EVT_0146_intelligence_005_1193da46df (sha256:1193da46df1b3ddd8edff66a69dea71a3c730de9ed7567671798f07c8e9b918e) | EVT_0146_intelligence_002_bd9e95452f (sha256:bd9e95452f3e9899a80c7ed8268a4e5aefa71e15d16e0fcacc85bd1eb0e2f2d5) | EVT_0146_intelligence_008_9214e99c2a (sha256:9214e99c2a2a417e16419613d7263e4480b4bb011b41cc3ab407e280b99315a2)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`

## Event Spotlights
- `EVT_0146_rebellion_005_9424b0e9c5` elari_ascendancy civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:9424b0e9c553d7bec9ab1f36550f95c1bfed8f86e289e5458edc1b522c0b7976)
- `EVT_0146_rebellion_003_691970bf99` galactic_union civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:691970bf99709cd36cd53bae224158102226e55b6b9b74db3de5767636192449)
- `EVT_0146_rebellion_001_ad31b00b23` ai_warlord civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:ad31b00b234a67da701a73e19e37b0cc13e65a15cc35bcf5ab284390ec5b98af)
- `EVT_0146_population_001_5eb0166aff` galactic_union refugee stress=0.481 refugee_population=0.894 (type=REFUGEE_CRISIS, payload=sha256:5eb0166aff0d3c523e9d7219184a04369740b059f4802d3f5624cb3f4e287823)
- `EVT_0146_rebellion_007_9a55be9111` outer_colonies fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:9a55be91117c233eb09f4be6921e996c995c1c46e8f4a71ac41011c3a54ee045)

## Deterministic Samples
- `EVT_0146_rebellion_001_ad31b00b23` ai_warlord civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:ad31b00b234a67da701a73e19e37b0cc13e65a15cc35bcf5ab284390ec5b98af)
- `EVT_0146_rebellion_009_d53eeaf7fa` outer_colonies mass conscription trigger=internal_conflict active_insurgencies=1 (type=MASS_CONSCRIPTION, payload=sha256:d53eeaf7fae48700b79460fad4fb459e068252e4ced6da5f3d09a7289a0324e0)
- `EVT_0146_intelligence_003_a8c543810c` outer_colonies compromised by pmc_syndicate ci_strength=0.220 (type=INTELLIGENCE_COMPROMISE, payload=sha256:a8c543810c6bb19cf034a027575899bd7850d32c918285657c41329f33359bf3)

## Drift From Prior Run
- Stability delta: `+0.001366`
- Risk delta: `-0.001396`
- Prior summary: `Turn 145: stability=0.348, risk=0.661, v3_events=48`

## Next Step
- Next automation run should resume from turn `146` and advance one additional turn.
