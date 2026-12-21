# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-16T22:00:49.752539-04:00`
- Generated at (UTC): `2026-03-17T02:00:49.752539+00:00`
- Seed: `99`
- Previous turn: `0`
- Current turn: `1`
- Snapshot path: `/tmp/seed99_snap_t0001.json`
- Event ledger path: `/tmp/advanced_event_ledger.ndjson`
- Event ledger records: `142`
- Ledger checkpoint hash: `sha256:c27266e5a8f100725cce082b1467ebd4acd12e9920d5d35671ce1dad1780f947`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/sessions/admiring-practical-archimedes/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS_SEED99/hourly_retrospectives/retrospective_20260317T020049Z_turn_0001.evidence.json`
- Latest evidence JSON path: `/sessions/admiring-practical-archimedes/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS_SEED99/latest_t0001_evidence.json`

## Current Snapshot
- Summary: `Turn 1: stability=0.605, risk=0.354, v3_events=142`
- Stability index: `0.604911`
- Risk index: `0.354451`
- V3 event count: `142`
- Turn event atoms: `142`

## Component Metrics
- Avg population stability: `0.603157`
- Avg leader legitimacy: `0.689905`
- Avg trust: `0.497340`
- Conflict pressure: `0.375000`
- Insurgency pressure: `0.000000`

## Trend Metrics
- 3-turn stability slope: `-0.246911`
- 3-turn risk slope: `0.296549`
- 6-turn stability volatility: `0.123456`
- 6-turn risk volatility: `0.148275`
- 6-turn mean event count: `91.000000`

## Alerts
- [medium] EVENT_SURGE: `V3 event count 142 is above threshold 35.`
- [medium] RISK_UPTREND_3: `3-turn risk slope +0.2965 exceeds +0.0025.`
- [medium] STABILITY_DOWNTREND_3: `3-turn stability slope -0.2469 is below -0.0025.`
- [medium] RISK_VOLATILE_6: `6-turn risk volatility 0.1483 exceeds 0.0100.`
- [medium] STABILITY_VOLATILE_6: `6-turn stability volatility 0.1235 exceeds 0.0100.`

## L2 Narrative
The observable turn was dominated by technology activity (118 of 142 event atoms). Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress.

## Named Operational Context
- Named actors: `none`
- Named organizations: `none`
- Named locations: `none`
- Mobile assets: `none`
- Logistics hotspots: `none`
- Pressure hotspots: `none`

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 1: population accounted for 6/142 event atoms, while conflict_pressure remained 0.375 and insurgency_pressure remained 0.000.`
- Evidence: `phase_counts population=6 intelligence=18 rebellion=0 technology=118 | event_type_counts POPULATION_MIGRATION=6 REFUGEE_CRISIS=0`
- Event refs: `EVT_0001_population_002_637749163f (sha256:637749163f136ccd6c81f506128e4eb8c35f49f486dfb655eb95f244fe608c6a) | EVT_0001_population_004_ad1faf4aa3 (sha256:ad1faf4aa3a2236f28c05d4962e188dbc4f0ffdcce4c644d0a907627f14b0a5a) | EVT_0001_population_003_613d648880 (sha256:613d6488806df5861d6782d0234b9dc2969e2c4996ddebe2ed924949ad629cbd) | EVT_0001_population_005_3323aec22d (sha256:3323aec22d3e0f58cd15f95a62508754f0c7fcc25aa77051e8e67419173fab0d) | EVT_0001_population_001_7553b7f35c (sha256:7553b7f35cd62e6bc9b438f6b757e9924eb754195b7f1b9eb8fa2341fe697d5e)`
- Falsifier: `This claim is false if recomputing turn 1 from ledger checkpoint sha256:c27266e5a8f100725cce082b1467ebd4acd12e9920d5d35671ce1dad1780f947 yields no population events, or if conflict_pressure is not 0.375 in the exported snapshot.`
### Claim 2
- Claim: `Intelligence pressure remained broad, with 15 compromise events touching 9 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=18 | defending_factions=ai_warlord, crimson_pact, elari_ascendancy, galactic_union, kaelar_orders, prime_construct, tharaxian_nomads, velar_imperium, zyphari_compact | event_type_counts INTELLIGENCE_COMPROMISE=15 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0001_intelligence_009_ba0f5ae474 (sha256:ba0f5ae474e4bb14dca3f4856cea8b642a58ac981618db70da44f5d9d1c8264b) | EVT_0001_intelligence_007_c074974477 (sha256:c0749744776cd63a9f003a16ff0367f353f997d888e4476f8abbae1973fa3fc2) | EVT_0001_intelligence_015_678ebf1ac7 (sha256:678ebf1ac7473d6e2ec2fc813e7841e12c201cb070c043388141e379938869a8) | EVT_0001_intelligence_014_ac3c650842 (sha256:ac3c65084289d30e643f3652f8dc6614611876820092d5046edc27c65ffc684e) | EVT_0001_intelligence_013_e84f1dbd75 (sha256:e84f1dbd7505399af7b03b56459448ea96fd4a23e9b5afcbec6d9c1095c64efa)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`

