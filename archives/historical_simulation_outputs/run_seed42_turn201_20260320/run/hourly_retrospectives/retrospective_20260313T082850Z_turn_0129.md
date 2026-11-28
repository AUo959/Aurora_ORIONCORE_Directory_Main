# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-13T04:28:50.991464-04:00`
- Generated at (UTC): `2026-03-13T08:28:50.991464+00:00`
- Seed: `42`
- Previous turn: `128`
- Current turn: `129`
- Snapshot path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `4663`
- Ledger checkpoint hash: `sha256:5b1b6489b01957818d2ff9db47e28f37a1af1d771678dcbdede80289e72c9493`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260313T082850Z_turn_0129.evidence.json`
- Latest evidence JSON path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 129: stability=0.350, risk=0.659, v3_events=42`
- Stability index: `0.350086`
- Risk index: `0.658501`
- V3 event count: `42`
- Turn event atoms: `42`

## Component Metrics
- Avg population stability: `0.072658`
- Avg leader legitimacy: `0.301143`
- Avg trust: `0.537250`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `-0.002457`
- 3-turn risk slope: `0.002250`
- 6-turn stability volatility: `0.002022`
- 6-turn risk volatility: `0.002194`
- 6-turn mean event count: `43.333333`

## Alerts
- [high] RISK_HIGH: `Risk index 0.659 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.350 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 42 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`

