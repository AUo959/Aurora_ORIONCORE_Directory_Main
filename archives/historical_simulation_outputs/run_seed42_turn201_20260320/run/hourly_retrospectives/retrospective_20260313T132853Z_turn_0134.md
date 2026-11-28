# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-13T09:28:53.547093-04:00`
- Generated at (UTC): `2026-03-13T13:28:53.547093+00:00`
- Seed: `42`
- Previous turn: `133`
- Current turn: `134`
- Snapshot path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `4865`
- Ledger checkpoint hash: `sha256:f8f0900788dba83f3434d89c91fa0b4c29863bc0e5d748138089af9c426f7485`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260313T132853Z_turn_0134.evidence.json`
- Latest evidence JSON path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 134: stability=0.344, risk=0.665, v3_events=31`
- Stability index: `0.343957`
- Risk index: `0.664526`
- V3 event count: `31`
- Turn event atoms: `31`

## Component Metrics
- Avg population stability: `0.056786`
- Avg leader legitimacy: `0.300000`
- Avg trust: `0.536328`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `-0.001021`
- 3-turn risk slope: `0.001263`
- 6-turn stability volatility: `0.002349`
- 6-turn risk volatility: `0.002250`
- 6-turn mean event count: `40.666667`

## Alerts
- [high] RISK_HIGH: `Risk index 0.665 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.344 is below threshold 0.480.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`

## L2 Narrative
The observable turn was dominated by population activity (13 of 31 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 134: population accounted for 13/31 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=13 intelligence=11 rebellion=6 technology=1 | event_type_counts POPULATION_MIGRATION=11 REFUGEE_CRISIS=2`
- Event refs: `EVT_0134_population_001_a7ad0b5b33 (sha256:a7ad0b5b33022d3c6de7e23e02dce7eba6ab3142c9dc28cbfe61fb83ec0e5a2a) | EVT_0134_population_002_bf74937671 (sha256:bf7493767199a58b8bffff169aa735780c916b570ec7ea32f651cef9b2a1df74) | EVT_0134_population_006_f99560c6d1 (sha256:f99560c6d11bcfb40d73d8b72620983804f7bda9147b204c1ce7cd2a3f819344) | EVT_0134_population_004_7dec347032 (sha256:7dec34703263b4ffddaed8d988088d99068bdc4a1957cea9ae37cd04e6a1af03) | EVT_0134_population_013_2c4b18bcf4 (sha256:2c4b18bcf40f080ce4773c3649a3a685b38ba271c399a6be28029863217e04a7)`
- Falsifier: `This claim is false if recomputing turn 134 from ledger checkpoint sha256:f8f0900788dba83f3434d89c91fa0b4c29863bc0e5d748138089af9c426f7485 yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, elari_ascendancy, galactic_union, outer_colonies.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.432, elari_ascendancy territory=0.800 support=0.359, galactic_union territory=0.800 support=0.358, outer_colonies territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=2 STATE_FRAGMENTATION=3`
- Event refs: `EVT_0134_rebellion_003_e74e895f9c (sha256:e74e895f9ce898c1608816e70b46fefb806ac2c0c5789c66d52406d66fd2d0a6) | EVT_0134_rebellion_001_472b12d8bd (sha256:472b12d8bd59e19084ea58c57f0e0f87fb033ed41dbdf5bccc23eeff5d8e6679) | EVT_0134_rebellion_005_1fbdd0326e (sha256:1fbdd0326eae9bac8553bfea5be7f90ba4cc20db9ca268663530e640de3ac7ae) | EVT_0134_rebellion_004_f4bc800106 (sha256:f4bc80010681b95c2ad2f0c4082c6a5f7b6d88f1b453f430c9aa293412c48c90) | EVT_0134_rebellion_002_fe28576146 (sha256:fe285761460052dd1a0bbb6d4adc08ef16ddf303ffa38e6a910605053f19140f)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 8 compromise events touching 5 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=11 | defending_factions=ai_warlord, galactic_union, pmc_syndicate, prime_construct, velar_imperium | event_type_counts INTELLIGENCE_COMPROMISE=8 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0134_intelligence_006_7e26aec51f (sha256:7e26aec51f1d0856376870ae0981cd9e8ee95ea1465acc4d11b246c3975211a3) | EVT_0134_intelligence_005_05b53ee750 (sha256:05b53ee7506fe2dc0dd62add668235c3e6e223a347e53394b7ae9fa8dbd6610d) | EVT_0134_intelligence_007_be04440f40 (sha256:be04440f406838f52bac2b09c7e8ada4fc67721494c3e382ad69b9e4d1ceff64) | EVT_0134_intelligence_004_0a3158871a (sha256:0a3158871a3a71d6f5b1493172bc0612f38a4e844751e5f3f7202ceb30174892) | EVT_0134_intelligence_008_9ecf0f9656 (sha256:9ecf0f9656a9b474c926d00b45e9ac1dfedb73081610c9c7ee811ebc5839783a)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 1 diffusion events against 30 non-technology events.`
- Evidence: `phase_count technology=1 | event_type_count TECH_DIFFUSION=1`
- Event refs: `EVT_0134_technology_001_2f39d3b071 (sha256:2f39d3b071a82905cdc50b6894a64018711bb9c84a32c4f87a77e4a3c85e6945)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0134_rebellion_003_e74e895f9c` elari_ascendancy civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:e74e895f9ce898c1608816e70b46fefb806ac2c0c5789c66d52406d66fd2d0a6)
- `EVT_0134_rebellion_001_472b12d8bd` galactic_union civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:472b12d8bd59e19084ea58c57f0e0f87fb033ed41dbdf5bccc23eeff5d8e6679)
- `EVT_0134_population_001_a7ad0b5b33` galactic_union refugee stress=0.477 refugee_population=0.894 (type=REFUGEE_CRISIS, payload=sha256:a7ad0b5b33022d3c6de7e23e02dce7eba6ab3142c9dc28cbfe61fb83ec0e5a2a)
- `EVT_0134_rebellion_005_1fbdd0326e` outer_colonies fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:1fbdd0326eae9bac8553bfea5be7f90ba4cc20db9ca268663530e640de3ac7ae)
- `EVT_0134_rebellion_004_f4bc800106` elari_ascendancy fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:f4bc80010681b95c2ad2f0c4082c6a5f7b6d88f1b453f430c9aa293412c48c90)

## Deterministic Samples
- `EVT_0134_intelligence_007_be04440f40` ai_warlord compromised by elari_ascendancy ci_strength=0.218 (type=INTELLIGENCE_COMPROMISE, payload=sha256:be04440f406838f52bac2b09c7e8ada4fc67721494c3e382ad69b9e4d1ceff64)
- `EVT_0134_population_007_5dae57e393` tharaxian_nomads -> outer_colonies migration magnitude=0.0098 (type=POPULATION_MIGRATION, payload=sha256:5dae57e39322c7dcc9de1c55242a282bcbaf25abcbd53f52defdb6c60da86f1d)
- `EVT_0134_population_003_bc4c77060d` velar_imperium -> galactic_union migration magnitude=0.0117 (type=POPULATION_MIGRATION, payload=sha256:bc4c77060d527d41a58caaa8baf7f80c48cbb8c934b3a59a17d2389fcf1400ea)

## Drift From Prior Run
- Stability delta: `-0.000701`
- Risk delta: `+0.000760`
- Prior summary: `Turn 133: stability=0.345, risk=0.664, v3_events=44`

## Next Step
- Next automation run should resume from turn `134` and advance one additional turn.
