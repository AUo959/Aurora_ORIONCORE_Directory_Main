# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-19T18:05:12.906780-04:00`
- Generated at (UTC): `2026-03-19T22:05:12.906780+00:00`
- Seed: `42`
- Previous turn: `179`
- Current turn: `180`
- Snapshot path: `/sessions/confident-tender-carson/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/sessions/confident-tender-carson/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `6676`
- Ledger checkpoint hash: `sha256:2f1e4890630c27e8c167fca9b8edc5b2fde9811f4e0500f753770e2d73a8af6f`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/sessions/confident-tender-carson/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260319T220512Z_turn_0180.evidence.json`
- Latest evidence JSON path: `/sessions/confident-tender-carson/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 180: stability=0.356, risk=0.652, v3_events=42`
- Stability index: `0.356351`
- Risk index: `0.651997`
- V3 event count: `42`
- Turn event atoms: `42`

## Component Metrics
- Avg population stability: `0.092929`
- Avg leader legitimacy: `0.308333`
- Avg trust: `0.525304`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `0.001676`
- 3-turn risk slope: `-0.001501`
- 6-turn stability volatility: `0.002106`
- 6-turn risk volatility: `0.001826`
- 6-turn mean event count: `39.000000`

## Alerts
- [high] RISK_HIGH: `Risk index 0.652 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.356 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 42 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`

