# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-12T22:28:23.425551-04:00`
- Generated at (UTC): `2026-03-13T02:28:23.425551+00:00`
- Seed: `42`
- Previous turn: `121`
- Current turn: `122`
- Snapshot path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `4367`
- Ledger checkpoint hash: `sha256:71c052d35917026649c9ac7488b28580ab79b18fbc0e8aabc33c8a2ced56e1d5`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260313T022823Z_turn_0122.evidence.json`
- Latest evidence JSON path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 122: stability=0.351, risk=0.657, v3_events=41`
- Stability index: `0.351451`
- Risk index: `0.657227`
- V3 event count: `41`
- Turn event atoms: `41`

## Component Metrics
- Avg population stability: `0.074809`
- Avg leader legitimacy: `0.304286`
- Avg trust: `0.535928`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `0.001725`
- 3-turn risk slope: `-0.001887`
- 6-turn stability volatility: `0.001632`
- 6-turn risk volatility: `0.001740`
- 6-turn mean event count: `35.000000`

## Alerts
- [high] RISK_HIGH: `Risk index 0.657 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.351 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 41 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`

## L2 Narrative
The observable turn was dominated by intelligence activity (15 of 41 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 122: population accounted for 14/41 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=14 intelligence=15 rebellion=9 technology=3 | event_type_counts POPULATION_MIGRATION=11 REFUGEE_CRISIS=3`
- Event refs: `EVT_0122_population_001_f4e2df41d8 (sha256:f4e2df41d8787b624e7a27e322b871d0b1db2f04fc7e660abe40eb8484265159) | EVT_0122_population_003_3e8e9e652c (sha256:3e8e9e652cfbb722eb50bb24bf521b103e1f0b847b37fbde4b23260bdf5e4cb6) | EVT_0122_population_002_881036b352 (sha256:881036b35280b92e3c2215f919bdfd91f1bd73b695020594ec7ef76a95ba6d86) | EVT_0122_population_006_edcc1ca430 (sha256:edcc1ca43036386d5d2f518d307510de0182764a4dd853009c93f2e80fe3552a) | EVT_0122_population_012_afe62eab50 (sha256:afe62eab5080e70a9ec1a8ff1e8c5dcab692edb5f45f8b23113735da39d8c91e)`
- Falsifier: `This claim is false if recomputing turn 122 from ledger checkpoint sha256:71c052d35917026649c9ac7488b28580ab79b18fbc0e8aabc33c8a2ced56e1d5 yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, elari_ascendancy, galactic_union, outer_colonies.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.432, elari_ascendancy territory=0.800 support=0.359, galactic_union territory=0.800 support=0.358, outer_colonies territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=4 STATE_FRAGMENTATION=3`
- Event refs: `EVT_0122_rebellion_006_4f9cd48755 (sha256:4f9cd4875568ce9fbf27ce7a90259dc3debacd701cf4fe828c1117fc14185350) | EVT_0122_rebellion_004_3dac0eee9a (sha256:3dac0eee9a86f635e301bb6e1eae73366ba0c57b7a9b2dd1e9f5acdfa9324c93) | EVT_0122_rebellion_003_6e7f490a3d (sha256:6e7f490a3d80059920cda97432900f835cd8edc27ea92ca7da4943544fa4cf3e) | EVT_0122_rebellion_001_35c1d48ffd (sha256:35c1d48ffd3d218fa9f37326ce537d338e01830f7d3645038e7cd084869173fd) | EVT_0122_rebellion_007_a7581f2ede (sha256:a7581f2ede6ebb8530be622ef962bf31756c1a916efecc648576af9157803ea3)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 12 compromise events touching 9 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=15 | defending_factions=crimson_pact, elari_ascendancy, galactic_union, pmc_syndicate, separatist_confed, tharaxian_nomads, velar_imperium, vorran_clans, zyphari_compact | event_type_counts INTELLIGENCE_COMPROMISE=12 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0122_intelligence_008_21eb03c652 (sha256:21eb03c6529ba351d1ddc2f100691f0dd4743345f4ad3120c2dbb69b6f23a541) | EVT_0122_intelligence_006_b33aded73b (sha256:b33aded73bf90543c5db6a9a88806a35eb783b5fe26bc2325461228ba24dd2fe) | EVT_0122_intelligence_005_4680e2c0cb (sha256:4680e2c0cb3941df0124ee6b86db34f30eac3440b935a5884b291681e923b442) | EVT_0122_intelligence_004_6791522608 (sha256:679152260886cc88e2587c4738435d905706a9205a7ceb4a2723bf752a3e1d28) | EVT_0122_intelligence_003_81b6d28d35 (sha256:81b6d28d3586bf92e45f8d44412d5d3161d28c18845897d9e70a6b78fe657aea)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 3 diffusion events against 38 non-technology events.`
- Evidence: `phase_count technology=3 | event_type_count TECH_DIFFUSION=3`
- Event refs: `EVT_0122_technology_001_cfb9d40b05 (sha256:cfb9d40b059a5ce27ebbd0e8d58c727e0d7d8d47050b41b47c1d00b74d006574) | EVT_0122_technology_003_6ea364f215 (sha256:6ea364f21569344b545d174e2783b417557c72b6851cd3b562fe84eac50f0a37) | EVT_0122_technology_002_d1317bcb96 (sha256:d1317bcb96fbde5af19d83ba65026a0d377509d5160a9809cd78cab20ff689ab)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0122_rebellion_006_4f9cd48755` outer_colonies civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:4f9cd4875568ce9fbf27ce7a90259dc3debacd701cf4fe828c1117fc14185350)
- `EVT_0122_rebellion_004_3dac0eee9a` elari_ascendancy civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:3dac0eee9a86f635e301bb6e1eae73366ba0c57b7a9b2dd1e9f5acdfa9324c93)
- `EVT_0122_rebellion_003_6e7f490a3d` galactic_union civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:6e7f490a3d80059920cda97432900f835cd8edc27ea92ca7da4943544fa4cf3e)
- `EVT_0122_rebellion_001_35c1d48ffd` ai_warlord civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:35c1d48ffd3d218fa9f37326ce537d338e01830f7d3645038e7cd084869173fd)
- `EVT_0122_population_001_f4e2df41d8` galactic_union refugee stress=0.473 refugee_population=0.894 (type=REFUGEE_CRISIS, payload=sha256:f4e2df41d8787b624e7a27e322b871d0b1db2f04fc7e660abe40eb8484265159)

## Deterministic Samples
- `EVT_0122_rebellion_006_4f9cd48755` outer_colonies civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:4f9cd4875568ce9fbf27ce7a90259dc3debacd701cf4fe828c1117fc14185350)
- `EVT_0122_technology_003_6ea364f215` ai_warlord -> pmc_syndicate computing amount=0.0183 (type=TECH_DIFFUSION, payload=sha256:6ea364f21569344b545d174e2783b417557c72b6851cd3b562fe84eac50f0a37)
- `EVT_0122_population_006_edcc1ca430` elari_ascendancy -> outer_colonies migration magnitude=0.0203 (type=POPULATION_MIGRATION, payload=sha256:edcc1ca43036386d5d2f518d307510de0182764a4dd853009c93f2e80fe3552a)

## Drift From Prior Run
- Stability delta: `+0.003415`
- Risk delta: `-0.003335`
- Prior summary: `Turn 121: stability=0.348, risk=0.661, v3_events=34`

## Next Step
- Next automation run should resume from turn `122` and advance one additional turn.
