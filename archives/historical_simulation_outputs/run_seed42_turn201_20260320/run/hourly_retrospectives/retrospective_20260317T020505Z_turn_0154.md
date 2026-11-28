# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-16T22:05:05.758044-04:00`
- Generated at (UTC): `2026-03-17T02:05:05.758044+00:00`
- Seed: `42`
- Previous turn: `153`
- Current turn: `154`
- Snapshot path: `/sessions/dazzling-nice-euler/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/sessions/dazzling-nice-euler/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `5653`
- Ledger checkpoint hash: `sha256:4d549037516e194a88faa8e83851b6af787bccd3da8ddedaa04ca40024d7639c`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/sessions/dazzling-nice-euler/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260317T020505Z_turn_0154.evidence.json`
- Latest evidence JSON path: `/sessions/dazzling-nice-euler/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 154: stability=0.355, risk=0.653, v3_events=32`
- Stability index: `0.355249`
- Risk index: `0.653241`
- V3 event count: `32`
- Turn event atoms: `32`

## Component Metrics
- Avg population stability: `0.087820`
- Avg leader legitimacy: `0.307905`
- Avg trust: `0.528564`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `-0.001375`
- 3-turn risk slope: `0.001120`
- 6-turn stability volatility: `0.001295`
- 6-turn risk volatility: `0.001323`
- 6-turn mean event count: `35.333333`

## Alerts
- [high] RISK_HIGH: `Risk index 0.653 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.355 is below threshold 0.480.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`

