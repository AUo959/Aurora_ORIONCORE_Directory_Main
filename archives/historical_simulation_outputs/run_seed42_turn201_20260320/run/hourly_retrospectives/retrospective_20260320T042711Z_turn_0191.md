# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-20T00:27:11.237271-04:00`
- Generated at (UTC): `2026-03-20T04:27:11.237271+00:00`
- Seed: `42`
- Previous turn: `190`
- Current turn: `191`
- Snapshot path: `/sessions/zealous-elegant-dirac/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/sessions/zealous-elegant-dirac/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `7096`
- Ledger checkpoint hash: `sha256:4f697a7394dbe533c273fa4d797442977c81a9b104eb715cbc287da8d0d8b369`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/sessions/zealous-elegant-dirac/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260320T042711Z_turn_0191.evidence.json`
- Latest evidence JSON path: `/sessions/zealous-elegant-dirac/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 191: stability=0.357, risk=0.652, v3_events=37`
- Stability index: `0.356676`
- Risk index: `0.651987`
- V3 event count: `37`
- Turn event atoms: `37`

## Component Metrics
- Avg population stability: `0.088562`
- Avg leader legitimacy: `0.314000`
- Avg trust: `0.525916`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `0.002838`
- 3-turn risk slope: `-0.002507`
- 6-turn stability volatility: `0.002826`
- 6-turn risk volatility: `0.002755`
- 6-turn mean event count: `40.666667`

## Alerts
- [high] RISK_HIGH: `Risk index 0.652 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.357 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 37 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`
- [watch] L2_ACTOR_WATCH__VIREX_TALVAREN: `Lord Marshal Virex Tal'Varen (Velar Imperium) — escalation risk 0.291. Bias: zero_sum_thinking (treats all conflict as inherently competitive; no mutual-gain solution seen). esc_threshold=0.500, risk_tolerance=0.500.`
- [high] L2_ACTOR_HIGH__RHAEGON_TORR_KAI: `Supreme Commander Rhaegon Torr-Kai (Separatist Confederation) — escalation risk 0.392. Bias: sunk_cost_fallacy (committed prior losses raise psychological cost of de-escalation). esc_threshold=0.500, risk_tolerance=0.500.`
- [watch] L2_ACTOR_WATCH__MALRIK_VOSKA: `Supreme War-Chaplain Malrik Voska (Crimson Pact) — escalation risk 0.250. Bias: fear_based_decision_making (may preemptively escalate to forestall perceived imminent threat). esc_threshold=0.500, risk_tolerance=0.500.`
- [watch] L2_ACTOR_WATCH__DRENN_KORVATH: `Resonance Chief Drenn Korvath (Vorran Clans) — escalation risk 0.250. Bias: zero_sum_thinking (treats all conflict as inherently competitive; no mutual-gain solution seen). esc_threshold=0.500, risk_tolerance=0.500.`
- [high] L2_CIVIL_WAR_ACTOR__SEPARATIST_CONFED: `Supreme Commander Rhaegon Torr-Kai (Separatist Confederation) is governing a faction in civil war (1 active civil war insurgency). Leader bias sunk_cost_fallacy: committed prior losses raise psychological cost of de-escalation. Net escalation risk: 0.392.`
- [high] L2_CIVIL_WAR_ACTOR__GALACTIC_UNION: `Chancellor Zylox Rhaegos (Galactic Union) is governing a faction in civil war (1 active civil war insurgency). Leader bias status_quo_bias: strong preference for present state dampens both escalation and de-escalation. Net escalation risk: 0.069.`
- [high] L2_CIVIL_WAR_ACTOR__KAELAR_ORDERS: `Elder Inscriber Thessa Nai-Oruun (Kaelar Monastic Orders) is governing a faction in civil war (1 active civil war insurgency). Leader bias status_quo_bias: strong preference for present state dampens both escalation and de-escalation. Net escalation risk: 0.060.`
- [high] L2_CIVIL_WAR_ACTOR__AI_WARLORD: `Nemesis Core Intelligence (AI-Warlord Collective) is governing a faction in civil war (1 active civil war insurgency). Leader bias hyper_rationalism_bias: analytically weighs odds; willing to withdraw from a losing position. Net escalation risk: 0.140.`
- [watch] L2_BIAS_WATCH__UNION_IMPERIUM_BORDER__VELAR_IMPERIUM: `Conflict union_imperium_border (phase: resolution): Lord Marshal Virex Tal'Varen (Velar Imperium) holds zero_sum_thinking — treats all conflict as inherently competitive; no mutual-gain solution seen (modifier: +0.25).`
- [watch] L2_BIAS_WATCH__SEPARATIST_TENSION__SEPARATIST_CONFED: `Conflict separatist_tension (phase: resolution): Supreme Commander Rhaegon Torr-Kai (Separatist Confederation) holds sunk_cost_fallacy — committed prior losses raise psychological cost of de-escalation (modifier: +0.18).`
- [watch] L2_BIAS_WATCH__CONFLICT_GALACTIC_UNION_CRIMSON_PACT_133__CRIMSON_PACT: `Conflict conflict_galactic_union_crimson_pact_133 (phase: resolution): Supreme War-Chaplain Malrik Voska (Crimson Pact) holds fear_based_decision_making — may preemptively escalate to forestall perceived imminent threat (modifier: +0.22).`
- [high] L2_ESCALATION_PRECONDITION: `Stability 0.357 below 0.40 while 4 high-aggression-bias leader(s) hold power: Lord Marshal Virex Tal'Varen (Velar Imperium, zero_sum_thinking), Supreme Commander Rhaegon Torr-Kai (Separatist Confederation, sunk_cost_fallacy), Supreme War-Chaplain Malrik Voska (Crimson Pact, fear_based_decision_making), Resonance Chief Drenn Korvath (Vorran Clans, zero_sum_thinking). Pre-crisis escalation window open.`

