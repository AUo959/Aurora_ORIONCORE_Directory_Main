# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-19T01:05:04.287883-04:00`
- Generated at (UTC): `2026-03-19T05:05:04.287883+00:00`
- Seed: `42`
- Previous turn: `162`
- Current turn: `163`
- Snapshot path: `/sessions/bold-eloquent-ritchie/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/sessions/bold-eloquent-ritchie/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `6016`
- Ledger checkpoint hash: `sha256:971b8d7f1cd8ebfdf59b978c3d39b3caa23e945d4189665f414d69b2e499890f`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/sessions/bold-eloquent-ritchie/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260319T050504Z_turn_0163.evidence.json`
- Latest evidence JSON path: `/sessions/bold-eloquent-ritchie/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 163: stability=0.354, risk=0.654, v3_events=38`
- Stability index: `0.354067`
- Risk index: `0.654029`
- V3 event count: `38`
- Turn event atoms: `38`

## Component Metrics
- Avg population stability: `0.091089`
- Avg leader legitimacy: `0.300762`
- Avg trust: `0.527831`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `0.000034`
- 3-turn risk slope: `0.000014`
- 6-turn stability volatility: `0.001454`
- 6-turn risk volatility: `0.001073`
- 6-turn mean event count: `39.833333`

## Alerts
- [high] RISK_HIGH: `Risk index 0.654 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.354 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 38 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`

