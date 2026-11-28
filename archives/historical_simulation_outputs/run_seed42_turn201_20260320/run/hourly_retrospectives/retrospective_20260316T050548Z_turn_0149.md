# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-16T01:05:48.782340-04:00`
- Generated at (UTC): `2026-03-16T05:05:48.782340+00:00`
- Seed: `42`
- Previous turn: `148`
- Current turn: `149`
- Snapshot path: `/sessions/cool-dazzling-hamilton/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/sessions/cool-dazzling-hamilton/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `5471`
- Ledger checkpoint hash: `sha256:5177be6610b7f5b9f5d6f9ccf605b92fd5844a66020f56bc738e47e2e6678fba`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/sessions/cool-dazzling-hamilton/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260316T050548Z_turn_0149.evidence.json`
- Latest evidence JSON path: `/sessions/cool-dazzling-hamilton/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 149: stability=0.359, risk=0.650, v3_events=30`
- Stability index: `0.358640`
- Risk index: `0.650219`
- V3 event count: `30`
- Turn event atoms: `30`

## Component Metrics
- Avg population stability: `0.091536`
- Avg leader legitimacy: `0.312810`
- Avg trust: `0.531037`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `0.000820`
- 3-turn risk slope: `-0.000890`
- 6-turn stability volatility: `0.004683`
- 6-turn risk volatility: `0.004432`
- 6-turn mean event count: `35.333333`

## Alerts
- [high] RISK_HIGH: `Risk index 0.650 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.359 is below threshold 0.480.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`

