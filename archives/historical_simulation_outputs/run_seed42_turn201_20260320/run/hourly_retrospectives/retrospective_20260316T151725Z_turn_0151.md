# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-16T11:17:25.567818-04:00`
- Generated at (UTC): `2026-03-16T15:17:25.567818+00:00`
- Seed: `42`
- Previous turn: `150`
- Current turn: `151`
- Snapshot path: `/sessions/awesome-hopeful-meitner/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/sessions/awesome-hopeful-meitner/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `5551`
- Ledger checkpoint hash: `sha256:04e7d5293cdd21bb18c2d5d849b52a681a4e49251ec268fd65a2760134095f2c`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/sessions/awesome-hopeful-meitner/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260316T151725Z_turn_0151.evidence.json`
- Latest evidence JSON path: `/sessions/awesome-hopeful-meitner/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 151: stability=0.358, risk=0.650, v3_events=48`
- Stability index: `0.358248`
- Risk index: `0.650494`
- V3 event count: `48`
- Turn event atoms: `48`

## Component Metrics
- Avg population stability: `0.092264`
- Avg leader legitimacy: `0.311571`
- Avg trust: `0.529936`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `-0.000376`
- 3-turn risk slope: `0.000247`
- 6-turn stability volatility: `0.003593`
- 6-turn risk volatility: `0.003364`
- 6-turn mean event count: `35.833333`

## Alerts
- [high] RISK_HIGH: `Risk index 0.650 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.358 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 48 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`

