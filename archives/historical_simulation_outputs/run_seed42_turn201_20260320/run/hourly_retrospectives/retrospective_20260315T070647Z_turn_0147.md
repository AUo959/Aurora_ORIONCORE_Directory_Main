# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-15T03:06:47.866762-04:00`
- Generated at (UTC): `2026-03-15T07:06:47.866762+00:00`
- Seed: `42`
- Previous turn: `146`
- Current turn: `147`
- Snapshot path: `/sessions/sharp-zealous-mayer/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/sessions/sharp-zealous-mayer/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `5408`
- Ledger checkpoint hash: `sha256:ca3ce382bb54f4e121efecf180ecd540fb4435ebee720ab295acaf0c7364057b`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/sessions/sharp-zealous-mayer/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260315T070647Z_turn_0147.evidence.json`
- Latest evidence JSON path: `/sessions/sharp-zealous-mayer/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 147: stability=0.357, risk=0.652, v3_events=38`
- Stability index: `0.356743`
- Risk index: `0.651860`
- V3 event count: `38`
- Turn event atoms: `38`

## Component Metrics
- Avg population stability: `0.090564`
- Avg leader legitimacy: `0.307333`
- Avg trust: `0.531381`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `0.004371`
- 3-turn risk slope: `-0.004570`
- 6-turn stability volatility: `0.003855`
- 6-turn risk volatility: `0.003677`
- 6-turn mean event count: `40.000000`

## Alerts
- [high] RISK_HIGH: `Risk index 0.652 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.357 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 38 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`

