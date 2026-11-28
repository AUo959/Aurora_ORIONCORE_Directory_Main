# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-13T20:41:38.018622-04:00`
- Generated at (UTC): `2026-03-14T00:41:38.018622+00:00`
- Seed: `42`
- Previous turn: `141`
- Current turn: `142`
- Snapshot path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `5218`
- Ledger checkpoint hash: `sha256:30063f44954d4aad469c43c02a9c2ea80b627880c8d33380893efd7a41d36112`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260314T004138Z_turn_0142.evidence.json`
- Latest evidence JSON path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 142: stability=0.358, risk=0.651, v3_events=48`
- Stability index: `0.358455`
- Risk index: `0.650528`
- V3 event count: `48`
- Turn event atoms: `48`

## Component Metrics
- Avg population stability: `0.089788`
- Avg leader legitimacy: `0.308952`
- Avg trust: `0.537372`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `0.003727`
- 3-turn risk slope: `-0.003236`
- 6-turn stability volatility: `0.003553`
- 6-turn risk volatility: `0.003340`
- 6-turn mean event count: `46.500000`

## Alerts
- [high] RISK_HIGH: `Risk index 0.651 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.358 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 48 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`

## L2 Narrative
The observable turn was dominated by population activity (16 of 48 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 142: population accounted for 16/48 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=16 intelligence=11 rebellion=7 technology=14 | event_type_counts POPULATION_MIGRATION=14 REFUGEE_CRISIS=2`
- Event refs: `EVT_0142_population_001_5cafd08d94 (sha256:5cafd08d943767f5a2a5470aa9ef10be878b5f39e8b754f43feaed91f2d7b595) | EVT_0142_population_002_3e6970562a (sha256:3e6970562aa9e984f2998aace2fadf26d06519f82c3ef6e813b5819435114e34) | EVT_0142_population_006_c2ec93632e (sha256:c2ec93632e3ae674b71ae81f203020ed4dfe8a52bb0ffa11958cf1aa061907b9) | EVT_0142_population_003_bede5ee49d (sha256:bede5ee49d437d2525aa101e829d62ed559cc0b780ab9f90601bd720202510f3) | EVT_0142_population_014_0186a626b0 (sha256:0186a626b0d04c617a7b548db968bf14bf06b766c983e9c85379ee0cde08f6ef)`
- Falsifier: `This claim is false if recomputing turn 142 from ledger checkpoint sha256:30063f44954d4aad469c43c02a9c2ea80b627880c8d33380893efd7a41d36112 yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, elari_ascendancy, galactic_union, outer_colonies.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.432, elari_ascendancy territory=0.800 support=0.359, galactic_union territory=0.800 support=0.358, outer_colonies territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=3 STATE_FRAGMENTATION=4`
- Event refs: `EVT_0142_rebellion_006_ac3a38c473 (sha256:ac3a38c47349a720390f93621620e005ef427940ae85f055080a84b0a530a66a) | EVT_0142_rebellion_004_ddd30b1204 (sha256:ddd30b1204b1fdd08490e4423388f1e148400fa2b5ef9587f51553c1ef505169) | EVT_0142_rebellion_002_de5b4a12c6 (sha256:de5b4a12c62d181b0da173dedbe634ef621719bf86789623544e4e45d5b97fd0) | EVT_0142_rebellion_007_c16c5d7514 (sha256:c16c5d751436c056bb4e0c304d25dd1e02530b9a769e65fd9c143b123f8be156) | EVT_0142_rebellion_005_48e5363187 (sha256:48e53631876c6b75bd1cf123e9d2af43b05326260de43c75448c52247621cc36)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 8 compromise events touching 7 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=11 | defending_factions=ai_warlord, galactic_union, kaelar_orders, outer_colonies, pmc_syndicate, vorran_clans, zyphari_compact | event_type_counts INTELLIGENCE_COMPROMISE=8 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0142_intelligence_003_a0725ee5bf (sha256:a0725ee5bf9ce507623baea048d93a1b2df38a15c02cf0887d2c4742e58d008c) | EVT_0142_intelligence_001_8bdaeb49db (sha256:8bdaeb49dbb48e8047be99cf7595e02a97a619d37762c492e94091cf2d81b0ce) | EVT_0142_intelligence_007_39d8087211 (sha256:39d808721189f9028fc972973a8366f68286796e98a92459ee45ecc322e18e2f) | EVT_0142_intelligence_002_e25678313a (sha256:e25678313a8b740bbeca1568cc5ad40a18a0fb5bfbe1c4ac1f66566db37871b2) | EVT_0142_intelligence_006_d7f063afd5 (sha256:d7f063afd53003403562b57395da1f28abc02683aee6e86bbc042841c965900a)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 2 diffusion events against 34 non-technology events.`
- Evidence: `phase_count technology=14 | event_type_count TECH_DIFFUSION=2`
- Event refs: `EVT_0142_technology_014_d5e4c51551 (sha256:d5e4c5155149d18f2c628604f9f20f7059ee5fb5cf252d83650172ff0cd1bcff) | EVT_0142_technology_013_cbc5c3d15b (sha256:cbc5c3d15b81915b80fc47ae3dcfa3cfeadbbb73c661951008c361f4b273a420)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0142_technology_012_efc0558dd8` TECH_BREAKTHROUGH_ADVANCED (type=TECH_BREAKTHROUGH_ADVANCED, payload=sha256:efc0558dd85a9f6a466e6e0f00262797c8cc5db090fab66ec5594f7953877c3b)
- `EVT_0142_technology_011_ba8c71eb2b` TECH_BREAKTHROUGH_ADVANCED (type=TECH_BREAKTHROUGH_ADVANCED, payload=sha256:ba8c71eb2bafaaffcc4b118701f6085b0fad37976560a88bd366bddc6cd4f265)
- `EVT_0142_technology_010_f0d43f28f9` TECH_BREAKTHROUGH_ADVANCED (type=TECH_BREAKTHROUGH_ADVANCED, payload=sha256:f0d43f28f9b0f630b3452b359297f0f1150dd1f42b0329a12c78c51e2622295b)
- `EVT_0142_technology_009_f3fd19b723` TECH_BREAKTHROUGH_ADVANCED (type=TECH_BREAKTHROUGH_ADVANCED, payload=sha256:f3fd19b7236e103e22129f39185c3fb74db2ebf1c46a9cf95b18293a575e9d39)
- `EVT_0142_technology_008_05a2687a6b` TECH_BREAKTHROUGH_ADVANCED (type=TECH_BREAKTHROUGH_ADVANCED, payload=sha256:05a2687a6bfedfcd91b878e44228486900aac9225d031efb58e960a153ff7387)

## Deterministic Samples
- `EVT_0142_technology_007_c9a44b1ebe` TECH_BREAKTHROUGH_ADVANCED (type=TECH_BREAKTHROUGH_ADVANCED, payload=sha256:c9a44b1ebe331420c0329e9b43538f3990f00140c2fa1866e0da42fa9effedb1)
- `EVT_0142_population_001_5cafd08d94` galactic_union refugee stress=0.479 refugee_population=0.894 (type=REFUGEE_CRISIS, payload=sha256:5cafd08d943767f5a2a5470aa9ef10be878b5f39e8b754f43feaed91f2d7b595)
- `EVT_0142_intelligence_004_8dffd44044` vorran_clans compromised by pmc_syndicate ci_strength=0.219 (type=INTELLIGENCE_COMPROMISE, payload=sha256:8dffd44044dd9ed06f5a5787a159adddf0048d90280bbde3f97c857ee82eb109)

## Drift From Prior Run
- Stability delta: `+0.000850`
- Risk delta: `-0.000599`
- Prior summary: `Turn 141: stability=0.358, risk=0.651, v3_events=30`

## Next Step
- Next automation run should resume from turn `142` and advance one additional turn.
