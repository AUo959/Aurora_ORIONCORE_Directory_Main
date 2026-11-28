# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-20T14:06:52.686307-04:00`
- Generated at (UTC): `2026-03-20T18:06:52.686307+00:00`
- Seed: `42`
- Previous turn: `197`
- Current turn: `198`
- Snapshot path: `/sessions/nifty-blissful-brahmagupta/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/sessions/nifty-blissful-brahmagupta/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `7378`
- Ledger checkpoint hash: `sha256:8ad8b24fe2a11490539ffb4a5a803dc09a19eadf88197992cba5f7bc53d6b88e`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/sessions/nifty-blissful-brahmagupta/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260320T180652Z_turn_0198.evidence.json`
- Latest evidence JSON path: `/sessions/nifty-blissful-brahmagupta/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 198: stability=0.352, risk=0.657, v3_events=46`
- Stability index: `0.351514`
- Risk index: `0.657120`
- V3 event count: `46`
- Turn event atoms: `46`

## Component Metrics
- Avg population stability: `0.074191`
- Avg leader legitimacy: `0.314143`
- Avg trust: `0.525219`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `-0.001243`
- 3-turn risk slope: `0.001060`
- 6-turn stability volatility: `0.001167`
- 6-turn risk volatility: `0.001118`
- 6-turn mean event count: `40.333333`

## Alerts
- [high] RISK_HIGH: `Risk index 0.657 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.352 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 46 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`
- [watch] L2_ACTOR_WATCH__VIREX_TALVAREN: `Lord Marshal Virex Tal'Varen (Velar Imperium) — escalation risk 0.280. Bias: zero_sum_thinking (treats all conflict as inherently competitive; no mutual-gain solution seen). esc_threshold=0.500, risk_tolerance=0.500.`
- [high] L2_ACTOR_HIGH__RHAEGON_TORR_KAI: `Supreme Commander Rhaegon Torr-Kai (Separatist Confederation) — escalation risk 0.380. Bias: sunk_cost_fallacy (committed prior losses raise psychological cost of de-escalation). esc_threshold=0.500, risk_tolerance=0.500.`
- [watch] L2_ACTOR_WATCH__MALRIK_VOSKA: `Supreme War-Chaplain Malrik Voska (Crimson Pact) — escalation risk 0.250. Bias: fear_based_decision_making (may preemptively escalate to forestall perceived imminent threat). esc_threshold=0.500, risk_tolerance=0.500.`
- [watch] L2_ACTOR_WATCH__DRENN_KORVATH: `Resonance Chief Drenn Korvath (Vorran Clans) — escalation risk 0.250. Bias: zero_sum_thinking (treats all conflict as inherently competitive; no mutual-gain solution seen). esc_threshold=0.500, risk_tolerance=0.500.`
- [high] L2_CIVIL_WAR_ACTOR__KAELAR_ORDERS: `Elder Inscriber Thessa Nai-Oruun (Kaelar Monastic Orders) is governing a faction in civil war (1 active civil war insurgency). Leader bias status_quo_bias: strong preference for present state dampens both escalation and de-escalation. Net escalation risk: 0.071.`
- [high] L2_CIVIL_WAR_ACTOR__AI_WARLORD: `Nemesis Core Intelligence (AI-Warlord Collective) is governing a faction in civil war (1 active civil war insurgency). Leader bias hyper_rationalism_bias: analytically weighs odds; willing to withdraw from a losing position. Net escalation risk: 0.140.`
- [high] L2_CIVIL_WAR_ACTOR__GALACTIC_UNION: `Chancellor Zylox Rhaegos (Galactic Union) is governing a faction in civil war (1 active civil war insurgency). Leader bias status_quo_bias: strong preference for present state dampens both escalation and de-escalation. Net escalation risk: 0.060.`
- [high] L2_CIVIL_WAR_ACTOR__SEPARATIST_CONFED: `Supreme Commander Rhaegon Torr-Kai (Separatist Confederation) is governing a faction in civil war (1 active civil war insurgency). Leader bias sunk_cost_fallacy: committed prior losses raise psychological cost of de-escalation. Net escalation risk: 0.380.`
- [watch] L2_BIAS_WATCH__UNION_IMPERIUM_BORDER__VELAR_IMPERIUM: `Conflict union_imperium_border (phase: resolution): Lord Marshal Virex Tal'Varen (Velar Imperium) holds zero_sum_thinking — treats all conflict as inherently competitive; no mutual-gain solution seen (modifier: +0.25).`
- [watch] L2_BIAS_WATCH__SEPARATIST_TENSION__SEPARATIST_CONFED: `Conflict separatist_tension (phase: resolution): Supreme Commander Rhaegon Torr-Kai (Separatist Confederation) holds sunk_cost_fallacy — committed prior losses raise psychological cost of de-escalation (modifier: +0.18).`
- [watch] L2_BIAS_WATCH__CONFLICT_GALACTIC_UNION_CRIMSON_PACT_133__CRIMSON_PACT: `Conflict conflict_galactic_union_crimson_pact_133 (phase: resolution): Supreme War-Chaplain Malrik Voska (Crimson Pact) holds fear_based_decision_making — may preemptively escalate to forestall perceived imminent threat (modifier: +0.22).`
- [high] L2_ESCALATION_PRECONDITION: `Stability 0.352 below 0.40 while 4 high-aggression-bias leader(s) hold power: Lord Marshal Virex Tal'Varen (Velar Imperium, zero_sum_thinking), Supreme Commander Rhaegon Torr-Kai (Separatist Confederation, sunk_cost_fallacy), Supreme War-Chaplain Malrik Voska (Crimson Pact, fear_based_decision_making), Resonance Chief Drenn Korvath (Vorran Clans, zero_sum_thinking). Pre-crisis escalation window open.`

