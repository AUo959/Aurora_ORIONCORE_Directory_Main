# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-21T04:04:42.586789-04:00`
- Generated at (UTC): `2026-03-21T08:04:42.586789+00:00`
- Seed: `42`
- Previous turn: `112`
- Current turn: `113`
- Snapshot path: `/sessions/stoic-upbeat-faraday/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/sessions/stoic-upbeat-faraday/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `4042`
- Ledger checkpoint hash: `sha256:f08c4e4c7da8d3ec11a8dc9bf3fb8fd794ed047806443cf0d8f283e0c612235e`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/sessions/stoic-upbeat-faraday/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260321T080442Z_turn_0113.evidence.json`
- Latest evidence JSON path: `/sessions/stoic-upbeat-faraday/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 113: stability=0.354, risk=0.654, v3_events=45`
- Stability index: `0.353887`
- Risk index: `0.654297`
- V3 event count: `45`
- Turn event atoms: `45`

## Component Metrics
- Avg population stability: `0.089218`
- Avg leader legitimacy: `0.301476`
- Avg trust: `0.528874`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `-0.001056`
- 3-turn risk slope: `0.000648`
- 6-turn stability volatility: `0.000936`
- 6-turn risk volatility: `0.000774`
- 6-turn mean event count: `37.833333`

## Alerts
- [high] RISK_HIGH: `Risk index 0.654 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.354 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 45 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`
- [watch] L2_ACTOR_WATCH__VIREX_TALVAREN: `Lord Marshal Virex Tal'Varen (Velar Imperium) — escalation risk 0.298. Bias: zero_sum_thinking (treats all conflict as inherently competitive; no mutual-gain solution seen). esc_threshold=0.500, risk_tolerance=0.500.`
- [high] L2_ACTOR_HIGH__RHAEGON_TORR_KAI: `Supreme Commander Rhaegon Torr-Kai (Separatist Confederation) — escalation risk 0.384. Bias: sunk_cost_fallacy (committed prior losses raise psychological cost of de-escalation). esc_threshold=0.500, risk_tolerance=0.500.`
- [watch] L2_ACTOR_WATCH__MALRIK_VOSKA: `Supreme War-Chaplain Malrik Voska (Crimson Pact) — escalation risk 0.220. Bias: fear_based_decision_making (may preemptively escalate to forestall perceived imminent threat). esc_threshold=0.500, risk_tolerance=0.500.`
- [watch] L2_ACTOR_WATCH__DRENN_KORVATH: `Resonance Chief Drenn Korvath (Vorran Clans) — escalation risk 0.250. Bias: zero_sum_thinking (treats all conflict as inherently competitive; no mutual-gain solution seen). esc_threshold=0.500, risk_tolerance=0.500.`
- [high] L2_CIVIL_WAR_ACTOR__SEPARATIST_CONFED: `Supreme Commander Rhaegon Torr-Kai (Separatist Confederation) is governing a faction in civil war (1 active civil war insurgency). Leader bias sunk_cost_fallacy: committed prior losses raise psychological cost of de-escalation. Net escalation risk: 0.384.`
- [high] L2_CIVIL_WAR_ACTOR__GALACTIC_UNION: `Chancellor Zylox Rhaegos (Galactic Union) is governing a faction in civil war (1 active civil war insurgency). Leader bias status_quo_bias: strong preference for present state dampens both escalation and de-escalation. Net escalation risk: 0.060.`
- [high] L2_CIVIL_WAR_ACTOR__KAELAR_ORDERS: `Elder Inscriber Thessa Nai-Oruun (Kaelar Monastic Orders) is governing a faction in civil war (1 active civil war insurgency). Leader bias status_quo_bias: strong preference for present state dampens both escalation and de-escalation. Net escalation risk: 0.060.`
- [high] L2_CIVIL_WAR_ACTOR__AI_WARLORD: `Nemesis Core Intelligence (AI-Warlord Collective) is governing a faction in civil war (1 active civil war insurgency). Leader bias hyper_rationalism_bias: analytically weighs odds; willing to withdraw from a losing position. Net escalation risk: 0.156.`
- [watch] L2_BIAS_WATCH__UNION_IMPERIUM_BORDER__VELAR_IMPERIUM: `Conflict union_imperium_border (phase: resolution): Lord Marshal Virex Tal'Varen (Velar Imperium) holds zero_sum_thinking — treats all conflict as inherently competitive; no mutual-gain solution seen (modifier: +0.25).`
- [watch] L2_BIAS_WATCH__SEPARATIST_TENSION__SEPARATIST_CONFED: `Conflict separatist_tension (phase: resolution): Supreme Commander Rhaegon Torr-Kai (Separatist Confederation) holds sunk_cost_fallacy — committed prior losses raise psychological cost of de-escalation (modifier: +0.18).`
- [high] L2_ESCALATION_PRECONDITION: `Stability 0.354 below 0.40 while 4 high-aggression-bias leader(s) hold power: Lord Marshal Virex Tal'Varen (Velar Imperium, zero_sum_thinking), Supreme Commander Rhaegon Torr-Kai (Separatist Confederation, sunk_cost_fallacy), Supreme War-Chaplain Malrik Voska (Crimson Pact, fear_based_decision_making), Resonance Chief Drenn Korvath (Vorran Clans, zero_sum_thinking). Pre-crisis escalation window open.`

