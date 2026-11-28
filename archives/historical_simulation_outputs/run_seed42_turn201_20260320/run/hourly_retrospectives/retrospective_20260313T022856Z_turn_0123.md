# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-12T22:28:56.315375-04:00`
- Generated at (UTC): `2026-03-13T02:28:56.315375+00:00`
- Seed: `42`
- Previous turn: `122`
- Current turn: `123`
- Snapshot path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `4403`
- Ledger checkpoint hash: `sha256:ca97a29ae9a2b582aac3e12d88a573b2d8f13fe4f5e3c0432b1f15a29408c0da`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260313T022856Z_turn_0123.evidence.json`
- Latest evidence JSON path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 123: stability=0.353, risk=0.656, v3_events=36`
- Stability index: `0.352816`
- Risk index: `0.655990`
- V3 event count: `36`
- Turn event atoms: `36`

## Component Metrics
- Avg population stability: `0.076601`
- Avg leader legitimacy: `0.306190`
- Avg trust: `0.536594`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `0.002408`
- 3-turn risk slope: `-0.002505`
- 6-turn stability volatility: `0.001776`
- 6-turn risk volatility: `0.001888`
- 6-turn mean event count: `34.333333`

## Alerts
- [high] RISK_HIGH: `Risk index 0.656 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.353 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 36 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`

