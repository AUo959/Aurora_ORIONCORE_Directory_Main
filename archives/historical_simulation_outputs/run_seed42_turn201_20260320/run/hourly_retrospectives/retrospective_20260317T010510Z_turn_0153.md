# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-16T21:05:10.446891-04:00`
- Generated at (UTC): `2026-03-17T01:05:10.446891+00:00`
- Seed: `42`
- Previous turn: `152`
- Current turn: `153`
- Snapshot path: `/sessions/exciting-charming-franklin/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/sessions/exciting-charming-franklin/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `5621`
- Ledger checkpoint hash: `sha256:04db9414046199b85d405a03bc4498b9294d1aae3b743a798789e931d3659182`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/sessions/exciting-charming-franklin/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260317T010510Z_turn_0153.evidence.json`
- Latest evidence JSON path: `/sessions/exciting-charming-franklin/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 153: stability=0.357, risk=0.651, v3_events=37`
- Stability index: `0.357160`
- Risk index: `0.651256`
- V3 event count: `37`
- Turn event atoms: `37`

## Component Metrics
- Avg population stability: `0.094639`
- Avg leader legitimacy: `0.305762`
- Avg trust: `0.529232`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `-0.000420`
- 3-turn risk slope: `0.000628`
- 6-turn stability volatility: `0.000698`
- 6-turn risk volatility: `0.000743`
- 6-turn mean event count: `35.500000`

## Alerts
- [high] RISK_HIGH: `Risk index 0.651 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.357 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 37 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`