## L2 Narrative
The observable turn was dominated by population activity (12 of 32 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Named Operational Context
- Named actors: `none`
- Named organizations: `none`
- Named locations: `none`
- Mobile assets: `none`
- Logistics hotspots: `none`
- Pressure hotspots: `none`

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 154: population accounted for 12/32 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=12 intelligence=11 rebellion=7 technology=2 | event_type_counts POPULATION_MIGRATION=9 REFUGEE_CRISIS=3`
- Event refs: `EVT_0154_population_001_c56ef6ba0a (sha256:c56ef6ba0ab84d68c0c4be26014580d3d9986a0e6571ba62d8a3266979b71555) | EVT_0154_population_002_4387426855 (sha256:4387426855c99ecebf7e8de85be9dce9d25511115c60167b6e74cbba04116803) | EVT_0154_population_003_34f3cc4ff3 (sha256:34f3cc4ff3c25a4a37d9ccc4a4b8f6a90663c651192683a38f1e781d5a00527f) | EVT_0154_population_005_c01ab8bbac (sha256:c01ab8bbac33cb6b5655d121161b357e9842e20b3c2be1df78fda9c7bc699cf3) | EVT_0154_population_010_9da561ad53 (sha256:9da561ad538ba2b30433f0af7b705022b26acc6e3fe2aeeebfaf7638f68a40bd)`
- Falsifier: `This claim is false if recomputing turn 154 from ledger checkpoint sha256:4d549037516e194a88faa8e83851b6af787bccd3da8ddedaa04ca40024d7639c yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, galactic_union, kaelar_orders, separatist_confed.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.420, galactic_union territory=0.800 support=0.408, kaelar_orders territory=0.800 support=0.424, separatist_confed territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=1 STATE_FRAGMENTATION=3`
- Event refs: `EVT_0154_rebellion_002_7d64b5535e (sha256:7d64b5535e18a145e35ed7bb0925aa8624906bc86e9edde2931a956424887503) | EVT_0154_rebellion_005_355f2eb095 (sha256:355f2eb095a62d9efcf8db8dafa0d6a4de9161da2e04324056abc9e7330113dd) | EVT_0154_rebellion_004_f6030154f9 (sha256:f6030154f9e1b38e310ff76c3983e766c9a0acbb39dd6a2de4b4e9e093cb969a) | EVT_0154_rebellion_001_545716e8d5 (sha256:545716e8d5d19564d946edc8bb3f409f09744dcce65262774e2a1de569f93064)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 8 compromise events touching 6 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=11 | defending_factions=crimson_pact, outer_colonies, pmc_syndicate, separatist_confed, tharaxian_nomads, zyphari_compact | event_type_counts INTELLIGENCE_COMPROMISE=8 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0154_intelligence_005_72ea65466e (sha256:72ea65466e1f17f9c8aae3ec89e3e52eabbeae0c1cee331bfe0712abd7cf8f7a) | EVT_0154_intelligence_007_703cde12e9 (sha256:703cde12e9917a16f3491234ac839274e79b040d8133c2974b2553862c06117b) | EVT_0154_intelligence_006_f7dc9bfa23 (sha256:f7dc9bfa236d8402b62628b95a1067885f3bf9faf8373c044918081a5916fabb) | EVT_0154_intelligence_008_03ba43c1b2 (sha256:03ba43c1b2dcf09dc703825e6d602a5ccc8f1c91565e11db92568e480182173c) | EVT_0154_intelligence_003_72d44238ca (sha256:72d44238ca21e99e5890978ef12c64dd43af20bb1632133510701f14f6cd145a)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 2 diffusion events against 30 non-technology events.`
- Evidence: `phase_count technology=2 | event_type_count TECH_DIFFUSION=2`
- Event refs: `EVT_0154_technology_001_49ec53d48b (sha256:49ec53d48b7a7f46811089202d5860aea59cda5825caa443f72e8a69b40360bc) | EVT_0154_technology_002_56e59474fa (sha256:56e59474fa6281393ed7f58ccaea58b54e2db3fc7fdeb297d86b84dd23cee6b8)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0154_rebellion_003_9a96100954` SEPARATIST_DECLARATION (type=SEPARATIST_DECLARATION, payload=sha256:9a961009546978d918f441a4e687ac74e3ef4a534b2075613333ee7aed2c8907)
- `EVT_0154_population_001_c56ef6ba0a` galactic_union refugee stress=0.558 refugee_population=1.513 (type=REFUGEE_CRISIS, payload=sha256:c56ef6ba0ab84d68c0c4be26014580d3d9986a0e6571ba62d8a3266979b71555)
- `EVT_0154_rebellion_002_7d64b5535e` ai_warlord civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:7d64b5535e18a145e35ed7bb0925aa8624906bc86e9edde2931a956424887503)
- `EVT_0154_rebellion_005_355f2eb095` kaelar_orders fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:355f2eb095a62d9efcf8db8dafa0d6a4de9161da2e04324056abc9e7330113dd)
- `EVT_0154_rebellion_004_f6030154f9` separatist_confed fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:f6030154f9e1b38e310ff76c3983e766c9a0acbb39dd6a2de4b4e9e093cb969a)

## Deterministic Samples
- `EVT_0154_population_007_1c147623fb` prime_construct -> elari_ascendancy migration magnitude=0.0097 (type=POPULATION_MIGRATION, payload=sha256:1c147623fb5aa222e784a4fe2bebf36a1ddfd4df6267d1d606ec40b67ed3cbad)
- `EVT_0154_rebellion_002_7d64b5535e` ai_warlord civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:7d64b5535e18a145e35ed7bb0925aa8624906bc86e9edde2931a956424887503)
- `EVT_0154_population_005_c01ab8bbac` elari_ascendancy -> velar_imperium migration magnitude=0.0197 (type=POPULATION_MIGRATION, payload=sha256:c01ab8bbac33cb6b5655d121161b357e9842e20b3c2be1df78fda9c7bc699cf3)

## Drift From Prior Run
- Stability delta: `-0.001911`
- Risk delta: `+0.001985`
- Prior summary: `Turn 153: stability=0.357, risk=0.651, v3_events=37`

## Next Step
- Next automation run should resume from turn `154` and advance one additional turn.
