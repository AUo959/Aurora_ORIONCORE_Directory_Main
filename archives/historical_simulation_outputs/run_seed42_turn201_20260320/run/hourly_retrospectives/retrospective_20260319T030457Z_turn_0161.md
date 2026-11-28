# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-18T23:04:57.288814-04:00`
- Generated at (UTC): `2026-03-19T03:04:57.288814+00:00`
- Seed: `42`
- Previous turn: `160`
- Current turn: `161`
- Snapshot path: `/sessions/practical-blissful-franklin/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/sessions/practical-blissful-franklin/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `5949`
- Ledger checkpoint hash: `sha256:cbb14cf8b0dc6479a63329a5bd08e3c212112631c9ec74c2775e3be506672cf2`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/sessions/practical-blissful-franklin/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260319T030457Z_turn_0161.evidence.json`
- Latest evidence JSON path: `/sessions/practical-blissful-franklin/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 161: stability=0.354, risk=0.654, v3_events=50`
- Stability index: `0.354133`
- Risk index: `0.653840`
- V3 event count: `50`
- Turn event atoms: `50`

## Component Metrics
- Avg population stability: `0.093384`
- Avg leader legitimacy: `0.298286`
- Avg trust: `0.527853`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `-0.001933`
- 3-turn risk slope: `0.001420`
- 6-turn stability volatility: `0.001472`
- 6-turn risk volatility: `0.001075`
- 6-turn mean event count: `42.833333`

## Alerts
- [high] RISK_HIGH: `Risk index 0.654 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.354 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 50 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`