## L2 Narrative
The observable turn was dominated by intelligence activity (18 of 45 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Named Operational Context
- Named actors: `Admiral Selene Arcturus, Captain Alric Tann, Chancellor Zylox, Chief Engineer Rhen Kailo, Chief Marshal Vael Saros`
- Named organizations: `Galactic Union, Interceptor Squads, Office of Strategic Diplomacy, Tactical Enforcement Officers, The Black Hand`
- Named locations: `GU-CORE-01, GU-FRONT-01, GU-LOG-01, ZY-TRADE-01`
- Mobile assets: `G.U.S. Judicator Prime, G.U.S. Umbra Stalker, G.U.S. Iron Vow, G.U.S. Resolute Bastion, G.U.S. Ordinance Swift`
- Logistics hotspots: `GU-FRONT-01, GU-LOG-01, ZY-TRADE-01`
- Pressure hotspots: `GU-FRONT-01`

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 113: population accounted for 16/45 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=16 intelligence=18 rebellion=9 technology=2 | event_type_counts POPULATION_MIGRATION=14 REFUGEE_CRISIS=2`
- Event refs: `EVT_0113_population_001_b1a25ae99e (sha256:b1a25ae99e207c9e9ad4779fb86274357aa3aa7cef1c31249fbd45c14d7741af) | EVT_0113_population_002_070c547e0c (sha256:070c547e0c0232cc2efcd6953b7ca8c974093abde8afc7ef54d7eb194281996c) | EVT_0113_population_003_6bdb927bd5 (sha256:6bdb927bd549be78c642d8a183e639cb6c7cd5914d5ccd9eec8c9a493e84c8b9) | EVT_0113_population_007_7c7d1b885f (sha256:7c7d1b885f8d63a00b80654414eec4ad99c78a4e10871d698f713b5c7aec0ce6) | EVT_0113_population_006_99a867fa82 (sha256:99a867fa82a2d3a5081113a8ebb30cb6a46be76e1d2d96f465706e042d058141)`
- Falsifier: `This claim is false if recomputing turn 113 from ledger checkpoint sha256:f08c4e4c7da8d3ec11a8dc9bf3fb8fd794ed047806443cf0d8f283e0c612235e yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, galactic_union, kaelar_orders, separatist_confed.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.420, galactic_union territory=0.800 support=0.408, kaelar_orders territory=0.800 support=0.424, separatist_confed territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=3 STATE_FRAGMENTATION=3`
- Event refs: `EVT_0113_rebellion_008_606babe46e (sha256:606babe46ea8b1e77dbe4beae6a890604c42d6eaf839d6b116c4dbf1a892638c) | EVT_0113_rebellion_006_932122e7ff (sha256:932122e7ff8dce35faaa7b566cb93dd5fa060326d3be2c6cde4a0ec61ae75df2) | EVT_0113_rebellion_001_6cf6850f81 (sha256:6cf6850f81ff753d8b5030f89a9b273d968cddae2b8234982cd4aec161e2543a) | EVT_0113_rebellion_007_3fdbb43070 (sha256:3fdbb430703a01eae7c426643d095d60f6f909341322548ebb4522deb311ecac) | EVT_0113_rebellion_004_fd2e1af49a (sha256:fd2e1af49a0a1be51b57188e44406ce85a44c3360dfde085c4193b6f0bbab920)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 15 compromise events touching 11 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=18 | defending_factions=crimson_pact, elari_ascendancy, galactic_union, kaelar_orders, outer_colonies, pmc_syndicate, prime_construct, separatist_confed, tharaxian_nomads, vorran_clans, zyphari_compact | event_type_counts INTELLIGENCE_COMPROMISE=15 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0113_intelligence_010_a608024c88 (sha256:a608024c88f3d640ad20f00bc9faa4a4f3b12b0b61bd7918ae6a3a52732837ec) | EVT_0113_intelligence_002_cdc50af909 (sha256:cdc50af909a805dd261bbf5af934a206f2f966c2810aac80f0b850b9167ab734) | EVT_0113_intelligence_008_0b8d99191e (sha256:0b8d99191e7734b857706609840a1b832f10ef213182a09d8407e7b1c14280cd) | EVT_0113_intelligence_003_b04f592510 (sha256:b04f592510c36c4bfa5e97297761d399b06ffd958f5d1290c4b76e928c28f8ae) | EVT_0113_intelligence_011_81baa05dab (sha256:81baa05dab0766fec3a5c8ca0046afc793765f81279b9bc78fa551bd7fdd5503)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 2 diffusion events against 43 non-technology events.`
- Evidence: `phase_count technology=2 | event_type_count TECH_DIFFUSION=2`
- Event refs: `EVT_0113_technology_001_bbdb0bee8f (sha256:bbdb0bee8f5c49782f172f870bf6e4ed75a7a192fc2067c6b8447e2fca842253) | EVT_0113_technology_002_001bdce977 (sha256:001bdce977b4e76d9c5ea3cc2d77de513d4b6e5906f5af730ca5e11336cbf416)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0113_rebellion_005_16fb376b55` SEPARATIST_DECLARATION (type=SEPARATIST_DECLARATION, payload=sha256:16fb376b55691d226e6e956f8add5ce09f7f283e7f88c8928f06bdef91f9cb98)
- `EVT_0113_rebellion_003_127a1031d1` SEPARATIST_DECLARATION (type=SEPARATIST_DECLARATION, payload=sha256:127a1031d145d0f0c9ecf8361211d398f3537f8a129f33d5128acd2851378985)
- `EVT_0113_rebellion_008_606babe46e` kaelar_orders civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:606babe46ea8b1e77dbe4beae6a890604c42d6eaf839d6b116c4dbf1a892638c)
- `EVT_0113_rebellion_006_932122e7ff` separatist_confed civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:932122e7ff8dce35faaa7b566cb93dd5fa060326d3be2c6cde4a0ec61ae75df2)
- `EVT_0113_rebellion_001_6cf6850f81` galactic_union civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:6cf6850f81ff753d8b5030f89a9b273d968cddae2b8234982cd4aec161e2543a)

## Deterministic Samples
- `EVT_0113_population_002_070c547e0c` separatist_confed refugee stress=0.377 refugee_population=0.361 (type=REFUGEE_CRISIS, payload=sha256:070c547e0c0232cc2efcd6953b7ca8c974093abde8afc7ef54d7eb194281996c)
- `EVT_0113_intelligence_009_b2f8f920e6` prime_construct compromised by elari_ascendancy ci_strength=0.216 (type=INTELLIGENCE_COMPROMISE, payload=sha256:b2f8f920e6e90eaee3cf66dc9efe21e0e90720c1fb7df0e7d50dce583a12272e)
- `EVT_0113_population_004_87d6b3cc14` separatist_confed -> galactic_union migration magnitude=0.0100 (type=POPULATION_MIGRATION, payload=sha256:87d6b3cc14c97eef8622ef7457a0e4b1cea7a52ff9670f6220f0805cbecc595d)

## Drift From Prior Run
- Stability delta: `-0.002642`
- Risk delta: `+0.002496`
- Prior summary: `Turn 112: stability=0.357, risk=0.652, v3_events=37`

## Next Step
- Next automation run should resume from turn `113` and advance one additional turn.
