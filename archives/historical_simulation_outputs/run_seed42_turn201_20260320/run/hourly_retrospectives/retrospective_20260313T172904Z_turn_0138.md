# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-13T13:29:04.564686-04:00`
- Generated at (UTC): `2026-03-13T17:29:04.564686+00:00`
- Seed: `42`
- Previous turn: `137`
- Current turn: `138`
- Snapshot path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `5023`
- Ledger checkpoint hash: `sha256:0afbca903706086d6f591f938d493f20b012592b77d732ac8436c47a0fbb63bd`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260313T172904Z_turn_0138.evidence.json`
- Latest evidence JSON path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 138: stability=0.349, risk=0.660, v3_events=42`
- Stability index: `0.348670`
- Risk index: `0.659750`
- V3 event count: `42`
- Turn event atoms: `42`

## Component Metrics
- Avg population stability: `0.071247`
- Avg leader legitimacy: `0.299333`
- Avg trust: `0.535733`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `-0.000665`
- 3-turn risk slope: `0.000375`
- 6-turn stability volatility: `0.002857`
- 6-turn risk volatility: `0.003104`
- 6-turn mean event count: `38.833333`

## Alerts
- [high] RISK_HIGH: `Risk index 0.660 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.349 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 42 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`

## L2 Narrative
The observable turn was dominated by population activity (18 of 42 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 138: population accounted for 18/42 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=18 intelligence=12 rebellion=9 technology=3 | event_type_counts POPULATION_MIGRATION=14 REFUGEE_CRISIS=4`
- Event refs: `EVT_0138_population_001_f60e16d18c (sha256:f60e16d18c84d0144acfc790aaef683dc6b0adf7977616361a2d0f201d17b106) | EVT_0138_population_003_96a7cbf38f (sha256:96a7cbf38fadfbe2f38065f9e8ebfea634e1c2c9e39d1f7d1ebc1c8ac467cadb) | EVT_0138_population_004_ab84fed8c5 (sha256:ab84fed8c5bab98c39060aef66d9aa2a2576f9d4caaf811fb2ba4b6913434c04) | EVT_0138_population_002_6a67e22642 (sha256:6a67e226420e270cd895c3ad0915b90ed84fcc08f817d6401e74ef37df583059) | EVT_0138_population_005_a8209c9d15 (sha256:a8209c9d1508452cdb534a2d18432c1f05a177f8c68d1583acbb6d9a10d54d68)`
- Falsifier: `This claim is false if recomputing turn 138 from ledger checkpoint sha256:0afbca903706086d6f591f938d493f20b012592b77d732ac8436c47a0fbb63bd yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, elari_ascendancy, galactic_union, outer_colonies.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.432, elari_ascendancy territory=0.800 support=0.359, galactic_union territory=0.800 support=0.358, outer_colonies territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=3 STATE_FRAGMENTATION=4`
- Event refs: `EVT_0138_rebellion_006_77ee13f47d (sha256:77ee13f47d6eead93e671c6269e42e42a5b4f5f03065a9433adf4015eedece96) | EVT_0138_rebellion_004_f53b90e6c9 (sha256:f53b90e6c97cd583fc2cef8cae9b78f7ebac3607dd452e21a2ff49b160cce7ec) | EVT_0138_rebellion_002_49436fd922 (sha256:49436fd922c90797e47c0bf7bf13b6de408a2d7c75bd5b8c5f71f0285c86aa23) | EVT_0138_rebellion_007_e33a8bfe62 (sha256:e33a8bfe62542e52a9aa13389796a8679f34c681e287d68126ef927f780a7328) | EVT_0138_rebellion_005_8a8d7e0af4 (sha256:8a8d7e0af414f6c8e15af5721a200059eedc4b00b241a1c485efe71360b8ef87)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 9 compromise events touching 7 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=12 | defending_factions=ai_warlord, crimson_pact, elari_ascendancy, kaelar_orders, pmc_syndicate, prime_construct, vorran_clans | event_type_counts INTELLIGENCE_COMPROMISE=9 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0138_intelligence_007_b60cc5a698 (sha256:b60cc5a69890f1f11b093dbc7ce2daf8fe79f509a79cad2455d2b70481118537) | EVT_0138_intelligence_003_2c2e65047d (sha256:2c2e65047daa36b1ad5d1487a99fd1a81d4926dad25512c3293ab276655ec033) | EVT_0138_intelligence_001_44dab4768b (sha256:44dab4768b70067f8c225b3693881226df5bada7e082a74be74841d4ded02096) | EVT_0138_intelligence_008_a576abccb2 (sha256:a576abccb24d2e539f5a42684aeb4342a7ecc13994ca64da892274b4de784dfc) | EVT_0138_intelligence_006_9e49cd907d (sha256:9e49cd907db4ebbe83be9cd2744437fec4c1d00338e1a158485de6b9b55eba47)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 3 diffusion events against 39 non-technology events.`
- Evidence: `phase_count technology=3 | event_type_count TECH_DIFFUSION=3`
- Event refs: `EVT_0138_technology_001_853b5916c8 (sha256:853b5916c8f04248343a939f092e6728233578ed5e40817469ed2fd2c5a5e5aa) | EVT_0138_technology_002_73492984b3 (sha256:73492984b3edf3172dd1039d8be8223bde2f0c3f3d6c8d047e87e91fa866b22b) | EVT_0138_technology_003_dce1224e44 (sha256:dce1224e44848ee0a61a6e4f5bbe9a4e7ba2a301f4ec567813c16d2e7ab8af9e)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0138_rebellion_006_77ee13f47d` outer_colonies civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:77ee13f47d6eead93e671c6269e42e42a5b4f5f03065a9433adf4015eedece96)
- `EVT_0138_rebellion_004_f53b90e6c9` elari_ascendancy civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:f53b90e6c97cd583fc2cef8cae9b78f7ebac3607dd452e21a2ff49b160cce7ec)
- `EVT_0138_rebellion_002_49436fd922` galactic_union civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:49436fd922c90797e47c0bf7bf13b6de408a2d7c75bd5b8c5f71f0285c86aa23)
- `EVT_0138_population_001_f60e16d18c` galactic_union refugee stress=0.478 refugee_population=0.894 (type=REFUGEE_CRISIS, payload=sha256:f60e16d18c84d0144acfc790aaef683dc6b0adf7977616361a2d0f201d17b106)
- `EVT_0138_rebellion_007_e33a8bfe62` outer_colonies fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:e33a8bfe62542e52a9aa13389796a8679f34c681e287d68126ef927f780a7328)

## Deterministic Samples
- `EVT_0138_rebellion_008_b88d6d0fb3` outer_colonies mass conscription trigger=internal_conflict active_insurgencies=1 (type=MASS_CONSCRIPTION, payload=sha256:b88d6d0fb3676cbf12e23c481b515ff17115c03aa28450173ba4acd3c7608e63)
- `EVT_0138_population_017_2044927b42` pmc_syndicate -> tharaxian_nomads migration magnitude=0.0061 (type=POPULATION_MIGRATION, payload=sha256:2044927b42f723e0be8c6ff0b46f8346682fb160a07bafb2dba0037fd45ae54e)
- `EVT_0138_population_004_ab84fed8c5` ai_warlord refugee stress=0.440 refugee_population=0.486 (type=REFUGEE_CRISIS, payload=sha256:ab84fed8c5bab98c39060aef66d9aa2a2576f9d4caaf811fb2ba4b6913434c04)

## Drift From Prior Run
- Stability delta: `-0.003737`
- Risk delta: `+0.003572`
- Prior summary: `Turn 137: stability=0.352, risk=0.656, v3_events=42`

## Next Step
- Next automation run should resume from turn `138` and advance one additional turn.
