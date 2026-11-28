# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-16T00:19:23.906754-04:00`
- Generated at (UTC): `2026-03-16T04:19:23.906754+00:00`
- Seed: `42`
- Previous turn: `147`
- Current turn: `148`
- Snapshot path: `/sessions/awesome-gifted-sagan/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/sessions/awesome-gifted-sagan/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `5441`
- Ledger checkpoint hash: `sha256:92a364762edbec93449645550e653700d6f55e858de31aad74c2b74241b176c7`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/sessions/awesome-gifted-sagan/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260316T041923Z_turn_0148.evidence.json`
- Latest evidence JSON path: `/sessions/awesome-gifted-sagan/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 148: stability=0.359, risk=0.650, v3_events=33`
- Stability index: `0.358705`
- Risk index: `0.650164`
- V3 event count: `33`
- Turn event atoms: `33`

## Component Metrics
- Avg population stability: `0.091592`
- Avg leader legitimacy: `0.312714`
- Avg trust: `0.531336`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `0.004853`
- 3-turn risk slope: `-0.004418`
- 6-turn stability volatility: `0.004068`
- 6-turn risk volatility: `0.003850`
- 6-turn mean event count: `37.500000`

## Alerts
- [high] RISK_HIGH: `Risk index 0.650 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.359 is below threshold 0.480.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`

## L2 Narrative
The observable turn was dominated by population activity (14 of 33 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Named Operational Context
- Named actors: `none`
- Named organizations: `none`
- Named locations: `none`
- Mobile assets: `none`
- Logistics hotspots: `none`
- Pressure hotspots: `none`

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 148: population accounted for 14/33 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=14 intelligence=14 rebellion=4 technology=1 | event_type_counts POPULATION_MIGRATION=10 REFUGEE_CRISIS=4`
- Event refs: `EVT_0148_population_001_b594235007 (sha256:b5942350072e97ae2fcbec60877e7ff431fb67eaad4a0a71d5997525cda224fe) | EVT_0148_population_002_747446ae55 (sha256:747446ae555fdee982e6a3ec35b43fe6c11ef3f74ce612646cfd20353a49643e) | EVT_0148_population_003_2f1abac26a (sha256:2f1abac26ad70c7c61c21a2732d2cecf62a26f65e336268217137150ba71c5b6) | EVT_0148_population_004_79a1bac8c1 (sha256:79a1bac8c1d75c4045dd10745d57aa597f55171c631339cd2e9a67850a843b16) | EVT_0148_population_008_ab7c2e0e1e (sha256:ab7c2e0e1e06a97c18a9c4b695f0d067a21655e272663a6e5079f1122068212c)`
- Falsifier: `This claim is false if recomputing turn 148 from ledger checkpoint sha256:92a364762edbec93449645550e653700d6f55e858de31aad74c2b74241b176c7 yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, galactic_union, kaelar_orders, separatist_confed.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.420, galactic_union territory=0.800 support=0.408, kaelar_orders territory=0.800 support=0.424, separatist_confed territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=1 STATE_FRAGMENTATION=3`
- Event refs: `EVT_0148_rebellion_001_da90fbc6d2 (sha256:da90fbc6d2000e921f3e8fa6126fb319143efed0496d5fd5b31b39a85e3138a8) | EVT_0148_rebellion_004_2386aa5301 (sha256:2386aa530120e37c4463348b5fc2cd40fb02b24242005cd31e580f60c765f5e7) | EVT_0148_rebellion_003_718bdf7210 (sha256:718bdf72107f046aa9ec05899e65d7d43c8e87ed7725ee14e9e76e6332796c16) | EVT_0148_rebellion_002_7b5294bac3 (sha256:7b5294bac311394c158b5de1b4967ffc5853aeb1f3861e5f229d8ab1f5ccddb3)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 11 compromise events touching 9 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=14 | defending_factions=ai_warlord, crimson_pact, elari_ascendancy, pmc_syndicate, prime_construct, separatist_confed, tharaxian_nomads, velar_imperium, vorran_clans | event_type_counts INTELLIGENCE_COMPROMISE=11 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0148_intelligence_004_5b48f8c8b0 (sha256:5b48f8c8b0b6ee83c911b68380fe72e739c43d1c585aa6b8e7bdc5e20a6aedfb) | EVT_0148_intelligence_010_b3146fd2e0 (sha256:b3146fd2e0645d042d2da4f9a5b170111596c64abfcaf0297555569c5cff5099) | EVT_0148_intelligence_001_adb2be5a29 (sha256:adb2be5a29a55cc5706412b728b0e3f4c2ff3341e8d1e9a7f038f3d5d8023d12) | EVT_0148_intelligence_007_d3c53901f8 (sha256:d3c53901f8d3f98849db6c424e45c67103a5850bfe01ab81d028bd3ec0679dac) | EVT_0148_intelligence_002_0845e20259 (sha256:0845e20259685f2f16b2c77c09976b5a848d5436e8a1311573fd8a6284530831)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 1 diffusion events against 32 non-technology events.`
- Evidence: `phase_count technology=1 | event_type_count TECH_DIFFUSION=1`
- Event refs: `EVT_0148_technology_001_209d156e4f (sha256:209d156e4f7abafe0f8d137eba33ca1c8c40e26ed8030d1703fb169b8887b059)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0148_population_001_b594235007` galactic_union refugee stress=0.549 refugee_population=1.513 (type=REFUGEE_CRISIS, payload=sha256:b5942350072e97ae2fcbec60877e7ff431fb67eaad4a0a71d5997525cda224fe)
- `EVT_0148_rebellion_001_da90fbc6d2` galactic_union civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:da90fbc6d2000e921f3e8fa6126fb319143efed0496d5fd5b31b39a85e3138a8)
- `EVT_0148_rebellion_004_2386aa5301` separatist_confed fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:2386aa530120e37c4463348b5fc2cd40fb02b24242005cd31e580f60c765f5e7)
- `EVT_0148_rebellion_003_718bdf7210` ai_warlord fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:718bdf72107f046aa9ec05899e65d7d43c8e87ed7725ee14e9e76e6332796c16)
- `EVT_0148_rebellion_002_7b5294bac3` galactic_union fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:7b5294bac311394c158b5de1b4967ffc5853aeb1f3861e5f229d8ab1f5ccddb3)

## Deterministic Samples
- `EVT_0148_population_003_2f1abac26a` ai_warlord refugee stress=0.475 refugee_population=0.491 (type=REFUGEE_CRISIS, payload=sha256:2f1abac26ad70c7c61c21a2732d2cecf62a26f65e336268217137150ba71c5b6)
- `EVT_0148_intelligence_006_61604d5351` tharaxian_nomads compromised by galactic_union ci_strength=0.218 (type=INTELLIGENCE_COMPROMISE, payload=sha256:61604d535193f884666a099d2e1b5ae8e6d22a3c49635a2cfb1c192c0b0802ec)
- `EVT_0148_rebellion_004_2386aa5301` separatist_confed fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:2386aa530120e37c4463348b5fc2cd40fb02b24242005cd31e580f60c765f5e7)

## Drift From Prior Run
- Stability delta: `+0.001963`
- Risk delta: `-0.001696`
- Prior summary: `Turn 147: stability=0.357, risk=0.652, v3_events=38`

## Next Step
- Next automation run should resume from turn `148` and advance one additional turn.
