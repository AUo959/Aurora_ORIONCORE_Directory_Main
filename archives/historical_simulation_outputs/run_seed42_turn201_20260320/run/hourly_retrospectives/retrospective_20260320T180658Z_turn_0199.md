# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-20T14:06:58.322649-04:00`
- Generated at (UTC): `2026-03-20T18:06:58.322649+00:00`
- Seed: `42`
- Previous turn: `198`
- Current turn: `199`
- Snapshot path: `/sessions/relaxed-nice-sagan/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/sessions/relaxed-nice-sagan/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `7409`
- Ledger checkpoint hash: `sha256:e8488d585d49b760e3952623bd8b7d31435093f026abf32faf8a59db3696af37`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/sessions/relaxed-nice-sagan/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260320T180658Z_turn_0199.evidence.json`
- Latest evidence JSON path: `/sessions/relaxed-nice-sagan/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 199: stability=0.356, risk=0.653, v3_events=31`
- Stability index: `0.356130`
- Risk index: `0.652710`
- V3 event count: `31`
- Turn event atoms: `31`

## Component Metrics
- Avg population stability: `0.083739`
- Avg leader legitimacy: `0.319048`
- Avg trust: `0.524429`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `0.002565`
- 3-turn risk slope: `-0.002645`
- 6-turn stability volatility: `0.001712`
- 6-turn risk volatility: `0.001758`
- 6-turn mean event count: `38.666667`

## Alerts
- [high] RISK_HIGH: `Risk index 0.653 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.356 is below threshold 0.480.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`
- [watch] L2_ACTOR_WATCH__VIREX_TALVAREN: `Lord Marshal Virex Tal'Varen (Velar Imperium) — escalation risk 0.280. Bias: zero_sum_thinking (treats all conflict as inherently competitive; no mutual-gain solution seen). esc_threshold=0.500, risk_tolerance=0.500.`
- [high] L2_ACTOR_HIGH__RHAEGON_TORR_KAI: `Supreme Commander Rhaegon Torr-Kai (Separatist Confederation) — escalation risk 0.380. Bias: sunk_cost_fallacy (committed prior losses raise psychological cost of de-escalation). esc_threshold=0.500, risk_tolerance=0.500.`
- [watch] L2_ACTOR_WATCH__MALRIK_VOSKA: `Supreme War-Chaplain Malrik Voska (Crimson Pact) — escalation risk 0.250. Bias: fear_based_decision_making (may preemptively escalate to forestall perceived imminent threat). esc_threshold=0.500, risk_tolerance=0.500.`
- [watch] L2_ACTOR_WATCH__DRENN_KORVATH: `Resonance Chief Drenn Korvath (Vorran Clans) — escalation risk 0.259. Bias: zero_sum_thinking (treats all conflict as inherently competitive; no mutual-gain solution seen). esc_threshold=0.500, risk_tolerance=0.500.`
- [high] L2_CIVIL_WAR_ACTOR__GALACTIC_UNION: `Chancellor Zylox Rhaegos (Galactic Union) is governing a faction in civil war (1 active civil war insurgency). Leader bias status_quo_bias: strong preference for present state dampens both escalation and de-escalation. Net escalation risk: 0.060.`
- [high] L2_CIVIL_WAR_ACTOR__SEPARATIST_CONFED: `Supreme Commander Rhaegon Torr-Kai (Separatist Confederation) is governing a faction in civil war (1 active civil war insurgency). Leader bias sunk_cost_fallacy: committed prior losses raise psychological cost of de-escalation. Net escalation risk: 0.380.`
- [high] L2_CIVIL_WAR_ACTOR__AI_WARLORD: `Nemesis Core Intelligence (AI-Warlord Collective) is governing a faction in civil war (1 active civil war insurgency). Leader bias hyper_rationalism_bias: analytically weighs odds; willing to withdraw from a losing position. Net escalation risk: 0.140.`
- [high] L2_CIVIL_WAR_ACTOR__KAELAR_ORDERS: `Elder Inscriber Thessa Nai-Oruun (Kaelar Monastic Orders) is governing a faction in civil war (1 active civil war insurgency). Leader bias status_quo_bias: strong preference for present state dampens both escalation and de-escalation. Net escalation risk: 0.065.`
- [watch] L2_BIAS_WATCH__UNION_IMPERIUM_BORDER__VELAR_IMPERIUM: `Conflict union_imperium_border (phase: resolution): Lord Marshal Virex Tal'Varen (Velar Imperium) holds zero_sum_thinking — treats all conflict as inherently competitive; no mutual-gain solution seen (modifier: +0.25).`
- [watch] L2_BIAS_WATCH__SEPARATIST_TENSION__SEPARATIST_CONFED: `Conflict separatist_tension (phase: resolution): Supreme Commander Rhaegon Torr-Kai (Separatist Confederation) holds sunk_cost_fallacy — committed prior losses raise psychological cost of de-escalation (modifier: +0.18).`
- [watch] L2_BIAS_WATCH__CONFLICT_GALACTIC_UNION_CRIMSON_PACT_133__CRIMSON_PACT: `Conflict conflict_galactic_union_crimson_pact_133 (phase: resolution): Supreme War-Chaplain Malrik Voska (Crimson Pact) holds fear_based_decision_making — may preemptively escalate to forestall perceived imminent threat (modifier: +0.22).`
- [high] L2_ESCALATION_PRECONDITION: `Stability 0.356 below 0.40 while 4 high-aggression-bias leader(s) hold power: Lord Marshal Virex Tal'Varen (Velar Imperium, zero_sum_thinking), Supreme Commander Rhaegon Torr-Kai (Separatist Confederation, sunk_cost_fallacy), Supreme War-Chaplain Malrik Voska (Crimson Pact, fear_based_decision_making), Resonance Chief Drenn Korvath (Vorran Clans, zero_sum_thinking). Pre-crisis escalation window open.`