## L2 Narrative
The observable turn was dominated by population activity (20 of 46 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Named Operational Context
- Named actors: `Omega-Veil, Sovereign Nexus, Prime Construct, Admiral Selene Arcturus, Captain Alric Tann`
- Named organizations: `Prime Construct Polity, Galactic Union, Interceptor Squads, Office of Strategic Diplomacy, Tactical Enforcement Officers`
- Named locations: `GU-CORE-01, GU-FRONT-01, GU-LOG-01, VEL-BORDER-01, VEL-CORE-01`
- Mobile assets: `Nemesis Prime, G.U.S. Judicator Prime, G.U.S. Umbra Stalker, G.U.S. Iron Vow, G.U.S. Resolute Bastion`
- Logistics hotspots: `GU-FRONT-01, GU-LOG-01, Vel-Surak`
- Pressure hotspots: `GU-FRONT-01`

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 198: population accounted for 20/46 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=20 intelligence=17 rebellion=8 technology=1 | event_type_counts POPULATION_MIGRATION=16 REFUGEE_CRISIS=4`
- Event refs: `EVT_0198_population_001_35088552fd (sha256:35088552fd786e5341b048311e7d4355c853d5905b658ae4a7d0084f934ec518) | EVT_0198_population_002_ed566e53e8 (sha256:ed566e53e8545407bf4a79e353c8af653b4b5facfc5ba7b279f9ce2fa659e5a6) | EVT_0198_population_003_67b4919183 (sha256:67b49191835124c0e07115c0cc63d068bf05cc6e1388d6f1287b4188b41841e7) | EVT_0198_population_004_e24f2b12f5 (sha256:e24f2b12f5b63679f32a91aba93f3c1a4e1453fbe514b32cbd9046e8e659d9bb) | EVT_0198_population_007_e048c93d97 (sha256:e048c93d9780bb298cabbb5c0bca91940d48d409331d06c03a413f9c0766d37a)`
- Falsifier: `This claim is false if recomputing turn 198 from ledger checkpoint sha256:8ad8b24fe2a11490539ffb4a5a803dc09a19eadf88197992cba5f7bc53d6b88e yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, galactic_union, kaelar_orders, separatist_confed.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.420, galactic_union territory=0.800 support=0.408, kaelar_orders territory=0.800 support=0.424, separatist_confed territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=2 STATE_FRAGMENTATION=3`
- Event refs: `EVT_0198_rebellion_004_3efab31dd5 (sha256:3efab31dd5fffda36b8632279f01d02db6901c4da66525021cb790d28be6c25b) | EVT_0198_rebellion_001_2a1dd89971 (sha256:2a1dd899719c3ea4111ab5de896f03534985ae72026a33bf45530ef8d29191cc) | EVT_0198_rebellion_006_bbc3168582 (sha256:bbc3168582cda45de74cca5a0d0d0924304a6845dedf45c75c509107bb3eaec8) | EVT_0198_rebellion_005_16579d3479 (sha256:16579d347993b2d132204187b331381cf174e0a7548e8b09890385febc224664) | EVT_0198_rebellion_003_97985bdf32 (sha256:97985bdf322ef2c1831350c32b8c32a8e845feffde9637e82d4163485bf32f96)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 14 compromise events touching 9 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=17 | defending_factions=ai_warlord, galactic_union, kaelar_orders, outer_colonies, pmc_syndicate, separatist_confed, velar_imperium, vorran_clans, zyphari_compact | event_type_counts INTELLIGENCE_COMPROMISE=14 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0198_intelligence_009_3d879e87e1 (sha256:3d879e87e1043b4b53083481173a082f50c227d93350d65892d2c565aa6dc1a2) | EVT_0198_intelligence_002_052f7bb332 (sha256:052f7bb332f01134a53f6a9436455ff5eb90eec5c1574fe6450a98dd6d6f5156) | EVT_0198_intelligence_007_1d47fb0e00 (sha256:1d47fb0e00156ae9933073c0de8f3a8d5a6749f2fa8e2655c9a44f2bc2818f47) | EVT_0198_intelligence_010_159b072d07 (sha256:159b072d0771edb672b3516aabb2185b443ee6516c5f91503933f142c42ed824) | EVT_0198_intelligence_006_10e7dc4082 (sha256:10e7dc4082b416daed9b189353f71a5861a269d6025d3b16de1a7b3c74fdf6b9)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 1 diffusion events against 45 non-technology events.`
- Evidence: `phase_count technology=1 | event_type_count TECH_DIFFUSION=1`
- Event refs: `EVT_0198_technology_001_49be3c9606 (sha256:49be3c9606de5adc0ec739581b18404216cd5d620b3ed32b95bf6e8c78a285d1)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0198_rebellion_002_c8a19798e9` SEPARATIST_DECLARATION (type=SEPARATIST_DECLARATION, payload=sha256:c8a19798e9dfb31a030e43833a5ff2008720f178bf85350cb9181415a21765f3)
- `EVT_0198_population_001_35088552fd` galactic_union refugee stress=0.578 refugee_population=1.513 (type=REFUGEE_CRISIS, payload=sha256:35088552fd786e5341b048311e7d4355c853d5905b658ae4a7d0084f934ec518)
- `EVT_0198_rebellion_004_3efab31dd5` separatist_confed civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:3efab31dd5fffda36b8632279f01d02db6901c4da66525021cb790d28be6c25b)
- `EVT_0198_rebellion_001_2a1dd89971` galactic_union civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:2a1dd899719c3ea4111ab5de896f03534985ae72026a33bf45530ef8d29191cc)
- `EVT_0198_rebellion_006_bbc3168582` kaelar_orders fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:bbc3168582cda45de74cca5a0d0d0924304a6845dedf45c75c509107bb3eaec8)

## Deterministic Samples
- `EVT_0198_intelligence_008_828ef7f226` zyphari_compact compromised by separatist_confed ci_strength=0.217 (type=INTELLIGENCE_COMPROMISE, payload=sha256:828ef7f22670254ab925a3531f94773db6cf299c850347e5c3eb11234171404b)
- `EVT_0198_intelligence_013_a35ae86f64` separatist_confed compromised by prime_construct ci_strength=0.217 (type=INTELLIGENCE_COMPROMISE, payload=sha256:a35ae86f642f23859b8d9de12510fceea0a80c5b85ebdeea6084f99822e2e8f1)
- `EVT_0198_population_001_35088552fd` galactic_union refugee stress=0.578 refugee_population=1.513 (type=REFUGEE_CRISIS, payload=sha256:35088552fd786e5341b048311e7d4355c853d5905b658ae4a7d0084f934ec518)

## Drift From Prior Run
- Stability delta: `+0.000782`
- Risk delta: `-0.000712`
- Prior summary: `Turn 197: stability=0.351, risk=0.658, v3_events=37`

## Next Step
- Next automation run should resume from turn `198` and advance one additional turn.
