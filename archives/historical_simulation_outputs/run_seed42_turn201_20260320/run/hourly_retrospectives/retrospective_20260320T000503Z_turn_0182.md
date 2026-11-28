# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-19T20:05:03.542426-04:00`
- Generated at (UTC): `2026-03-20T00:05:03.542426+00:00`
- Seed: `42`
- Previous turn: `181`
- Current turn: `182`
- Snapshot path: `/sessions/tender-gifted-heisenberg/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/sessions/tender-gifted-heisenberg/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `6752`
- Ledger checkpoint hash: `sha256:8c8f9d81cfbeb3b7d493acdf58bc2e720cabfc3de80b65c59798ca1ce329508d`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/sessions/tender-gifted-heisenberg/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260320T000503Z_turn_0182.evidence.json`
- Latest evidence JSON path: `/sessions/tender-gifted-heisenberg/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 182: stability=0.357, risk=0.651, v3_events=39`
- Stability index: `0.357062`
- Risk index: `0.651308`
- V3 event count: `39`
- Turn event atoms: `39`

## Component Metrics
- Avg population stability: `0.094662`
- Avg leader legitimacy: `0.308333`
- Avg trust: `0.525719`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `0.000531`
- 3-turn risk slope: `-0.000346`
- 6-turn stability volatility: `0.001907`
- 6-turn risk volatility: `0.001828`
- 6-turn mean event count: `39.333333`

## Alerts
- [high] RISK_HIGH: `Risk index 0.651 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.357 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 39 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`

