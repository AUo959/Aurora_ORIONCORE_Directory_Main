# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-18T15:11:14.939681-04:00`
- Generated at (UTC): `2026-03-18T19:11:14.939681+00:00`
- Seed: `42`
- Previous turn: `154`
- Current turn: `155`
- Snapshot path: `/sessions/elegant-quirky-mendel/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/sessions/elegant-quirky-mendel/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `5692`
- Ledger checkpoint hash: `sha256:644ac179b9c9b68ed559f356d750122d8a090acac442dcbe8c765a82c5bf5259`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/sessions/elegant-quirky-mendel/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260318T191114Z_turn_0155.evidence.json`
- Latest evidence JSON path: `/sessions/elegant-quirky-mendel/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 155: stability=0.355, risk=0.654, v3_events=39`
- Stability index: `0.354600`
- Risk index: `0.653704`
- V3 event count: `39`
- Turn event atoms: `39`

## Component Metrics
- Avg population stability: `0.089053`
- Avg leader legitimacy: `0.304905`
- Avg trust: `0.527838`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `-0.001200`
- 3-turn risk slope: `0.001352`
- 6-turn stability volatility: `0.001619`
- 6-turn risk volatility: `0.001624`
- 6-turn mean event count: `36.833333`

## Alerts
- [high] RISK_HIGH: `Risk index 0.654 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.355 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 39 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`

## L2 Narrative
The observable turn was dominated by population activity (17 of 39 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Named Operational Context
- Named actors: `none`
- Named organizations: `none`
- Named locations: `none`
- Mobile assets: `none`
- Logistics hotspots: `none`
- Pressure hotspots: `none`

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 155: population accounted for 17/39 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=17 intelligence=13 rebellion=8 technology=1 | event_type_counts POPULATION_MIGRATION=13 REFUGEE_CRISIS=4`
- Event refs: `EVT_0155_population_001_c9f1e528d7 (sha256:c9f1e528d73752dfe977b7db40da00800c5ca4f07c000d138ae5dad16a80e490) | EVT_0155_population_003_be76b04e2f (sha256:be76b04e2fe24d4dc0b2af8ca4a8111be2d82d7b936117ee612008fbb11306f9) | EVT_0155_population_004_7548f88eae (sha256:7548f88eae0d6b4faecf4c9698803cd005a4ddd61bf9b59f6e8c563155a83d70) | EVT_0155_population_002_23e279d996 (sha256:23e279d996c2ebaa94827d47679016f60d4a1361c7cff88d0a2939104772632e) | EVT_0155_population_008_ef2ea66323 (sha256:ef2ea6632378c7a960dcad85edb8d769380f2e5d38f14feeec11ea198b45a55f)`
- Falsifier: `This claim is false if recomputing turn 155 from ledger checkpoint sha256:644ac179b9c9b68ed559f356d750122d8a090acac442dcbe8c765a82c5bf5259 yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, galactic_union, kaelar_orders, separatist_confed.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.420, galactic_union territory=0.800 support=0.408, kaelar_orders territory=0.800 support=0.424, separatist_confed territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=2 STATE_FRAGMENTATION=1`
- Event refs: `EVT_0155_rebellion_003_e55d9276c0 (sha256:e55d9276c04e2715db115a7afab0970a6a123799e417f662841959c904cb996e) | EVT_0155_rebellion_001_fc7797d338 (sha256:fc7797d338e23a9fdc28a5ad844ddb2911e8e41c5171c6ca99e8b4abc7ef3232) | EVT_0155_rebellion_004_5d72a2f36d (sha256:5d72a2f36d4df3a188a9e94d17aec694a42fcb202ee2b522be1f555e229ac25f)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 10 compromise events touching 6 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=13 | defending_factions=ai_warlord, pmc_syndicate, prime_construct, separatist_confed, tharaxian_nomads, zyphari_compact | event_type_counts INTELLIGENCE_COMPROMISE=10 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0155_intelligence_001_fb45e62605 (sha256:fb45e62605827f2b47b37810799c8c7a6904268d95f67b9338957ac2296e78dd) | EVT_0155_intelligence_010_4b5bd933a5 (sha256:4b5bd933a5d2a83919ca8aeb08f72d548f4740fc01a87059378cfda3057f06af) | EVT_0155_intelligence_008_74fe1a017a (sha256:74fe1a017a7d7c18cd829eb622941a03f3ed2517b645cc8159aa36e832af9ba8) | EVT_0155_intelligence_009_0b742f37de (sha256:0b742f37ded43c7ef8a6a8fd3652ba46e8ccdbb84d3197423d67fa558fad670e) | EVT_0155_intelligence_004_df179f42d5 (sha256:df179f42d5ef73b235e7ae86d14e88d72eb6d085e4feddfa2ee5bec1362aad62)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 1 diffusion events against 38 non-technology events.`
- Evidence: `phase_count technology=1 | event_type_count TECH_DIFFUSION=1`
- Event refs: `EVT_0155_technology_001_227a30b8e8 (sha256:227a30b8e817c523af332e14a00aee8bf35e1b930b0ca57f3a0184e20e913906)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0155_rebellion_002_372dc8d117` SEPARATIST_DECLARATION (type=SEPARATIST_DECLARATION, payload=sha256:372dc8d1177c569bdc5735b19897238c91aca2965f5481ec9e525435e8f07da6)
- `EVT_0155_population_001_c9f1e528d7` galactic_union refugee stress=0.558 refugee_population=1.513 (type=REFUGEE_CRISIS, payload=sha256:c9f1e528d73752dfe977b7db40da00800c5ca4f07c000d138ae5dad16a80e490)
- `EVT_0155_rebellion_003_e55d9276c0` ai_warlord civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:e55d9276c04e2715db115a7afab0970a6a123799e417f662841959c904cb996e)
- `EVT_0155_rebellion_001_fc7797d338` galactic_union civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:fc7797d338e23a9fdc28a5ad844ddb2911e8e41c5171c6ca99e8b4abc7ef3232)
- `EVT_0155_rebellion_004_5d72a2f36d` kaelar_orders fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:5d72a2f36d4df3a188a9e94d17aec694a42fcb202ee2b522be1f555e229ac25f)

## Deterministic Samples
- `EVT_0155_intelligence_001_fb45e62605` zyphari_compact compromised by pmc_syndicate ci_strength=0.212 (type=INTELLIGENCE_COMPROMISE, payload=sha256:fb45e62605827f2b47b37810799c8c7a6904268d95f67b9338957ac2296e78dd)
- `EVT_0155_population_006_29bc438458` pmc_syndicate -> galactic_union migration magnitude=0.0099 (type=POPULATION_MIGRATION, payload=sha256:29bc438458ad25f5eac175fe044a913f9cf9ed9a6f2ed6b82e8faaa0d7f7839b)
- `EVT_0155_population_003_be76b04e2f` prime_construct refugee stress=0.455 refugee_population=0.536 (type=REFUGEE_CRISIS, payload=sha256:be76b04e2fe24d4dc0b2af8ca4a8111be2d82d7b936117ee612008fbb11306f9)

## Drift From Prior Run
- Stability delta: `-0.000650`
- Risk delta: `+0.000464`
- Prior summary: `Turn 154: stability=0.355, risk=0.653, v3_events=32`

## Next Step
- Next automation run should resume from turn `155` and advance one additional turn.
