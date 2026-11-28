# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-18T22:04:54.983109-04:00`
- Generated at (UTC): `2026-03-19T02:04:54.983109+00:00`
- Seed: `42`
- Previous turn: `159`
- Current turn: `160`
- Snapshot path: `/sessions/magical-sharp-curie/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/sessions/magical-sharp-curie/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `5899`
- Ledger checkpoint hash: `sha256:ba661395561e9384c5fd3308fc887633fe730b29fa99da908f226f41fd25bb1c`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/sessions/magical-sharp-curie/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260319T020454Z_turn_0160.evidence.json`
- Latest evidence JSON path: `/sessions/magical-sharp-curie/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 160: stability=0.356, risk=0.652, v3_events=43`
- Stability index: `0.356419`
- Risk index: `0.651908`
- V3 event count: `43`
- Turn event atoms: `43`

## Component Metrics
- Avg population stability: `0.093763`
- Avg leader legitimacy: `0.306048`
- Avg trust: `0.527150`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `0.001209`
- 3-turn risk slope: `-0.000546`
- 6-turn stability volatility: `0.001418`
- 6-turn risk volatility: `0.001115`
- 6-turn mean event count: `41.000000`

## Alerts
- [high] RISK_HIGH: `Risk index 0.652 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.356 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 43 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`