## L2 Narrative
The observable turn was dominated by population activity (18 of 42 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Named Operational Context
- Named actors: `none`
- Named organizations: `none`
- Named locations: `none`
- Mobile assets: `none`
- Logistics hotspots: `none`
- Pressure hotspots: `none`

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 180: population accounted for 18/42 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=18 intelligence=15 rebellion=6 technology=3 | event_type_counts POPULATION_MIGRATION=15 REFUGEE_CRISIS=3`
- Event refs: `EVT_0180_population_001_d9f147f7d7 (sha256:d9f147f7d7e0404f1084a576a11a5acd5fef0b3c7b49cfce8d7c52ecfd961990) | EVT_0180_population_002_ba4a3cdeb4 (sha256:ba4a3cdeb4996a6f43e7952a1759803d76e12d660ec5dfaf2234e3a4c326311e) | EVT_0180_population_003_f1a2e63463 (sha256:f1a2e63463430c3604552d860e1b86a6be690b3d9e0ea1e81a34ae16fc939ef6) | EVT_0180_population_004_29feb84e4c (sha256:29feb84e4cca8fab910675040e5f50afd9e0353f766d636c5cba7289cf325c71) | EVT_0180_population_009_612bf2a5e7 (sha256:612bf2a5e75b31f8b96a9018df048bc6c97878a7bfd4693008ac4628822222c2)`
- Falsifier: `This claim is false if recomputing turn 180 from ledger checkpoint sha256:2f1e4890630c27e8c167fca9b8edc5b2fde9811f4e0500f753770e2d73a8af6f yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, galactic_union, kaelar_orders, separatist_confed.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.420, galactic_union territory=0.800 support=0.408, kaelar_orders territory=0.800 support=0.424, separatist_confed territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=3 STATE_FRAGMENTATION=2`
- Event refs: `EVT_0180_rebellion_004_e3342f07d3 (sha256:e3342f07d3c9927aa7ccdfd1186d9f24d8dd6bfd0308d8b99ac75e92cf841ee8) | EVT_0180_rebellion_003_9ed1e6116c (sha256:9ed1e6116c7a8abc06b8700c152d1ae22b4427ffc7470f7de93115299b0a1ad6) | EVT_0180_rebellion_001_2aa0c49179 (sha256:2aa0c491796681c62498ea5b0b182a81dd6eebcba922e65eb851d020ef222724) | EVT_0180_rebellion_005_5116b5c660 (sha256:5116b5c66054cea35ce34400ad94a636a9924fd18310d23d217427c755ae1096) | EVT_0180_rebellion_002_9e969b7e56 (sha256:9e969b7e56b73bcdc0d3358b6bf743e6079bd07b657b3cc074a93e93567ed3f6)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 12 compromise events touching 7 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=15 | defending_factions=ai_warlord, crimson_pact, elari_ascendancy, pmc_syndicate, prime_construct, separatist_confed, zyphari_compact | event_type_counts INTELLIGENCE_COMPROMISE=12 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0180_intelligence_008_c5301d1dd3 (sha256:c5301d1dd39bf36e766c60aaf544b9b8f2f3d557555d768816e567c88a746dd9) | EVT_0180_intelligence_006_2ae8576f5c (sha256:2ae8576f5c2620313a896f2924807315144991d281d3930090620af2ce0e6481) | EVT_0180_intelligence_010_79e9d86af9 (sha256:79e9d86af9e5f8d0f6bebb78c53a70c795adb2f5ab4eb5919a0304ffee444f73) | EVT_0180_intelligence_005_03c7f153fc (sha256:03c7f153fc528990910dbfa5ee73d33031cae68835ecbea5a00eb3d252f6cc69) | EVT_0180_intelligence_012_b2aeae8e80 (sha256:b2aeae8e80e6ee1f6b00192f22a9251ae9090d0ef1d0dfd6a041683e6ee8df29)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 3 diffusion events against 39 non-technology events.`
- Evidence: `phase_count technology=3 | event_type_count TECH_DIFFUSION=3`
- Event refs: `EVT_0180_technology_001_f6385db94e (sha256:f6385db94ea2b0db6ff94eacb272f515a2b1327d669478b84557e5c6ea90d9c2) | EVT_0180_technology_003_9818c9078c (sha256:9818c9078c36919f947e4e6ff02e8e0f464a5a6c08af38fdb1b75772cebf76ec) | EVT_0180_technology_002_34e282ccaa (sha256:34e282ccaae92d95ae460136d5ebda0f6b04955864b001ef25921f56c4b71322)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0180_population_001_d9f147f7d7` galactic_union refugee stress=0.579 refugee_population=1.513 (type=REFUGEE_CRISIS, payload=sha256:d9f147f7d7e0404f1084a576a11a5acd5fef0b3c7b49cfce8d7c52ecfd961990)
- `EVT_0180_rebellion_004_e3342f07d3` kaelar_orders civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:e3342f07d3c9927aa7ccdfd1186d9f24d8dd6bfd0308d8b99ac75e92cf841ee8)
- `EVT_0180_rebellion_003_9ed1e6116c` separatist_confed civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:9ed1e6116c7a8abc06b8700c152d1ae22b4427ffc7470f7de93115299b0a1ad6)
- `EVT_0180_rebellion_001_2aa0c49179` galactic_union civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:2aa0c491796681c62498ea5b0b182a81dd6eebcba922e65eb851d020ef222724)
- `EVT_0180_rebellion_005_5116b5c660` kaelar_orders fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:5116b5c66054cea35ce34400ad94a636a9924fd18310d23d217427c755ae1096)

## Deterministic Samples
- `EVT_0180_intelligence_003_106bc3d0e4` elari_ascendancy compromised by ai_warlord ci_strength=0.217 (type=INTELLIGENCE_COMPROMISE, payload=sha256:106bc3d0e4261b9e055954f57b3e726f30e15f8c46c4da3ad5cd97a1dffdc096)
- `EVT_0180_rebellion_004_e3342f07d3` kaelar_orders civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:e3342f07d3c9927aa7ccdfd1186d9f24d8dd6bfd0308d8b99ac75e92cf841ee8)
- `EVT_0180_intelligence_009_f68982eedc` separatist_confed compromised by pmc_syndicate ci_strength=0.219 (type=INTELLIGENCE_COMPROMISE, payload=sha256:f68982eedc838c13270fbb8df9c989c673767c90e9fdf827ced36456ed13659f)

## Drift From Prior Run
- Stability delta: `+0.004148`
- Risk delta: `-0.004010`
- Prior summary: `Turn 179: stability=0.352, risk=0.656, v3_events=33`

## Next Step
- Next automation run should resume from turn `180` and advance one additional turn.
