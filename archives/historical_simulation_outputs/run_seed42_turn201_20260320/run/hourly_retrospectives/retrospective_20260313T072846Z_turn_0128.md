# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-13T03:28:46.744588-04:00`
- Generated at (UTC): `2026-03-13T07:28:46.744588+00:00`
- Seed: `42`
- Previous turn: `127`
- Current turn: `128`
- Snapshot path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `4621`
- Ledger checkpoint hash: `sha256:739fe3c957aabe7220d44edef8c70bc963fa565bcb00b29cf41ddb1ec3f07daa`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260313T072846Z_turn_0128.evidence.json`
- Latest evidence JSON path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 128: stability=0.349, risk=0.660, v3_events=40`
- Stability index: `0.348879`
- Risk index: `0.659622`
- V3 event count: `40`
- Turn event atoms: `40`

## Component Metrics
- Avg population stability: `0.070659`
- Avg leader legitimacy: `0.299571`
- Avg trust: `0.537105`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `-0.001061`
- 3-turn risk slope: `0.000811`
- 6-turn stability volatility: `0.001922`
- 6-turn risk volatility: `0.001944`
- 6-turn mean event count: `42.333333`

## Alerts
- [high] RISK_HIGH: `Risk index 0.660 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.349 is below threshold 0.480.`
- [medium] RISK_ACCELERATING: `Risk increased by +0.006 (threshold +0.005).`
- [medium] STABILITY_DROPPING: `Stability changed by -0.006 (threshold -0.005).`
- [medium] EVENT_SURGE: `V3 event count 40 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`

## L2 Narrative
The observable turn was dominated by population activity (16 of 40 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 128: population accounted for 16/40 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=16 intelligence=14 rebellion=8 technology=2 | event_type_counts POPULATION_MIGRATION=13 REFUGEE_CRISIS=3`
- Event refs: `EVT_0128_population_001_babd384394 (sha256:babd3843944ae1ebc85586f257f437211accc648a4d8c046e9c7f770a5a9af94) | EVT_0128_population_002_2d59e91ad0 (sha256:2d59e91ad05817299f8fc06acbc0c838a684e5120e636f113cb2470ca0d39be3) | EVT_0128_population_003_3e8be2f60d (sha256:3e8be2f60da2e837bcb0b09ff6eac53862934c13e02bdca2e074719248944ae3) | EVT_0128_population_010_58559dca43 (sha256:58559dca439261e61e817ff8e8cd04c2b1bfe88599c12d996775239363c5b1ca) | EVT_0128_population_007_8b8906adce (sha256:8b8906adce35e4049a0055fe2124edb0a3a16a6b7f96a8351f15dede74443bc4)`
- Falsifier: `This claim is false if recomputing turn 128 from ledger checkpoint sha256:739fe3c957aabe7220d44edef8c70bc963fa565bcb00b29cf41ddb1ec3f07daa yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, elari_ascendancy, galactic_union, outer_colonies.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.432, elari_ascendancy territory=0.800 support=0.359, galactic_union territory=0.800 support=0.358, outer_colonies territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=2 STATE_FRAGMENTATION=4`
- Event refs: `EVT_0128_rebellion_004_88cbcc6940 (sha256:88cbcc6940dede2a5384f46377e85e8b5e8371b37ef2d869105fcb9eae748afc) | EVT_0128_rebellion_002_a503c9ee21 (sha256:a503c9ee2147b013c429b7adf03330381d9efa92762f398c430eeee757094707) | EVT_0128_rebellion_006_bfe77cfeb1 (sha256:bfe77cfeb1e5d47985e02567962a71b517bf43ed8be5ce6a340fd88414333b0a) | EVT_0128_rebellion_005_62133dae69 (sha256:62133dae697b6f40a4bc241893d9db16b92680968aa662b233cca95776c67de1) | EVT_0128_rebellion_003_fb9783338b (sha256:fb9783338b9cc186924bbc3f1e0874272d3148f0b2ddd3e64d88a55e216ecce5)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 11 compromise events touching 7 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=14 | defending_factions=galactic_union, kaelar_orders, outer_colonies, pmc_syndicate, tharaxian_nomads, velar_imperium, vorran_clans | event_type_counts INTELLIGENCE_COMPROMISE=11 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0128_intelligence_010_a441c0c81e (sha256:a441c0c81ec8216dbf91b5dc5973e14e8e31f66ec5c32413e7411c7d4c8d2d5b) | EVT_0128_intelligence_004_4a9e9666fb (sha256:4a9e9666fbf128097f4f8125a78853757d3add8b67e7ba7810040dcd13574a5b) | EVT_0128_intelligence_003_30f6dcd60d (sha256:30f6dcd60d3a042a05b9fb928042186fad512d7ec61cf24cf6bf4ee0b8106426) | EVT_0128_intelligence_009_ff7878fd0f (sha256:ff7878fd0f812219f803fdcb698f97af4a967c0657980b2e976e492fda10e3ee) | EVT_0128_intelligence_008_51eea48dd1 (sha256:51eea48dd1b47a88fc0d86a8d421438eed38485c2f888b11be7bdfcb3794a965)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 2 diffusion events against 38 non-technology events.`
- Evidence: `phase_count technology=2 | event_type_count TECH_DIFFUSION=2`
- Event refs: `EVT_0128_technology_001_cd99d25684 (sha256:cd99d25684046fc1e5674631dda28b55492886458d8f5e02a44384f4ba625bcd) | EVT_0128_technology_002_086c8031b0 (sha256:086c8031b0503603c9b1b9661eae85bf65981e22a435c7c72ac4f6d3e2ab4ccb)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0128_rebellion_004_88cbcc6940` elari_ascendancy civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:88cbcc6940dede2a5384f46377e85e8b5e8371b37ef2d869105fcb9eae748afc)
- `EVT_0128_rebellion_002_a503c9ee21` galactic_union civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:a503c9ee2147b013c429b7adf03330381d9efa92762f398c430eeee757094707)
- `EVT_0128_population_001_babd384394` galactic_union refugee stress=0.477 refugee_population=0.894 (type=REFUGEE_CRISIS, payload=sha256:babd3843944ae1ebc85586f257f437211accc648a4d8c046e9c7f770a5a9af94)
- `EVT_0128_rebellion_006_bfe77cfeb1` outer_colonies fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:bfe77cfeb1e5d47985e02567962a71b517bf43ed8be5ce6a340fd88414333b0a)
- `EVT_0128_rebellion_005_62133dae69` elari_ascendancy fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:62133dae697b6f40a4bc241893d9db16b92680968aa662b233cca95776c67de1)

## Deterministic Samples
- `EVT_0128_population_001_babd384394` galactic_union refugee stress=0.477 refugee_population=0.894 (type=REFUGEE_CRISIS, payload=sha256:babd3843944ae1ebc85586f257f437211accc648a4d8c046e9c7f770a5a9af94)
- `EVT_0128_rebellion_002_a503c9ee21` galactic_union civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:a503c9ee2147b013c429b7adf03330381d9efa92762f398c430eeee757094707)
- `EVT_0128_population_009_8c4df51675` pmc_syndicate -> zyphari_compact migration magnitude=0.0068 (type=POPULATION_MIGRATION, payload=sha256:8c4df5167504db1cec3f5d45e97a440c5b19feaf5a0dbeae7137809ae65bb3f6)

## Drift From Prior Run
- Stability delta: `-0.006465`
- Risk delta: `+0.005995`
- Prior summary: `Turn 127: stability=0.355, risk=0.654, v3_events=43`

## Next Step
- Next automation run should resume from turn `128` and advance one additional turn.
