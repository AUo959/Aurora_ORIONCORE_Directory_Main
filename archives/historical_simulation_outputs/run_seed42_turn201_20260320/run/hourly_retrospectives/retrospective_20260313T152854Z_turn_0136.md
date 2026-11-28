# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-13T11:28:54.211135-04:00`
- Generated at (UTC): `2026-03-13T15:28:54.211135+00:00`
- Seed: `42`
- Previous turn: `135`
- Current turn: `136`
- Snapshot path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `4939`
- Ledger checkpoint hash: `sha256:13fd57aad3b5cbe8710acc9b2585bf847e777e54a3bc0fec63a8e7771987d341`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260313T152854Z_turn_0136.evidence.json`
- Latest evidence JSON path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 136: stability=0.350, risk=0.659, v3_events=40`
- Stability index: `0.350025`
- Risk index: `0.658576`
- V3 event count: `40`
- Turn event atoms: `40`

## Component Metrics
- Avg population stability: `0.072040`
- Avg leader legitimacy: `0.302762`
- Avg trust: `0.535931`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `0.003013`
- 3-turn risk slope: `-0.003212`
- 6-turn stability volatility: `0.002570`
- 6-turn risk volatility: `0.002565`
- 6-turn mean event count: `39.833333`

## Alerts
- [high] RISK_HIGH: `Risk index 0.659 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.350 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 40 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`

## L2 Narrative
The observable turn was dominated by intelligence activity (20 of 40 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 136: population accounted for 12/40 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=12 intelligence=20 rebellion=6 technology=2 | event_type_counts POPULATION_MIGRATION=10 REFUGEE_CRISIS=2`
- Event refs: `EVT_0136_population_001_8b78b72b98 (sha256:8b78b72b982683d8a00ba4c607f8eb531d89e9eee2a367cbe41b4416b6d61037) | EVT_0136_population_002_a9aa708dd8 (sha256:a9aa708dd83c45ec4cb86b3a2553dfe1dba2550d0b344844fa964a4855364667) | EVT_0136_population_007_71ff761db5 (sha256:71ff761db5baab8dc060949e2bb1a3db8a08d22eeadda0327ffabb9e8ebd595e) | EVT_0136_population_004_a1e402b564 (sha256:a1e402b5641f73c24a2c424ece9408e849d079c5f282dc40f1e61f61a57e2654) | EVT_0136_population_009_8d4b208c12 (sha256:8d4b208c123e6c5b96a45ba48a04a77c9ace1d8d5bbe0d7bad78d772c08a9ea6)`
- Falsifier: `This claim is false if recomputing turn 136 from ledger checkpoint sha256:13fd57aad3b5cbe8710acc9b2585bf847e777e54a3bc0fec63a8e7771987d341 yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, elari_ascendancy, galactic_union, outer_colonies.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.432, elari_ascendancy territory=0.800 support=0.359, galactic_union territory=0.800 support=0.358, outer_colonies territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=2 STATE_FRAGMENTATION=3`
- Event refs: `EVT_0136_rebellion_004_22ddaf5e44 (sha256:22ddaf5e440ae2a679a508d8d5316d1f413bc1e5c4976b5730301de6148d1f5f) | EVT_0136_rebellion_002_abd455a598 (sha256:abd455a598624778d18f4d0e45c22937757a5d932518efdba284d9075ac0a1f8) | EVT_0136_rebellion_005_685e2302cf (sha256:685e2302cf2a4dca0754d68a2dc8e82b794cfb151a5b2326899fa82ada854e23) | EVT_0136_rebellion_003_f99f8fa3f8 (sha256:f99f8fa3f8deda61b8001a3e8414cf50a89b58f5d4aeb08a184e4c55aae7276b) | EVT_0136_rebellion_001_75961ef290 (sha256:75961ef29005fb3d3b865a5f4cd53c307ba828df21ffdae3bc7d745a5586b81d)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 17 compromise events touching 11 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=20 | defending_factions=ai_warlord, crimson_pact, galactic_union, outer_colonies, pmc_syndicate, prime_construct, separatist_confed, tharaxian_nomads, velar_imperium, vorran_clans, zyphari_compact | event_type_counts INTELLIGENCE_COMPROMISE=17 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0136_intelligence_014_0f7b7f5f6a (sha256:0f7b7f5f6a8368215eeb4e8529027343084cdea3e595c07577670e27dfde00bd) | EVT_0136_intelligence_011_5e77616a37 (sha256:5e77616a373809a21f284aaa36ff8240b0d080ef255c058caf06ea7762a28546) | EVT_0136_intelligence_012_d6048b77a6 (sha256:d6048b77a63f348f9519c36a0ff4f4241c13bf8b6136bb25f38b1dd9fb89e928) | EVT_0136_intelligence_002_394ee61bb0 (sha256:394ee61bb0ccfe6460ba3b5ae9edb10ec8c6476224388fa0ab75dd815f5c31c0) | EVT_0136_intelligence_016_82b79ba8cf (sha256:82b79ba8cf8664fd25d5cddeb8a3d5fb7e7448e797b2c03838e2d0cc0ee30738)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 2 diffusion events against 38 non-technology events.`
- Evidence: `phase_count technology=2 | event_type_count TECH_DIFFUSION=2`
- Event refs: `EVT_0136_technology_001_65bd262a7d (sha256:65bd262a7db8db66de16f461e4e36026fe321b411fe3fa9c9fd523e2413c7503) | EVT_0136_technology_002_752fb0814d (sha256:752fb0814dc32f2eff0b953e284dd4c3d09b59c3c8c65aef75edff7a032bb1bb)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0136_rebellion_004_22ddaf5e44` elari_ascendancy civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:22ddaf5e440ae2a679a508d8d5316d1f413bc1e5c4976b5730301de6148d1f5f)
- `EVT_0136_rebellion_002_abd455a598` galactic_union civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:abd455a598624778d18f4d0e45c22937757a5d932518efdba284d9075ac0a1f8)
- `EVT_0136_rebellion_005_685e2302cf` elari_ascendancy fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:685e2302cf2a4dca0754d68a2dc8e82b794cfb151a5b2326899fa82ada854e23)
- `EVT_0136_rebellion_003_f99f8fa3f8` galactic_union fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:f99f8fa3f8deda61b8001a3e8414cf50a89b58f5d4aeb08a184e4c55aae7276b)
- `EVT_0136_rebellion_001_75961ef290` ai_warlord fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:75961ef29005fb3d3b865a5f4cd53c307ba828df21ffdae3bc7d745a5586b81d)

## Deterministic Samples
- `EVT_0136_intelligence_002_394ee61bb0` velar_imperium compromised by ai_warlord ci_strength=0.213 (type=INTELLIGENCE_COMPROMISE, payload=sha256:394ee61bb0ccfe6460ba3b5ae9edb10ec8c6476224388fa0ab75dd815f5c31c0)
- `EVT_0136_population_003_f0e5b018ac` outer_colonies -> galactic_union migration magnitude=0.0148 (type=POPULATION_MIGRATION, payload=sha256:f0e5b018ac8677d9f210adba60aaf96e52fe1147b3de0b6e3257a180ac8a6607)
- `EVT_0136_rebellion_004_22ddaf5e44` elari_ascendancy civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:22ddaf5e440ae2a679a508d8d5316d1f413bc1e5c4976b5730301de6148d1f5f)

## Drift From Prior Run
- Stability delta: `+0.000191`
- Risk delta: `-0.000491`
- Prior summary: `Turn 135: stability=0.350, risk=0.659, v3_events=34`

## Next Step
- Next automation run should resume from turn `136` and advance one additional turn.