## L2 Narrative
The observable turn was dominated by population activity (16 of 38 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Named Operational Context
- Named actors: `none`
- Named organizations: `none`
- Named locations: `none`
- Mobile assets: `none`
- Logistics hotspots: `none`
- Pressure hotspots: `none`

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 147: population accounted for 16/38 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=16 intelligence=14 rebellion=7 technology=1 | event_type_counts POPULATION_MIGRATION=14 REFUGEE_CRISIS=2`
- Event refs: `EVT_0147_population_001_7b7f713e37 (sha256:7b7f713e3785c169a53cd7a4721daadb92c708c87bdd7f8a366f48134777064c) | EVT_0147_population_002_50aa178ee8 (sha256:50aa178ee8962e998f169a8b94d0bddd8cceea83b42015597e07d768ed2ca9af) | EVT_0147_population_012_f540b3d92f (sha256:f540b3d92f04bf460b7441741b746ac65f7aecc29fef4660a397300cd40d6f15) | EVT_0147_population_011_876b24ac47 (sha256:876b24ac472b470125f0d534c9dbb92ef98c2355faad161db499ec7001878f48) | EVT_0147_population_014_97ada18c72 (sha256:97ada18c720eaec686f0aee9a7f76c18a43785a666f4310b5182e48bc4833276)`
- Falsifier: `This claim is false if recomputing turn 147 from ledger checkpoint sha256:ca3ce382bb54f4e121efecf180ecd540fb4435ebee720ab295acaf0c7364057b yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, galactic_union, kaelar_orders, separatist_confed.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.420, galactic_union territory=0.800 support=0.408, kaelar_orders territory=0.800 support=0.424, separatist_confed territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=2 STATE_FRAGMENTATION=3`
- Event refs: `EVT_0147_rebellion_003_49645ea75b (sha256:49645ea75b600fe88b3bc3e4a5c2998ba01f437055e8b88f251c1f4504e7725b) | EVT_0147_rebellion_001_a3dcbaa9a1 (sha256:a3dcbaa9a1389da5bd6bfd90f8ca8cd4df3554df76d4174f1df8f3bc94ab1a45) | EVT_0147_rebellion_005_585aa8b035 (sha256:585aa8b035edd958909d1db8506cd5262ae65fe9f26fb92e8ce5f16ab3340197) | EVT_0147_rebellion_004_cce92f1a40 (sha256:cce92f1a4049c6354796a7bd07d875226ade6ca1d85820a5835c4865f1d95e5d) | EVT_0147_rebellion_002_5ff3ce52cd (sha256:5ff3ce52cdab59d2ef4e193f823acb6b519b466b6e40f820b5aded115c33f96b)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 11 compromise events touching 9 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=14 | defending_factions=elari_ascendancy, galactic_union, kaelar_orders, outer_colonies, pmc_syndicate, separatist_confed, tharaxian_nomads, velar_imperium, zyphari_compact | event_type_counts INTELLIGENCE_COMPROMISE=11 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0147_intelligence_005_02485e62b6 (sha256:02485e62b6f384807ed0e6782961c55373171b1b8fae4bc5e04bf01f4e2c328f) | EVT_0147_intelligence_009_54cdecb261 (sha256:54cdecb261b7588c1441990137d1f628fd8e51097918d354e668085d2c6149ac) | EVT_0147_intelligence_007_431b1c10ce (sha256:431b1c10ce7d32435a64e9f559db2187baa580936e76a5f4afe1ea1892768cac) | EVT_0147_intelligence_002_65cd39604a (sha256:65cd39604ad4cd50656d55afb07389ab25d7c0929110f35cee3da80e5571a52b) | EVT_0147_intelligence_003_eeedfd5db1 (sha256:eeedfd5db1d7027613407788795ea64e89aac2c860dc9782ac4ade7aa8c045d6)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 1 diffusion events against 37 non-technology events.`
- Evidence: `phase_count technology=1 | event_type_count TECH_DIFFUSION=1`
- Event refs: `EVT_0147_technology_001_c688bf65bf (sha256:c688bf65bfbc3033f4c7c107bc8967ed1247497fdbd8b402a47f8d2dc79672b9)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0147_population_001_7b7f713e37` galactic_union refugee stress=0.548 refugee_population=1.513 (type=REFUGEE_CRISIS, payload=sha256:7b7f713e3785c169a53cd7a4721daadb92c708c87bdd7f8a366f48134777064c)
- `EVT_0147_rebellion_003_49645ea75b` separatist_confed civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:49645ea75b600fe88b3bc3e4a5c2998ba01f437055e8b88f251c1f4504e7725b)
- `EVT_0147_rebellion_001_a3dcbaa9a1` ai_warlord civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:a3dcbaa9a1389da5bd6bfd90f8ca8cd4df3554df76d4174f1df8f3bc94ab1a45)
- `EVT_0147_rebellion_005_585aa8b035` kaelar_orders fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:585aa8b035edd958909d1db8506cd5262ae65fe9f26fb92e8ce5f16ab3340197)
- `EVT_0147_rebellion_004_cce92f1a40` separatist_confed fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:cce92f1a4049c6354796a7bd07d875226ade6ca1d85820a5835c4865f1d95e5d)

## Deterministic Samples
- `EVT_0147_intelligence_011_2b3eeffa81` pmc_syndicate compromised by tharaxian_nomads ci_strength=0.219 (type=INTELLIGENCE_COMPROMISE, payload=sha256:2b3eeffa81fccb11addba9d869325de8988217b4a06784815bd5cd3b29f88798)
- `EVT_0147_population_002_50aa178ee8` prime_construct refugee stress=0.455 refugee_population=0.536 (type=REFUGEE_CRISIS, payload=sha256:50aa178ee8962e998f169a8b94d0bddd8cceea83b42015597e07d768ed2ca9af)
- `EVT_0147_intelligence_005_02485e62b6` elari_ascendancy compromised by tharaxian_nomads ci_strength=0.215 (type=INTELLIGENCE_COMPROMISE, payload=sha256:02485e62b6f384807ed0e6782961c55373171b1b8fae4bc5e04bf01f4e2c328f)

## Drift From Prior Run
- Stability delta: `+0.007739`
- Risk delta: `-0.007360`
- Prior summary: `Turn 146: stability=0.349, risk=0.659, v3_events=34`

## Next Step
- Next automation run should resume from turn `147` and advance one additional turn.