## L2 Narrative
The observable turn was dominated by intelligence activity (10 of 31 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Named Operational Context
- Named actors: `Omega-Veil, Sovereign Nexus, Admiral Selene Arcturus, Captain Alric Tann, Chancellor Zylox`
- Named organizations: `Galactic Union, Interceptor Squads, Office of Strategic Diplomacy, Tactical Enforcement Officers, The Black Hand`
- Named locations: `GU-CORE-01, GU-FRONT-01, GU-LOG-01, ZY-TRADE-01`
- Mobile assets: `Nemesis Prime, G.U.S. Judicator Prime, G.U.S. Umbra Stalker, G.U.S. Iron Vow, G.U.S. Resolute Bastion`
- Logistics hotspots: `GU-FRONT-01, GU-LOG-01, ZY-TRADE-01`
- Pressure hotspots: `GU-FRONT-01`

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 199: population accounted for 9/31 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=9 intelligence=10 rebellion=9 technology=3 | event_type_counts POPULATION_MIGRATION=7 REFUGEE_CRISIS=2`
- Event refs: `EVT_0199_population_001_ca86a111ce (sha256:ca86a111ce1041ef2e7d30ae47ddc0a701f3ee901183b56c13bef7e0ed30907d) | EVT_0199_population_002_f5be40b539 (sha256:f5be40b5399986578d2b83ca8ead2fe9186357ba609d838a532db47010bf7508) | EVT_0199_population_003_c2c33e346e (sha256:c2c33e346e8f939b53acc1795874f744ea06e219226c10295faed3f67cb1fd9b) | EVT_0199_population_008_01ddb2213c (sha256:01ddb2213c8f58af09f266331d148d5899967929debdb712d2893407282ff4ac) | EVT_0199_population_006_7d1a93c076 (sha256:7d1a93c076e5766576cba430472cac77cee36589e91539da3b55660be9b29661)`
- Falsifier: `This claim is false if recomputing turn 199 from ledger checkpoint sha256:e8488d585d49b760e3952623bd8b7d31435093f026abf32faf8a59db3696af37 yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, galactic_union, kaelar_orders, separatist_confed.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.420, galactic_union territory=0.800 support=0.408, kaelar_orders territory=0.800 support=0.424, separatist_confed territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=3 STATE_FRAGMENTATION=4`
- Event refs: `EVT_0199_rebellion_007_b234f894bc (sha256:b234f894bc2a77b681ba1cbaaa24a3ae9bb94af7e282955fcabd942fed322e00) | EVT_0199_rebellion_003_6c39937ec7 (sha256:6c39937ec75dd3473add8ddb6449c66c54c61ac517502fca6a01ff00d567e577) | EVT_0199_rebellion_001_19cb08a155 (sha256:19cb08a155bf2e30a3c6e4f181a2f41f8747395f4db0578b2b4d8727dfc23b60) | EVT_0199_rebellion_008_ab7f7954dd (sha256:ab7f7954dd2a0de2de1c499c8bb9724b3bb59473b11af529761bddf2b05a5473) | EVT_0199_rebellion_006_e165f4a728 (sha256:e165f4a728b0dd4d22f198aab59bb27ae1eb20a10db911820a052188a97abfc7)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 7 compromise events touching 4 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=10 | defending_factions=ai_warlord, pmc_syndicate, prime_construct, zyphari_compact | event_type_counts INTELLIGENCE_COMPROMISE=7 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0199_intelligence_007_300f6373cb (sha256:300f6373cbab247ace6c91b0cf1adb1dfdec6021821a3138c61189ac2cb941cf) | EVT_0199_intelligence_005_a63d024693 (sha256:a63d024693db6b2ad95f729cb092ffccf405c1fa49f328f6ca7f22b186b89809) | EVT_0199_intelligence_004_cca95dac14 (sha256:cca95dac148f9141b7a010b99bb9355476f425dcb56d5f1450e5c4e8ce85fedf) | EVT_0199_intelligence_003_e6442affd8 (sha256:e6442affd8a240df88ed43e9f385ef8f752a6a1998319a96da9159a66fbe45e0) | EVT_0199_intelligence_002_4ea3b5d109 (sha256:4ea3b5d10977fc82fd34c26994c2d68781fd4161e26fa57e47a72f787c715fe7)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 3 diffusion events against 28 non-technology events.`
- Evidence: `phase_count technology=3 | event_type_count TECH_DIFFUSION=3`
- Event refs: `EVT_0199_technology_001_5580f5d926 (sha256:5580f5d92658f227eb4f5e2a16b9426c020b4ef777ffe2bdc9f66ad9651b6d74) | EVT_0199_technology_003_2a22caed33 (sha256:2a22caed33b65225e9f00b3d75d353e15e18633757a2a16901b58a8d9686f42a) | EVT_0199_technology_002_46211ee139 (sha256:46211ee1394334436112cf585313b7759b90e2c9a051cc5d43c3ec53abf416e5)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0199_rebellion_005_7f143c964a` SEPARATIST_DECLARATION (type=SEPARATIST_DECLARATION, payload=sha256:7f143c964a2c29a75c06566755435b77e132460c4c2cbc9ecf6bcb9db7790597)
- `EVT_0199_population_001_ca86a111ce` galactic_union refugee stress=0.578 refugee_population=1.513 (type=REFUGEE_CRISIS, payload=sha256:ca86a111ce1041ef2e7d30ae47ddc0a701f3ee901183b56c13bef7e0ed30907d)
- `EVT_0199_rebellion_007_b234f894bc` kaelar_orders civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:b234f894bc2a77b681ba1cbaaa24a3ae9bb94af7e282955fcabd942fed322e00)
- `EVT_0199_rebellion_003_6c39937ec7` ai_warlord civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:6c39937ec75dd3473add8ddb6449c66c54c61ac517502fca6a01ff00d567e577)
- `EVT_0199_rebellion_001_19cb08a155` galactic_union civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:19cb08a155bf2e30a3c6e4f181a2f41f8747395f4db0578b2b4d8727dfc23b60)

## Deterministic Samples
- `EVT_0199_rebellion_007_b234f894bc` kaelar_orders civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:b234f894bc2a77b681ba1cbaaa24a3ae9bb94af7e282955fcabd942fed322e00)
- `EVT_0199_population_005_dfba8aa67a` prime_construct -> zyphari_compact migration magnitude=0.0053 (type=POPULATION_MIGRATION, payload=sha256:dfba8aa67ac12007bc747e7d0155b9b84fff0d7439d4c23f63e649b96dfd51e8)
- `EVT_0199_technology_003_2a22caed33` ai_warlord -> pmc_syndicate materials amount=0.0109 (type=TECH_DIFFUSION, payload=sha256:2a22caed33b65225e9f00b3d75d353e15e18633757a2a16901b58a8d9686f42a)

## Drift From Prior Run
- Stability delta: `+0.004616`
- Risk delta: `-0.004410`
- Prior summary: `Turn 198: stability=0.352, risk=0.657, v3_events=46`

## Next Step
- Next automation run should resume from turn `199` and advance one additional turn.
