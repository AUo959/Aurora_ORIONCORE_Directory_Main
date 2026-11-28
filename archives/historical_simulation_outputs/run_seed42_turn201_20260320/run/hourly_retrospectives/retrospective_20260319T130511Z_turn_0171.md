# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-19T09:05:11.234053-04:00`
- Generated at (UTC): `2026-03-19T13:05:11.234053+00:00`
- Seed: `42`
- Previous turn: `170`
- Current turn: `171`
- Snapshot path: `/sessions/vibrant-tender-galileo/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/sessions/vibrant-tender-galileo/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `6321`
- Ledger checkpoint hash: `sha256:063453ea0bc6838def98864fb81cfda401c2e2d9ceda09ba63f325c4cd23d2d2`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/sessions/vibrant-tender-galileo/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260319T130511Z_turn_0171.evidence.json`
- Latest evidence JSON path: `/sessions/vibrant-tender-galileo/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 171: stability=0.353, risk=0.655, v3_events=38`
- Stability index: `0.353142`
- Risk index: `0.655292`
- V3 event count: `38`
- Turn event atoms: `38`

## Component Metrics
- Avg population stability: `0.082343`
- Avg leader legitimacy: `0.309714`
- Avg trust: `0.525632`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `-0.001929`
- 3-turn risk slope: `0.002146`
- 6-turn stability volatility: `0.001730`
- 6-turn risk volatility: `0.001723`
- 6-turn mean event count: `38.333333`

## Alerts
- [high] RISK_HIGH: `Risk index 0.655 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.353 is below threshold 0.480.`
- [medium] RISK_ACCELERATING: `Risk increased by +0.005 (threshold +0.005).`
- [medium] STABILITY_DROPPING: `Stability changed by -0.005 (threshold -0.005).`
- [medium] EVENT_SURGE: `V3 event count 38 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`

