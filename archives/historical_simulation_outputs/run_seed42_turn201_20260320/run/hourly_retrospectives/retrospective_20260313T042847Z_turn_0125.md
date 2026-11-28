# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-13T00:28:47.948015-04:00`
- Generated at (UTC): `2026-03-13T04:28:47.948015+00:00`
- Seed: `42`
- Previous turn: `124`
- Current turn: `125`
- Snapshot path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `4479`
- Ledger checkpoint hash: `sha256:91f74b4a72c52e29104e80576c83ee1e695cb050651c0684c94423322bc48593`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260313T042847Z_turn_0125.evidence.json`
- Latest evidence JSON path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 125: stability=0.353, risk=0.655, v3_events=37`
- Stability index: `0.353441`
- Risk index: `0.655293`
- V3 event count: `37`
- Turn event atoms: `37`

## Component Metrics
- Avg population stability: `0.079730`
- Avg leader legitimacy: `0.303952`
- Avg trust: `0.537399`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `0.000220`
- 3-turn risk slope: `-0.000353`
- 6-turn stability volatility: `0.002307`
- 6-turn risk volatility: `0.002520`
- 6-turn mean event count: `36.666667`

## Alerts
- [high] RISK_HIGH: `Risk index 0.655 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.353 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 37 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`

## L2 Narrative
The observable turn was dominated by population activity (17 of 37 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress.

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 125: population accounted for 17/37 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=17 intelligence=13 rebellion=7 technology=0 | event_type_counts POPULATION_MIGRATION=12 REFUGEE_CRISIS=5`
- Event refs: `EVT_0125_population_001_fbb4dbd88e (sha256:fbb4dbd88eb823130919f70307e8ffcfcd2432f7a811821360f4ad02a313d8b4) | EVT_0125_population_003_db052154e1 (sha256:db052154e1025ad201f37c860f413ec04827fdaedbbb54915329aabf8632d69c) | EVT_0125_population_004_7c10cb7575 (sha256:7c10cb7575279784772458db6d08442db105dba6b342cc672fccd3cb0975c1e0) | EVT_0125_population_005_e3648d05e7 (sha256:e3648d05e7422d6f8ed9636eba000ddf384ce196abd8f334640d95443bc826f0) | EVT_0125_population_002_52d6dc5b82 (sha256:52d6dc5b82e699bbd07c97c8e9ba380d9a8be1ca76eb5caab4d2450d2d061e5a)`
- Falsifier: `This claim is false if recomputing turn 125 from ledger checkpoint sha256:91f74b4a72c52e29104e80576c83ee1e695cb050651c0684c94423322bc48593 yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, elari_ascendancy, galactic_union, outer_colonies.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.432, elari_ascendancy territory=0.800 support=0.359, galactic_union territory=0.800 support=0.358, outer_colonies territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=2 STATE_FRAGMENTATION=4`
- Event refs: `EVT_0125_rebellion_004_446441e947 (sha256:446441e947ee516a40ea72dfb4d4ab8d6b528a29f125c059707ffe83a155e094) | EVT_0125_rebellion_002_ddf283a8ff (sha256:ddf283a8ff5fdff3f1d8a920136b407e0508379dfd67c00ef1c37aff6c76cf6a) | EVT_0125_rebellion_006_ce731474f3 (sha256:ce731474f3a14d0d8bc926611a8b88bc42529acd7d7f1571e80a5300e5eccc36) | EVT_0125_rebellion_005_d156652ad3 (sha256:d156652ad341e06fa73e238455b6e5496d9d2978b52059d5ef6d3b4de7a97ca4) | EVT_0125_rebellion_003_5715a5a1c9 (sha256:5715a5a1c977cd18cdbb19ff36b84cebed36ab591ae130f5728e77265331dbe9)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 10 compromise events touching 8 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=13 | defending_factions=ai_warlord, crimson_pact, galactic_union, kaelar_orders, outer_colonies, separatist_confed, tharaxian_nomads, vorran_clans | event_type_counts INTELLIGENCE_COMPROMISE=10 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0125_intelligence_003_e918228b1d (sha256:e918228b1d1ee8d36414a0c2092d03a55e39ca51303b4d299986522e3cb01da3) | EVT_0125_intelligence_010_bcf31ae425 (sha256:bcf31ae425477df21d481139e492f9b6b4c47f6c4eb721de9867e294416b63eb) | EVT_0125_intelligence_009_a2c1c16933 (sha256:a2c1c16933f77fcc6d5f26a157fdaaf1e5cabc65d3f769ace2699b0bd2056571) | EVT_0125_intelligence_007_2efbf5f2e5 (sha256:2efbf5f2e5c3ea4becf259605810cf2ea2304f26d3ace0fd66737c2acb531b52) | EVT_0125_intelligence_005_3acb4a9dff (sha256:3acb4a9dff2a78c1d33da18a2e1ee661c0670a80defd8c55a0a346828950f39f)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`

## Event Spotlights
- `EVT_0125_rebellion_004_446441e947` elari_ascendancy civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:446441e947ee516a40ea72dfb4d4ab8d6b528a29f125c059707ffe83a155e094)
- `EVT_0125_rebellion_002_ddf283a8ff` galactic_union civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:ddf283a8ff5fdff3f1d8a920136b407e0508379dfd67c00ef1c37aff6c76cf6a)
- `EVT_0125_population_001_fbb4dbd88e` galactic_union refugee stress=0.474 refugee_population=0.894 (type=REFUGEE_CRISIS, payload=sha256:fbb4dbd88eb823130919f70307e8ffcfcd2432f7a811821360f4ad02a313d8b4)
- `EVT_0125_rebellion_006_ce731474f3` outer_colonies fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:ce731474f3a14d0d8bc926611a8b88bc42529acd7d7f1571e80a5300e5eccc36)
- `EVT_0125_rebellion_005_d156652ad3` elari_ascendancy fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:d156652ad341e06fa73e238455b6e5496d9d2978b52059d5ef6d3b4de7a97ca4)

## Deterministic Samples
- `EVT_0125_population_010_309930c4fd` elari_ascendancy -> outer_colonies migration magnitude=0.0153 (type=POPULATION_MIGRATION, payload=sha256:309930c4fd5b2d3615f3b2c599429c0521f9fbeaf26247b5d755f750dbbc5bf4)
- `EVT_0125_rebellion_002_ddf283a8ff` galactic_union civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:ddf283a8ff5fdff3f1d8a920136b407e0508379dfd67c00ef1c37aff6c76cf6a)
- `EVT_0125_intelligence_005_3acb4a9dff` tharaxian_nomads compromised by elari_ascendancy ci_strength=0.217 (type=INTELLIGENCE_COMPROMISE, payload=sha256:3acb4a9dff2a78c1d33da18a2e1ee661c0670a80defd8c55a0a346828950f39f)

## Drift From Prior Run
- Stability delta: `+0.000207`
- Risk delta: `+0.000035`
- Prior summary: `Turn 124: stability=0.353, risk=0.655, v3_events=39`

## Next Step
- Next automation run should resume from turn `125` and advance one additional turn.
