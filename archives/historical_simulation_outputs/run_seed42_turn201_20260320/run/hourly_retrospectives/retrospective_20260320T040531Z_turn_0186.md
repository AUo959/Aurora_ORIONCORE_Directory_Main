# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-20T00:05:31.919160-04:00`
- Generated at (UTC): `2026-03-20T04:05:31.919160+00:00`
- Seed: `42`
- Previous turn: `185`
- Current turn: `186`
- Snapshot path: `/sessions/ecstatic-zealous-ramanujan/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/sessions/ecstatic-zealous-ramanujan/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `6893`
- Ledger checkpoint hash: `sha256:cd3d238f5b92af078bde23774ed643ac9642c0697e154a0ff33acbf6da16bf0f`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/sessions/ecstatic-zealous-ramanujan/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260320T040531Z_turn_0186.evidence.json`
- Latest evidence JSON path: `/sessions/ecstatic-zealous-ramanujan/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 186: stability=0.357, risk=0.651, v3_events=41`
- Stability index: `0.357067`
- Risk index: `0.651242`
- V3 event count: `41`
- Turn event atoms: `41`

## Component Metrics
- Avg population stability: `0.095841`
- Avg leader legitimacy: `0.306190`
- Avg trust: `0.526662`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `-0.000466`
- 3-turn risk slope: `0.000621`
- 6-turn stability volatility: `0.001254`
- 6-turn risk volatility: `0.001077`
- 6-turn mean event count: `36.166667`

## Alerts
- [high] RISK_HIGH: `Risk index 0.651 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.357 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 41 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`
- [watch] L2_ACTOR_WATCH__VIREX_TALVAREN: `Lord Marshal Virex Tal'Varen (Velar Imperium) — escalation risk 0.286. Bias: zero_sum_thinking (treats all conflict as inherently competitive; no mutual-gain solution seen). esc_threshold=0.500, risk_tolerance=0.500.`
- [high] L2_ACTOR_HIGH__RHAEGON_TORR_KAI: `Supreme Commander Rhaegon Torr-Kai (Separatist Confederation) — escalation risk 0.380. Bias: sunk_cost_fallacy (committed prior losses raise psychological cost of de-escalation). esc_threshold=0.500, risk_tolerance=0.500.`
- [watch] L2_ACTOR_WATCH__MALRIK_VOSKA: `Supreme War-Chaplain Malrik Voska (Crimson Pact) — escalation risk 0.250. Bias: fear_based_decision_making (may preemptively escalate to forestall perceived imminent threat). esc_threshold=0.500, risk_tolerance=0.500.`
- [watch] L2_ACTOR_WATCH__DRENN_KORVATH: `Resonance Chief Drenn Korvath (Vorran Clans) — escalation risk 0.250. Bias: zero_sum_thinking (treats all conflict as inherently competitive; no mutual-gain solution seen). esc_threshold=0.500, risk_tolerance=0.500.`
- [high] L2_CIVIL_WAR_ACTOR__SEPARATIST_CONFED: `Supreme Commander Rhaegon Torr-Kai (Separatist Confederation) is governing a faction in civil war (1 active civil war insurgency). Leader bias sunk_cost_fallacy: committed prior losses raise psychological cost of de-escalation. Net escalation risk: 0.380.`
- [high] L2_CIVIL_WAR_ACTOR__GALACTIC_UNION: `Chancellor Zylox Rhaegos (Galactic Union) is governing a faction in civil war (1 active civil war insurgency). Leader bias status_quo_bias: strong preference for present state dampens both escalation and de-escalation. Net escalation risk: 0.060.`
- [high] L2_CIVIL_WAR_ACTOR__AI_WARLORD: `Nemesis Core Intelligence (AI-Warlord Collective) is governing a faction in civil war (1 active civil war insurgency). Leader bias hyper_rationalism_bias: analytically weighs odds; willing to withdraw from a losing position. Net escalation risk: 0.140.`
- [high] L2_CIVIL_WAR_ACTOR__KAELAR_ORDERS: `Elder Inscriber Thessa Nai-Oruun (Kaelar Monastic Orders) is governing a faction in civil war (1 active civil war insurgency). Leader bias status_quo_bias: strong preference for present state dampens both escalation and de-escalation. Net escalation risk: 0.060.`
- [watch] L2_BIAS_WATCH__UNION_IMPERIUM_BORDER__VELAR_IMPERIUM: `Conflict union_imperium_border (phase: resolution): Lord Marshal Virex Tal'Varen (Velar Imperium) holds zero_sum_thinking — treats all conflict as inherently competitive; no mutual-gain solution seen (modifier: +0.25).`
- [watch] L2_BIAS_WATCH__SEPARATIST_TENSION__SEPARATIST_CONFED: `Conflict separatist_tension (phase: resolution): Supreme Commander Rhaegon Torr-Kai (Separatist Confederation) holds sunk_cost_fallacy — committed prior losses raise psychological cost of de-escalation (modifier: +0.18).`
- [watch] L2_BIAS_WATCH__CONFLICT_GALACTIC_UNION_CRIMSON_PACT_133__CRIMSON_PACT: `Conflict conflict_galactic_union_crimson_pact_133 (phase: resolution): Supreme War-Chaplain Malrik Voska (Crimson Pact) holds fear_based_decision_making — may preemptively escalate to forestall perceived imminent threat (modifier: +0.22).`
- [high] L2_ESCALATION_PRECONDITION: `Stability 0.357 below 0.40 while 4 high-aggression-bias leader(s) hold power: Lord Marshal Virex Tal'Varen (Velar Imperium, zero_sum_thinking), Supreme Commander Rhaegon Torr-Kai (Separatist Confederation, sunk_cost_fallacy), Supreme War-Chaplain Malrik Voska (Crimson Pact, fear_based_decision_making), Resonance Chief Drenn Korvath (Vorran Clans, zero_sum_thinking). Pre-crisis escalation window open.`

