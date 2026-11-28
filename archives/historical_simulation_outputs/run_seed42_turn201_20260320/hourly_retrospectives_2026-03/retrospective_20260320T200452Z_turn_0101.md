# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-20T16:04:52.335415-04:00`
- Generated at (UTC): `2026-03-20T20:04:52.335415+00:00`
- Seed: `42`
- Previous turn: `100`
- Current turn: `101`
- Snapshot path: `/sessions/eloquent-dazzling-heisenberg/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/sessions/eloquent-dazzling-heisenberg/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `3589`
- Ledger checkpoint hash: `sha256:f97d802aec6a9c73db94ef9a75ed76a7dfc995374ba83e2b80c769b4f91f57e1`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/sessions/eloquent-dazzling-heisenberg/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260320T200452Z_turn_0101.evidence.json`
- Latest evidence JSON path: `/sessions/eloquent-dazzling-heisenberg/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 101: stability=0.358, risk=0.651, v3_events=34`
- Stability index: `0.357748`
- Risk index: `0.650598`
- V3 event count: `34`
- Turn event atoms: `34`

## Component Metrics
- Avg population stability: `0.097873`
- Avg leader legitimacy: `0.301905`
- Avg trust: `0.531685`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `-0.008252`
- 3-turn risk slope: `0.024598`
- 6-turn stability volatility: `0.004126`
- 6-turn risk volatility: `0.012299`
- 6-turn mean event count: `32.500000`

## Alerts
- [high] RISK_HIGH: `Risk index 0.651 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.358 is below threshold 0.480.`
- [medium] RISK_ACCELERATING: `Risk increased by +0.024 (threshold +0.005).`
- [medium] STABILITY_DROPPING: `Stability changed by -0.009 (threshold -0.005).`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`
- [medium] RISK_UPTREND_3: `3-turn risk slope +0.0246 exceeds +0.0025.`
- [medium] STABILITY_DOWNTREND_3: `3-turn stability slope -0.0083 is below -0.0025.`
- [medium] RISK_VOLATILE_6: `6-turn risk volatility 0.0123 exceeds 0.0100.`
- [watch] L2_ACTOR_WATCH__VIREX_TALVAREN: `Lord Marshal Virex Tal'Varen (Velar Imperium) — escalation risk 0.280. Bias: zero_sum_thinking (treats all conflict as inherently competitive; no mutual-gain solution seen). esc_threshold=0.500, risk_tolerance=0.500.`
- [high] L2_ACTOR_HIGH__RHAEGON_TORR_KAI: `Supreme Commander Rhaegon Torr-Kai (Separatist Confederation) — escalation risk 0.389. Bias: sunk_cost_fallacy (committed prior losses raise psychological cost of de-escalation). esc_threshold=0.500, risk_tolerance=0.500.`
- [watch] L2_ACTOR_WATCH__MALRIK_VOSKA: `Supreme War-Chaplain Malrik Voska (Crimson Pact) — escalation risk 0.220. Bias: fear_based_decision_making (may preemptively escalate to forestall perceived imminent threat). esc_threshold=0.500, risk_tolerance=0.500.`
- [watch] L2_ACTOR_WATCH__DRENN_KORVATH: `Resonance Chief Drenn Korvath (Vorran Clans) — escalation risk 0.250. Bias: zero_sum_thinking (treats all conflict as inherently competitive; no mutual-gain solution seen). esc_threshold=0.500, risk_tolerance=0.500.`
- [high] L2_CIVIL_WAR_ACTOR__AI_WARLORD: `Nemesis Core Intelligence (AI-Warlord Collective) is governing a faction in civil war (1 active civil war insurgency). Leader bias hyper_rationalism_bias: analytically weighs odds; willing to withdraw from a losing position. Net escalation risk: 0.140.`
- [high] L2_CIVIL_WAR_ACTOR__GALACTIC_UNION: `Chancellor Zylox Rhaegos (Galactic Union) is governing a faction in civil war (1 active civil war insurgency). Leader bias status_quo_bias: strong preference for present state dampens both escalation and de-escalation. Net escalation risk: 0.060.`
- [high] L2_CIVIL_WAR_ACTOR__KAELAR_ORDERS: `Elder Inscriber Thessa Nai-Oruun (Kaelar Monastic Orders) is governing a faction in civil war (1 active civil war insurgency). Leader bias status_quo_bias: strong preference for present state dampens both escalation and de-escalation. Net escalation risk: 0.066.`
- [high] L2_CIVIL_WAR_ACTOR__SEPARATIST_CONFED: `Supreme Commander Rhaegon Torr-Kai (Separatist Confederation) is governing a faction in civil war (1 active civil war insurgency). Leader bias sunk_cost_fallacy: committed prior losses raise psychological cost of de-escalation. Net escalation risk: 0.389.`
- [watch] L2_BIAS_WATCH__UNION_IMPERIUM_BORDER__VELAR_IMPERIUM: `Conflict union_imperium_border (phase: resolution): Lord Marshal Virex Tal'Varen (Velar Imperium) holds zero_sum_thinking — treats all conflict as inherently competitive; no mutual-gain solution seen (modifier: +0.25).`
- [watch] L2_BIAS_WATCH__SEPARATIST_TENSION__SEPARATIST_CONFED: `Conflict separatist_tension (phase: resolution): Supreme Commander Rhaegon Torr-Kai (Separatist Confederation) holds sunk_cost_fallacy — committed prior losses raise psychological cost of de-escalation (modifier: +0.18).`
- [high] L2_ESCALATION_PRECONDITION: `Stability 0.358 below 0.40 while 4 high-aggression-bias leader(s) hold power: Lord Marshal Virex Tal'Varen (Velar Imperium, zero_sum_thinking), Supreme Commander Rhaegon Torr-Kai (Separatist Confederation, sunk_cost_fallacy), Supreme War-Chaplain Malrik Voska (Crimson Pact, fear_based_decision_making), Resonance Chief Drenn Korvath (Vorran Clans, zero_sum_thinking). Pre-crisis escalation window open.`

