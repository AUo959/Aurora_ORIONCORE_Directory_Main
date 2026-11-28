# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-20T00:28:20.392826-04:00`
- Generated at (UTC): `2026-03-20T04:28:20.392826+00:00`
- Seed: `42`
- Previous turn: `191`
- Current turn: `192`
- Snapshot path: `/sessions/friendly-modest-noether/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/sessions/friendly-modest-noether/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `7136`
- Ledger checkpoint hash: `sha256:4457653856a4d57af02474610dfae3b1f54152291424aa5973500f6924b3a54f`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/sessions/friendly-modest-noether/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260320T042820Z_turn_0192.evidence.json`
- Latest evidence JSON path: `/sessions/friendly-modest-noether/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 192: stability=0.352, risk=0.657, v3_events=40`
- Stability index: `0.351859`
- Risk index: `0.656551`
- V3 event count: `40`
- Turn event atoms: `40`

## Component Metrics
- Avg population stability: `0.079197`
- Avg leader legitimacy: `0.308429`
- Avg trust: `0.526446`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `0.000430`
- 3-turn risk slope: `-0.000224`
- 6-turn stability volatility: `0.002810`
- 6-turn risk volatility: `0.002690`
- 6-turn mean event count: `40.500000`

## Alerts
- [high] RISK_HIGH: `Risk index 0.657 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.352 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 40 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`
- [watch] L2_ACTOR_WATCH__VIREX_TALVAREN: `Lord Marshal Virex Tal'Varen (Velar Imperium) — escalation risk 0.285. Bias: zero_sum_thinking (treats all conflict as inherently competitive; no mutual-gain solution seen). esc_threshold=0.500, risk_tolerance=0.500.`
- [high] L2_ACTOR_HIGH__RHAEGON_TORR_KAI: `Supreme Commander Rhaegon Torr-Kai (Separatist Confederation) — escalation risk 0.386. Bias: sunk_cost_fallacy (committed prior losses raise psychological cost of de-escalation). esc_threshold=0.500, risk_tolerance=0.500.`
- [watch] L2_ACTOR_WATCH__MALRIK_VOSKA: `Supreme War-Chaplain Malrik Voska (Crimson Pact) — escalation risk 0.250. Bias: fear_based_decision_making (may preemptively escalate to forestall perceived imminent threat). esc_threshold=0.500, risk_tolerance=0.500.`
- [watch] L2_ACTOR_WATCH__DRENN_KORVATH: `Resonance Chief Drenn Korvath (Vorran Clans) — escalation risk 0.260. Bias: zero_sum_thinking (treats all conflict as inherently competitive; no mutual-gain solution seen). esc_threshold=0.500, risk_tolerance=0.500.`
- [high] L2_CIVIL_WAR_ACTOR__AI_WARLORD: `Nemesis Core Intelligence (AI-Warlord Collective) is governing a faction in civil war (1 active civil war insurgency). Leader bias hyper_rationalism_bias: analytically weighs odds; willing to withdraw from a losing position. Net escalation risk: 0.140.`
- [high] L2_CIVIL_WAR_ACTOR__SEPARATIST_CONFED: `Supreme Commander Rhaegon Torr-Kai (Separatist Confederation) is governing a faction in civil war (1 active civil war insurgency). Leader bias sunk_cost_fallacy: committed prior losses raise psychological cost of de-escalation. Net escalation risk: 0.386.`
- [high] L2_CIVIL_WAR_ACTOR__KAELAR_ORDERS: `Elder Inscriber Thessa Nai-Oruun (Kaelar Monastic Orders) is governing a faction in civil war (1 active civil war insurgency). Leader bias status_quo_bias: strong preference for present state dampens both escalation and de-escalation. Net escalation risk: 0.071.`
- [high] L2_CIVIL_WAR_ACTOR__GALACTIC_UNION: `Chancellor Zylox Rhaegos (Galactic Union) is governing a faction in civil war (1 active civil war insurgency). Leader bias status_quo_bias: strong preference for present state dampens both escalation and de-escalation. Net escalation risk: 0.069.`
- [watch] L2_BIAS_WATCH__UNION_IMPERIUM_BORDER__VELAR_IMPERIUM: `Conflict union_imperium_border (phase: resolution): Lord Marshal Virex Tal'Varen (Velar Imperium) holds zero_sum_thinking — treats all conflict as inherently competitive; no mutual-gain solution seen (modifier: +0.25).`
- [watch] L2_BIAS_WATCH__SEPARATIST_TENSION__SEPARATIST_CONFED: `Conflict separatist_tension (phase: resolution): Supreme Commander Rhaegon Torr-Kai (Separatist Confederation) holds sunk_cost_fallacy — committed prior losses raise psychological cost of de-escalation (modifier: +0.18).`
- [watch] L2_BIAS_WATCH__CONFLICT_GALACTIC_UNION_CRIMSON_PACT_133__CRIMSON_PACT: `Conflict conflict_galactic_union_crimson_pact_133 (phase: resolution): Supreme War-Chaplain Malrik Voska (Crimson Pact) holds fear_based_decision_making — may preemptively escalate to forestall perceived imminent threat (modifier: +0.22).`
- [high] L2_ESCALATION_PRECONDITION: `Stability 0.352 below 0.40 while 4 high-aggression-bias leader(s) hold power: Lord Marshal Virex Tal'Varen (Velar Imperium, zero_sum_thinking), Supreme Commander Rhaegon Torr-Kai (Separatist Confederation, sunk_cost_fallacy), Supreme War-Chaplain Malrik Voska (Crimson Pact, fear_based_decision_making), Resonance Chief Drenn Korvath (Vorran Clans, zero_sum_thinking). Pre-crisis escalation window open.`

