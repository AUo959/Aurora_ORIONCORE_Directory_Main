# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-19T15:05:20.106904-04:00`
- Generated at (UTC): `2026-03-19T19:05:20.106904+00:00`
- Seed: `42`
- Previous turn: `176`
- Current turn: `177`
- Snapshot path: `/sessions/epic-laughing-mccarthy/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/sessions/epic-laughing-mccarthy/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `6561`
- Ledger checkpoint hash: `sha256:49ce22a1327ce29e08d53d7f1acd191974deeae186cfc823797f4ee8eb57b991`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/sessions/epic-laughing-mccarthy/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260319T190520Z_turn_0177.evidence.json`
- Latest evidence JSON path: `/sessions/epic-laughing-mccarthy/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 177: stability=0.353, risk=0.655, v3_events=45`
- Stability index: `0.353086`
- Risk index: `0.655249`
- V3 event count: `45`
- Turn event atoms: `45`

## Component Metrics
- Avg population stability: `0.083941`
- Avg leader legitimacy: `0.307333`
- Avg trust: `0.526027`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `-0.000457`
- 3-turn risk slope: `0.000124`
- 6-turn stability volatility: `0.002409`
- 6-turn risk volatility: `0.002130`
- 6-turn mean event count: `40.000000`

## Alerts
- [high] RISK_HIGH: `Risk index 0.655 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.353 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 45 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`