## L2 Narrative
The observable turn was dominated by intelligence activity (22 of 50 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Named Operational Context
- Named actors: `none`
- Named organizations: `none`
- Named locations: `none`
- Mobile assets: `none`
- Logistics hotspots: `none`
- Pressure hotspots: `none`

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 161: population accounted for 17/50 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=17 intelligence=22 rebellion=9 technology=2 | event_type_counts POPULATION_MIGRATION=14 REFUGEE_CRISIS=3`
- Event refs: `EVT_0161_population_001_0a1113e575 (sha256:0a1113e5759c70eac4a4c729ae80a6589ab64680e47a3fb79282cbfb5d09214c) | EVT_0161_population_002_434c51068e (sha256:434c51068e5b116ca02fa82c6fcdf22a5b5be48b81e4eaecd45343d75623fede) | EVT_0161_population_003_e12889b840 (sha256:e12889b84092f626cff038c071df175bfb9a997d7a222e5e516f05ee6f9710d2) | EVT_0161_population_016_892a5cb71c (sha256:892a5cb71c5d3baf57de9d5ab970c031b49d8a763bbba54c694b26339eb02032) | EVT_0161_population_011_1c418a03ff (sha256:1c418a03fffb2512b71647f8390f48466776421bb323932af296130f3c335342)`
- Falsifier: `This claim is false if recomputing turn 161 from ledger checkpoint sha256:cbb14cf8b0dc6479a63329a5bd08e3c212112631c9ec74c2775e3be506672cf2 yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, galactic_union, kaelar_orders, separatist_confed.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.420, galactic_union territory=0.800 support=0.408, kaelar_orders territory=0.800 support=0.424, separatist_confed territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=3 STATE_FRAGMENTATION=3`
- Event refs: `EVT_0161_rebellion_006_392e79d602 (sha256:392e79d6028264f90a50d17a848e1d7098039c4bae4674eeecc0188350ea520f) | EVT_0161_rebellion_003_f4c6e0593c (sha256:f4c6e0593c674e1b6f47987b1b7050f07b8f7032a3f3f761d70506556e9858ce) | EVT_0161_rebellion_001_a5e1171ff0 (sha256:a5e1171ff08850af54540132c3a49ccfe54e4f0233eb6ea6dcd414a59985428d) | EVT_0161_rebellion_005_99a017ff7d (sha256:99a017ff7d6ca2f2e080c659a00f4199ee93b8c6eb868e4885dc2d982371b863) | EVT_0161_rebellion_004_1916122e68 (sha256:1916122e68fb989e9960e198c5b7dcd7026af37f08a7699d2f3ce7fcbfeb086c)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 19 compromise events touching 12 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=22 | defending_factions=ai_warlord, crimson_pact, elari_ascendancy, galactic_union, kaelar_orders, outer_colonies, pmc_syndicate, prime_construct, separatist_confed, tharaxian_nomads, velar_imperium, vorran_clans | event_type_counts INTELLIGENCE_COMPROMISE=19 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0161_intelligence_005_b2588d02b0 (sha256:b2588d02b077a72ba260a0ed10ccc1b103fa5fc3bcd77fa2bfc14612ffa93f26) | EVT_0161_intelligence_015_8ca8a137a5 (sha256:8ca8a137a54ec254a56f574b73d0ba15d46d9d47a209e12397ed2d23b9ae5aae) | EVT_0161_intelligence_010_63b28bd803 (sha256:63b28bd803faab2e4ffe411f7902413c8d3dd16b038324dbcd2165bb9b795941) | EVT_0161_intelligence_012_55a59fdeca (sha256:55a59fdecac664316655846fe72f96f3283822fb7e282f3d5be7d0c5f223b33a) | EVT_0161_intelligence_003_6c1fa09978 (sha256:6c1fa09978016d35689ef6dbf85aea8c76ae580195a935525785b38c9e6d6c0f)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 2 diffusion events against 48 non-technology events.`
- Evidence: `phase_count technology=2 | event_type_count TECH_DIFFUSION=2`
- Event refs: `EVT_0161_technology_002_a6c623d143 (sha256:a6c623d14361f32cc25815087af4531670faa1e47d1ed22d976dbb981458ddd8) | EVT_0161_technology_001_451e3ff0a0 (sha256:451e3ff0a06053eed4c41a84d8d2eace55e2766a9cc9bcbf8e3474d957598e77)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0161_population_001_0a1113e575` galactic_union refugee stress=0.564 refugee_population=1.513 (type=REFUGEE_CRISIS, payload=sha256:0a1113e5759c70eac4a4c729ae80a6589ab64680e47a3fb79282cbfb5d09214c)
- `EVT_0161_rebellion_006_392e79d602` kaelar_orders civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:392e79d6028264f90a50d17a848e1d7098039c4bae4674eeecc0188350ea520f)
- `EVT_0161_rebellion_003_f4c6e0593c` ai_warlord civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:f4c6e0593c674e1b6f47987b1b7050f07b8f7032a3f3f761d70506556e9858ce)
- `EVT_0161_rebellion_001_a5e1171ff0` galactic_union civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:a5e1171ff08850af54540132c3a49ccfe54e4f0233eb6ea6dcd414a59985428d)
- `EVT_0161_rebellion_005_99a017ff7d` separatist_confed fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:99a017ff7d6ca2f2e080c659a00f4199ee93b8c6eb868e4885dc2d982371b863)

## Deterministic Samples
- `EVT_0161_population_013_566cbe1638` ai_warlord -> vorran_clans migration magnitude=0.0091 (type=POPULATION_MIGRATION, payload=sha256:566cbe163827459acd037745fc9c32a905ff83674f405a969c94261aa466427c)
- `EVT_0161_intelligence_009_c5075572eb` kaelar_orders compromised by zyphari_compact ci_strength=0.220 (type=INTELLIGENCE_COMPROMISE, payload=sha256:c5075572eb89cfa10f6c546f24adabc8fff86babac4b5d222519ced7292dbd55)
- `EVT_0161_intelligence_005_b2588d02b0` elari_ascendancy compromised by vorran_clans ci_strength=0.210 (type=INTELLIGENCE_COMPROMISE, payload=sha256:b2588d02b077a72ba260a0ed10ccc1b103fa5fc3bcd77fa2bfc14612ffa93f26)

## Drift From Prior Run
- Stability delta: `-0.002286`
- Risk delta: `+0.001933`
- Prior summary: `Turn 160: stability=0.356, risk=0.652, v3_events=43`

## Next Step
- Next automation run should resume from turn `161` and advance one additional turn.