## L2 Narrative
The observable turn was dominated by population activity (14 of 37 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Named Operational Context
- Named actors: `none`
- Named organizations: `none`
- Named locations: `none`
- Mobile assets: `none`
- Logistics hotspots: `none`
- Pressure hotspots: `none`

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 153: population accounted for 14/37 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=14 intelligence=13 rebellion=8 technology=2 | event_type_counts POPULATION_MIGRATION=10 REFUGEE_CRISIS=4`
- Event refs: `EVT_0153_population_001_20540c7cce (sha256:20540c7cceb8fc8c7229543641c9213d0fb35d2a8e5a6560b404c597f1b26d74) | EVT_0153_population_003_3d316f02fb (sha256:3d316f02fbf9499f69f382c418f0fb79d1d0000cbe13d526348ae8de43c8801c) | EVT_0153_population_002_9124b01638 (sha256:9124b01638e96126fd5ddbf939b7e9ed956acc81617aedc0b0967ecf64232071) | EVT_0153_population_004_13f1a5d0db (sha256:13f1a5d0db1948a0ce491bca14f0b6ecdcba3b9ff0e8d58ea87aa7ccdd289908) | EVT_0153_population_005_472199eecf (sha256:472199eecf3fca6c60a95079be3f78247ca394ac64a7c098b64f96a9bae10a7b)`
- Falsifier: `This claim is false if recomputing turn 153 from ledger checkpoint sha256:04db9414046199b85d405a03bc4498b9294d1aae3b743a798789e931d3659182 yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, galactic_union, kaelar_orders, separatist_confed.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.420, galactic_union territory=0.800 support=0.408, kaelar_orders territory=0.800 support=0.424, separatist_confed territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=3 STATE_FRAGMENTATION=3`
- Event refs: `EVT_0153_rebellion_005_6915324bd1 (sha256:6915324bd18d5c6d3d9a396386651950fbcd9055fcffaf5a22d4afd1ea6393bd) | EVT_0153_rebellion_003_c2f817720b (sha256:c2f817720b01890fef481da81ffb85a9fad1e1192a9f20ef0ced2a1a41f67391) | EVT_0153_rebellion_001_f5108e85cb (sha256:f5108e85cb55c4780705c67c94efb952db66f7b5ccc4dde234dd70fcb51158c1) | EVT_0153_rebellion_007_c4b2032bba (sha256:c4b2032bba28083070b4d48aed79b68c061879745feef942b749809ae5b6d5c4) | EVT_0153_rebellion_006_d14d7bbeb2 (sha256:d14d7bbeb2b8b78648f3e571e1b930fdc9fe36d94b102be2db0f686c4acd866f)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 10 compromise events touching 6 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=13 | defending_factions=crimson_pact, elari_ascendancy, pmc_syndicate, separatist_confed, vorran_clans, zyphari_compact | event_type_counts INTELLIGENCE_COMPROMISE=10 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0153_intelligence_007_5002070788 (sha256:500207078875752cf1b96649a74fe45ee3ebf812ac923acf9f059f4e604ec9ae) | EVT_0153_intelligence_003_9096980fd1 (sha256:9096980fd15a92030441dc43f9598b7e826fd31230e512a0fb55fc0058405a84) | EVT_0153_intelligence_005_331a253c86 (sha256:331a253c863fd7dd91a4c487bc79fb35d8482b5c4ae7821628918a29a6ea3369) | EVT_0153_intelligence_006_7b7aba873c (sha256:7b7aba873c31c514087247ff7e64d4cdddaea6e70834498f3ccf588c40ea281d) | EVT_0153_intelligence_008_6a9237d4b7 (sha256:6a9237d4b7e80fc227da1bb969e5525c42252c8e144a0b6ae96001d13ed16934)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 2 diffusion events against 35 non-technology events.`
- Evidence: `phase_count technology=2 | event_type_count TECH_DIFFUSION=2`
- Event refs: `EVT_0153_technology_001_026d7fc117 (sha256:026d7fc117fa9e486fb94a903672b93c61dde05353b431d7e53a3c61ef381833) | EVT_0153_technology_002_958b59bfe0 (sha256:958b59bfe07a7190d2f3d17737408cbe95b1d51bb9232ae7b9822630f595e683)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0153_rebellion_002_ee5afb62aa` SEPARATIST_DECLARATION (type=SEPARATIST_DECLARATION, payload=sha256:ee5afb62aaf5428ab0bbb3935e811235e621b8f74dd7c840ff9209fe6554b228)
- `EVT_0153_population_001_20540c7cce` galactic_union refugee stress=0.555 refugee_population=1.513 (type=REFUGEE_CRISIS, payload=sha256:20540c7cceb8fc8c7229543641c9213d0fb35d2a8e5a6560b404c597f1b26d74)
- `EVT_0153_rebellion_005_6915324bd1` separatist_confed civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:6915324bd18d5c6d3d9a396386651950fbcd9055fcffaf5a22d4afd1ea6393bd)
- `EVT_0153_rebellion_003_c2f817720b` ai_warlord civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:c2f817720b01890fef481da81ffb85a9fad1e1192a9f20ef0ced2a1a41f67391)
- `EVT_0153_rebellion_001_f5108e85cb` galactic_union civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:f5108e85cb55c4780705c67c94efb952db66f7b5ccc4dde234dd70fcb51158c1)

## Deterministic Samples
- `EVT_0153_intelligence_007_5002070788` crimson_pact compromised by galactic_union ci_strength=0.206 (type=INTELLIGENCE_COMPROMISE, payload=sha256:500207078875752cf1b96649a74fe45ee3ebf812ac923acf9f059f4e604ec9ae)
- `EVT_0153_rebellion_007_c4b2032bba` kaelar_orders fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:c4b2032bba28083070b4d48aed79b68c061879745feef942b749809ae5b6d5c4)
- `EVT_0153_intelligence_004_dfdf006099` vorran_clans compromised by crimson_pact ci_strength=0.218 (type=INTELLIGENCE_COMPROMISE, payload=sha256:dfdf006099888a70e0c69ef3e4d402e848b36f70cfacab99ca4f2357a53a8f74)

## Drift From Prior Run
- Stability delta: `-0.000870`
- Risk delta: `+0.000630`
- Prior summary: `Turn 152: stability=0.358, risk=0.651, v3_events=33`

## Next Step
- Next automation run should resume from turn `153` and advance one additional turn.