## L2 Narrative
The observable turn was dominated by population activity (17 of 34 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Named Operational Context
- Named actors: `Admiral Selene Arcturus, Captain Alric Tann, Chancellor Zylox, Chief Engineer Rhen Kailo, Chief Marshal Vael Saros`
- Named organizations: `Galactic Union, Interceptor Squads, Office of Strategic Diplomacy, Tactical Enforcement Officers, The Black Hand`
- Named locations: `GU-CORE-01, GU-FRONT-01, GU-LOG-01, VEL-BORDER-01, VEL-CORE-01`
- Mobile assets: `G.U.S. Judicator Prime, G.U.S. Umbra Stalker, G.U.S. Iron Vow, G.U.S. Resolute Bastion, G.U.S. Ordinance Swift`
- Logistics hotspots: `GU-FRONT-01, GU-LOG-01, Vel-Surak, ZY-TRADE-01`
- Pressure hotspots: `GU-FRONT-01`

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 101: population accounted for 17/34 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=17 intelligence=11 rebellion=5 technology=1 | event_type_counts POPULATION_MIGRATION=15 REFUGEE_CRISIS=2`
- Event refs: `EVT_0101_population_001_92bdca4e0c (sha256:92bdca4e0c62f584cfff32e7df8fa4d03a3ec120ab6bf48cb8789ddef90f432a) | EVT_0101_population_002_1d8992d91b (sha256:1d8992d91bc823082fb214f6a5116cdd6f97155ed833c459bc5eeeef9273569d) | EVT_0101_population_005_84726ff380 (sha256:84726ff3806d3c7f7de30b7a3db667e19144916280d653880e45b2463b03569d) | EVT_0101_population_006_920b3ed925 (sha256:920b3ed92509e5e68215259ea8374c0504d5c198e4536879f2274c49331886b7) | EVT_0101_population_008_2774ea0a70 (sha256:2774ea0a7067f292a77b48970e2ab6775063f0b509aad3d7a83fae8befab7798)`
- Falsifier: `This claim is false if recomputing turn 101 from ledger checkpoint sha256:f97d802aec6a9c73db94ef9a75ed76a7dfc995374ba83e2b80c769b4f91f57e1 yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, galactic_union, kaelar_orders, separatist_confed.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.420, galactic_union territory=0.800 support=0.408, kaelar_orders territory=0.800 support=0.424, separatist_confed territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=0 STATE_FRAGMENTATION=4`
- Event refs: `EVT_0101_rebellion_004_8a00f15987 (sha256:8a00f15987531460cb0122c5f13ed1dfc6bd05730242f8ebebe3da9fce611e16) | EVT_0101_rebellion_003_c12eb025f0 (sha256:c12eb025f05650d8d53e510912ce565864dee342794d3e5b8896ba7503b242f7) | EVT_0101_rebellion_002_4f7eddb079 (sha256:4f7eddb079d7ee90652f2159fc8c38ba91fd60f27fb9276e1f8820ec7ea56e67) | EVT_0101_rebellion_001_13ec776277 (sha256:13ec77627723d679629484c2c1a2d45895383557d2da8ed7f7cdfa040a8d41cd)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 8 compromise events touching 7 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=11 | defending_factions=crimson_pact, galactic_union, kaelar_orders, outer_colonies, velar_imperium, vorran_clans, zyphari_compact | event_type_counts INTELLIGENCE_COMPROMISE=8 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0101_intelligence_004_35236dcc17 (sha256:35236dcc17e94763cc9898b88a72064567bfcbfe82150aea7c3317171ab52f8f) | EVT_0101_intelligence_006_0480cb79e1 (sha256:0480cb79e19a08b9f26909c075635babda52617a1429df58a4c4b4c2e10b3f8c) | EVT_0101_intelligence_002_3748e8d17a (sha256:3748e8d17aad9befde9b0bbc9c9aa37570f2a7439bcb3375793e47bf6c886b1b) | EVT_0101_intelligence_001_61e69f67aa (sha256:61e69f67aa4055850520fe5b5cf1d78bddc492d54baae42e12245c10aedab46c) | EVT_0101_intelligence_003_918efa2bda (sha256:918efa2bdaa4b5372a11822a08b87667c51ab0c12a6b78411d59848d17fdc6d6)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 1 diffusion events against 33 non-technology events.`
- Evidence: `phase_count technology=1 | event_type_count TECH_DIFFUSION=1`
- Event refs: `EVT_0101_technology_001_17c029d1bb (sha256:17c029d1bb6a5f0b3982cf76e4a15ad761db9f180f4486ce9e79a3e6fe91abae)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0101_population_001_92bdca4e0c` galactic_union refugee stress=0.495 refugee_population=0.890 (type=REFUGEE_CRISIS, payload=sha256:92bdca4e0c62f584cfff32e7df8fa4d03a3ec120ab6bf48cb8789ddef90f432a)
- `EVT_0101_rebellion_004_8a00f15987` kaelar_orders fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:8a00f15987531460cb0122c5f13ed1dfc6bd05730242f8ebebe3da9fce611e16)
- `EVT_0101_rebellion_003_c12eb025f0` separatist_confed fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:c12eb025f05650d8d53e510912ce565864dee342794d3e5b8896ba7503b242f7)
- `EVT_0101_rebellion_002_4f7eddb079` ai_warlord fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:4f7eddb079d7ee90652f2159fc8c38ba91fd60f27fb9276e1f8820ec7ea56e67)
- `EVT_0101_rebellion_001_13ec776277` galactic_union fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:13ec77627723d679629484c2c1a2d45895383557d2da8ed7f7cdfa040a8d41cd)

## Deterministic Samples
- `EVT_0101_intelligence_007_a877064560` kaelar_orders compromised by zyphari_compact ci_strength=0.219 (type=INTELLIGENCE_COMPROMISE, payload=sha256:a877064560a8a401e55aff422e32b911eaa7aee6b672867db63df8d6379b8204)
- `EVT_0101_rebellion_001_13ec776277` galactic_union fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:13ec77627723d679629484c2c1a2d45895383557d2da8ed7f7cdfa040a8d41cd)
- `EVT_0101_population_012_18a6530702` prime_construct -> elari_ascendancy migration magnitude=0.0085 (type=POPULATION_MIGRATION, payload=sha256:18a6530702bd6aaccb4d4316fa1fe7fe2d222c8d54e8cff7c4eb01d003a10fbb)

## Drift From Prior Run
- Stability delta: `-0.008599`
- Risk delta: `+0.024356`
- Prior summary: `Turn 100: stability=0.366, risk=0.626, v3_events=31`

## Next Step
- Next automation run should resume from turn `101` and advance one additional turn.
