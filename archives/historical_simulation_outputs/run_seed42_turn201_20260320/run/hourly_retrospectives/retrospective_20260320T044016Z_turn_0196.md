# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-20T00:40:16.765442-04:00`
- Generated at (UTC): `2026-03-20T04:40:16.765442+00:00`
- Seed: `42`
- Previous turn: `195`
- Current turn: `196`
- Snapshot path: `/sessions/cool-zealous-faraday/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/sessions/cool-zealous-faraday/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `7295`
- Ledger checkpoint hash: `sha256:b6ca5d8a2e5dc1f92ea47a56263bcffe8cd56c9c30e722c989e7312eb8989e04`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/sessions/cool-zealous-faraday/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260320T044016Z_turn_0196.evidence.json`
- Latest evidence JSON path: `/sessions/cool-zealous-faraday/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 196: stability=0.354, risk=0.655, v3_events=38`
- Stability index: `0.353924`
- Risk index: `0.654650`
- V3 event count: `38`
- Turn event atoms: `38`

## Component Metrics
- Avg population stability: `0.082209`
- Avg leader legitimacy: `0.312286`
- Avg trust: `0.525858`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `0.000962`
- 3-turn risk slope: `-0.001175`
- 6-turn stability volatility: `0.001697`
- 6-turn risk volatility: `0.001716`
- 6-turn mean event count: `39.333333`

## Alerts
- [high] RISK_HIGH: `Risk index 0.655 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.354 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 38 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`
- [watch] L2_ACTOR_WATCH__VIREX_TALVAREN: `Lord Marshal Virex Tal'Varen (Velar Imperium) — escalation risk 0.282. Bias: zero_sum_thinking (treats all conflict as inherently competitive; no mutual-gain solution seen). esc_threshold=0.500, risk_tolerance=0.500.`
- [high] L2_ACTOR_HIGH__RHAEGON_TORR_KAI: `Supreme Commander Rhaegon Torr-Kai (Separatist Confederation) — escalation risk 0.380. Bias: sunk_cost_fallacy (committed prior losses raise psychological cost of de-escalation). esc_threshold=0.500, risk_tolerance=0.500.`
- [watch] L2_ACTOR_WATCH__MALRIK_VOSKA: `Supreme War-Chaplain Malrik Voska (Crimson Pact) — escalation risk 0.250. Bias: fear_based_decision_making (may preemptively escalate to forestall perceived imminent threat). esc_threshold=0.500, risk_tolerance=0.500.`
- [watch] L2_ACTOR_WATCH__DRENN_KORVATH: `Resonance Chief Drenn Korvath (Vorran Clans) — escalation risk 0.250. Bias: zero_sum_thinking (treats all conflict as inherently competitive; no mutual-gain solution seen). esc_threshold=0.500, risk_tolerance=0.500.`
- [high] L2_CIVIL_WAR_ACTOR__AI_WARLORD: `Nemesis Core Intelligence (AI-Warlord Collective) is governing a faction in civil war (1 active civil war insurgency). Leader bias hyper_rationalism_bias: analytically weighs odds; willing to withdraw from a losing position. Net escalation risk: 0.140.`
- [high] L2_CIVIL_WAR_ACTOR__GALACTIC_UNION: `Chancellor Zylox Rhaegos (Galactic Union) is governing a faction in civil war (1 active civil war insurgency). Leader bias status_quo_bias: strong preference for present state dampens both escalation and de-escalation. Net escalation risk: 0.064.`
- [high] L2_CIVIL_WAR_ACTOR__KAELAR_ORDERS: `Elder Inscriber Thessa Nai-Oruun (Kaelar Monastic Orders) is governing a faction in civil war (1 active civil war insurgency). Leader bias status_quo_bias: strong preference for present state dampens both escalation and de-escalation. Net escalation risk: 0.060.`
- [high] L2_CIVIL_WAR_ACTOR__SEPARATIST_CONFED: `Supreme Commander Rhaegon Torr-Kai (Separatist Confederation) is governing a faction in civil war (1 active civil war insurgency). Leader bias sunk_cost_fallacy: committed prior losses raise psychological cost of de-escalation. Net escalation risk: 0.380.`
- [watch] L2_BIAS_WATCH__UNION_IMPERIUM_BORDER__VELAR_IMPERIUM: `Conflict union_imperium_border (phase: resolution): Lord Marshal Virex Tal'Varen (Velar Imperium) holds zero_sum_thinking — treats all conflict as inherently competitive; no mutual-gain solution seen (modifier: +0.25).`
- [watch] L2_BIAS_WATCH__SEPARATIST_TENSION__SEPARATIST_CONFED: `Conflict separatist_tension (phase: resolution): Supreme Commander Rhaegon Torr-Kai (Separatist Confederation) holds sunk_cost_fallacy — committed prior losses raise psychological cost of de-escalation (modifier: +0.18).`
- [watch] L2_BIAS_WATCH__CONFLICT_GALACTIC_UNION_CRIMSON_PACT_133__CRIMSON_PACT: `Conflict conflict_galactic_union_crimson_pact_133 (phase: resolution): Supreme War-Chaplain Malrik Voska (Crimson Pact) holds fear_based_decision_making — may preemptively escalate to forestall perceived imminent threat (modifier: +0.22).`
- [high] L2_ESCALATION_PRECONDITION: `Stability 0.354 below 0.40 while 4 high-aggression-bias leader(s) hold power: Lord Marshal Virex Tal'Varen (Velar Imperium, zero_sum_thinking), Supreme Commander Rhaegon Torr-Kai (Separatist Confederation, sunk_cost_fallacy), Supreme War-Chaplain Malrik Voska (Crimson Pact, fear_based_decision_making), Resonance Chief Drenn Korvath (Vorran Clans, zero_sum_thinking). Pre-crisis escalation window open.`

