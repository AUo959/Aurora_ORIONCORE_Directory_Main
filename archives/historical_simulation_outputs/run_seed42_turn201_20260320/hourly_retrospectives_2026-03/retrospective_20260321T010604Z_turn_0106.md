# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-20T21:06:04.455360-04:00`
- Generated at (UTC): `2026-03-21T01:06:04.455360+00:00`
- Seed: `42`
- Previous turn: `105`
- Current turn: `106`
- Snapshot path: `/sessions/nifty-eloquent-volta/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/sessions/nifty-eloquent-volta/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `3782`
- Ledger checkpoint hash: `sha256:edf13a45fe4a3d5b3610d1df0eb562a238f0fbb601e4d2dd8ba9606e134803cf`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/sessions/nifty-eloquent-volta/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260321T010604Z_turn_0106.evidence.json`
- Latest evidence JSON path: `/sessions/nifty-eloquent-volta/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 106: stability=0.358, risk=0.651, v3_events=44`
- Stability index: `0.357921`
- Risk index: `0.650720`
- V3 event count: `44`
- Turn event atoms: `44`

## Component Metrics
- Avg population stability: `0.093273`
- Avg leader legitimacy: `0.308143`
- Avg trust: `0.531329`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `0.000960`
- 3-turn risk slope: `-0.000640`
- 6-turn stability volatility: `0.001371`
- 6-turn risk volatility: `0.001295`
- 6-turn mean event count: `37.833333`

## Alerts
- [high] RISK_HIGH: `Risk index 0.651 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.358 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 44 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`
- [watch] L2_ACTOR_WATCH__VIREX_TALVAREN: `Lord Marshal Virex Tal'Varen (Velar Imperium) — escalation risk 0.280. Bias: zero_sum_thinking (treats all conflict as inherently competitive; no mutual-gain solution seen). esc_threshold=0.500, risk_tolerance=0.500.`
- [high] L2_ACTOR_HIGH__RHAEGON_TORR_KAI: `Supreme Commander Rhaegon Torr-Kai (Separatist Confederation) — escalation risk 0.380. Bias: sunk_cost_fallacy (committed prior losses raise psychological cost of de-escalation). esc_threshold=0.500, risk_tolerance=0.500.`
- [watch] L2_ACTOR_WATCH__MALRIK_VOSKA: `Supreme War-Chaplain Malrik Voska (Crimson Pact) — escalation risk 0.220. Bias: fear_based_decision_making (may preemptively escalate to forestall perceived imminent threat). esc_threshold=0.500, risk_tolerance=0.500.`
- [watch] L2_ACTOR_WATCH__DRENN_KORVATH: `Resonance Chief Drenn Korvath (Vorran Clans) — escalation risk 0.250. Bias: zero_sum_thinking (treats all conflict as inherently competitive; no mutual-gain solution seen). esc_threshold=0.500, risk_tolerance=0.500.`
- [high] L2_CIVIL_WAR_ACTOR__SEPARATIST_CONFED: `Supreme Commander Rhaegon Torr-Kai (Separatist Confederation) is governing a faction in civil war (1 active civil war insurgency). Leader bias sunk_cost_fallacy: committed prior losses raise psychological cost of de-escalation. Net escalation risk: 0.380.`
- [high] L2_CIVIL_WAR_ACTOR__AI_WARLORD: `Nemesis Core Intelligence (AI-Warlord Collective) is governing a faction in civil war (1 active civil war insurgency). Leader bias hyper_rationalism_bias: analytically weighs odds; willing to withdraw from a losing position. Net escalation risk: 0.140.`
- [high] L2_CIVIL_WAR_ACTOR__GALACTIC_UNION: `Chancellor Zylox Rhaegos (Galactic Union) is governing a faction in civil war (1 active civil war insurgency). Leader bias status_quo_bias: strong preference for present state dampens both escalation and de-escalation. Net escalation risk: 0.066.`
- [high] L2_CIVIL_WAR_ACTOR__KAELAR_ORDERS: `Elder Inscriber Thessa Nai-Oruun (Kaelar Monastic Orders) is governing a faction in civil war (1 active civil war insurgency). Leader bias status_quo_bias: strong preference for present state dampens both escalation and de-escalation. Net escalation risk: 0.060.`
- [watch] L2_BIAS_WATCH__UNION_IMPERIUM_BORDER__VELAR_IMPERIUM: `Conflict union_imperium_border (phase: resolution): Lord Marshal Virex Tal'Varen (Velar Imperium) holds zero_sum_thinking — treats all conflict as inherently competitive; no mutual-gain solution seen (modifier: +0.25).`
- [watch] L2_BIAS_WATCH__SEPARATIST_TENSION__SEPARATIST_CONFED: `Conflict separatist_tension (phase: resolution): Supreme Commander Rhaegon Torr-Kai (Separatist Confederation) holds sunk_cost_fallacy — committed prior losses raise psychological cost of de-escalation (modifier: +0.18).`
- [high] L2_ESCALATION_PRECONDITION: `Stability 0.358 below 0.40 while 4 high-aggression-bias leader(s) hold power: Lord Marshal Virex Tal'Varen (Velar Imperium, zero_sum_thinking), Supreme Commander Rhaegon Torr-Kai (Separatist Confederation, sunk_cost_fallacy), Supreme War-Chaplain Malrik Voska (Crimson Pact, fear_based_decision_making), Resonance Chief Drenn Korvath (Vorran Clans, zero_sum_thinking). Pre-crisis escalation window open.`

