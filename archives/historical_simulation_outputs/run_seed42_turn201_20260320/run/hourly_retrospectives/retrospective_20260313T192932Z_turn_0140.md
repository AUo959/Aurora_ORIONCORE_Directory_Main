# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-13T15:29:32.701837-04:00`
- Generated at (UTC): `2026-03-13T19:29:32.701837+00:00`
- Seed: `42`
- Previous turn: `139`
- Current turn: `140`
- Snapshot path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `5140`
- Ledger checkpoint hash: `sha256:3b91a7f93254065524622b633fcf42d0f73a21e3b8b867f2b4305fe17a8c6734`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260313T192932Z_turn_0140.evidence.json`
- Latest evidence JSON path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 140: stability=0.351, risk=0.657, v3_events=77`
- Stability index: `0.351227`
- Risk index: `0.657187`
- V3 event count: `77`
- Turn event atoms: `77`

## Component Metrics
- Avg population stability: `0.078827`
- Avg leader legitimacy: `0.298000`
- Avg trust: `0.536949`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `0.001113`
- 3-turn risk slope: `-0.001406`
- 6-turn stability volatility: `0.001120`
- 6-turn risk volatility: `0.001557`
- 6-turn mean event count: `45.833333`

## Alerts
- [high] RISK_HIGH: `Risk index 0.657 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.351 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 77 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`

## L2 Narrative
The observable turn was dominated by technology activity (48 of 77 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress.

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 140: population accounted for 11/77 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=11 intelligence=11 rebellion=7 technology=48 | event_type_counts POPULATION_MIGRATION=7 REFUGEE_CRISIS=4`
- Event refs: `EVT_0140_population_001_e8ecb4d1eb (sha256:e8ecb4d1eb0b08dcd41fa1397d29a5e84a9c29061fa9335cdd38969384de50b9) | EVT_0140_population_003_5051d12674 (sha256:5051d12674a108811b26b685b40ebd3c34e4369acdb38b2f01d9215c614f43e3) | EVT_0140_population_004_b312e50a3a (sha256:b312e50a3a1dbcc3aeb80eeac0c5b6b9723b57cf7ad02b6ecdf1985235b9deb6) | EVT_0140_population_002_7afe343778 (sha256:7afe343778279e26ae5132d8cf7c2e4a177d188b5d795634fdb13639571e6338) | EVT_0140_population_006_209462588a (sha256:209462588ac978b607fec0a08be077f1d7de094fb5a988b74407e9afa7a7d1e4)`
- Falsifier: `This claim is false if recomputing turn 140 from ledger checkpoint sha256:3b91a7f93254065524622b633fcf42d0f73a21e3b8b867f2b4305fe17a8c6734 yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, elari_ascendancy, galactic_union, outer_colonies.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.432, elari_ascendancy territory=0.800 support=0.359, galactic_union territory=0.800 support=0.358, outer_colonies territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=2 STATE_FRAGMENTATION=3`
- Event refs: `EVT_0140_rebellion_004_d65e936b6c (sha256:d65e936b6c9758ccd5d19bab2e95727117e24a90afcff57100df776ef58e0c84) | EVT_0140_rebellion_002_018d496c7d (sha256:018d496c7da4601c720cb583278a22de796c847c6c0f748802c38eda3b616aad) | EVT_0140_rebellion_005_90fcebab89 (sha256:90fcebab890894fb667e80e6e0df9cd0bd6ca150190db63d435acd15d5b00e28) | EVT_0140_rebellion_003_c6eb61acb0 (sha256:c6eb61acb06c6aabb593bf09d02fa2de351d5d1394adcf535cd5b59b9564e14e) | EVT_0140_rebellion_001_f34d51cf86 (sha256:f34d51cf86f7f3c35f6fb78bee9ea7174af86e63536e07795578be8494f126a4)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 8 compromise events touching 5 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=11 | defending_factions=crimson_pact, elari_ascendancy, galactic_union, prime_construct, tharaxian_nomads | event_type_counts INTELLIGENCE_COMPROMISE=8 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0140_intelligence_007_a2cf539681 (sha256:a2cf53968118461c10998a82ef3f3652003c237b7a42944feda1bfcdf84c1bbf) | EVT_0140_intelligence_008_08d041d0d9 (sha256:08d041d0d90057c511478fc4d8ce15fdc57779e0fd23b2ac7cd41fe084481808) | EVT_0140_intelligence_006_1fbaef3635 (sha256:1fbaef3635ac822138282dfe791eea61cc37a487878b9d69dddb84387f216523) | EVT_0140_intelligence_003_4bf704eca4 (sha256:4bf704eca469d85973d10a5babef41e36df42df3a320f87086d66737efa8ae8e) | EVT_0140_intelligence_002_c09ee7be38 (sha256:c09ee7be38202c65a9b4ad2b702844c54a65d7174480a63abd159c72be1450a9)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`

## Event Spotlights
- `EVT_0140_technology_048_5da114017f` TECH_BREAKTHROUGH_ADVANCED (type=TECH_BREAKTHROUGH_ADVANCED, payload=sha256:5da114017f9743c0a27b6e309ac429f29cec0cbb37e3c98f7590fd396e829732)
- `EVT_0140_technology_047_214e28d8bd` TECH_BREAKTHROUGH_ADVANCED (type=TECH_BREAKTHROUGH_ADVANCED, payload=sha256:214e28d8bd571dcc3de2a74bc569ea8c66b6fae7072d24e5d01dffd0ee74e1b1)
- `EVT_0140_technology_046_88fd766dcb` TECH_BREAKTHROUGH_ADVANCED (type=TECH_BREAKTHROUGH_ADVANCED, payload=sha256:88fd766dcbc9ed681d0e6403ba9172144a7dbe7ae05b8e147a5617345af7b5aa)
- `EVT_0140_technology_045_f55c5e2516` TECH_BREAKTHROUGH_ADVANCED (type=TECH_BREAKTHROUGH_ADVANCED, payload=sha256:f55c5e2516ede5b0d3215399c9f762b70845875206797268204a2d68747479a0)
- `EVT_0140_technology_044_325bc331ce` TECH_BREAKTHROUGH_ADVANCED (type=TECH_BREAKTHROUGH_ADVANCED, payload=sha256:325bc331ce50da1a8ee943382c956ab519ca9c0d96a372af05af70ae0740c80d)

## Deterministic Samples
- `EVT_0140_technology_006_41caa57577` TECH_BREAKTHROUGH_ADVANCED (type=TECH_BREAKTHROUGH_ADVANCED, payload=sha256:41caa57577765dc07abd9b0af7ced26e2cff7bb2781018b6e9dd8cc951d30045)
- `EVT_0140_technology_042_c53521aa8f` TECH_BREAKTHROUGH_ADVANCED (type=TECH_BREAKTHROUGH_ADVANCED, payload=sha256:c53521aa8f96b66cd794911de80bb3551bf97767c153279bc1a4394a0f2752d6)
- `EVT_0140_population_008_acd37a668c` tharaxian_nomads -> elari_ascendancy migration magnitude=0.0107 (type=POPULATION_MIGRATION, payload=sha256:acd37a668c48316292bbf25f41cf861acc79571dd3681623ba5217f400be9cdf)

## Drift From Prior Run
- Stability delta: `-0.001133`
- Risk delta: `+0.001011`
- Prior summary: `Turn 139: stability=0.352, risk=0.656, v3_events=40`

## Next Step
- Next automation run should resume from turn `140` and advance one additional turn.
