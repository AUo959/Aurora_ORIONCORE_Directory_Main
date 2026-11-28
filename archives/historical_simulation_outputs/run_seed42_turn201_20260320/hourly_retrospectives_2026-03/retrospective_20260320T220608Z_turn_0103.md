# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-20T18:06:08.988848-04:00`
- Generated at (UTC): `2026-03-20T22:06:08.988848+00:00`
- Seed: `42`
- Previous turn: `102`
- Current turn: `103`
- Snapshot path: `/sessions/funny-magical-clarke/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/sessions/funny-magical-clarke/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `3668`
- Ledger checkpoint hash: `sha256:91746c1cfe8c11f360f7432e58cfa15e3a99519859d8d03daf0fc28506c32de6`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/sessions/funny-magical-clarke/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260320T220608Z_turn_0103.evidence.json`
- Latest evidence JSON path: `/sessions/funny-magical-clarke/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 103: stability=0.358, risk=0.650, v3_events=39`
- Stability index: `0.357829`
- Risk index: `0.650387`
- V3 event count: `39`
- Turn event atoms: `39`

## Component Metrics
- Avg population stability: `0.100303`
- Avg leader legitimacy: `0.299524`
- Avg trust: `0.531465`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `-0.000085`
- 3-turn risk slope: `-0.000307`
- 6-turn stability volatility: `0.003858`
- 6-turn risk volatility: `0.011068`
- 6-turn mean event count: `36.000000`

## Alerts
- [high] RISK_HIGH: `Risk index 0.650 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.358 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 39 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`
- [medium] RISK_VOLATILE_6: `6-turn risk volatility 0.0111 exceeds 0.0100.`
- [watch] L2_ACTOR_WATCH__VIREX_TALVAREN: `Lord Marshal Virex Tal'Varen (Velar Imperium) — escalation risk 0.291. Bias: zero_sum_thinking (treats all conflict as inherently competitive; no mutual-gain solution seen). esc_threshold=0.500, risk_tolerance=0.500.`
- [high] L2_ACTOR_HIGH__RHAEGON_TORR_KAI: `Supreme Commander Rhaegon Torr-Kai (Separatist Confederation) — escalation risk 0.389. Bias: sunk_cost_fallacy (committed prior losses raise psychological cost of de-escalation). esc_threshold=0.500, risk_tolerance=0.500.`
- [watch] L2_ACTOR_WATCH__MALRIK_VOSKA: `Supreme War-Chaplain Malrik Voska (Crimson Pact) — escalation risk 0.220. Bias: fear_based_decision_making (may preemptively escalate to forestall perceived imminent threat). esc_threshold=0.500, risk_tolerance=0.500.`
- [watch] L2_ACTOR_WATCH__DRENN_KORVATH: `Resonance Chief Drenn Korvath (Vorran Clans) — escalation risk 0.250. Bias: zero_sum_thinking (treats all conflict as inherently competitive; no mutual-gain solution seen). esc_threshold=0.500, risk_tolerance=0.500.`
- [high] L2_CIVIL_WAR_ACTOR__GALACTIC_UNION: `Chancellor Zylox Rhaegos (Galactic Union) is governing a faction in civil war (1 active civil war insurgency). Leader bias status_quo_bias: strong preference for present state dampens both escalation and de-escalation. Net escalation risk: 0.060.`
- [high] L2_CIVIL_WAR_ACTOR__KAELAR_ORDERS: `Elder Inscriber Thessa Nai-Oruun (Kaelar Monastic Orders) is governing a faction in civil war (1 active civil war insurgency). Leader bias status_quo_bias: strong preference for present state dampens both escalation and de-escalation. Net escalation risk: 0.060.`
- [high] L2_CIVIL_WAR_ACTOR__AI_WARLORD: `Nemesis Core Intelligence (AI-Warlord Collective) is governing a faction in civil war (1 active civil war insurgency). Leader bias hyper_rationalism_bias: analytically weighs odds; willing to withdraw from a losing position. Net escalation risk: 0.140.`
- [high] L2_CIVIL_WAR_ACTOR__SEPARATIST_CONFED: `Supreme Commander Rhaegon Torr-Kai (Separatist Confederation) is governing a faction in civil war (1 active civil war insurgency). Leader bias sunk_cost_fallacy: committed prior losses raise psychological cost of de-escalation. Net escalation risk: 0.389.`
- [watch] L2_BIAS_WATCH__UNION_IMPERIUM_BORDER__VELAR_IMPERIUM: `Conflict union_imperium_border (phase: resolution): Lord Marshal Virex Tal'Varen (Velar Imperium) holds zero_sum_thinking — treats all conflict as inherently competitive; no mutual-gain solution seen (modifier: +0.25).`
- [watch] L2_BIAS_WATCH__SEPARATIST_TENSION__SEPARATIST_CONFED: `Conflict separatist_tension (phase: resolution): Supreme Commander Rhaegon Torr-Kai (Separatist Confederation) holds sunk_cost_fallacy — committed prior losses raise psychological cost of de-escalation (modifier: +0.18).`
- [high] L2_ESCALATION_PRECONDITION: `Stability 0.358 below 0.40 while 4 high-aggression-bias leader(s) hold power: Lord Marshal Virex Tal'Varen (Velar Imperium, zero_sum_thinking), Supreme Commander Rhaegon Torr-Kai (Separatist Confederation, sunk_cost_fallacy), Supreme War-Chaplain Malrik Voska (Crimson Pact, fear_based_decision_making), Resonance Chief Drenn Korvath (Vorran Clans, zero_sum_thinking). Pre-crisis escalation window open.`