## L2 Narrative
The observable turn was dominated by intelligence activity (19 of 39 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Named Operational Context
- Named actors: `none`
- Named organizations: `none`
- Named locations: `none`
- Mobile assets: `none`
- Logistics hotspots: `none`
- Pressure hotspots: `none`

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 182: population accounted for 9/39 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=9 intelligence=19 rebellion=10 technology=1 | event_type_counts POPULATION_MIGRATION=7 REFUGEE_CRISIS=2`
- Event refs: `EVT_0182_population_001_d9fa4d2dbf (sha256:d9fa4d2dbf4aa50df1492fc04f0b45b67d4780ed6dee0960d2b4bac55492c612) | EVT_0182_population_002_92956ab6d6 (sha256:92956ab6d64bf070d16330a8c7c6684f52fd52fcf6e7714ec5ff5fc2ebf59005) | EVT_0182_population_005_be146cbea5 (sha256:be146cbea5556dfc0a847676f756d109a525f52a04ce736c49a9cd76816df010) | EVT_0182_population_008_eaeb87c044 (sha256:eaeb87c04491b27d16ba80e2730a6fd9c89f106c7bcd65e2557fb8836dc4403d) | EVT_0182_population_006_dc862efa59 (sha256:dc862efa59d5c7c2fb8ce1c7c7ae185c174df8b7e5216fb9c656eb502ca27b82)`
- Falsifier: `This claim is false if recomputing turn 182 from ledger checkpoint sha256:8c8f9d81cfbeb3b7d493acdf58bc2e720cabfc3de80b65c59798ca1ce329508d yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, galactic_union, kaelar_orders, separatist_confed.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.420, galactic_union territory=0.800 support=0.408, kaelar_orders territory=0.800 support=0.424, separatist_confed territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=3 STATE_FRAGMENTATION=4`
- Event refs: `EVT_0182_rebellion_005_c08ee0a2e4 (sha256:c08ee0a2e413cd71d4605fb9c1232ba2d5950a89e7fe0bed88808a0d109429b8) | EVT_0182_rebellion_003_011fbc57d0 (sha256:011fbc57d01335682fdd3ac551d4f0ffd650afd9ba5ca3c58c3854e3f85ee1ad) | EVT_0182_rebellion_001_82f839307c (sha256:82f839307cf824e8239201c43a340f4d12b987a6c9e67896f3501ca42abdba94) | EVT_0182_rebellion_007_0e11db1cb2 (sha256:0e11db1cb2f0401929f87e09d1d2f2ec500cc0ebe74d67c5515b16f9971ceeb1) | EVT_0182_rebellion_006_2f44085494 (sha256:2f44085494bb546cb8dd4a08ad6611c8698f5020b4df56e171c8ada481448fa0)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 16 compromise events touching 9 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=19 | defending_factions=elari_ascendancy, kaelar_orders, outer_colonies, pmc_syndicate, prime_construct, separatist_confed, tharaxian_nomads, vorran_clans, zyphari_compact | event_type_counts INTELLIGENCE_COMPROMISE=16 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0182_intelligence_005_aa83653591 (sha256:aa836535919cd0674611c7eb3fefe0b1989f76c04eab05e04293f9e834c38a19) | EVT_0182_intelligence_006_ca7c584b6d (sha256:ca7c584b6dac01c452ac3b33ff1f7599f87ee7ec37dd919c2a56645fc322ec92) | EVT_0182_intelligence_001_7fcd7f1080 (sha256:7fcd7f1080d453264930064293ec801b8840aba71fadd1ce3ad749aafd0925ba) | EVT_0182_intelligence_009_9b99895a2d (sha256:9b99895a2d53c7bfbb451254e55532ae9c0dd1b6abae4a08b0e5aebec396a46c) | EVT_0182_intelligence_016_151269f30a (sha256:151269f30a7fe257a49898744f528d96d7960d86f5f7c5156ea1dd3dcfbc6a72)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 1 diffusion events against 38 non-technology events.`
- Evidence: `phase_count technology=1 | event_type_count TECH_DIFFUSION=1`
- Event refs: `EVT_0182_technology_001_89a6fdc44a (sha256:89a6fdc44a614884c9e4f662dec50629c1f38a7139f9d4ad1b59122851cd882f)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0182_population_001_d9fa4d2dbf` galactic_union refugee stress=0.579 refugee_population=1.513 (type=REFUGEE_CRISIS, payload=sha256:d9fa4d2dbf4aa50df1492fc04f0b45b67d4780ed6dee0960d2b4bac55492c612)
- `EVT_0182_rebellion_005_c08ee0a2e4` separatist_confed civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:c08ee0a2e413cd71d4605fb9c1232ba2d5950a89e7fe0bed88808a0d109429b8)
- `EVT_0182_rebellion_003_011fbc57d0` ai_warlord civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:011fbc57d01335682fdd3ac551d4f0ffd650afd9ba5ca3c58c3854e3f85ee1ad)
- `EVT_0182_rebellion_001_82f839307c` galactic_union civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:82f839307cf824e8239201c43a340f4d12b987a6c9e67896f3501ca42abdba94)
- `EVT_0182_rebellion_007_0e11db1cb2` kaelar_orders fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:0e11db1cb2f0401929f87e09d1d2f2ec500cc0ebe74d67c5515b16f9971ceeb1)

## Deterministic Samples
- `EVT_0182_population_002_92956ab6d6` prime_construct refugee stress=0.455 refugee_population=0.536 (type=REFUGEE_CRISIS, payload=sha256:92956ab6d64bf070d16330a8c7c6684f52fd52fcf6e7714ec5ff5fc2ebf59005)
- `EVT_0182_rebellion_004_0ab81fca52` ai_warlord fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:0ab81fca5235bd2e66ae45ca5adaf56f47313f819348dce822f2289688531fc8)
- `EVT_0182_rebellion_010_d7e1d64918` separatist_confed mass conscription trigger=internal_conflict active_insurgencies=1 (type=MASS_CONSCRIPTION, payload=sha256:d7e1d64918c6eeda59cee7e898254762d629699180ebdae56d96d67899490963)

## Drift From Prior Run
- Stability delta: `+0.001354`
- Risk delta: `-0.001166`
- Prior summary: `Turn 181: stability=0.356, risk=0.652, v3_events=37`

## Next Step
- Next automation run should resume from turn `182` and advance one additional turn.
