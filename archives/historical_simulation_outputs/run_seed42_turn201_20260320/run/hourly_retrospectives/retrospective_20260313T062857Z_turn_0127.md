# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-13T02:28:57.541927-04:00`
- Generated at (UTC): `2026-03-13T06:28:57.541927+00:00`
- Seed: `42`
- Previous turn: `126`
- Current turn: `127`
- Snapshot path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `4581`
- Ledger checkpoint hash: `sha256:f71f8e926bc9f6e6d027c9419bf2e3194238da20a4d2b4d7427fd7a6415675ab`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260313T062857Z_turn_0127.evidence.json`
- Latest evidence JSON path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 127: stability=0.355, risk=0.654, v3_events=43`
- Stability index: `0.355344`
- Risk index: `0.653627`
- V3 event count: `43`
- Turn event atoms: `43`

## Component Metrics
- Avg population stability: `0.081033`
- Avg leader legitimacy: `0.309190`
- Avg trust: `0.536901`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `0.001172`
- 3-turn risk slope: `-0.000686`
- 6-turn stability volatility: `0.001474`
- 6-turn risk volatility: `0.001433`
- 6-turn mean event count: `42.500000`

## Alerts
- [high] RISK_HIGH: `Risk index 0.654 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.355 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 43 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`

## L2 Narrative
The observable turn was dominated by population activity (20 of 43 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 127: population accounted for 20/43 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=20 intelligence=16 rebellion=6 technology=1 | event_type_counts POPULATION_MIGRATION=18 REFUGEE_CRISIS=2`
- Event refs: `EVT_0127_population_001_644771a9f8 (sha256:644771a9f89d156f73225a94bf824356863be0336ff8b44fb8c919ddeef70109) | EVT_0127_population_002_c9cb03d7cc (sha256:c9cb03d7cc4ac9bc42474404d2466304259b64aec3ca2cadd414487b3b77260f) | EVT_0127_population_009_25e720bacd (sha256:25e720bacdba065df8a2c94e5b71dfad72658e64cb1220fc92f4b19b7f9f9dca) | EVT_0127_population_003_3a576f47ca (sha256:3a576f47ca8382bb45f559fc7fa6d72c632c2afa4ec9c35bf5328a247f86d977) | EVT_0127_population_007_2041d1dddc (sha256:2041d1dddcb23724155102c008e85bf70d3e168d1ef8f5b7dc92bcf9d05151b0)`
- Falsifier: `This claim is false if recomputing turn 127 from ledger checkpoint sha256:f71f8e926bc9f6e6d027c9419bf2e3194238da20a4d2b4d7427fd7a6415675ab yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, elari_ascendancy, galactic_union, outer_colonies.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.432, elari_ascendancy territory=0.800 support=0.359, galactic_union territory=0.800 support=0.358, outer_colonies territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=1 STATE_FRAGMENTATION=3`
- Event refs: `EVT_0127_rebellion_003_78a57aa076 (sha256:78a57aa076c1f5ef68cf9cdeff74f9d9a1288ffd3f5923337b1fa974f8649cd3) | EVT_0127_rebellion_005_dbb4ce437a (sha256:dbb4ce437a5a181d8dae659cb411b4412d77e96c4ec8df912740f58e2cadef99) | EVT_0127_rebellion_004_af1c24c7d7 (sha256:af1c24c7d7422174cf72d9df8de7b137191614bbc5972d9fe743447e9067d80f) | EVT_0127_rebellion_001_0e15171c1f (sha256:0e15171c1fc9bffacae9a238f3403b80bd0fd9b96aff254c6111261d4b0fce82)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 13 compromise events touching 10 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=16 | defending_factions=ai_warlord, crimson_pact, elari_ascendancy, kaelar_orders, outer_colonies, pmc_syndicate, prime_construct, velar_imperium, vorran_clans, zyphari_compact | event_type_counts INTELLIGENCE_COMPROMISE=13 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0127_intelligence_011_163e4b5e89 (sha256:163e4b5e89287c4b55ce0b27ffd636918cc296812bf7af88286c74ffc5d7ce34) | EVT_0127_intelligence_013_958968f746 (sha256:958968f7469b2169ffb68fb70704ad92a648400bb5f135218899bbae9b0e0f35) | EVT_0127_intelligence_010_49708c6ef1 (sha256:49708c6ef1a583ec91250cb29795fdd5abae1b2f30bd92ed528b2e0a94339c30) | EVT_0127_intelligence_009_970e98e286 (sha256:970e98e286e060a22f9720048c89e6cacd09261cfe8b06931e8033bfae04096b) | EVT_0127_intelligence_008_02668bade0 (sha256:02668bade0bdb1eba20ec3cae97a49d8e49ff2cd5d4ddc9f226ab31d9951fa66)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 1 diffusion events against 42 non-technology events.`
- Evidence: `phase_count technology=1 | event_type_count TECH_DIFFUSION=1`
- Event refs: `EVT_0127_technology_001_a4ae62edb7 (sha256:a4ae62edb79cbe6336f0c5191e60789e72fe4697d788f7589d21bc181a987073)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0127_rebellion_002_dc6128adc3` SEPARATIST_DECLARATION (type=SEPARATIST_DECLARATION, payload=sha256:dc6128adc3e1a4270ab1e63e13e68f4c5a31007d901b14045037fc0ed01b3951)
- `EVT_0127_rebellion_003_78a57aa076` elari_ascendancy civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:78a57aa076c1f5ef68cf9cdeff74f9d9a1288ffd3f5923337b1fa974f8649cd3)
- `EVT_0127_population_001_644771a9f8` galactic_union refugee stress=0.476 refugee_population=0.894 (type=REFUGEE_CRISIS, payload=sha256:644771a9f89d156f73225a94bf824356863be0336ff8b44fb8c919ddeef70109)
- `EVT_0127_rebellion_005_dbb4ce437a` outer_colonies fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:dbb4ce437a5a181d8dae659cb411b4412d77e96c4ec8df912740f58e2cadef99)
- `EVT_0127_rebellion_004_af1c24c7d7` elari_ascendancy fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:af1c24c7d7422174cf72d9df8de7b137191614bbc5972d9fe743447e9067d80f)

## Deterministic Samples
- `EVT_0127_intelligence_005_6a721cca3d` vorran_clans compromised by tharaxian_nomads ci_strength=0.218 (type=INTELLIGENCE_COMPROMISE, payload=sha256:6a721cca3d5bf005f5adc5989eacd0d57f433c4394033ba6d68462acc1232579)
- `EVT_0127_population_010_0d1d06fdf0` prime_construct -> outer_colonies migration magnitude=0.0109 (type=POPULATION_MIGRATION, payload=sha256:0d1d06fdf00902b01ea93f8601c059e4f11252474f0d3da9946bee2382778d23)
- `EVT_0127_population_017_2714cce721` separatist_confed -> kaelar_orders migration magnitude=0.0084 (type=POPULATION_MIGRATION, payload=sha256:2714cce721c1e0a5b0590160d8c7bc0dd10411a77570e9739f04cb1af496cabb)

## Drift From Prior Run
- Stability delta: `+0.004592`
- Risk delta: `-0.003990`
- Prior summary: `Turn 126: stability=0.351, risk=0.658, v3_events=59`

## Next Step
- Next automation run should resume from turn `127` and advance one additional turn.
