# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-20T14:21:08.634496-04:00`
- Generated at (UTC): `2026-03-20T18:21:08.634496+00:00`
- Seed: `42`
- Previous turn: `199`
- Current turn: `200`
- Snapshot path: `/sessions/great-sharp-wright/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/sessions/great-sharp-wright/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `7449`
- Ledger checkpoint hash: `sha256:a06c3876ba66e281366fe3f800964fc80563a32973500e9c241a995bf389fe4c`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/sessions/great-sharp-wright/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260320T182108Z_turn_0200.evidence.json`
- Latest evidence JSON path: `/sessions/great-sharp-wright/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 200: stability=0.355, risk=0.653, v3_events=40`
- Stability index: `0.355417`
- Risk index: `0.653119`
- V3 event count: `40`
- Turn event atoms: `40`

## Component Metrics
- Avg population stability: `0.086932`
- Avg leader legitimacy: `0.312810`
- Avg trust: `0.524593`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `0.001709`
- 3-turn risk slope: `-0.001940`
- 6-turn stability volatility: `0.001760`
- 6-turn risk volatility: `0.001841`
- 6-turn mean event count: `37.000000`

## Alerts
- [high] RISK_HIGH: `Risk index 0.653 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.355 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 40 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`
- [watch] L2_ACTOR_WATCH__VIREX_TALVAREN: `Lord Marshal Virex Tal'Varen (Velar Imperium) — escalation risk 0.280. Bias: zero_sum_thinking (treats all conflict as inherently competitive; no mutual-gain solution seen). esc_threshold=0.500, risk_tolerance=0.500.`
- [high] L2_ACTOR_HIGH__RHAEGON_TORR_KAI: `Supreme Commander Rhaegon Torr-Kai (Separatist Confederation) — escalation risk 0.380. Bias: sunk_cost_fallacy (committed prior losses raise psychological cost of de-escalation). esc_threshold=0.500, risk_tolerance=0.500.`
- [watch] L2_ACTOR_WATCH__MALRIK_VOSKA: `Supreme War-Chaplain Malrik Voska (Crimson Pact) — escalation risk 0.250. Bias: fear_based_decision_making (may preemptively escalate to forestall perceived imminent threat). esc_threshold=0.500, risk_tolerance=0.500.`
- [watch] L2_ACTOR_WATCH__DRENN_KORVATH: `Resonance Chief Drenn Korvath (Vorran Clans) — escalation risk 0.253. Bias: zero_sum_thinking (treats all conflict as inherently competitive; no mutual-gain solution seen). esc_threshold=0.500, risk_tolerance=0.500.`
- [high] L2_CIVIL_WAR_ACTOR__SEPARATIST_CONFED: `Supreme Commander Rhaegon Torr-Kai (Separatist Confederation) is governing a faction in civil war (1 active civil war insurgency). Leader bias sunk_cost_fallacy: committed prior losses raise psychological cost of de-escalation. Net escalation risk: 0.380.`
- [high] L2_CIVIL_WAR_ACTOR__GALACTIC_UNION: `Chancellor Zylox Rhaegos (Galactic Union) is governing a faction in civil war (1 active civil war insurgency). Leader bias status_quo_bias: strong preference for present state dampens both escalation and de-escalation. Net escalation risk: 0.060.`
- [high] L2_CIVIL_WAR_ACTOR__AI_WARLORD: `Nemesis Core Intelligence (AI-Warlord Collective) is governing a faction in civil war (1 active civil war insurgency). Leader bias hyper_rationalism_bias: analytically weighs odds; willing to withdraw from a losing position. Net escalation risk: 0.140.`
- [high] L2_CIVIL_WAR_ACTOR__KAELAR_ORDERS: `Elder Inscriber Thessa Nai-Oruun (Kaelar Monastic Orders) is governing a faction in civil war (1 active civil war insurgency). Leader bias status_quo_bias: strong preference for present state dampens both escalation and de-escalation. Net escalation risk: 0.060.`
- [watch] L2_BIAS_WATCH__UNION_IMPERIUM_BORDER__VELAR_IMPERIUM: `Conflict union_imperium_border (phase: resolution): Lord Marshal Virex Tal'Varen (Velar Imperium) holds zero_sum_thinking — treats all conflict as inherently competitive; no mutual-gain solution seen (modifier: +0.25).`
- [watch] L2_BIAS_WATCH__SEPARATIST_TENSION__SEPARATIST_CONFED: `Conflict separatist_tension (phase: resolution): Supreme Commander Rhaegon Torr-Kai (Separatist Confederation) holds sunk_cost_fallacy — committed prior losses raise psychological cost of de-escalation (modifier: +0.18).`
- [watch] L2_BIAS_WATCH__CONFLICT_GALACTIC_UNION_CRIMSON_PACT_133__CRIMSON_PACT: `Conflict conflict_galactic_union_crimson_pact_133 (phase: resolution): Supreme War-Chaplain Malrik Voska (Crimson Pact) holds fear_based_decision_making — may preemptively escalate to forestall perceived imminent threat (modifier: +0.22).`
- [high] L2_ESCALATION_PRECONDITION: `Stability 0.355 below 0.40 while 4 high-aggression-bias leader(s) hold power: Lord Marshal Virex Tal'Varen (Velar Imperium, zero_sum_thinking), Supreme Commander Rhaegon Torr-Kai (Separatist Confederation, sunk_cost_fallacy), Supreme War-Chaplain Malrik Voska (Crimson Pact, fear_based_decision_making), Resonance Chief Drenn Korvath (Vorran Clans, zero_sum_thinking). Pre-crisis escalation window open.`