## L2 Narrative
The observable turn was dominated by intelligence activity (18 of 41 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Named Operational Context
- Named actors: `Commander Lyra Voss, Darek Voss, Kael Voss, Admiral Selene Arcturus, Captain Alric Tann`
- Named organizations: `Galactic Union, Interceptor Squads, Office of Strategic Diplomacy, Tactical Enforcement Officers, The Black Hand`
- Named locations: `GU-CORE-01, GU-FRONT-01, GU-LOG-01`
- Mobile assets: `G.U.S. Judicator Prime, G.U.S. Umbra Stalker, G.U.S. Iron Vow, G.U.S. Resolute Bastion, G.U.S. Ordinance Swift`
- Logistics hotspots: `GU-FRONT-01, GU-LOG-01`
- Pressure hotspots: `GU-FRONT-01`

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 186: population accounted for 14/41 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=14 intelligence=18 rebellion=8 technology=1 | event_type_counts POPULATION_MIGRATION=11 REFUGEE_CRISIS=3`
- Event refs: `EVT_0186_population_001_d143ffbdaa (sha256:d143ffbdaaee32deebe058a552eb077b7aa824f8706fd38f89f2460357fc2936) | EVT_0186_population_003_d14bbbf73b (sha256:d14bbbf73bf0b31874da85ae46daef8bbe6cc53bd08992614b5ee56eaf829da9) | EVT_0186_population_002_b37f92fea1 (sha256:b37f92fea1a5fde43e558b939db463bfc8313e8bb27e326e76ce40d12ea218fd) | EVT_0186_population_004_dd57cafecb (sha256:dd57cafecb7b851ce3083be2d4bfa15e3d7e27d0f4134d0859f3776c86a841a0) | EVT_0186_population_009_ad5077dce0 (sha256:ad5077dce0e148e44b6ce6eac7204a70607529f7223415cef4767515481e49f8)`
- Falsifier: `This claim is false if recomputing turn 186 from ledger checkpoint sha256:cd3d238f5b92af078bde23774ed643ac9642c0697e154a0ff33acbf6da16bf0f yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, galactic_union, kaelar_orders, separatist_confed.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.420, galactic_union territory=0.800 support=0.408, kaelar_orders territory=0.800 support=0.424, separatist_confed territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=2 STATE_FRAGMENTATION=3`
- Event refs: `EVT_0186_rebellion_004_6d9ac9325b (sha256:6d9ac9325beb75da28b6d9067bdc4f271f91e22d835ee6326f1c7575e5110988) | EVT_0186_rebellion_001_01594e2b5f (sha256:01594e2b5fe8d7368a026c2efcec9824475c6f37884480c66b216ddf882023f3) | EVT_0186_rebellion_005_9befe4525b (sha256:9befe4525b1edb9de8c4749b18782834d4c081f7619c4acf2ed3e6c3289fac3f) | EVT_0186_rebellion_003_9a54b730ea (sha256:9a54b730eab9caac61b38b589eb950e5c3b6c784397edb2cf68164c17af649c9) | EVT_0186_rebellion_002_96e3f54995 (sha256:96e3f5499576bc416a96841544c6b60ac0b2e834f7f83bc52a0a873c6dcf1e82)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 15 compromise events touching 11 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=18 | defending_factions=ai_warlord, crimson_pact, elari_ascendancy, galactic_union, kaelar_orders, outer_colonies, pmc_syndicate, prime_construct, tharaxian_nomads, vorran_clans, zyphari_compact | event_type_counts INTELLIGENCE_COMPROMISE=15 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0186_intelligence_012_c53e1c5af8 (sha256:c53e1c5af8593cce4700bbfcbb47c279b1d909d196531fb9b1eb1aead4a6ab45) | EVT_0186_intelligence_006_c31ab900a2 (sha256:c31ab900a256b4933cc140507bf5226782546d95354d6de6263593502ba7c711) | EVT_0186_intelligence_013_3f31f8c19f (sha256:3f31f8c19f37282a3a2e683638952c8408aee4ad2ca2473da82b8dd7f105d633) | EVT_0186_intelligence_008_98f4e66935 (sha256:98f4e6693595ff082c8acd3e092576b25c1036491b972678c306553d04112db3) | EVT_0186_intelligence_005_f1de0e824f (sha256:f1de0e824f65f6c4d171684bba68521799f8c3f3998fb52caf1369300d99d25e)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 1 diffusion events against 40 non-technology events.`
- Evidence: `phase_count technology=1 | event_type_count TECH_DIFFUSION=1`
- Event refs: `EVT_0186_technology_001_7c39e76089 (sha256:7c39e76089abce9469063d2730368479fdbc597833aff9799cb7616ed6087e20)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0186_population_001_d143ffbdaa` galactic_union refugee stress=0.578 refugee_population=1.513 (type=REFUGEE_CRISIS, payload=sha256:d143ffbdaaee32deebe058a552eb077b7aa824f8706fd38f89f2460357fc2936)
- `EVT_0186_rebellion_004_6d9ac9325b` kaelar_orders civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:6d9ac9325beb75da28b6d9067bdc4f271f91e22d835ee6326f1c7575e5110988)
- `EVT_0186_rebellion_001_01594e2b5f` galactic_union civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:01594e2b5fe8d7368a026c2efcec9824475c6f37884480c66b216ddf882023f3)
- `EVT_0186_rebellion_005_9befe4525b` kaelar_orders fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:9befe4525b1edb9de8c4749b18782834d4c081f7619c4acf2ed3e6c3289fac3f)
- `EVT_0186_rebellion_003_9a54b730ea` ai_warlord fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:9a54b730eab9caac61b38b589eb950e5c3b6c784397edb2cf68164c17af649c9)

## Deterministic Samples
- `EVT_0186_intelligence_015_93e16dc80e` crimson_pact compromised by vorran_clans ci_strength=0.218 (type=INTELLIGENCE_COMPROMISE, payload=sha256:93e16dc80e33d57e217595de541813acb266516f91786c0e7b131ba1827a26e6)
- `EVT_0186_intelligence_013_3f31f8c19f` pmc_syndicate compromised by kaelar_orders ci_strength=0.215 (type=INTELLIGENCE_COMPROMISE, payload=sha256:3f31f8c19f37282a3a2e683638952c8408aee4ad2ca2473da82b8dd7f105d633)
- `EVT_0186_population_001_d143ffbdaa` galactic_union refugee stress=0.578 refugee_population=1.513 (type=REFUGEE_CRISIS, payload=sha256:d143ffbdaaee32deebe058a552eb077b7aa824f8706fd38f89f2460357fc2936)

## Drift From Prior Run
- Stability delta: `-0.002657`
- Risk delta: `+0.002301`
- Prior summary: `Turn 185: stability=0.360, risk=0.649, v3_events=36`

## Next Step
- Next automation run should resume from turn `186` and advance one additional turn.