## L2 Narrative
The observable turn was dominated by intelligence activity (20 of 48 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Named Operational Context
- Named actors: `none`
- Named organizations: `none`
- Named locations: `none`
- Mobile assets: `none`
- Logistics hotspots: `none`
- Pressure hotspots: `none`

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 151: population accounted for 15/48 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=15 intelligence=20 rebellion=10 technology=3 | event_type_counts POPULATION_MIGRATION=13 REFUGEE_CRISIS=2`
- Event refs: `EVT_0151_population_001_1b4d6a0fa3 (sha256:1b4d6a0fa371735c8cf6d9ba49763f5568a37d5d9f688b1a4800a2cddc5721be) | EVT_0151_population_002_d106c1519a (sha256:d106c1519a40d561037bce47131c0a267e6568cf8f1c816493ea10073da42370) | EVT_0151_population_012_49891638b2 (sha256:49891638b2eb2d68f5f88f3cf19513bce91a0d5df24c3d9f9b4182f2e7b0f655) | EVT_0151_population_013_4c2c26d39e (sha256:4c2c26d39efb936bcd642a09aea3f596c498ddd5db4fba553f9291e0af57d413) | EVT_0151_population_008_fa7299dc3d (sha256:fa7299dc3db61ad976092a8742567f9617311cd432ee0121d64f03cee3b6522b)`
- Falsifier: `This claim is false if recomputing turn 151 from ledger checkpoint sha256:04e7d5293cdd21bb18c2d5d849b52a681a4e49251ec268fd65a2760134095f2c yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, galactic_union, kaelar_orders, separatist_confed.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.420, galactic_union territory=0.800 support=0.408, kaelar_orders territory=0.800 support=0.424, separatist_confed territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=4 STATE_FRAGMENTATION=4`
- Event refs: `EVT_0151_rebellion_008_0fbbd38529 (sha256:0fbbd38529ee9f25d4f2ba9123782e09b6285d812c86c41bea6b2e59fa503332) | EVT_0151_rebellion_006_c0dae574fa (sha256:c0dae574fa3cc1237b9db322cf6e4839e7b0943830fdff4013665e32f79e8ac5) | EVT_0151_rebellion_004_2e39a9aba8 (sha256:2e39a9aba806dd99f75ba1e146ea70242013ca0cba71e9cdc3e868b2e1983bc7) | EVT_0151_rebellion_001_44549d4e18 (sha256:44549d4e1829609c846bf7398fcc43a389bbf924052b494c9e8151208d6b14b1) | EVT_0151_rebellion_009_c90e4217a2 (sha256:c90e4217a247656c14ed63b7dce7c6471d769a4efc9dc81043dc1d09f64062dd)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 17 compromise events touching 9 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=20 | defending_factions=ai_warlord, elari_ascendancy, galactic_union, outer_colonies, pmc_syndicate, prime_construct, tharaxian_nomads, velar_imperium, vorran_clans | event_type_counts INTELLIGENCE_COMPROMISE=17 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0151_intelligence_012_17f4ac51d8 (sha256:17f4ac51d8b13310623bc93fc7f6861ff22c6a290645123b486b2991653286b6) | EVT_0151_intelligence_015_39523915b2 (sha256:39523915b2cfa2a2893d22516786c1e48954df6bf72b2c38cd444e68a0e73252) | EVT_0151_intelligence_004_4537646682 (sha256:45376466822af1c89d7ff28c3b863451a75d68f166b2b30a9094d55c16f9fd34) | EVT_0151_intelligence_017_1ed9513147 (sha256:1ed9513147d513587c4dd72e025fba6b2ab221e746ab5ec25ccc16039cc05879) | EVT_0151_intelligence_014_5f0442437e (sha256:5f0442437e0e09bea74daadb08f0c10fe2a418a3cc5cd94956bd664255fb0f76)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 3 diffusion events against 45 non-technology events.`
- Evidence: `phase_count technology=3 | event_type_count TECH_DIFFUSION=3`
- Event refs: `EVT_0151_technology_001_5005aa21c3 (sha256:5005aa21c36e8ce124f2a4ae010725bf77cb6b74eab1bb12a0d8ef0fcb8c3444) | EVT_0151_technology_002_6b244e4864 (sha256:6b244e48641afbff7c884c2d98a4b4955787e7a136ea873b6560f43307d2973e) | EVT_0151_technology_003_6261fcde95 (sha256:6261fcde9513f019d40bbd1477d1bbd4757bee965e5546c0676d19111c66cf78)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0151_rebellion_003_ac9ff82d47` SEPARATIST_DECLARATION (type=SEPARATIST_DECLARATION, payload=sha256:ac9ff82d47306798f8b6fc3c26fbb18441ea9f6be907deeb40bbba656a08dbe7)
- `EVT_0151_population_001_1b4d6a0fa3` galactic_union refugee stress=0.553 refugee_population=1.513 (type=REFUGEE_CRISIS, payload=sha256:1b4d6a0fa371735c8cf6d9ba49763f5568a37d5d9f688b1a4800a2cddc5721be)
- `EVT_0151_rebellion_008_0fbbd38529` kaelar_orders civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:0fbbd38529ee9f25d4f2ba9123782e09b6285d812c86c41bea6b2e59fa503332)
- `EVT_0151_rebellion_006_c0dae574fa` separatist_confed civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:c0dae574fa3cc1237b9db322cf6e4839e7b0943830fdff4013665e32f79e8ac5)
- `EVT_0151_rebellion_004_2e39a9aba8` ai_warlord civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:2e39a9aba806dd99f75ba1e146ea70242013ca0cba71e9cdc3e868b2e1983bc7)

## Deterministic Samples
- `EVT_0151_population_011_ea99cbe6dc` pmc_syndicate -> zyphari_compact migration magnitude=0.0072 (type=POPULATION_MIGRATION, payload=sha256:ea99cbe6dc7be3e16f41209654f3d1d5a4b565b0ba9945d71cfc007a14dce5cf)
- `EVT_0151_intelligence_004_4537646682` velar_imperium compromised by galactic_union ci_strength=0.214 (type=INTELLIGENCE_COMPROMISE, payload=sha256:45376466822af1c89d7ff28c3b863451a75d68f166b2b30a9094d55c16f9fd34)
- `EVT_0151_population_015_ddbf7c3ea4` crimson_pact -> pmc_syndicate migration magnitude=0.0058 (type=POPULATION_MIGRATION, payload=sha256:ddbf7c3ea4ecc6c09f5add4bd35a39e33b79e64b8abd86fa1305b33b5987c41c)

## Drift From Prior Run
- Stability delta: `-0.001061`
- Risk delta: `+0.001101`
- Prior summary: `Turn 150: stability=0.359, risk=0.649, v3_events=32`

## Next Step
- Next automation run should resume from turn `151` and advance one additional turn.