## L2 Narrative
The observable turn was dominated by population activity (19 of 38 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Named Operational Context
- Named actors: `Omega-Veil, Sovereign Nexus, Prime Construct, Admiral Selene Arcturus, Captain Alric Tann`
- Named organizations: `Prime Construct Polity, Galactic Union, Interceptor Squads, Office of Strategic Diplomacy, Tactical Enforcement Officers`
- Named locations: `VEL-BORDER-01, VEL-CORE-01, Vel-Surak, Vel-Surak megacity infrastructure (gravity/atmosphere districts), Velar Crescent (Post‑Imperial Fault Line)`
- Mobile assets: `Nemesis Prime, G.U.S. Judicator Prime, G.U.S. Umbra Stalker, G.U.S. Iron Vow, G.U.S. Resolute Bastion`
- Logistics hotspots: `Vel-Surak, GU-FRONT-01, GU-LOG-01`
- Pressure hotspots: `GU-FRONT-01`

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 196: population accounted for 19/38 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=19 intelligence=11 rebellion=7 technology=1 | event_type_counts POPULATION_MIGRATION=15 REFUGEE_CRISIS=4`
- Event refs: `EVT_0196_population_001_2292205661 (sha256:2292205661725bd15eb1062da0bff3e25885925b779cc8d7a20e10afa45eee3d) | EVT_0196_population_002_493b69422c (sha256:493b69422c312688e147572c822171096596928d5e5286ab1f8d3f78168b50aa) | EVT_0196_population_003_0d974c22d5 (sha256:0d974c22d5bddef5462436122ff775f037fcbb8f8066aaf466c99ec3b55bdea2) | EVT_0196_population_004_4a94dd5c76 (sha256:4a94dd5c7604028e6fc794fe755170290445ae4689e7848972791ba560d31be3) | EVT_0196_population_005_91551c896e (sha256:91551c896e1744a81a6b7f8274efd1a1ba5bc49ad9448d2bf9e9f12abcb290f1)`
- Falsifier: `This claim is false if recomputing turn 196 from ledger checkpoint sha256:b6ca5d8a2e5dc1f92ea47a56263bcffe8cd56c9c30e722c989e7312eb8989e04 yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, galactic_union, kaelar_orders, separatist_confed.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.420, galactic_union territory=0.800 support=0.408, kaelar_orders territory=0.800 support=0.424, separatist_confed territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=3 STATE_FRAGMENTATION=3`
- Event refs: `EVT_0196_rebellion_006_b7e5c29c9c (sha256:b7e5c29c9ca17c7307b875b95944bcfb3f737c6d852308b3e414fcfdd119d2bd) | EVT_0196_rebellion_003_42926254e3 (sha256:42926254e387f6c1e543ef2e712e9b8beb323cc28b7d114c71df41e87bb87ba9) | EVT_0196_rebellion_001_9d041174e8 (sha256:9d041174e86e35f7bc54f9ca7ae050ab9ebdff20a787afa5cc66abf46f207789) | EVT_0196_rebellion_007_06c3c764f4 (sha256:06c3c764f4f55982702cf689ee533ba5d4cf392d401ee5c939d14aec6b0995cb) | EVT_0196_rebellion_005_2b8c90792d (sha256:2b8c90792d29cb8dd0d51a8474999ec441ff0887444edd63bddb5fbcd0dcb5d9)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 8 compromise events touching 8 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=11 | defending_factions=ai_warlord, crimson_pact, galactic_union, kaelar_orders, separatist_confed, velar_imperium, vorran_clans, zyphari_compact | event_type_counts INTELLIGENCE_COMPROMISE=8 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0196_intelligence_008_ac71aa711f (sha256:ac71aa711fa04041643ad23d8a503e379c94d718078d88bf5a0cd06336eb27c6) | EVT_0196_intelligence_006_c167721b66 (sha256:c167721b665fe105e14472877eb8c2feceda55d6449508a90b6886daf124edf0) | EVT_0196_intelligence_004_4b6c88f9ec (sha256:4b6c88f9ec18de7c9a47e375460831608563d6088cd6f7ef76edfc330a577ec4) | EVT_0196_intelligence_007_0a3d509f8a (sha256:0a3d509f8a7d7f07d055302cb692ae3f15ba598ed7f4ca00813db4465fdc60e7) | EVT_0196_intelligence_005_db200dba2e (sha256:db200dba2efb15f8369be1ca8e0d32bc16ce9e539be3f88f8508b246ff8cd6d3)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 1 diffusion events against 37 non-technology events.`
- Evidence: `phase_count technology=1 | event_type_count TECH_DIFFUSION=1`
- Event refs: `EVT_0196_technology_001_d1adbca347 (sha256:d1adbca3478c20d2c948e1423ee2a1c9c0b0922a71007b04aa470bbb1debb57f)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0196_rebellion_004_e945ef42be` SEPARATIST_DECLARATION (type=SEPARATIST_DECLARATION, payload=sha256:e945ef42be33f4b7649c072971cb68d908d22655dfee2211b43d0eef1f1283b5)
- `EVT_0196_population_001_2292205661` galactic_union refugee stress=0.578 refugee_population=1.513 (type=REFUGEE_CRISIS, payload=sha256:2292205661725bd15eb1062da0bff3e25885925b779cc8d7a20e10afa45eee3d)
- `EVT_0196_rebellion_006_b7e5c29c9c` kaelar_orders civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:b7e5c29c9ca17c7307b875b95944bcfb3f737c6d852308b3e414fcfdd119d2bd)
- `EVT_0196_rebellion_003_42926254e3` ai_warlord civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:42926254e387f6c1e543ef2e712e9b8beb323cc28b7d114c71df41e87bb87ba9)
- `EVT_0196_rebellion_001_9d041174e8` galactic_union civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:9d041174e86e35f7bc54f9ca7ae050ab9ebdff20a787afa5cc66abf46f207789)

## Deterministic Samples
- `EVT_0196_population_014_c08f23bef4` crimson_pact -> vorran_clans migration magnitude=0.0124 (type=POPULATION_MIGRATION, payload=sha256:c08f23bef43d144be7454681396d08f9398c9b8828468da8b6646a570630b9d8)
- `EVT_0196_rebellion_006_b7e5c29c9c` kaelar_orders civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:b7e5c29c9ca17c7307b875b95944bcfb3f737c6d852308b3e414fcfdd119d2bd)
- `EVT_0196_intelligence_005_db200dba2e` kaelar_orders compromised by crimson_pact ci_strength=0.217 (type=INTELLIGENCE_COMPROMISE, payload=sha256:db200dba2efb15f8369be1ca8e0d32bc16ce9e539be3f88f8508b246ff8cd6d3)

## Drift From Prior Run
- Stability delta: `+0.000101`
- Risk delta: `-0.000023`
- Prior summary: `Turn 195: stability=0.354, risk=0.655, v3_events=30`

## Next Step
- Next automation run should resume from turn `196` and advance one additional turn.