## L2 Narrative
The observable turn was dominated by intelligence activity (15 of 38 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Named Operational Context
- Named actors: `none`
- Named organizations: `none`
- Named locations: `none`
- Mobile assets: `none`
- Logistics hotspots: `none`
- Pressure hotspots: `none`

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 163: population accounted for 14/38 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=14 intelligence=15 rebellion=8 technology=1 | event_type_counts POPULATION_MIGRATION=10 REFUGEE_CRISIS=4`
- Event refs: `EVT_0163_population_001_9f8f3dced3 (sha256:9f8f3dced36a9b1924ccdcf93ba1f31c7f906cab7142e7ab0f1d2580c8784d6a) | EVT_0163_population_003_ca2fb55136 (sha256:ca2fb55136f8c73d2263fcfd5bb0d3d3a89511ad5bb6337e99c8cf4db7edc06a) | EVT_0163_population_004_ba0a6c1d3d (sha256:ba0a6c1d3d1bd9e879cfb94c6cea08fc87c86ceafec0b99fcb208b9a69c0b406) | EVT_0163_population_002_3d5a5c1462 (sha256:3d5a5c1462307e2426159299b8a23eb111bd4551f2e990a0bc9b083aec9029af) | EVT_0163_population_008_db3e91fc40 (sha256:db3e91fc40e1c6d0419cc786f5c3136de945bad108c3fd9055332b79c707f826)`
- Falsifier: `This claim is false if recomputing turn 163 from ledger checkpoint sha256:971b8d7f1cd8ebfdf59b978c3d39b3caa23e945d4189665f414d69b2e499890f yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, galactic_union, kaelar_orders, separatist_confed.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.420, galactic_union territory=0.800 support=0.408, kaelar_orders territory=0.800 support=0.424, separatist_confed territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=3 STATE_FRAGMENTATION=4`
- Event refs: `EVT_0163_rebellion_006_eb1897cc43 (sha256:eb1897cc4354ca46c828aac7d97ffb33922519121b2ab356f8d5ef7991a1d6ad) | EVT_0163_rebellion_004_78f766d212 (sha256:78f766d212c7e9db055c2c6011635084ff4d9df4005574523e9d255440f160d4) | EVT_0163_rebellion_001_71989e5483 (sha256:71989e54835f0c2985e46695a2240eaf71f2abfa3d1b1064e8ce78af2b5e85fa) | EVT_0163_rebellion_007_fe96103072 (sha256:fe9610307232bfbfb360d1a91af41f124137bec9975e3c5c898716f9646111fc) | EVT_0163_rebellion_005_b2fddce4e9 (sha256:b2fddce4e9eee89b411b1e428ad192a018d630a8773dd8f42f6d960c1439b5b7)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 12 compromise events touching 8 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=15 | defending_factions=ai_warlord, crimson_pact, elari_ascendancy, kaelar_orders, outer_colonies, pmc_syndicate, separatist_confed, tharaxian_nomads | event_type_counts INTELLIGENCE_COMPROMISE=12 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0163_intelligence_004_f845d191f9 (sha256:f845d191f9025e9906e27ca89460956eb5d3a506e353de26f5072f585467ec84) | EVT_0163_intelligence_006_30f529e8ae (sha256:30f529e8aec9255cf073c06fe48ade9d6ea535b152dac6da534fda6d0397a7ba) | EVT_0163_intelligence_005_c1972e3052 (sha256:c1972e3052904c9e461fa46a31f39df53ff6bebc98b768be419188416f0caeb0) | EVT_0163_intelligence_001_40e7f0ed28 (sha256:40e7f0ed28701d28be629e68598184b001c45639543ae2fdd6b6b64eddbe1cb4) | EVT_0163_intelligence_009_daaa68b60b (sha256:daaa68b60b43c6ec4ee76eb773eccd47f530ad836e4c52dcd9781c816672adb9)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 1 diffusion events against 37 non-technology events.`
- Evidence: `phase_count technology=1 | event_type_count TECH_DIFFUSION=1`
- Event refs: `EVT_0163_technology_001_5ccd0fc56e (sha256:5ccd0fc56ed142d2344dc3fac6b6db620f62251c77808fe2ff70bc3129371a9e)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0163_population_001_9f8f3dced3` galactic_union refugee stress=0.566 refugee_population=1.513 (type=REFUGEE_CRISIS, payload=sha256:9f8f3dced36a9b1924ccdcf93ba1f31c7f906cab7142e7ab0f1d2580c8784d6a)
- `EVT_0163_rebellion_006_eb1897cc43` kaelar_orders civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:eb1897cc4354ca46c828aac7d97ffb33922519121b2ab356f8d5ef7991a1d6ad)
- `EVT_0163_rebellion_004_78f766d212` separatist_confed civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:78f766d212c7e9db055c2c6011635084ff4d9df4005574523e9d255440f160d4)
- `EVT_0163_rebellion_001_71989e5483` galactic_union civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:71989e54835f0c2985e46695a2240eaf71f2abfa3d1b1064e8ce78af2b5e85fa)
- `EVT_0163_rebellion_007_fe96103072` kaelar_orders fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:fe9610307232bfbfb360d1a91af41f124137bec9975e3c5c898716f9646111fc)

## Deterministic Samples
- `EVT_0163_intelligence_009_daaa68b60b` separatist_confed compromised by kaelar_orders ci_strength=0.216 (type=INTELLIGENCE_COMPROMISE, payload=sha256:daaa68b60b43c6ec4ee76eb773eccd47f530ad836e4c52dcd9781c816672adb9)
- `EVT_0163_intelligence_011_39cf1b771a` pmc_syndicate compromised by elari_ascendancy ci_strength=0.217 (type=INTELLIGENCE_COMPROMISE, payload=sha256:39cf1b771a1b7ed6de1cb8829baf78872edcc77e35a9bb0f998fadbf271262bc)
- `EVT_0163_population_006_4eab43c33d` zyphari_compact -> velar_imperium migration magnitude=0.0114 (type=POPULATION_MIGRATION, payload=sha256:4eab43c33dd12ffc3d6d0728e3301d418e6f7487c5d4ee4a09293475a18a5705)

## Drift From Prior Run
- Stability delta: `-0.001022`
- Risk delta: `+0.000935`
- Prior summary: `Turn 162: stability=0.355, risk=0.653, v3_events=29`

## Next Step
- Next automation run should resume from turn `163` and advance one additional turn.