## L2 Narrative
The observable turn was dominated by intelligence activity (13 of 37 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Named Operational Context
- Named actors: `Omega-Veil, Sovereign Nexus, Admiral Selene Arcturus, Captain Alric Tann, Chancellor Zylox`
- Named organizations: `Galactic Union, Interceptor Squads, Office of Strategic Diplomacy, Tactical Enforcement Officers, The Black Hand`
- Named locations: `GU-CORE-01, GU-FRONT-01, GU-LOG-01, VEL-BORDER-01, VEL-CORE-01`
- Mobile assets: `Nemesis Prime, G.U.S. Judicator Prime, G.U.S. Umbra Stalker, G.U.S. Iron Vow, G.U.S. Resolute Bastion`
- Logistics hotspots: `GU-FRONT-01, GU-LOG-01, Vel-Surak`
- Pressure hotspots: `GU-FRONT-01`

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 191: population accounted for 12/37 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=12 intelligence=13 rebellion=11 technology=1 | event_type_counts POPULATION_MIGRATION=9 REFUGEE_CRISIS=3`
- Event refs: `EVT_0191_population_001_5f2724b85b (sha256:5f2724b85bfa872c0f6e92dbbaa1f6e2b682c0a916223bbdfd785ad495f0861b) | EVT_0191_population_002_6a5e82c370 (sha256:6a5e82c37097deb3463879187726e2475d0d73a736d2a505c47291a3fcc45bf6) | EVT_0191_population_003_6d1259472a (sha256:6d1259472a33069c588ade0611bcca93b6706400aa7be863a1e8812e8fc7e7c9) | EVT_0191_population_008_0a34c4feb7 (sha256:0a34c4feb7a5908e5fa79f097855c2a449f290f8adf1c2e678f943eadab3f7f9) | EVT_0191_population_010_30931fe507 (sha256:30931fe507aa60e72fe0485c2d849188cee606767c06a693df3ebfb51b8eb368)`
- Falsifier: `This claim is false if recomputing turn 191 from ledger checkpoint sha256:4f697a7394dbe533c273fa4d797442977c81a9b104eb715cbc287da8d0d8b369 yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, galactic_union, kaelar_orders, separatist_confed.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.420, galactic_union territory=0.800 support=0.408, kaelar_orders territory=0.800 support=0.424, separatist_confed territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=3 STATE_FRAGMENTATION=4`
- Event refs: `EVT_0191_rebellion_007_34538fb7dd (sha256:34538fb7dd9e18bb1950dc5a970b45eb7ac8edec1a3e6772b82dc715399e6fbb) | EVT_0191_rebellion_005_ec5194d9e5 (sha256:ec5194d9e5825bebd72be48f9280d0a3a056d42b2bc93db4027ae1b0364087b9) | EVT_0191_rebellion_001_09aef91ee3 (sha256:09aef91ee33c7dea3039bc992e7bde9fe40e2a90f580fc2454dfe0888f6169c8) | EVT_0191_rebellion_008_53442112e1 (sha256:53442112e162111dfed82349bf2ad3e4897a888b987d49a58313aa04f6b93557) | EVT_0191_rebellion_006_f70b30470a (sha256:f70b30470a76f9dfec03afec31d88addc3e17c2045565e506ff1071ab3ca1768)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 10 compromise events touching 7 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=13 | defending_factions=ai_warlord, crimson_pact, outer_colonies, separatist_confed, tharaxian_nomads, velar_imperium, vorran_clans | event_type_counts INTELLIGENCE_COMPROMISE=10 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0191_intelligence_005_5f2306817a (sha256:5f2306817a4479d4e936ccad33bc047c49509303318681f8cdce578a0c57e2cd) | EVT_0191_intelligence_006_fefe097093 (sha256:fefe097093f115cabd05c42bd63d7c15f8edc3615aa8b0b930fe4a78ac4b1d1b) | EVT_0191_intelligence_001_3c051629cf (sha256:3c051629cf3166a88b7e01687371a050ec777bf0d52d1afaa2eaa27632ba0973) | EVT_0191_intelligence_002_efc993b272 (sha256:efc993b2724d361ba81ada9918b5af4f33e95c2f018b53b5ddddd1f6ec95a5ea) | EVT_0191_intelligence_009_17933d8c6e (sha256:17933d8c6e1d62bc49fe380141c78f06a17ac8140734ad84d47d620ecdb683a8)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 1 diffusion events against 36 non-technology events.`
- Evidence: `phase_count technology=1 | event_type_count TECH_DIFFUSION=1`
- Event refs: `EVT_0191_technology_001_96d8137628 (sha256:96d8137628b84d20f14d80dcf0854e6da5e2cc26a1c67011b1396d5e9f4d75bc)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0191_rebellion_003_3aef816870` SEPARATIST_DECLARATION (type=SEPARATIST_DECLARATION, payload=sha256:3aef8168700647b87eaca473bb052a9794268907d4f242598b9de3a2fbde451f)
- `EVT_0191_population_001_5f2724b85b` galactic_union refugee stress=0.578 refugee_population=1.513 (type=REFUGEE_CRISIS, payload=sha256:5f2724b85bfa872c0f6e92dbbaa1f6e2b682c0a916223bbdfd785ad495f0861b)
- `EVT_0191_rebellion_007_34538fb7dd` kaelar_orders civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:34538fb7dd9e18bb1950dc5a970b45eb7ac8edec1a3e6772b82dc715399e6fbb)
- `EVT_0191_rebellion_005_ec5194d9e5` separatist_confed civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:ec5194d9e5825bebd72be48f9280d0a3a056d42b2bc93db4027ae1b0364087b9)
- `EVT_0191_rebellion_001_09aef91ee3` galactic_union civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:09aef91ee33c7dea3039bc992e7bde9fe40e2a90f580fc2454dfe0888f6169c8)

## Deterministic Samples
- `EVT_0191_population_012_50d020c47e` separatist_confed -> ai_warlord migration magnitude=0.0098 (type=POPULATION_MIGRATION, payload=sha256:50d020c47e45b3a7d379cb0339b71211ce248a16daddb610476164cc8aabf287)
- `EVT_0191_rebellion_007_34538fb7dd` kaelar_orders civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:34538fb7dd9e18bb1950dc5a970b45eb7ac8edec1a3e6772b82dc715399e6fbb)
- `EVT_0191_rebellion_011_8559a7b7d6` ai_warlord mass conscription trigger=internal_conflict active_insurgencies=1 (type=MASS_CONSCRIPTION, payload=sha256:8559a7b7d6104d984e8d7db838b452722ae35fe9e5b20bdfd04326fcc536664b)

## Drift From Prior Run
- Stability delta: `+0.006124`
- Risk delta: `-0.005483`
- Prior summary: `Turn 190: stability=0.351, risk=0.657, v3_events=39`

## Next Step
- Next automation run should resume from turn `191` and advance one additional turn.