## L2 Narrative
The observable turn was dominated by intelligence activity (17 of 42 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 129: population accounted for 13/42 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=13 intelligence=17 rebellion=9 technology=3 | event_type_counts POPULATION_MIGRATION=10 REFUGEE_CRISIS=3`
- Event refs: `EVT_0129_population_001_5d9eff461e (sha256:5d9eff461e0b204a3c0bb92990b26edbbd2e4324a5e9ccdab967d02bfe1df567) | EVT_0129_population_002_d39dd2f119 (sha256:d39dd2f1196e3f666a21b5737f2dd2e47977c4503ba378313590c6d7756dfff0) | EVT_0129_population_003_4bdc6bbacd (sha256:4bdc6bbacd7b7134e7089d35c71e94b4baf138133c4477878ede96dd40e0f0d7) | EVT_0129_population_011_eb841ece7e (sha256:eb841ece7e191f94533d06b3f676841a5767b4bf442a70dbed62b8b778741332) | EVT_0129_population_005_6522627f2e (sha256:6522627f2eb4eda314069fa31a3cff7f5f8f9ad41e77a42c6dccf07865b5370f)`
- Falsifier: `This claim is false if recomputing turn 129 from ledger checkpoint sha256:5b1b6489b01957818d2ff9db47e28f37a1af1d771678dcbdede80289e72c9493 yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, elari_ascendancy, galactic_union, outer_colonies.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.432, elari_ascendancy territory=0.800 support=0.359, galactic_union territory=0.800 support=0.358, outer_colonies territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=3 STATE_FRAGMENTATION=4`
- Event refs: `EVT_0129_rebellion_006_539315e96f (sha256:539315e96fa343ae06c051ddd8924d83b31982e15d05ac2df35f226aa129c43d) | EVT_0129_rebellion_003_513143b194 (sha256:513143b1944a0fb5749a2cc2c7189a3e35a7c543bbc3d366e396001844115276) | EVT_0129_rebellion_001_b1a6d7d758 (sha256:b1a6d7d758f5a49cba20752a8feb930606677d7b6826875f19ae19a32512bd85) | EVT_0129_rebellion_007_5fe164042f (sha256:5fe164042f5735c6a7a90e8c0622b33270d9b133cc26c592083d06ba622be47d) | EVT_0129_rebellion_005_5803fa4778 (sha256:5803fa4778d6169704ef1d8cb1d9b11691402fe434d81db3d9c5e6cd4f25ad0d)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 14 compromise events touching 8 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=17 | defending_factions=ai_warlord, crimson_pact, galactic_union, kaelar_orders, prime_construct, separatist_confed, tharaxian_nomads, zyphari_compact | event_type_counts INTELLIGENCE_COMPROMISE=14 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0129_intelligence_011_16d4de2b66 (sha256:16d4de2b66b6735f44a05090e2237b193cce22bc91090388c6a281a72641323b) | EVT_0129_intelligence_001_e2e384b402 (sha256:e2e384b402db3f46090f779f4c35c3fe30c12701f314a93bb850924d8e48b01a) | EVT_0129_intelligence_013_504a3478d5 (sha256:504a3478d50d1182db682059f68d198a9d80629f8a0a0f173ac994b16645b9dc) | EVT_0129_intelligence_014_1f051f6a33 (sha256:1f051f6a3318c77d0af1bd37fd23e9720d825de685717af9d178cf6fe17b9aef) | EVT_0129_intelligence_008_1803c4ff50 (sha256:1803c4ff5049b162db17811f761b3d913e8d6f7f7d34011b093a4927e5aa9494)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 3 diffusion events against 39 non-technology events.`
- Evidence: `phase_count technology=3 | event_type_count TECH_DIFFUSION=3`
- Event refs: `EVT_0129_technology_003_72f39abcd3 (sha256:72f39abcd3090a20ddbe591fe5dfa206c8adec077e624688964cf2cf3bdec373) | EVT_0129_technology_002_18ece6a11f (sha256:18ece6a11f1cf1c1c949164132f04676eab17b69ff14b7e43656e5f6de35f782) | EVT_0129_technology_001_850da912d1 (sha256:850da912d1e51135897b5697739305b10ddfcb03e2000f54299b12ccd63ddb4d)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0129_rebellion_006_539315e96f` outer_colonies civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:539315e96fa343ae06c051ddd8924d83b31982e15d05ac2df35f226aa129c43d)
- `EVT_0129_rebellion_003_513143b194` galactic_union civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:513143b1944a0fb5749a2cc2c7189a3e35a7c543bbc3d366e396001844115276)
- `EVT_0129_rebellion_001_b1a6d7d758` ai_warlord civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:b1a6d7d758f5a49cba20752a8feb930606677d7b6826875f19ae19a32512bd85)
- `EVT_0129_population_001_5d9eff461e` galactic_union refugee stress=0.477 refugee_population=0.894 (type=REFUGEE_CRISIS, payload=sha256:5d9eff461e0b204a3c0bb92990b26edbbd2e4324a5e9ccdab967d02bfe1df567)
- `EVT_0129_rebellion_007_5fe164042f` outer_colonies fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:5fe164042f5735c6a7a90e8c0622b33270d9b133cc26c592083d06ba622be47d)

## Deterministic Samples
- `EVT_0129_intelligence_001_e2e384b402` galactic_union compromised by separatist_confed ci_strength=0.212 (type=INTELLIGENCE_COMPROMISE, payload=sha256:e2e384b402db3f46090f779f4c35c3fe30c12701f314a93bb850924d8e48b01a)
- `EVT_0129_population_009_8158bf4b4a` prime_construct -> elari_ascendancy migration magnitude=0.0062 (type=POPULATION_MIGRATION, payload=sha256:8158bf4b4a411937ac8f5332aa79a4387a1a57b64390b12ac1ce540d855d3784)
- `EVT_0129_intelligence_010_d60def426f` ai_warlord compromised by separatist_confed ci_strength=0.217 (type=INTELLIGENCE_COMPROMISE, payload=sha256:d60def426f5a2297fe3b3530db95e34b3a1a854f6b7d39fc3de4171377bf6442)

## Drift From Prior Run
- Stability delta: `+0.001207`
- Risk delta: `-0.001121`
- Prior summary: `Turn 128: stability=0.349, risk=0.660, v3_events=40`

## Next Step
- Next automation run should resume from turn `129` and advance one additional turn.