## L2 Narrative
The observable turn was dominated by population activity (12 of 30 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Named Operational Context
- Named actors: `none`
- Named organizations: `none`
- Named locations: `none`
- Mobile assets: `none`
- Logistics hotspots: `none`
- Pressure hotspots: `none`

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 149: population accounted for 12/30 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=12 intelligence=7 rebellion=8 technology=3 | event_type_counts POPULATION_MIGRATION=9 REFUGEE_CRISIS=3`
- Event refs: `EVT_0149_population_001_7e46431368 (sha256:7e46431368a216b11a50d78221a8438f90af3a0d215ee87f572145f0b7e92e5a) | EVT_0149_population_002_4a9fb17d55 (sha256:4a9fb17d55f282ebc9c8c06b683b0348d57b9ec5960ba951806c896874cba30e) | EVT_0149_population_003_6bf4b175ee (sha256:6bf4b175ee0c9bacae89298eeb529fc4cbd4b1bfea14e8bbc7f693c0839441d8) | EVT_0149_population_007_feebed6033 (sha256:feebed603343cc41d721f38e01365c4abddacb24989696297bfa7632d645a4c6) | EVT_0149_population_011_eb1090edd3 (sha256:eb1090edd3c067ae15cbe1d5f08dc84891dbde87e83ef4bda7d4c1a9f2d68150)`
- Falsifier: `This claim is false if recomputing turn 149 from ledger checkpoint sha256:5177be6610b7f5b9f5d6f9ccf605b92fd5844a66020f56bc738e47e2e6678fba yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, galactic_union, kaelar_orders, separatist_confed.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.420, galactic_union territory=0.800 support=0.408, kaelar_orders territory=0.800 support=0.424, separatist_confed territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=3 STATE_FRAGMENTATION=4`
- Event refs: `EVT_0149_rebellion_006_28fe44b857 (sha256:28fe44b85751dc999f6f6055e1f4576eaf046d038a723a81cb083c14db18cb46) | EVT_0149_rebellion_004_1c0e3a9447 (sha256:1c0e3a9447cf0a1b66831ce0e8be0748d670a70681ec81377a001becc253b743) | EVT_0149_rebellion_001_4aea3e2894 (sha256:4aea3e289478cfaca6326ff398ad42edbe298fe435abada73d1fdbc03dcfb328) | EVT_0149_rebellion_007_f3944d9f13 (sha256:f3944d9f13f7bc98db89f76424105c1609da3aac73fad3a44602046b4b6c5790) | EVT_0149_rebellion_005_dc70a2320f (sha256:dc70a2320fa9015dba8d7b65b7a3636d11c4c1f99b190aaec448f5947f0e5e31)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 4 compromise events touching 4 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=7 | defending_factions=ai_warlord, elari_ascendancy, kaelar_orders, vorran_clans | event_type_counts INTELLIGENCE_COMPROMISE=4 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0149_intelligence_003_a42464a71b (sha256:a42464a71bfa60bb6a1cc24c734ee802f84513a7fd399ecf82c38b9d1acd4d62) | EVT_0149_intelligence_002_62f3d9a22f (sha256:62f3d9a22f7fc47a5fff6a0def8380cb16b5a71197b102664d1f9fa1b41c3ede) | EVT_0149_intelligence_001_ad1e630066 (sha256:ad1e63006630258e36073366b17550b46493bed42863b9c43443240b1a3fd8cf) | EVT_0149_intelligence_004_cb9d654d3d (sha256:cb9d654d3dd5385604cd14c89670a0d9cedb57034b0a05c101ea6afdbfe6d30d) | EVT_0149_intelligence_007_d93f8826f1 (sha256:d93f8826f1360c1b1d8f713abafa2395d4e9afb39896c7db78ebf21579e738c6)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 3 diffusion events against 27 non-technology events.`
- Evidence: `phase_count technology=3 | event_type_count TECH_DIFFUSION=3`
- Event refs: `EVT_0149_technology_002_2923c0d9b3 (sha256:2923c0d9b3a584ea8ae5e9a4b2a66e5769675267c4ff30ee39ccef67e0b162e8) | EVT_0149_technology_001_e28a61bb00 (sha256:e28a61bb0097ce060657ea09b70f3975823c9b9bcf314fbf269e1bc404cf6641) | EVT_0149_technology_003_d33bf7fabc (sha256:d33bf7fabc0bc1856634344d22c013cee6a6467fb4a87ea6c4950af801b19188)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0149_population_001_7e46431368` galactic_union refugee stress=0.550 refugee_population=1.513 (type=REFUGEE_CRISIS, payload=sha256:7e46431368a216b11a50d78221a8438f90af3a0d215ee87f572145f0b7e92e5a)
- `EVT_0149_rebellion_006_28fe44b857` kaelar_orders civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:28fe44b85751dc999f6f6055e1f4576eaf046d038a723a81cb083c14db18cb46)
- `EVT_0149_rebellion_004_1c0e3a9447` separatist_confed civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:1c0e3a9447cf0a1b66831ce0e8be0748d670a70681ec81377a001becc253b743)
- `EVT_0149_rebellion_001_4aea3e2894` galactic_union civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:4aea3e289478cfaca6326ff398ad42edbe298fe435abada73d1fdbc03dcfb328)
- `EVT_0149_rebellion_007_f3944d9f13` kaelar_orders fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:f3944d9f13f7bc98db89f76424105c1609da3aac73fad3a44602046b4b6c5790)

## Deterministic Samples
- `EVT_0149_rebellion_004_1c0e3a9447` separatist_confed civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:1c0e3a9447cf0a1b66831ce0e8be0748d670a70681ec81377a001becc253b743)
- `EVT_0149_rebellion_002_5952f7013f` galactic_union fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:5952f7013f93282114867697d6d63af0ce500dd2bcc4f67c5e666cd0bc53cab5)
- `EVT_0149_population_004_4428be2c8c` zyphari_compact -> galactic_union migration magnitude=0.0105 (type=POPULATION_MIGRATION, payload=sha256:4428be2c8c11b7fd3197d2311a5d71e5db9a0ecc8ed328682027c25e7b6c8a94)

## Drift From Prior Run
- Stability delta: `-0.000066`
- Risk delta: `+0.000055`
- Prior summary: `Turn 148: stability=0.359, risk=0.650, v3_events=33`

## Next Step
- Next automation run should resume from turn `149` and advance one additional turn.