## L2 Narrative
The observable turn was dominated by population activity (18 of 45 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Named Operational Context
- Named actors: `none`
- Named organizations: `none`
- Named locations: `none`
- Mobile assets: `none`
- Logistics hotspots: `none`
- Pressure hotspots: `none`

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 177: population accounted for 18/45 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=18 intelligence=18 rebellion=6 technology=3 | event_type_counts POPULATION_MIGRATION=14 REFUGEE_CRISIS=4`
- Event refs: `EVT_0177_population_001_8dabf8a5ca (sha256:8dabf8a5ca86e9f6c8cc624f33c76c7851c09d35bfc7bce369a2e4730a9ef539) | EVT_0177_population_003_560aba312c (sha256:560aba312cae8ab3eb818a4417e7c2d03c2ff392035fd9b40bc2d2117c5dbffa) | EVT_0177_population_004_5f8304fbf1 (sha256:5f8304fbf1803fac0b04a1e0c39cb87e8563d3068f937576184488a79f12697a) | EVT_0177_population_002_3fde87bd69 (sha256:3fde87bd69924c6b6a17a2032b24fecc3b9142ed6bc02d86a4a15bcb01798949) | EVT_0177_population_005_6faa9a86c0 (sha256:6faa9a86c04ff6bcb097eb5236bb27e213d13fb0917022b498af4f5befccce38)`
- Falsifier: `This claim is false if recomputing turn 177 from ledger checkpoint sha256:49ce22a1327ce29e08d53d7f1acd191974deeae186cfc823797f4ee8eb57b991 yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, galactic_union, kaelar_orders, separatist_confed.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.420, galactic_union territory=0.800 support=0.408, kaelar_orders territory=0.800 support=0.424, separatist_confed territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=2 STATE_FRAGMENTATION=2`
- Event refs: `EVT_0177_rebellion_003_ba4588f93a (sha256:ba4588f93a85728e0ae89c0dd5c7493f018d88e5c7d9f76b214137cabccefa1f) | EVT_0177_rebellion_001_4429d02f6d (sha256:4429d02f6d3bebd770a7df0876c4aaafd165721674bfca546c0ee1a0bd771d26) | EVT_0177_rebellion_004_5dcccf1bfd (sha256:5dcccf1bfd0fd80f2d2e9e570d9cf4cd8780e99aa0037cc7a62b72a8b0866091) | EVT_0177_rebellion_002_cc25cadc3e (sha256:cc25cadc3e87c57a01a3db435d4e5bb234741c7e420e157facde5fd7338bfeed)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 15 compromise events touching 8 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=18 | defending_factions=ai_warlord, elari_ascendancy, galactic_union, kaelar_orders, outer_colonies, pmc_syndicate, prime_construct, tharaxian_nomads | event_type_counts INTELLIGENCE_COMPROMISE=15 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0177_intelligence_010_7c6b661b41 (sha256:7c6b661b41ac3c6532766f9cb57c1c6db59cf7b645a5b15a68f8c94bbde3d117) | EVT_0177_intelligence_007_783b67ab3e (sha256:783b67ab3e9f35636d5dad07f4a463f5b00df1f735f098cfa632d97b36996795) | EVT_0177_intelligence_012_fba7ab38e3 (sha256:fba7ab38e37dc396174db8d0d9c0d09d2d0db5f176f1d32699c2e40a1d67999c) | EVT_0177_intelligence_011_9ef5509da9 (sha256:9ef5509da955468a3ffcac647d8afb9ffb2d35de7756c2b13d31ea783e8807a5) | EVT_0177_intelligence_009_a07e3ecb96 (sha256:a07e3ecb960b2cffe1b85efa2cf309122820859d1f5fd843ee7eee0e6dc6232a)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 3 diffusion events against 42 non-technology events.`
- Evidence: `phase_count technology=3 | event_type_count TECH_DIFFUSION=3`
- Event refs: `EVT_0177_technology_001_6f742d98a3 (sha256:6f742d98a304e45765c57078d15720b06588386aabdff2a73d11831ba025a80a) | EVT_0177_technology_002_fe1c08a6f6 (sha256:fe1c08a6f6ee4a3668b2b011a4d74e762b61ad5995b7df6b87ee199dd6ed04d3) | EVT_0177_technology_003_4216ed4985 (sha256:4216ed498500a1b929f41e53e4eac02176523594efa6f7b431cfb1d67fbe6c5a)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0177_population_001_8dabf8a5ca` galactic_union refugee stress=0.579 refugee_population=1.513 (type=REFUGEE_CRISIS, payload=sha256:8dabf8a5ca86e9f6c8cc624f33c76c7851c09d35bfc7bce369a2e4730a9ef539)
- `EVT_0177_rebellion_003_ba4588f93a` kaelar_orders civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:ba4588f93a85728e0ae89c0dd5c7493f018d88e5c7d9f76b214137cabccefa1f)
- `EVT_0177_rebellion_001_4429d02f6d` galactic_union civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:4429d02f6d3bebd770a7df0876c4aaafd165721674bfca546c0ee1a0bd771d26)
- `EVT_0177_intelligence_010_7c6b661b41` prime_construct compromised by galactic_union ci_strength=0.199 (type=INTELLIGENCE_COMPROMISE, payload=sha256:7c6b661b41ac3c6532766f9cb57c1c6db59cf7b645a5b15a68f8c94bbde3d117)
- `EVT_0177_rebellion_004_5dcccf1bfd` kaelar_orders fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:5dcccf1bfd0fd80f2d2e9e570d9cf4cd8780e99aa0037cc7a62b72a8b0866091)

## Deterministic Samples
- `EVT_0177_population_017_eb10576a76` pmc_syndicate -> tharaxian_nomads migration magnitude=0.0073 (type=POPULATION_MIGRATION, payload=sha256:eb10576a76150f99293f5fad3c62d8edb3b99409f56c84be91fa72a3e160f9fc)
- `EVT_0177_population_005_6faa9a86c0` elari_ascendancy -> galactic_union migration magnitude=0.0166 (type=POPULATION_MIGRATION, payload=sha256:6faa9a86c04ff6bcb097eb5236bb27e213d13fb0917022b498af4f5befccce38)
- `EVT_0177_rebellion_003_ba4588f93a` kaelar_orders civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:ba4588f93a85728e0ae89c0dd5c7493f018d88e5c7d9f76b214137cabccefa1f)

## Drift From Prior Run
- Stability delta: `-0.004517`
- Risk delta: `+0.003980`
- Prior summary: `Turn 176: stability=0.358, risk=0.651, v3_events=35`

## Next Step
- Next automation run should resume from turn `177` and advance one additional turn.