## L2 Narrative
The observable turn was dominated by intelligence activity (16 of 38 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Named Operational Context
- Named actors: `none`
- Named organizations: `none`
- Named locations: `none`
- Mobile assets: `none`
- Logistics hotspots: `none`
- Pressure hotspots: `none`

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 171: population accounted for 9/38 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=9 intelligence=16 rebellion=5 technology=8 | event_type_counts POPULATION_MIGRATION=6 REFUGEE_CRISIS=3`
- Event refs: `EVT_0171_population_001_3fc9aa4547 (sha256:3fc9aa45477431ba2a5419edc1085d18b3884896579e6cb96880c5c231c664d9) | EVT_0171_population_002_3e4bcdc310 (sha256:3e4bcdc31090f5b91a3f9872a0026e7c128146b0919408edd2ab3b8b43e628d3) | EVT_0171_population_003_44845c2cea (sha256:44845c2cea7f102e8f1cce4c25562d4c602794183ba7beda12294d70d8b377b8) | EVT_0171_population_005_c8e32b39ee (sha256:c8e32b39ee7e5b06f99c3cf30207f2ca016062af62c2c57b845c94fd9374312d) | EVT_0171_population_009_6018d39a19 (sha256:6018d39a19bf3cec5f810d001ecccd5629628e627b4af7f26b8d3c9758fdcb9e)`
- Falsifier: `This claim is false if recomputing turn 171 from ledger checkpoint sha256:063453ea0bc6838def98864fb81cfda401c2e2d9ceda09ba63f325c4cd23d2d2 yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, galactic_union, kaelar_orders, separatist_confed.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.420, galactic_union territory=0.800 support=0.408, kaelar_orders territory=0.800 support=0.424, separatist_confed territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=2 STATE_FRAGMENTATION=2`
- Event refs: `EVT_0171_rebellion_002_0880231c6f (sha256:0880231c6fcf9a0ed1313eb366a140ede57264d60b14507bffa4b417d7a4f1f6) | EVT_0171_rebellion_001_0aa1054779 (sha256:0aa10547792410f6f75a16e60252f049254d4814294119bfb58c55638cdbea84) | EVT_0171_rebellion_004_a97abfe344 (sha256:a97abfe344ed593dff2076137220b372326bd7d24bc92d678ff1f2d3614908a1) | EVT_0171_rebellion_003_6451ae1802 (sha256:6451ae180285a9b08f00886bc996f0bd47b2ccb209b04782e4e6b7b63f9d9dcd)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 13 compromise events touching 8 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=16 | defending_factions=ai_warlord, elari_ascendancy, galactic_union, outer_colonies, pmc_syndicate, prime_construct, tharaxian_nomads, zyphari_compact | event_type_counts INTELLIGENCE_COMPROMISE=13 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0171_intelligence_010_db8199537e (sha256:db8199537e922d0d840839bd1b67ee90809649e9e1003ab6842904e19ca2c0e9) | EVT_0171_intelligence_004_1702b405f0 (sha256:1702b405f05833b76578df4315d35a3671c1157ad2ab235ae16284fe27d2f2dc) | EVT_0171_intelligence_005_1bd37b1286 (sha256:1bd37b128650c6931e0f7c42edd97a3f4f155ee24fa897ca1b67cec5a932d94d) | EVT_0171_intelligence_013_2022395e6a (sha256:2022395e6af2fc33b8caa2fe31d5264c8aa5b41655c181bb4e521c1f18f0b6e5) | EVT_0171_intelligence_009_6fa0f829e0 (sha256:6fa0f829e03a85fec6c5a0713ab821a7e6bd665da28558643619eafbe51d1b01)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 4 diffusion events against 30 non-technology events.`
- Evidence: `phase_count technology=8 | event_type_count TECH_DIFFUSION=4`
- Event refs: `EVT_0171_technology_006_fe346193de (sha256:fe346193de77d2032f509b7660c38ec46c5c5b6c8507fe1f48867a5795977b2a) | EVT_0171_technology_003_160614b9c5 (sha256:160614b9c5e2e01a76a8db1fc46ce131d6dc098919f57cdbe16c8bf2622b388f) | EVT_0171_technology_004_6a83d92677 (sha256:6a83d926770e0465afeb1558afc8bab907dd953f0880026c30cbb25ef29fd972) | EVT_0171_technology_005_c07c5991ee (sha256:c07c5991ee31ba0b1a2b9b0627b6b38f56994bc43bf67cdba84525d49db4d808)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0171_technology_002_36df97ffa5` TECH_BREAKTHROUGH_ADVANCED (type=TECH_BREAKTHROUGH_ADVANCED, payload=sha256:36df97ffa50edb4be163fe1dad71e9703d41d04db51ac6be2d8c74e2c1c2c4be)
- `EVT_0171_population_001_3fc9aa4547` galactic_union refugee stress=0.579 refugee_population=1.513 (type=REFUGEE_CRISIS, payload=sha256:3fc9aa45477431ba2a5419edc1085d18b3884896579e6cb96880c5c231c664d9)
- `EVT_0171_technology_001_2dbccb63fd` TECH_BREAKTHROUGH_ADVANCED (type=TECH_BREAKTHROUGH_ADVANCED, payload=sha256:2dbccb63fd6078c709943e9513a25badb213838e724eb6060059c21781337d1b)
- `EVT_0171_rebellion_002_0880231c6f` separatist_confed civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:0880231c6fcf9a0ed1313eb366a140ede57264d60b14507bffa4b417d7a4f1f6)
- `EVT_0171_rebellion_001_0aa1054779` galactic_union civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:0aa10547792410f6f75a16e60252f049254d4814294119bfb58c55638cdbea84)

## Deterministic Samples
- `EVT_0171_technology_003_160614b9c5` prime_construct -> separatist_confed weapons amount=0.0119 (type=TECH_DIFFUSION, payload=sha256:160614b9c5e2e01a76a8db1fc46ce131d6dc098919f57cdbe16c8bf2622b388f)
- `EVT_0171_population_007_100f5f165e` elari_ascendancy -> outer_colonies migration magnitude=0.0088 (type=POPULATION_MIGRATION, payload=sha256:100f5f165e7aef7fbdd336961b4cb911156e0ab67eced5dc788c9d7f0a45017c)
- `EVT_0171_rebellion_004_a97abfe344` kaelar_orders fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:a97abfe344ed593dff2076137220b372326bd7d24bc92d678ff1f2d3614908a1)

## Drift From Prior Run
- Stability delta: `-0.005248`
- Risk delta: `+0.005069`
- Prior summary: `Turn 170: stability=0.358, risk=0.650, v3_events=40`

## Next Step
- Next automation run should resume from turn `171` and advance one additional turn.
