# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-16T22:00:50.102814-04:00`
- Generated at (UTC): `2026-03-17T02:00:50.102814+00:00`
- Seed: `99`
- Previous turn: `0`
- Current turn: `30`
- Snapshot path: `/tmp/seed99_snap_t0030.json`
- Event ledger path: `/tmp/advanced_event_ledger.ndjson`
- Event ledger records: `1016`
- Ledger checkpoint hash: `sha256:0b4f71345eaae565f8907f433e0a2eb31edf1dfd4e9974af515ebe393ba62238`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/sessions/admiring-practical-archimedes/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS_SEED99/hourly_retrospectives/retrospective_20260317T020050Z_turn_0030.evidence.json`
- Latest evidence JSON path: `/sessions/admiring-practical-archimedes/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS_SEED99/latest_t0030_evidence.json`

## Current Snapshot
- Summary: `Turn 30: stability=0.504, risk=0.542, v3_events=32`
- Stability index: `0.504193`
- Risk index: `0.542110`
- V3 event count: `32`
- Turn event atoms: `32`

## Component Metrics
- Avg population stability: `0.471805`
- Avg leader legitimacy: `0.400952`
- Avg trust: `0.525103`
- Conflict pressure: `0.125000`
- Insurgency pressure: `1.000000`

## Trend Metrics
- 3-turn stability slope: `-0.084000`
- 3-turn risk slope: `0.081000`
- 6-turn stability volatility: `0.081684`
- 6-turn risk volatility: `0.103288`
- 6-turn mean event count: `51.833333`

## Alerts
- [high] RISK_HIGH: `Risk index 0.542 is above threshold 0.540.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 1.000 exceeds 0.500.`
- [medium] RISK_UPTREND_3: `3-turn risk slope +0.0810 exceeds +0.0025.`
- [medium] STABILITY_DOWNTREND_3: `3-turn stability slope -0.0840 is below -0.0025.`
- [medium] RISK_VOLATILE_6: `6-turn risk volatility 0.1033 exceeds 0.0100.`
- [medium] STABILITY_VOLATILE_6: `6-turn stability volatility 0.0817 exceeds 0.0100.`

## L2 Narrative
The observable turn was dominated by population activity (15 of 32 event atoms). Civil-war state persisted across 2 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress.

## Named Operational Context
- Named actors: `none`
- Named organizations: `none`
- Named locations: `none`
- Mobile assets: `none`
- Logistics hotspots: `none`
- Pressure hotspots: `none`

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 30: population accounted for 15/32 event atoms, while conflict_pressure remained 0.125 and insurgency_pressure remained 1.000.`
- Evidence: `phase_counts population=15 intelligence=13 rebellion=3 technology=0 | event_type_counts POPULATION_MIGRATION=11 REFUGEE_CRISIS=4`
- Event refs: `EVT_0030_population_001_6c371bc5b1 (sha256:6c371bc5b19d58809808e4ba2081bd7f756ad87c52b25637c3a7563052dcff91) | EVT_0030_population_003_7144b4f124 (sha256:7144b4f1244bbffb584c5a204669ddf315bb0a0cc32e99015a99309165034cc3) | EVT_0030_population_002_cd43515377 (sha256:cd43515377f790e9b18882d6b0adda102b646b0327956746f3bfea3f95f16e2d) | EVT_0030_population_004_568a8f7dc5 (sha256:568a8f7dc5c3b27ed54f2fb8be89ba8aeb6327202c8230c851e91f72650b904d) | EVT_0030_population_009_5b06220ebe (sha256:5b06220ebe0abb4e2e15a284b87bfce076f4aad149782ce9cec30b47bf24a0ab)`
- Falsifier: `This claim is false if recomputing turn 30 from ledger checkpoint sha256:0b4f71345eaae565f8907f433e0a2eb31edf1dfd4e9974af515ebe393ba62238 yields no population events, or if conflict_pressure is not 0.125 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 2 factions: ai_warlord, velar_imperium.`
- Evidence: `active_insurgency_count=6 | civil_war_factions=ai_warlord territory=0.047 support=0.363, velar_imperium territory=0.054 support=0.428 | event_type_counts CIVIL_WAR_ONSET=1 STATE_FRAGMENTATION=0`
- Event refs: `EVT_0030_rebellion_002_3f4a9ec941 (sha256:3f4a9ec9415da720f40aa8725656ef997ccd84e6c16c9387facb2746918b6600)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 10 compromise events touching 7 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=13 | defending_factions=ai_warlord, elari_ascendancy, galactic_union, kaelar_orders, tharaxian_nomads, vorran_clans, zyphari_compact | event_type_counts INTELLIGENCE_COMPROMISE=10 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0030_intelligence_008_a53770a9f8 (sha256:a53770a9f8cf295b1773657e3ebb187c99c0a16b1b68b556f640787c381cd21e) | EVT_0030_intelligence_001_ba058bfecb (sha256:ba058bfecb87e49744d6a112dcca9413a932686ab2d71946aa4a506415e7d64e) | EVT_0030_intelligence_002_dc2ddc6489 (sha256:dc2ddc6489ef2b01a48455cf804919a8e0fdbf765f7a57df015fba41396847b6) | EVT_0030_intelligence_007_68da9269ad (sha256:68da9269adc6f80a935717523b8e6bbf57b2b54698d6aaf6a3961acbb2b268e1) | EVT_0030_intelligence_009_e1e79d902a (sha256:e1e79d902ae9bf651cad91c90f581c725d6b4518be3185648ffe1ed28da2afa2)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`