## L2 Narrative
The observable turn was dominated by population activity (22 of 44 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Named Operational Context
- Named actors: `Prime Construct, Admiral Selene Arcturus, Captain Alric Tann, Chancellor Zylox, Chief Engineer Rhen Kailo`
- Named organizations: `Prime Construct Polity, Galactic Union, Interceptor Squads, Office of Strategic Diplomacy, Tactical Enforcement Officers`
- Named locations: `GU-CORE-01, GU-FRONT-01, GU-LOG-01`
- Mobile assets: `G.U.S. Judicator Prime, G.U.S. Umbra Stalker, G.U.S. Iron Vow, G.U.S. Resolute Bastion, G.U.S. Ordinance Swift`
- Logistics hotspots: `GU-FRONT-01, GU-LOG-01`
- Pressure hotspots: `GU-FRONT-01`

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 106: population accounted for 22/44 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=22 intelligence=13 rebellion=7 technology=2 | event_type_counts POPULATION_MIGRATION=19 REFUGEE_CRISIS=3`
- Event refs: `EVT_0106_population_001_2b26ff8531 (sha256:2b26ff853132793f4f0015b81b39445338ce8d84850dcefd6073bb7ad1959784) | EVT_0106_population_002_9676c3bd6d (sha256:9676c3bd6d0ad79c12e649da2be7e90263e9067f10331b5ccddae06fae0c4a2e) | EVT_0106_population_003_effbe1f944 (sha256:effbe1f94471f7a8ea04aa2fe5a25dc1ad10efb100e2ab3ccb925e980f66d72d) | EVT_0106_population_011_411264f273 (sha256:411264f2738854bd789594570a351911c49f843f03b2a4d2f56301d4ab701c95) | EVT_0106_population_015_b12ddc685a (sha256:b12ddc685a81547f68a95619590d823a5a33c88ced15d1f018d7079a52ebafd5)`
- Falsifier: `This claim is false if recomputing turn 106 from ledger checkpoint sha256:edf13a45fe4a3d5b3610d1df0eb562a238f0fbb601e4d2dd8ba9606e134803cf yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, galactic_union, kaelar_orders, separatist_confed.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.420, galactic_union territory=0.800 support=0.408, kaelar_orders territory=0.800 support=0.424, separatist_confed territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=3 STATE_FRAGMENTATION=4`
- Event refs: `EVT_0106_rebellion_006_37f5d6a587 (sha256:37f5d6a587ac748f94988d3100b4ba3227af3406f834f4d49073706ae0f4f39d) | EVT_0106_rebellion_003_b9e89c41e2 (sha256:b9e89c41e241b79476764407cd4b87c4ce5428b742677f79fa9599a303aab29e) | EVT_0106_rebellion_001_6cb610c8e5 (sha256:6cb610c8e5c16f03d5a0653dca01cbbc2985529605629e5aff72dd4f0c69e11e) | EVT_0106_rebellion_007_5b1d82971c (sha256:5b1d82971c3f21b24627f5a194adfe47bfd0e0cae897a48453e5fbfae1e56e27) | EVT_0106_rebellion_005_51b286e062 (sha256:51b286e0620882d8288eab4689508cc703341289ff735c9aabde41d87b34cf3b)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 10 compromise events touching 8 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=13 | defending_factions=ai_warlord, elari_ascendancy, galactic_union, kaelar_orders, outer_colonies, prime_construct, tharaxian_nomads, velar_imperium | event_type_counts INTELLIGENCE_COMPROMISE=10 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0106_intelligence_009_bd02ea7372 (sha256:bd02ea737215a327ff739a9012c4b1a6570fd022fb398af864091814e69e3772) | EVT_0106_intelligence_005_b9567e020d (sha256:b9567e020d14d9044eecc5901dae1c481a4110b0e8352fe092f3d105dd92314c) | EVT_0106_intelligence_001_5518aa1f1f (sha256:5518aa1f1f27153ea3d9697dbf4f5308365d0c0d3d3f999f60db9aae06d00cf5) | EVT_0106_intelligence_006_5086e3c30b (sha256:5086e3c30b9f8a0d52be98445ff3763fec9c644a2e2a8ed917c22c640f0e11c2) | EVT_0106_intelligence_008_7b2cee60c9 (sha256:7b2cee60c9af484c723acad553dab5ef92636ce70e5ae0f93721f4264fe21c67)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 2 diffusion events against 42 non-technology events.`
- Evidence: `phase_count technology=2 | event_type_count TECH_DIFFUSION=2`
- Event refs: `EVT_0106_technology_001_8bb5bbfc0e (sha256:8bb5bbfc0ecaaa4aee2ebbed6a46ff8d9159f3788c354d5b1b0bc8bb7fae9fdb) | EVT_0106_technology_002_e770c99b6e (sha256:e770c99b6ea9ff41ff886f9542de7a54b00d88f0737a64e5eebdb47d744f7410)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0106_rebellion_006_37f5d6a587` kaelar_orders civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:37f5d6a587ac748f94988d3100b4ba3227af3406f834f4d49073706ae0f4f39d)
- `EVT_0106_rebellion_003_b9e89c41e2` ai_warlord civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:b9e89c41e241b79476764407cd4b87c4ce5428b742677f79fa9599a303aab29e)
- `EVT_0106_rebellion_001_6cb610c8e5` galactic_union civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:6cb610c8e5c16f03d5a0653dca01cbbc2985529605629e5aff72dd4f0c69e11e)
- `EVT_0106_population_001_2b26ff8531` galactic_union refugee stress=0.496 refugee_population=0.890 (type=REFUGEE_CRISIS, payload=sha256:2b26ff853132793f4f0015b81b39445338ce8d84850dcefd6073bb7ad1959784)
- `EVT_0106_intelligence_009_bd02ea7372` prime_construct compromised by ai_warlord ci_strength=0.195 (type=INTELLIGENCE_COMPROMISE, payload=sha256:bd02ea737215a327ff739a9012c4b1a6570fd022fb398af864091814e69e3772)

## Deterministic Samples
- `EVT_0106_population_006_c630ab9f1f` ai_warlord -> galactic_union migration magnitude=0.0045 (type=POPULATION_MIGRATION, payload=sha256:c630ab9f1f9a4b63ae2a598bd5eaccf77144a9dd3c9103c8e3c770b4a989b80e)
- `EVT_0106_population_017_e442dc9fad` prime_construct -> kaelar_orders migration magnitude=0.0135 (type=POPULATION_MIGRATION, payload=sha256:e442dc9fad70142e2f4db7973018df65572884d417158ac28ac7a66e4002cde3)
- `EVT_0106_intelligence_010_b5ef7e51ab` ai_warlord compromised by zyphari_compact ci_strength=0.221 (type=INTELLIGENCE_COMPROMISE, payload=sha256:b5ef7e51ab06f6bb9388b0518245f7a8d3ac64d05c671ab44bda725387da51ff)

## Drift From Prior Run
- Stability delta: `-0.001864`
- Risk delta: `+0.001975`
- Prior summary: `Turn 105: stability=0.360, risk=0.649, v3_events=28`

## Next Step
- Next automation run should resume from turn `106` and advance one additional turn.