## L2 Narrative
The observable turn was dominated by intelligence activity (16 of 40 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress.

## Named Operational Context
- Named actors: `Admiral Selene Arcturus, Captain Alric Tann, Chancellor Zylox, Chief Engineer Rhen Kailo, Chief Marshal Vael Saros`
- Named organizations: `Galactic Union, Interceptor Squads, Office of Strategic Diplomacy, Tactical Enforcement Officers, The Black Hand`
- Named locations: `GU-CORE-01, GU-FRONT-01, GU-LOG-01`
- Mobile assets: `G.U.S. Judicator Prime, G.U.S. Umbra Stalker, G.U.S. Iron Vow, G.U.S. Resolute Bastion, G.U.S. Ordinance Swift`
- Logistics hotspots: `GU-FRONT-01, GU-LOG-01`
- Pressure hotspots: `GU-FRONT-01`

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 200: population accounted for 15/40 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=15 intelligence=16 rebellion=9 technology=0 | event_type_counts POPULATION_MIGRATION=12 REFUGEE_CRISIS=3`
- Event refs: `EVT_0200_population_001_c4b6bd0d8f (sha256:c4b6bd0d8f00c12e946b0697b7adcd67559dee7a44ccb2a6f276ccf213faa78f) | EVT_0200_population_002_8f11ea69d9 (sha256:8f11ea69d96815a8404fcfd4142838f6c41580cd9f2ef06fd98dcdb027b65dc5) | EVT_0200_population_003_36611ab609 (sha256:36611ab6092ab49d1daec4e613ec2baf4667f6fd6d1699e75f82ea39a72abc46) | EVT_0200_population_008_7a162ac649 (sha256:7a162ac6496a1df38f91438e1843fbcdd5b7302563212f243bdbc3d3ec789ae6) | EVT_0200_population_011_eefdb5a824 (sha256:eefdb5a824f272ae56efdc07c98f36448af93a8220e86037628d186d0b565fb9)`
- Falsifier: `This claim is false if recomputing turn 200 from ledger checkpoint sha256:a06c3876ba66e281366fe3f800964fc80563a32973500e9c241a995bf389fe4c yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, galactic_union, kaelar_orders, separatist_confed.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.420, galactic_union territory=0.800 support=0.408, kaelar_orders territory=0.800 support=0.424, separatist_confed territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=4 STATE_FRAGMENTATION=3`
- Event refs: `EVT_0200_rebellion_007_00a3b45e70 (sha256:00a3b45e70e0896d205ae3a8070950a81aa38e49327a9f5c391e7648e8cf90a1) | EVT_0200_rebellion_005_62258c061e (sha256:62258c061e350058413cd046e3abbbd3788052f1beaa806b352b4cbae7c8663d) | EVT_0200_rebellion_003_98b34bd928 (sha256:98b34bd92895ddffcd43596b44dbfac6e61a629490609f39f2dcda7a21420098) | EVT_0200_rebellion_001_d7a719e4ce (sha256:d7a719e4ce2aa2e4e24786183498b3669700d65c7030418b137dc00fc5308cdf) | EVT_0200_rebellion_006_f79f76a263 (sha256:f79f76a263913ec7884980a7b7b52111575556696f36ed87a0eca1cfd3307b08)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 13 compromise events touching 9 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=16 | defending_factions=ai_warlord, crimson_pact, elari_ascendancy, kaelar_orders, outer_colonies, prime_construct, separatist_confed, tharaxian_nomads, vorran_clans | event_type_counts INTELLIGENCE_COMPROMISE=13 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0200_intelligence_008_74a1fee422 (sha256:74a1fee422c8c14e1a0856a8f87cb563c7e080ae3bae4f9276216b7045898aa2) | EVT_0200_intelligence_001_2728250d3e (sha256:2728250d3e35ea422e778ae85adc7910743f57cf51f98ccc9e42ce2eec964633) | EVT_0200_intelligence_013_b8ee37d7e4 (sha256:b8ee37d7e49bb2f294831a80a4af576679f62f5c69e70e3988867d23925a9333) | EVT_0200_intelligence_012_38fca8ab87 (sha256:38fca8ab871956f603c55a674c3bbd2c9124e852bb772a4f97fcf0ae32cbe77e) | EVT_0200_intelligence_007_aba4eebdaf (sha256:aba4eebdaf43adf7a61ddb842c95aecfdffa1180c71b380aa846b6c986da0923)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`

## Event Spotlights
- `EVT_0200_population_001_c4b6bd0d8f` galactic_union refugee stress=0.578 refugee_population=1.513 (type=REFUGEE_CRISIS, payload=sha256:c4b6bd0d8f00c12e946b0697b7adcd67559dee7a44ccb2a6f276ccf213faa78f)
- `EVT_0200_rebellion_007_00a3b45e70` kaelar_orders civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:00a3b45e70e0896d205ae3a8070950a81aa38e49327a9f5c391e7648e8cf90a1)
- `EVT_0200_rebellion_005_62258c061e` separatist_confed civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:62258c061e350058413cd046e3abbbd3788052f1beaa806b352b4cbae7c8663d)
- `EVT_0200_rebellion_003_98b34bd928` ai_warlord civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:98b34bd92895ddffcd43596b44dbfac6e61a629490609f39f2dcda7a21420098)
- `EVT_0200_rebellion_001_d7a719e4ce` galactic_union civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:d7a719e4ce2aa2e4e24786183498b3669700d65c7030418b137dc00fc5308cdf)

## Deterministic Samples
- `EVT_0200_population_002_8f11ea69d9` prime_construct refugee stress=0.455 refugee_population=0.536 (type=REFUGEE_CRISIS, payload=sha256:8f11ea69d96815a8404fcfd4142838f6c41580cd9f2ef06fd98dcdb027b65dc5)
- `EVT_0200_rebellion_002_f74f880133` galactic_union fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:f74f880133c637a07c1c33209ac41e547135d91a33d0015aca94cd045fe3c626)
- `EVT_0200_intelligence_014_596424c945` velar_imperium surveillance=authoritarian legitimacy_penalty=-0.012 (type=SURVEILLANCE_EXPANSION, payload=sha256:596424c9459c2d066bd76b1cbcde61cfbb9ab0458b1ea6420bc31af120d00c2c)

## Drift From Prior Run
- Stability delta: `-0.000713`
- Risk delta: `+0.000409`
- Prior summary: `Turn 199: stability=0.356, risk=0.653, v3_events=31`

## Next Step
- Next automation run should resume from turn `200` and advance one additional turn.