## Event Spotlights
- `EVT_0030_rebellion_001_e3dc02b85d` REBELLION_ONSET (type=REBELLION_ONSET, payload=sha256:e3dc02b85d7d17f7f289b1956e10190e9d8ef1fb609f263f0b8c0b7f39b7bdf2)
- `EVT_0030_population_001_6c371bc5b1` galactic_union refugee stress=0.544 refugee_population=0.862 (type=REFUGEE_CRISIS, payload=sha256:6c371bc5b19d58809808e4ba2081bd7f756ad87c52b25637c3a7563052dcff91)
- `EVT_0030_rebellion_002_3f4a9ec941` velar_imperium civil war onset insurgent_strength=0.803 territory=0.054 (type=CIVIL_WAR_ONSET, payload=sha256:3f4a9ec9415da720f40aa8725656ef997ccd84e6c16c9387facb2746918b6600)
- `EVT_0030_intelligence_008_a53770a9f8` kaelar_orders compromised by tharaxian_nomads ci_strength=0.209 (type=INTELLIGENCE_COMPROMISE, payload=sha256:a53770a9f8cf295b1773657e3ebb187c99c0a16b1b68b556f640787c381cd21e)
- `EVT_0030_intelligence_001_ba058bfecb` galactic_union compromised by elari_ascendancy ci_strength=0.209 (type=INTELLIGENCE_COMPROMISE, payload=sha256:ba058bfecb87e49744d6a112dcca9413a932686ab2d71946aa4a506415e7d64e)

## Deterministic Samples
- `EVT_0030_population_015_79bdbce79c` ai_warlord -> prime_construct migration magnitude=0.0107 (type=POPULATION_MIGRATION, payload=sha256:79bdbce79c02b117b28c77fea913a164bf56f113d11914d71256e2fe7b1188a4)
- `EVT_0030_negotiation_001_22d1a8e80a` DIPLOMATIC_AGREEMENT (type=DIPLOMATIC_AGREEMENT, payload=sha256:22d1a8e80a2b554682438115d355d8f81b6403abac4408c10ca045eb2c18c8b6)
- `EVT_0030_population_013_513a157ebf` separatist_confed -> elari_ascendancy migration magnitude=0.0131 (type=POPULATION_MIGRATION, payload=sha256:513a157ebf859c54d8cbcbe7a32821dc9892c5cab80e479d132f10b2f804376e)

## Drift From Prior Run
- Baseline run: `true`
- Drift note: `No prior snapshot was available; this report establishes the baseline.`

## Next Step
- Next automation run should resume from turn `30` and advance one additional turn.
