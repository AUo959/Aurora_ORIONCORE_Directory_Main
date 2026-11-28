# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-13T10:28:56.478926-04:00`
- Generated at (UTC): `2026-03-13T14:28:56.478926+00:00`
- Seed: `42`
- Previous turn: `134`
- Current turn: `135`
- Snapshot path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `4899`
- Ledger checkpoint hash: `sha256:15d7c4399ebc939f93c0873f6ae78f15467b2b7e178b332c5b3b19ac36ebd38f`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260313T142856Z_turn_0135.evidence.json`
- Latest evidence JSON path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 135: stability=0.350, risk=0.659, v3_events=34`
- Stability index: `0.349834`
- Risk index: `0.659066`
- V3 event count: `34`
- Turn event atoms: `34`

## Component Metrics
- Avg population stability: `0.066366`
- Avg leader legitimacy: `0.308714`
- Avg trust: `0.535968`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `0.002417`
- 3-turn risk slope: `-0.002467`
- 6-turn stability volatility: `0.002306`
- 6-turn risk volatility: `0.002351`
- 6-turn mean event count: `39.333333`

## Alerts
- [high] RISK_HIGH: `Risk index 0.659 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.350 is below threshold 0.480.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`

## L2 Narrative
The observable turn was dominated by population activity (16 of 34 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 135: population accounted for 16/34 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=16 intelligence=9 rebellion=7 technology=2 | event_type_counts POPULATION_MIGRATION=14 REFUGEE_CRISIS=2`
- Event refs: `EVT_0135_population_001_b1488d616a (sha256:b1488d616af9eb147ef442baa23b9f1f854fd0cf7f88104ae94529171baa7e66) | EVT_0135_population_002_fda8e3dea5 (sha256:fda8e3dea553c9dca9c57a433ab39c18392d8492e173ce436ec4e181edfb96ae) | EVT_0135_population_007_4ae599c11c (sha256:4ae599c11c02d44d940ca68c56d2969848d48e65340fbeceea61188e79ababf1) | EVT_0135_population_004_a0c7ae8c4b (sha256:a0c7ae8c4b18d6d7a1bf2a6f5d3f17c0f910a870d6d173459dcc0cde212b6321) | EVT_0135_population_005_6280f7c631 (sha256:6280f7c631b9ffc81dd26280d2476d73e57ad1b3f0859761fa6030fb8901bb80)`
- Falsifier: `This claim is false if recomputing turn 135 from ledger checkpoint sha256:15d7c4399ebc939f93c0873f6ae78f15467b2b7e178b332c5b3b19ac36ebd38f yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, elari_ascendancy, galactic_union, outer_colonies.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.432, elari_ascendancy territory=0.800 support=0.359, galactic_union territory=0.800 support=0.358, outer_colonies territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=2 STATE_FRAGMENTATION=4`
- Event refs: `EVT_0135_rebellion_006_ac36c995c7 (sha256:ac36c995c744c53d720a390f7f7df9fa2b990aeae9cdef117c7a98accfc610a6) | EVT_0135_rebellion_002_b01ea63efe (sha256:b01ea63efe7988525c566a8b8175398bc4be8ec9a246ba5bd9191c1db879413b) | EVT_0135_rebellion_007_0fed771a60 (sha256:0fed771a60b7e0f83efaf8d82f2eec5c86896bb447bc33a3723f68b8215e44f9) | EVT_0135_rebellion_005_46a761ee3e (sha256:46a761ee3ecadd9007f34c7974255b316b832b9ef78b1abd468fb00503ccf154) | EVT_0135_rebellion_003_592c013923 (sha256:592c013923a20040d89f8f8baae9b0768be89af3446ee23c7aec5a80a19bff82)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 6 compromise events touching 4 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=9 | defending_factions=ai_warlord, galactic_union, pmc_syndicate, separatist_confed | event_type_counts INTELLIGENCE_COMPROMISE=6 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0135_intelligence_003_ef455b9703 (sha256:ef455b9703b1e0ae20ec49c9dd6a834b99defa9726ba193392b72da8b243b9cb) | EVT_0135_intelligence_001_d70ad70fce (sha256:d70ad70fce8abd1b58141c5398454fa5246b33fdf46bd6ad75a073ea083bb7a5) | EVT_0135_intelligence_002_435c6e4673 (sha256:435c6e46736ed0cb46144ededd187e1100f4c091e5e627d0be149b276121751b) | EVT_0135_intelligence_006_115130b192 (sha256:115130b192fa5c7393b812ba41198100b77f1bf13a1586fd42091f50e7ce9253) | EVT_0135_intelligence_005_40cb892c15 (sha256:40cb892c153c96f9434babc6a5710e7009b07fb69b90c776e9c2d2df67fc62c2)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 2 diffusion events against 32 non-technology events.`
- Evidence: `phase_count technology=2 | event_type_count TECH_DIFFUSION=2`
- Event refs: `EVT_0135_technology_001_4a1c3fde16 (sha256:4a1c3fde16361b8ab17bc3f49a125b1f010ca92941933d74f90190605f42a12c) | EVT_0135_technology_002_2e48c07017 (sha256:2e48c0701790f761512b84e83e8a35cdae736e91acc55bc7db76947353324cab)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0135_rebellion_004_5d90783086` SEPARATIST_DECLARATION (type=SEPARATIST_DECLARATION, payload=sha256:5d907830869c69eca1d35a0935199c061e64e131809142894ad6b2d4b85ed45c)
- `EVT_0135_rebellion_006_ac36c995c7` outer_colonies civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:ac36c995c744c53d720a390f7f7df9fa2b990aeae9cdef117c7a98accfc610a6)
- `EVT_0135_rebellion_002_b01ea63efe` galactic_union civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:b01ea63efe7988525c566a8b8175398bc4be8ec9a246ba5bd9191c1db879413b)
- `EVT_0135_rebellion_007_0fed771a60` outer_colonies fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:0fed771a60b7e0f83efaf8d82f2eec5c86896bb447bc33a3723f68b8215e44f9)
- `EVT_0135_rebellion_005_46a761ee3e` elari_ascendancy fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:46a761ee3ecadd9007f34c7974255b316b832b9ef78b1abd468fb00503ccf154)

## Deterministic Samples
- `EVT_0135_population_009_3632ba18b8` tharaxian_nomads -> outer_colonies migration magnitude=0.0078 (type=POPULATION_MIGRATION, payload=sha256:3632ba18b8522cf07e4a3be8a0eb5cbfcffa82dbb8121cad0372af1f695d9676)
- `EVT_0135_population_006_16cc57d649` ai_warlord -> velar_imperium migration magnitude=0.0052 (type=POPULATION_MIGRATION, payload=sha256:16cc57d6497aaa99982378ee957e7c91f31bcd79d770816d406706e3ae8e9c00)
- `EVT_0135_population_004_a0c7ae8c4b` zyphari_compact -> velar_imperium migration magnitude=0.0180 (type=POPULATION_MIGRATION, payload=sha256:a0c7ae8c4b18d6d7a1bf2a6f5d3f17c0f910a870d6d173459dcc0cde212b6321)

## Drift From Prior Run
- Stability delta: `+0.005877`
- Risk delta: `-0.005460`
- Prior summary: `Turn 134: stability=0.344, risk=0.665, v3_events=31`

## Next Step
- Next automation run should resume from turn `135` and advance one additional turn.