## L2 Narrative
The observable turn was dominated by population activity (21 of 40 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Named Operational Context
- Named actors: `Omega-Veil, Sovereign Nexus, Prime Construct`
- Named organizations: `Prime Construct Polity`
- Named locations: `ZY-TRADE-01, VEL-BORDER-01, VEL-CORE-01, Vel-Surak, Vel-Surak megacity infrastructure (gravity/atmosphere districts)`
- Mobile assets: `Nemesis Prime`
- Logistics hotspots: `ZY-TRADE-01, Vel-Surak`
- Pressure hotspots: `Xyphos Prime ruins, Hollow Expanse, Kaelor's Rift, Veil Nebula, Rethos IV`

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 192: population accounted for 21/40 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=21 intelligence=12 rebellion=6 technology=1 | event_type_counts POPULATION_MIGRATION=18 REFUGEE_CRISIS=3`
- Event refs: `EVT_0192_population_001_67feecae49 (sha256:67feecae4916aca09d0ac31367f270b7d6e4b21127f5ddf546d4f0286143cadf) | EVT_0192_population_002_ee922a858d (sha256:ee922a858d97ba23be15da46670f634759110de94aeb71ecb29e4fc22bf2cfde) | EVT_0192_population_003_b8efcda076 (sha256:b8efcda0768d3e85f31a6c310c2b0e754c8c640e1afb928e5c2f072ef745fad0) | EVT_0192_population_004_cfc08266a4 (sha256:cfc08266a4dd4b25d56a71c8a15f7c766651191b2204827d789930e7998d7ede) | EVT_0192_population_007_591c163ea7 (sha256:591c163ea75ee64457d9ca73ea99615c0f10d75b76a338d699c228495ca8464d)`
- Falsifier: `This claim is false if recomputing turn 192 from ledger checkpoint sha256:4457653856a4d57af02474610dfae3b1f54152291424aa5973500f6924b3a54f yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, galactic_union, kaelar_orders, separatist_confed.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.420, galactic_union territory=0.800 support=0.408, kaelar_orders territory=0.800 support=0.424, separatist_confed territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=2 STATE_FRAGMENTATION=2`
- Event refs: `EVT_0192_rebellion_004_d743b8ebd0 (sha256:d743b8ebd0dd1a6aa57dd2948fd6d6d4e8a70a4d9d68d44910686cf85fcc81f6) | EVT_0192_rebellion_001_b23e49f85e (sha256:b23e49f85ea5dc8ccec78a1cc1397ac3159c9c83389e69680275a12d60fa6b8c) | EVT_0192_rebellion_003_3256d6e611 (sha256:3256d6e611b4f86fe13791fb6c2921c3fcbe80cf08fb5c96127e90ae794cd225) | EVT_0192_rebellion_002_74f2891651 (sha256:74f2891651860b92c6bdd0bba7f94977d7ccb040015355f32dde01ecefa04619)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 9 compromise events touching 5 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=12 | defending_factions=ai_warlord, tharaxian_nomads, velar_imperium, vorran_clans, zyphari_compact | event_type_counts INTELLIGENCE_COMPROMISE=9 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0192_intelligence_004_1d2bcd5a75 (sha256:1d2bcd5a75fcafdd638d9c21e2536d20d02d9299c2ea5c3a8810745264bae8fa) | EVT_0192_intelligence_002_decd7082d9 (sha256:decd7082d9517101ca79005bf186ab24a998709b5d523f859fec6544f0eea4e5) | EVT_0192_intelligence_008_a16e558414 (sha256:a16e558414cdfceb34993f66e4f5f9f8b2041f98ef7380e512a2b7f2562c11b8) | EVT_0192_intelligence_007_8c1e835579 (sha256:8c1e8355796d183ab2b2a5bc0c8607d54f38f7418ccebbc07671fff23d8d5a3c) | EVT_0192_intelligence_006_868a6ba7ba (sha256:868a6ba7ba6d42bcf8a004e031f10d0f11b1afa373125cc986be78f2cc9418a7)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 1 diffusion events against 39 non-technology events.`
- Evidence: `phase_count technology=1 | event_type_count TECH_DIFFUSION=1`
- Event refs: `EVT_0192_technology_001_7e4568700b (sha256:7e4568700b545bf3ef6d7f54d16803ecbfa87bc4f12a9613d7c1c552a78f51e7)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0192_population_001_67feecae49` galactic_union refugee stress=0.578 refugee_population=1.513 (type=REFUGEE_CRISIS, payload=sha256:67feecae4916aca09d0ac31367f270b7d6e4b21127f5ddf546d4f0286143cadf)
- `EVT_0192_rebellion_004_d743b8ebd0` kaelar_orders civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:d743b8ebd0dd1a6aa57dd2948fd6d6d4e8a70a4d9d68d44910686cf85fcc81f6)
- `EVT_0192_rebellion_001_b23e49f85e` galactic_union civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:b23e49f85ea5dc8ccec78a1cc1397ac3159c9c83389e69680275a12d60fa6b8c)
- `EVT_0192_rebellion_003_3256d6e611` separatist_confed fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:3256d6e611b4f86fe13791fb6c2921c3fcbe80cf08fb5c96127e90ae794cd225)
- `EVT_0192_rebellion_002_74f2891651` ai_warlord fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:74f2891651860b92c6bdd0bba7f94977d7ccb040015355f32dde01ecefa04619)

## Deterministic Samples
- `EVT_0192_population_003_b8efcda076` separatist_confed refugee stress=0.377 refugee_population=0.361 (type=REFUGEE_CRISIS, payload=sha256:b8efcda0768d3e85f31a6c310c2b0e754c8c640e1afb928e5c2f072ef745fad0)
- `EVT_0192_intelligence_006_868a6ba7ba` tharaxian_nomads compromised by vorran_clans ci_strength=0.217 (type=INTELLIGENCE_COMPROMISE, payload=sha256:868a6ba7ba6d42bcf8a004e031f10d0f11b1afa373125cc986be78f2cc9418a7)
- `EVT_0192_population_021_7128a77b24` crimson_pact -> separatist_confed migration magnitude=0.0090 (type=POPULATION_MIGRATION, payload=sha256:7128a77b243b925e42c8f89c57376b9504ba069295fe6304eef7aec32b577232)

## Drift From Prior Run
- Stability delta: `-0.004817`
- Risk delta: `+0.004565`
- Prior summary: `Turn 191: stability=0.357, risk=0.652, v3_events=37`

## Next Step
- Next automation run should resume from turn `192` and advance one additional turn.
