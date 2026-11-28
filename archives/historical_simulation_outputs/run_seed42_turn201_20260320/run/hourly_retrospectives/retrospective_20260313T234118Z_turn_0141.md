# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-13T19:41:18.136987-04:00`
- Generated at (UTC): `2026-03-13T23:41:18.136987+00:00`
- Seed: `42`
- Previous turn: `140`
- Current turn: `141`
- Snapshot path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `5170`
- Ledger checkpoint hash: `sha256:8154b9edb3508149d3cdd1f41b14a9ff9fa370ac12daaeea13ad4e2c12e1954e`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260313T234118Z_turn_0141.evidence.json`
- Latest evidence JSON path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 141: stability=0.358, risk=0.651, v3_events=30`
- Stability index: `0.357604`
- Risk index: `0.651128`
- V3 event count: `30`
- Turn event atoms: `30`

## Component Metrics
- Avg population stability: `0.091657`
- Avg leader legitimacy: `0.303952`
- Avg trust: `0.537355`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `0.002802`
- 3-turn risk slope: `-0.002436`
- 6-turn stability volatility: `0.002750`
- 6-turn risk volatility: `0.002832`
- 6-turn mean event count: `45.166667`

## Alerts
- [high] RISK_HIGH: `Risk index 0.651 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.358 is below threshold 0.480.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`

## L2 Narrative
The observable turn was dominated by population activity (12 of 30 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 141: population accounted for 12/30 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=12 intelligence=11 rebellion=6 technology=1 | event_type_counts POPULATION_MIGRATION=9 REFUGEE_CRISIS=3`
- Event refs: `EVT_0141_population_001_9289b16a55 (sha256:9289b16a55bc53f9c5761c43bb2d009c4c7f5edf8d35f1d446ba976c396c7238) | EVT_0141_population_002_b76c372376 (sha256:b76c372376faa629e5faf559d0e0eea7462897719a83f1f3a2b0a49cdb5d165d) | EVT_0141_population_003_3f4c235bfe (sha256:3f4c235bfedd80c503706fbba71d1b5dd26a3e9173857bee2f4ec85350040b94) | EVT_0141_population_009_0dfc6f42bd (sha256:0dfc6f42bd41d84e22c8962ea57715265ed855c7e66de3037a8f117418da3a6c) | EVT_0141_population_012_226abe3d0e (sha256:226abe3d0e6cdec87fe9f468bbded9217df208c8df10028cc008c7317a1f38b7)`
- Falsifier: `This claim is false if recomputing turn 141 from ledger checkpoint sha256:8154b9edb3508149d3cdd1f41b14a9ff9fa370ac12daaeea13ad4e2c12e1954e yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, elari_ascendancy, galactic_union, outer_colonies.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.432, elari_ascendancy territory=0.800 support=0.359, galactic_union territory=0.800 support=0.358, outer_colonies territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=2 STATE_FRAGMENTATION=2`
- Event refs: `EVT_0141_rebellion_003_fa14c932a5 (sha256:fa14c932a57d51a1773c1f6ba7247e21c868c5c02c5796991b44619cab239570) | EVT_0141_rebellion_002_fa0f1466e8 (sha256:fa0f1466e8b9599e63db4817303817d4f393c4ad6b74abb956290ea228e846c3) | EVT_0141_rebellion_004_d36c56f10c (sha256:d36c56f10c00f06000d397081f4c7634f8f342651925373de4e4f244d549b138) | EVT_0141_rebellion_001_4ae25c7b04 (sha256:4ae25c7b042bea1477c395ac718c068049fa2396fb0e9ecb9e338696cbdbe899)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 8 compromise events touching 6 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=11 | defending_factions=ai_warlord, galactic_union, prime_construct, separatist_confed, tharaxian_nomads, velar_imperium | event_type_counts INTELLIGENCE_COMPROMISE=8 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0141_intelligence_007_2e553ad8a0 (sha256:2e553ad8a0f7564be23aff2d6a1034c8bb6ef46aec2550777c9c0b7355a04737) | EVT_0141_intelligence_008_41a9a524ac (sha256:41a9a524acefa26cae13d5cbc3f66a5ff2f33360e543dc5e5e63237ba1eaf608) | EVT_0141_intelligence_004_0c522f21ef (sha256:0c522f21efbe558ff2f22b58f622290c6273be4ef2e9bc03f75be57f80e9e313) | EVT_0141_intelligence_006_3e76667a54 (sha256:3e76667a546b75ff0600e6691a5839ec3775a544cf962c45bf97fc4d385474c5) | EVT_0141_intelligence_005_d0eb1ddd46 (sha256:d0eb1ddd46424860059a5469a0ce4a5b97b32d2b03e9fea5a8984bbd285d8204)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 1 diffusion events against 29 non-technology events.`
- Evidence: `phase_count technology=1 | event_type_count TECH_DIFFUSION=1`
- Event refs: `EVT_0141_technology_001_cc7604ce0b (sha256:cc7604ce0bf65b05718e3e26533bf75e9b62e40cf72421ad4a511f06e362f682)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0141_rebellion_003_fa14c932a5` elari_ascendancy civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:fa14c932a57d51a1773c1f6ba7247e21c868c5c02c5796991b44619cab239570)
- `EVT_0141_rebellion_002_fa0f1466e8` galactic_union civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:fa0f1466e8b9599e63db4817303817d4f393c4ad6b74abb956290ea228e846c3)
- `EVT_0141_population_001_9289b16a55` galactic_union refugee stress=0.480 refugee_population=0.894 (type=REFUGEE_CRISIS, payload=sha256:9289b16a55bc53f9c5761c43bb2d009c4c7f5edf8d35f1d446ba976c396c7238)
- `EVT_0141_rebellion_004_d36c56f10c` elari_ascendancy fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:d36c56f10c00f06000d397081f4c7634f8f342651925373de4e4f244d549b138)
- `EVT_0141_rebellion_001_4ae25c7b04` ai_warlord fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:4ae25c7b042bea1477c395ac718c068049fa2396fb0e9ecb9e338696cbdbe899)

## Deterministic Samples
- `EVT_0141_intelligence_010_8171170b9e` prime_construct surveillance=totalitarian legitimacy_penalty=-0.025 (type=SURVEILLANCE_EXPANSION, payload=sha256:8171170b9ee3c2f03c382a68fdcaf613b9f61e1e17b259d1c5294ffad8d638b1)
- `EVT_0141_intelligence_007_2e553ad8a0` ai_warlord compromised by prime_construct ci_strength=0.206 (type=INTELLIGENCE_COMPROMISE, payload=sha256:2e553ad8a0f7564be23aff2d6a1034c8bb6ef46aec2550777c9c0b7355a04737)
- `EVT_0141_rebellion_002_fa0f1466e8` galactic_union civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:fa0f1466e8b9599e63db4817303817d4f393c4ad6b74abb956290ea228e846c3)

## Drift From Prior Run
- Stability delta: `+0.006378`
- Risk delta: `-0.006060`
- Prior summary: `Turn 140: stability=0.351, risk=0.657, v3_events=77`

## Next Step
- Next automation run should resume from turn `141` and advance one additional turn.