## L2 Narrative
The observable turn was dominated by population activity (18 of 43 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Named Operational Context
- Named actors: `none`
- Named organizations: `none`
- Named locations: `none`
- Mobile assets: `none`
- Logistics hotspots: `none`
- Pressure hotspots: `none`

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 160: population accounted for 18/43 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=18 intelligence=12 rebellion=10 technology=3 | event_type_counts POPULATION_MIGRATION=15 REFUGEE_CRISIS=3`
- Event refs: `EVT_0160_population_001_d4614f8297 (sha256:d4614f829761441ee283d851853bb3cd7d85ee98fde5f3850b29698df207ddb2) | EVT_0160_population_003_969eb260c8 (sha256:969eb260c8e51400bb5d399c5576e5d95988723866e833761b661fb5b28460ee) | EVT_0160_population_002_a27b29f022 (sha256:a27b29f022f520f8ad00c7ddfe6e1bdcfc58a0dedc457b4bd1be334be340823e) | EVT_0160_population_004_afd2abd797 (sha256:afd2abd79779de0e5a7df80c5e4692b1670be6a5454f905aa50fb3ab8b3b86ba) | EVT_0160_population_017_02f9a1046b (sha256:02f9a1046bc6a71a20a8a81ee244ea3c4e2b5824fd89ee7f5ef5738b8aa7e103)`
- Falsifier: `This claim is false if recomputing turn 160 from ledger checkpoint sha256:ba661395561e9384c5fd3308fc887633fe730b29fa99da908f226f41fd25bb1c yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, galactic_union, kaelar_orders, separatist_confed.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.420, galactic_union territory=0.800 support=0.408, kaelar_orders territory=0.800 support=0.424, separatist_confed territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=3 STATE_FRAGMENTATION=3`
- Event refs: `EVT_0160_rebellion_007_fca4f3629b (sha256:fca4f3629bc3561c45d22fb947c0f96d03394f1fee936b8a04906f9358ec214b) | EVT_0160_rebellion_005_58a56263ba (sha256:58a56263baf1c89b787a6d1bab66d67a35b8362e70e9e5211e484408533f5356) | EVT_0160_rebellion_002_d0b7d9869d (sha256:d0b7d9869d30dae9b3e23662d7ce6f76539be6d4d71324d678c1a8a8c9dee6a8) | EVT_0160_rebellion_006_ea972ecce3 (sha256:ea972ecce3155a9ff48dce4fa401fe2aac16399a7dc7f8b9ce00d93b6faa0b80) | EVT_0160_rebellion_003_75e07e31b7 (sha256:75e07e31b77e1c74d5ffc8c067538b9ec70e6fc9f5f48c87631bf6c5a97d2eae)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 9 compromise events touching 7 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=12 | defending_factions=ai_warlord, crimson_pact, galactic_union, kaelar_orders, outer_colonies, separatist_confed, tharaxian_nomads | event_type_counts INTELLIGENCE_COMPROMISE=9 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0160_intelligence_006_1e2777d03d (sha256:1e2777d03dc67c0b2c259ed7b324c38b40c7b9f3ee8fb717c15efab8ea97b1f5) | EVT_0160_intelligence_002_6e58fd9d7a (sha256:6e58fd9d7a7e0dd966f25dcc2e3e3bb45467dfc36f2c04500ee95d752a219f56) | EVT_0160_intelligence_009_6b63716889 (sha256:6b637168892d9a30dc04c94741003dbe93780e5afea3e78f9e1be6be90668ce2) | EVT_0160_intelligence_005_6cabcb0881 (sha256:6cabcb0881bc8555635527c79f609094adb6f5820b2f74b82c1c2de38b28ba1f) | EVT_0160_intelligence_004_79dbb3398d (sha256:79dbb3398d1e83dcaeb8079237d806b9733241dcbf272fb5a692a2467be48a9f)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 3 diffusion events against 40 non-technology events.`
- Evidence: `phase_count technology=3 | event_type_count TECH_DIFFUSION=3`
- Event refs: `EVT_0160_technology_001_49e26dfbc6 (sha256:49e26dfbc642278fde82f63c154e3f0c22263689a2fea60e98de9cadead1c850) | EVT_0160_technology_003_580e1d6475 (sha256:580e1d64752db27478e8fd05947844b4a8d5d5009096da0ce4ee56a4ac28b24b) | EVT_0160_technology_002_d762b668b0 (sha256:d762b668b052a945b22027f305b25eb9f0b9d573851c6ba7dd17b98613be1999)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0160_rebellion_004_e6fff6905f` SEPARATIST_DECLARATION (type=SEPARATIST_DECLARATION, payload=sha256:e6fff6905fdd6e6e61719d7f31243a9e32fc4137fc72e93c2fbb06be6b8e9c90)
- `EVT_0160_population_001_d4614f8297` galactic_union refugee stress=0.562 refugee_population=1.513 (type=REFUGEE_CRISIS, payload=sha256:d4614f829761441ee283d851853bb3cd7d85ee98fde5f3850b29698df207ddb2)
- `EVT_0160_rebellion_007_fca4f3629b` kaelar_orders civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:fca4f3629bc3561c45d22fb947c0f96d03394f1fee936b8a04906f9358ec214b)
- `EVT_0160_rebellion_005_58a56263ba` separatist_confed civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:58a56263baf1c89b787a6d1bab66d67a35b8362e70e9e5211e484408533f5356)
- `EVT_0160_rebellion_002_d0b7d9869d` ai_warlord civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:d0b7d9869d30dae9b3e23662d7ce6f76539be6d4d71324d678c1a8a8c9dee6a8)

## Deterministic Samples
- `EVT_0160_technology_002_d762b668b0` ai_warlord -> separatist_confed computing amount=0.0146 (type=TECH_DIFFUSION, payload=sha256:d762b668b052a945b22027f305b25eb9f0b9d573851c6ba7dd17b98613be1999)
- `EVT_0160_rebellion_002_d0b7d9869d` ai_warlord civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:d0b7d9869d30dae9b3e23662d7ce6f76539be6d4d71324d678c1a8a8c9dee6a8)
- `EVT_0160_intelligence_012_4cc2f9e679` ai_warlord surveillance=totalitarian legitimacy_penalty=-0.025 (type=SURVEILLANCE_EXPANSION, payload=sha256:4cc2f9e679d49ace0266f90de6c27d02847ce905555bcdd378feb859acd2f965)

## Drift From Prior Run
- Stability delta: `-0.001117`
- Risk delta: `+0.001238`
- Prior summary: `Turn 159: stability=0.358, risk=0.651, v3_events=42`

## Next Step
- Next automation run should resume from turn `160` and advance one additional turn.