## Event Spotlights
- `EVT_0001_intelligence_009_ba0f5ae474` elari_ascendancy compromised by vorran_clans ci_strength=0.200 (type=INTELLIGENCE_COMPROMISE, payload=sha256:ba0f5ae474e4bb14dca3f4856cea8b642a58ac981618db70da44f5d9d1c8264b)
- `EVT_0001_intelligence_007_c074974477` zyphari_compact compromised by pmc_syndicate ci_strength=0.210 (type=INTELLIGENCE_COMPROMISE, payload=sha256:c0749744776cd63a9f003a16ff0367f353f997d888e4476f8abbae1973fa3fc2)
- `EVT_0001_intelligence_015_678ebf1ac7` crimson_pact compromised by pmc_syndicate ci_strength=0.220 (type=INTELLIGENCE_COMPROMISE, payload=sha256:678ebf1ac7473d6e2ec2fc813e7841e12c201cb070c043388141e379938869a8)
- `EVT_0001_intelligence_014_ac3c650842` ai_warlord compromised by kaelar_orders ci_strength=0.220 (type=INTELLIGENCE_COMPROMISE, payload=sha256:ac3c65084289d30e643f3652f8dc6614611876820092d5046edc27c65ffc684e)
- `EVT_0001_intelligence_013_e84f1dbd75` ai_warlord compromised by velar_imperium ci_strength=0.220 (type=INTELLIGENCE_COMPROMISE, payload=sha256:e84f1dbd7505399af7b03b56459448ea96fd4a23e9b5afcbec6d9c1095c64efa)

## Deterministic Samples
- `EVT_0001_technology_059_dc6c05f047` tharaxian_nomads unlocked Phase Shielding (shld_1, category=shielding) (type=TECH_NODE_UNLOCKED, payload=sha256:dc6c05f0475ae4202bf1c7816f52c45c3111312def88b0a55411e073f1b78194)
- `EVT_0001_technology_011_2da3bc6f81` velar_imperium unlocked Phase Shielding (shld_1, category=shielding) (type=TECH_NODE_UNLOCKED, payload=sha256:2da3bc6f818470a76cfe652708bca33f7f47f40bbda503bf22ea980a2a4918f2)
- `EVT_0001_technology_093_d4d2af2cf0` ai_warlord unlocked Precursor Archaeology (prec_1, category=precursor_tech) (type=TECH_NODE_UNLOCKED, payload=sha256:d4d2af2cf0d734c1a35184b4dbbb04721287d9f04b4b12f4f4210eb6e8755a99)

## Drift From Prior Run
- Baseline run: `true`
- Drift note: `No prior snapshot was available; this report establishes the baseline.`

## Next Step
- Next automation run should resume from turn `1` and advance one additional turn.