## L2 Narrative
The observable turn was dominated by population activity (14 of 36 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 123: population accounted for 14/36 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=14 intelligence=13 rebellion=6 technology=3 | event_type_counts POPULATION_MIGRATION=12 REFUGEE_CRISIS=2`
- Event refs: `EVT_0123_population_002_7c3de21b34 (sha256:7c3de21b34c7a6cf20f0d8d2e174a6d9a6ed53080ab72fa22f48f5cabddb5efb) | EVT_0123_population_001_299eae1332 (sha256:299eae1332335191effbc6dbaf6093927a2be319c547e81d45d4b7ad92c636cb) | EVT_0123_population_003_95f0c5168e (sha256:95f0c5168e5093b55da24b9daf916647d97771ba5b0f462ed415af28d0234351) | EVT_0123_population_006_175a70bcfb (sha256:175a70bcfbc57e98d4ba51aa9c25e90357039a2f025d235cd424321bf4413fc3) | EVT_0123_population_005_cba8cf259d (sha256:cba8cf259d3a91689902f05bffe91c37caab39fc9507e8327793a244c8bfbc06)`
- Falsifier: `This claim is false if recomputing turn 123 from ledger checkpoint sha256:ca97a29ae9a2b582aac3e12d88a573b2d8f13fe4f5e3c0432b1f15a29408c0da yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, elari_ascendancy, galactic_union, outer_colonies.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.432, elari_ascendancy territory=0.800 support=0.359, galactic_union territory=0.800 support=0.358, outer_colonies territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=2 STATE_FRAGMENTATION=3`
- Event refs: `EVT_0123_rebellion_004_8ee47a63a0 (sha256:8ee47a63a087c756103f8cbeac2240aa421a83dcdf267ecf98464010a097555c) | EVT_0123_rebellion_001_10c72953fb (sha256:10c72953fba899e84fe12a8ce393860f5b0b18315019d5f8e0bb3f6f09803161) | EVT_0123_rebellion_005_8533b5c8b4 (sha256:8533b5c8b42418a2aa07de51cc3b1c69418afd8cfa44f2654a317604d297a8d9) | EVT_0123_rebellion_003_7ff4b56647 (sha256:7ff4b56647a65f083f08c3d4b072a02f803979aca319a31af870ef5a3a78eb29) | EVT_0123_rebellion_002_0d6487a1bb (sha256:0d6487a1bbc91eda7fa4216f834986d8a2c8a1ea68cd712d1d4351fa8768973d)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 10 compromise events touching 7 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=13 | defending_factions=crimson_pact, outer_colonies, pmc_syndicate, separatist_confed, tharaxian_nomads, vorran_clans, zyphari_compact | event_type_counts INTELLIGENCE_COMPROMISE=10 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0123_intelligence_009_1c607cc92e (sha256:1c607cc92ed7eeb8415f2997d4b8f0f436a3a211fd6bd53b035ca06de3be7f84) | EVT_0123_intelligence_005_6353f5ebec (sha256:6353f5ebecd6305e55ae4ba8642523ddb81798406c1909bb84923c3d4bee2db6) | EVT_0123_intelligence_004_9d9fe626d0 (sha256:9d9fe626d0efea6aa36e75b34eba6058955ebd9d95c9fd98a95234a84a4e0ffd) | EVT_0123_intelligence_002_f459924e1f (sha256:f459924e1f06439783232bf4d2f8e3f1105fb4cea3fc88d09bbb336e81a05d08) | EVT_0123_intelligence_010_87d8d2feab (sha256:87d8d2feaba4825d675a428158ad41c8d778d7b7d83cb0f20dc1a5c26e403e70)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 3 diffusion events against 33 non-technology events.`
- Evidence: `phase_count technology=3 | event_type_count TECH_DIFFUSION=3`
- Event refs: `EVT_0123_technology_001_b93d82f953 (sha256:b93d82f95386c0a8e2f8ed9556eda3c536eff63f772c4fab7df1c933e01ae761) | EVT_0123_technology_002_4ddad45d69 (sha256:4ddad45d69c0ef6f71602927a977c8c54de4418fb82121fc544634c712760303) | EVT_0123_technology_003_00f328ed90 (sha256:00f328ed90423b4c95f01e61bd340368f2df71206b6a70222d9851474a0afcad)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0123_rebellion_004_8ee47a63a0` elari_ascendancy civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:8ee47a63a087c756103f8cbeac2240aa421a83dcdf267ecf98464010a097555c)
- `EVT_0123_rebellion_001_10c72953fb` ai_warlord civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:10c72953fba899e84fe12a8ce393860f5b0b18315019d5f8e0bb3f6f09803161)
- `EVT_0123_rebellion_005_8533b5c8b4` outer_colonies fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:8533b5c8b42418a2aa07de51cc3b1c69418afd8cfa44f2654a317604d297a8d9)
- `EVT_0123_rebellion_003_7ff4b56647` galactic_union fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:7ff4b56647a65f083f08c3d4b072a02f803979aca319a31af870ef5a3a78eb29)
- `EVT_0123_rebellion_002_0d6487a1bb` ai_warlord fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:0d6487a1bbc91eda7fa4216f834986d8a2c8a1ea68cd712d1d4351fa8768973d)

## Deterministic Samples
- `EVT_0123_population_009_efab9faba3` prime_construct -> vorran_clans migration magnitude=0.0149 (type=POPULATION_MIGRATION, payload=sha256:efab9faba348cebaf2213717ada898a414b8a00625c1faba0f420173ca1b8f5b)
- `EVT_0123_intelligence_009_1c607cc92e` crimson_pact compromised by outer_colonies ci_strength=0.215 (type=INTELLIGENCE_COMPROMISE, payload=sha256:1c607cc92ed7eeb8415f2997d4b8f0f436a3a211fd6bd53b035ca06de3be7f84)
- `EVT_0123_population_008_4678c1bc89` tharaxian_nomads -> vorran_clans migration magnitude=0.0120 (type=POPULATION_MIGRATION, payload=sha256:4678c1bc899a82145a8f408ca85520a3c0f652dbb33c33f94821d821f4127646)

## Drift From Prior Run
- Stability delta: `+0.001365`
- Risk delta: `-0.001237`
- Prior summary: `Turn 122: stability=0.351, risk=0.657, v3_events=41`

## Next Step
- Next automation run should resume from turn `123` and advance one additional turn.
