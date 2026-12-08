# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-16T21:43:43.609333-04:00`
- Generated at (UTC): `2026-03-17T01:43:43.609333+00:00`
- Seed: `99`
- Previous turn: `0`
- Current turn: `153`
- Snapshot path: `/sessions/admiring-practical-archimedes/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS_SEED99/advanced_skill_output.json`
- Event ledger path: `/sessions/admiring-practical-archimedes/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS_SEED99/advanced_event_ledger.ndjson`
- Event ledger records: `5621`
- Ledger checkpoint hash: `sha256:93c1ea695edd1c38cbd22f21d2435f3fcbdb107328816168deb65f9cefed8195`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/sessions/admiring-practical-archimedes/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS_SEED99/hourly_retrospectives/retrospective_20260317T014343Z_turn_0153.evidence.json`
- Latest evidence JSON path: `/sessions/admiring-practical-archimedes/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS_SEED99/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 153: stability=0.358, risk=0.651, v3_events=40`
- Stability index: `0.357941`
- Risk index: `0.651280`
- V3 event count: `40`
- Turn event atoms: `40`

## Component Metrics
- Avg population stability: `0.085149`
- Avg leader legitimacy: `0.307381`
- Avg trust: `0.543697`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `n/a`
- 3-turn risk slope: `n/a`
- 6-turn stability volatility: `n/a`
- 6-turn risk volatility: `n/a`
- 6-turn mean event count: `40.000000`

## Alerts
- [high] RISK_HIGH: `Risk index 0.651 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.358 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 40 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`

## L2 Narrative
The observable turn was dominated by population activity (18 of 40 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress.

## Named Operational Context
- Named actors: `none`
- Named organizations: `none`
- Named locations: `none`
- Mobile assets: `none`
- Logistics hotspots: `none`
- Pressure hotspots: `none`

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 153: population accounted for 18/40 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=18 intelligence=13 rebellion=9 technology=0 | event_type_counts POPULATION_MIGRATION=16 REFUGEE_CRISIS=2`
- Event refs: `EVT_0153_population_001_3788cdb4b4 (sha256:3788cdb4b43fce6e5e833b9dc7f85f1d8efea6d3f5e2af491913bf2a2d08b7eb) | EVT_0153_population_002_205e86e45a (sha256:205e86e45a3145be2713b7be0eb5ff60c2bab0cf5d5d3c2a8be0df00094636a0) | EVT_0153_population_007_09e072319a (sha256:09e072319aac083e49ce3123d9e9f220ee6986f49155ad3a98b923b6fd68f81a) | EVT_0153_population_014_7c00b0a870 (sha256:7c00b0a8705455264c5dd8e2a70af86d1c6b2f0314cdeced5bfaa4390e074ccd) | EVT_0153_population_013_2ecf31000c (sha256:2ecf31000c63f1b58b77d539ba6ec0a48426b5f898d46dc67ce0faa132bc94d4)`
- Falsifier: `This claim is false if recomputing turn 153 from ledger checkpoint sha256:93c1ea695edd1c38cbd22f21d2435f3fcbdb107328816168deb65f9cefed8195 yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, outer_colonies, separatist_confed, velar_imperium.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.363, outer_colonies territory=0.800 support=0.423, separatist_confed territory=0.800 support=0.392, velar_imperium territory=0.800 support=0.428 | event_type_counts CIVIL_WAR_ONSET=3 STATE_FRAGMENTATION=4`
- Event refs: `EVT_0153_rebellion_006_c3e28b49c2 (sha256:c3e28b49c24c25f32463a33b5b81688baf0ea9b7f0d83a2a8fd107f3fb4fb55a) | EVT_0153_rebellion_003_4bc02b5e90 (sha256:4bc02b5e9001e253aa09aeb9bb3589c10a0487aeead98643a1e28c8c82f1e533) | EVT_0153_rebellion_001_68487f9120 (sha256:68487f9120070a4839a70333b449ef58fcb4d632d6c5b9a920919d114dc5a322) | EVT_0153_rebellion_007_25d1939ef9 (sha256:25d1939ef9294787b9715f37886564567658a403172d505a876de57ade3d95e5) | EVT_0153_rebellion_005_ca8d38f19d (sha256:ca8d38f19d9b289bc2569a44dc6f24a87aa9e49461aa87edd380a805e770076d)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 10 compromise events touching 7 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=13 | defending_factions=crimson_pact, elari_ascendancy, separatist_confed, tharaxian_nomads, velar_imperium, vorran_clans, zyphari_compact | event_type_counts INTELLIGENCE_COMPROMISE=10 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0153_intelligence_002_6e1df1e404 (sha256:6e1df1e4048e72ac4efffcf7ea607d9d55e257fadc93fcbba4fcda3b8139cdae) | EVT_0153_intelligence_007_7c15b1ab23 (sha256:7c15b1ab23556dd51e17c6dce5f373f6ddc4ca9ff75c82b57b8dc71871405923) | EVT_0153_intelligence_010_6d07a2b8fe (sha256:6d07a2b8fe4830ef1cc5935677a6ae4321951cb3d4f27e86de3ec9645f0b04d3) | EVT_0153_intelligence_005_bbb9ffac28 (sha256:bbb9ffac28a50914a0ef424a69af7904fc76c299a12b93bbf9e04c7d274df688) | EVT_0153_intelligence_001_dda6657eaf (sha256:dda6657eaf7690a7dd06f957e5c8117118cca3eb5bb85d20246e531f047b62ca)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`

## Event Spotlights
- `EVT_0153_rebellion_006_c3e28b49c2` separatist_confed civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:c3e28b49c24c25f32463a33b5b81688baf0ea9b7f0d83a2a8fd107f3fb4fb55a)
- `EVT_0153_rebellion_003_4bc02b5e90` ai_warlord civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:4bc02b5e9001e253aa09aeb9bb3589c10a0487aeead98643a1e28c8c82f1e533)
- `EVT_0153_rebellion_001_68487f9120` velar_imperium civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:68487f9120070a4839a70333b449ef58fcb4d632d6c5b9a920919d114dc5a322)
- `EVT_0153_population_001_3788cdb4b4` galactic_union refugee stress=0.515 refugee_population=0.862 (type=REFUGEE_CRISIS, payload=sha256:3788cdb4b43fce6e5e833b9dc7f85f1d8efea6d3f5e2af491913bf2a2d08b7eb)
- `EVT_0153_rebellion_007_25d1939ef9` separatist_confed fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:25d1939ef9294787b9715f37886564567658a403172d505a876de57ade3d95e5)

## Deterministic Samples
- `EVT_0153_population_015_ca335f9880` separatist_confed -> kaelar_orders migration magnitude=0.0122 (type=POPULATION_MIGRATION, payload=sha256:ca335f9880f667226bd57ae22efd9e1115d49eb8df21ad73031c1d7c95f749b7)
- `EVT_0153_intelligence_001_dda6657eaf` velar_imperium compromised by pmc_syndicate ci_strength=0.216 (type=INTELLIGENCE_COMPROMISE, payload=sha256:dda6657eaf7690a7dd06f957e5c8117118cca3eb5bb85d20246e531f047b62ca)
- `EVT_0153_rebellion_002_8017294f0d` velar_imperium fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:8017294f0d15358c871602b1b4fc3cff27133ddcdabfd0056e1ceedeb3b0fda4)

## Drift From Prior Run
- Baseline run: `true`
- Drift note: `No prior snapshot was available; this report establishes the baseline.`

## Next Step
- Next automation run should resume from turn `153` and advance one additional turn.