## L2 Narrative
The observable turn was dominated by intelligence activity (17 of 39 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress.

## Named Operational Context
- Named actors: `Admiral Selene Arcturus, Captain Alric Tann, Chancellor Zylox, Chief Engineer Rhen Kailo, Chief Marshal Vael Saros`
- Named organizations: `Galactic Union, Interceptor Squads, Office of Strategic Diplomacy, Tactical Enforcement Officers, The Black Hand`
- Named locations: `GU-CORE-01, GU-FRONT-01, GU-LOG-01`
- Mobile assets: `G.U.S. Judicator Prime, G.U.S. Umbra Stalker, G.U.S. Iron Vow, G.U.S. Resolute Bastion, G.U.S. Ordinance Swift`
- Logistics hotspots: `GU-FRONT-01, GU-LOG-01`
- Pressure hotspots: `GU-FRONT-01`

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 103: population accounted for 14/39 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=14 intelligence=17 rebellion=8 technology=0 | event_type_counts POPULATION_MIGRATION=12 REFUGEE_CRISIS=2`
- Event refs: `EVT_0103_population_001_8e07fa6820 (sha256:8e07fa68207cca9a746468374a7a9fa618a484860d7b8b6dd096f183460c873d) | EVT_0103_population_002_c18288fba5 (sha256:c18288fba5dfb0a5d96b71033e3e7841788a90c3a742dd64b05befdb8c97140b) | EVT_0103_population_005_29187c1280 (sha256:29187c1280c9f0fe65b6e4b437a86fd60f66c46ad1c2dd957c62ef8f843df33a) | EVT_0103_population_003_be72a48131 (sha256:be72a48131fea369c8e30f4a40d76ce6c9dd6c0d59e779e8409252b96121f7fa) | EVT_0103_population_010_6868fb396e (sha256:6868fb396ed282b5f77d9f2271e52b844ce13baa805a800771374a4d52f7aec8)`
- Falsifier: `This claim is false if recomputing turn 103 from ledger checkpoint sha256:91746c1cfe8c11f360f7432e58cfa15e3a99519859d8d03daf0fc28506c32de6 yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, galactic_union, kaelar_orders, separatist_confed.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.420, galactic_union territory=0.800 support=0.408, kaelar_orders territory=0.800 support=0.424, separatist_confed territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=3 STATE_FRAGMENTATION=3`
- Event refs: `EVT_0103_rebellion_006_c28cc891c5 (sha256:c28cc891c5622585c0e6c9b824dd6350dd9b1ee05ef3bfb6339781bf4a279876) | EVT_0103_rebellion_003_cf704ffde5 (sha256:cf704ffde5600d5003329158f7650916b9d9ae89a15d45d4ef00f1eb977166f2) | EVT_0103_rebellion_001_896a11e4ea (sha256:896a11e4eaaf0765c4a94fe0f70c8f4eb254fc363bb99999bf74a3832a6b7093) | EVT_0103_rebellion_005_90f665a16d (sha256:90f665a16d9e1863002ce874d23409ce9c3c774678f5aa9394c10ca37c9a7990) | EVT_0103_rebellion_004_bc0a0ea790 (sha256:bc0a0ea79056419585707a222eb0b4ac6a0210a68c3add1e8868a16cf985f5d4)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 14 compromise events touching 11 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=17 | defending_factions=crimson_pact, elari_ascendancy, kaelar_orders, outer_colonies, pmc_syndicate, prime_construct, separatist_confed, tharaxian_nomads, velar_imperium, vorran_clans, zyphari_compact | event_type_counts INTELLIGENCE_COMPROMISE=14 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0103_intelligence_008_5cf1501c6d (sha256:5cf1501c6dee45a33888fa75b1f5f567c63090bf0fe853adc6e191b40e11038e) | EVT_0103_intelligence_001_cb9ffff509 (sha256:cb9ffff509d15c76b7c94de5c6b3190a58c19af972289c8ad32196e225338112) | EVT_0103_intelligence_002_51b7635db0 (sha256:51b7635db04dc9b48916c4dfa8614d73874c59b9de07908f2ae9faa2c6cf2f0b) | EVT_0103_intelligence_013_743d2f7ce3 (sha256:743d2f7ce35b9c890e5edd007285ee786f502b2128747a6f5b678cbe52c43410) | EVT_0103_intelligence_012_98e99a881c (sha256:98e99a881c606d9cfd34eae73bb89e702b1fbfa664729618f78dbca9a83a78c8)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`

## Event Spotlights
- `EVT_0103_rebellion_006_c28cc891c5` kaelar_orders civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:c28cc891c5622585c0e6c9b824dd6350dd9b1ee05ef3bfb6339781bf4a279876)
- `EVT_0103_rebellion_003_cf704ffde5` ai_warlord civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:cf704ffde5600d5003329158f7650916b9d9ae89a15d45d4ef00f1eb977166f2)
- `EVT_0103_rebellion_001_896a11e4ea` galactic_union civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:896a11e4eaaf0765c4a94fe0f70c8f4eb254fc363bb99999bf74a3832a6b7093)
- `EVT_0103_population_001_8e07fa6820` galactic_union refugee stress=0.495 refugee_population=0.890 (type=REFUGEE_CRISIS, payload=sha256:8e07fa68207cca9a746468374a7a9fa618a484860d7b8b6dd096f183460c873d)
- `EVT_0103_rebellion_005_90f665a16d` separatist_confed fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:90f665a16d9e1863002ce874d23409ce9c3c774678f5aa9394c10ca37c9a7990)

## Deterministic Samples
- `EVT_0103_population_008_6ed3189b1f` separatist_confed -> outer_colonies migration magnitude=0.0136 (type=POPULATION_MIGRATION, payload=sha256:6ed3189b1f911268597e0121cec18e6cc5e32ab34c467c464f9c3a453a683eb1)
- `EVT_0103_intelligence_017_c001ae28ba` ai_warlord surveillance=totalitarian legitimacy_penalty=-0.025 (type=SURVEILLANCE_EXPANSION, payload=sha256:c001ae28baae1e755dc4c1f7b840c5629bf14727e04e2a1eb9e4f296338130c3)
- `EVT_0103_rebellion_003_cf704ffde5` ai_warlord civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:cf704ffde5600d5003329158f7650916b9d9ae89a15d45d4ef00f1eb977166f2)

## Drift From Prior Run
- Stability delta: `+0.002278`
- Risk delta: `-0.002452`
- Prior summary: `Turn 102: stability=0.356, risk=0.653, v3_events=40`

## Next Step
- Next automation run should resume from turn `103` and advance one additional turn.
