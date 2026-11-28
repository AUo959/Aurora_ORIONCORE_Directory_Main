# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-20T15:05:40.470932-04:00`
- Generated at (UTC): `2026-03-20T19:05:40.470932+00:00`
- Seed: `42`
- Previous turn: `200`
- Current turn: `201`
- Snapshot path: `/sessions/modest-beautiful-johnson/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/sessions/modest-beautiful-johnson/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `7480`
- Ledger checkpoint hash: `sha256:162b30564012d5f9f4802844ec57d88102193d2ba1dace7faf69c50ea6cb6867`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/sessions/modest-beautiful-johnson/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260320T190540Z_turn_0201.evidence.json`
- Latest evidence JSON path: `/sessions/modest-beautiful-johnson/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 201: stability=0.358, risk=0.651, v3_events=31`
- Stability index: `0.357705`
- Risk index: `0.650812`
- V3 event count: `31`
- Turn event atoms: `31`

## Component Metrics
- Avg population stability: `0.093862`
- Avg leader legitimacy: `0.312000`
- Avg trust: `0.525014`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `0.000852`
- 3-turn risk slope: `-0.001094`
- 6-turn stability volatility: `0.002282`
- 6-turn risk volatility: `0.002478`
- 6-turn mean event count: `37.166667`

## Alerts
- [high] RISK_HIGH: `Risk index 0.651 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.358 is below threshold 0.480.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`
- [watch] L2_ACTOR_WATCH__VIREX_TALVAREN: `Lord Marshal Virex Tal'Varen (Velar Imperium) — escalation risk 0.280. Bias: zero_sum_thinking (treats all conflict as inherently competitive; no mutual-gain solution seen). esc_threshold=0.500, risk_tolerance=0.500.`
- [high] L2_ACTOR_HIGH__RHAEGON_TORR_KAI: `Supreme Commander Rhaegon Torr-Kai (Separatist Confederation) — escalation risk 0.380. Bias: sunk_cost_fallacy (committed prior losses raise psychological cost of de-escalation). esc_threshold=0.500, risk_tolerance=0.500.`
- [watch] L2_ACTOR_WATCH__MALRIK_VOSKA: `Supreme War-Chaplain Malrik Voska (Crimson Pact) — escalation risk 0.250. Bias: fear_based_decision_making (may preemptively escalate to forestall perceived imminent threat). esc_threshold=0.500, risk_tolerance=0.500.`
- [watch] L2_ACTOR_WATCH__DRENN_KORVATH: `Resonance Chief Drenn Korvath (Vorran Clans) — escalation risk 0.250. Bias: zero_sum_thinking (treats all conflict as inherently competitive; no mutual-gain solution seen). esc_threshold=0.500, risk_tolerance=0.500.`
- [high] L2_CIVIL_WAR_ACTOR__AI_WARLORD: `Nemesis Core Intelligence (AI-Warlord Collective) is governing a faction in civil war (1 active civil war insurgency). Leader bias hyper_rationalism_bias: analytically weighs odds; willing to withdraw from a losing position. Net escalation risk: 0.140.`
- [high] L2_CIVIL_WAR_ACTOR__KAELAR_ORDERS: `Elder Inscriber Thessa Nai-Oruun (Kaelar Monastic Orders) is governing a faction in civil war (1 active civil war insurgency). Leader bias status_quo_bias: strong preference for present state dampens both escalation and de-escalation. Net escalation risk: 0.060.`
- [high] L2_CIVIL_WAR_ACTOR__SEPARATIST_CONFED: `Supreme Commander Rhaegon Torr-Kai (Separatist Confederation) is governing a faction in civil war (1 active civil war insurgency). Leader bias sunk_cost_fallacy: committed prior losses raise psychological cost of de-escalation. Net escalation risk: 0.380.`
- [high] L2_CIVIL_WAR_ACTOR__GALACTIC_UNION: `Chancellor Zylox Rhaegos (Galactic Union) is governing a faction in civil war (1 active civil war insurgency). Leader bias status_quo_bias: strong preference for present state dampens both escalation and de-escalation. Net escalation risk: 0.060.`
- [watch] L2_BIAS_WATCH__UNION_IMPERIUM_BORDER__VELAR_IMPERIUM: `Conflict union_imperium_border (phase: resolution): Lord Marshal Virex Tal'Varen (Velar Imperium) holds zero_sum_thinking — treats all conflict as inherently competitive; no mutual-gain solution seen (modifier: +0.25).`
- [watch] L2_BIAS_WATCH__SEPARATIST_TENSION__SEPARATIST_CONFED: `Conflict separatist_tension (phase: resolution): Supreme Commander Rhaegon Torr-Kai (Separatist Confederation) holds sunk_cost_fallacy — committed prior losses raise psychological cost of de-escalation (modifier: +0.18).`
- [watch] L2_BIAS_WATCH__CONFLICT_GALACTIC_UNION_CRIMSON_PACT_133__CRIMSON_PACT: `Conflict conflict_galactic_union_crimson_pact_133 (phase: resolution): Supreme War-Chaplain Malrik Voska (Crimson Pact) holds fear_based_decision_making — may preemptively escalate to forestall perceived imminent threat (modifier: +0.22).`
- [high] L2_ESCALATION_PRECONDITION: `Stability 0.358 below 0.40 while 4 high-aggression-bias leader(s) hold power: Lord Marshal Virex Tal'Varen (Velar Imperium, zero_sum_thinking), Supreme Commander Rhaegon Torr-Kai (Separatist Confederation, sunk_cost_fallacy), Supreme War-Chaplain Malrik Voska (Crimson Pact, fear_based_decision_making), Resonance Chief Drenn Korvath (Vorran Clans, zero_sum_thinking). Pre-crisis escalation window open.`

## L2 Narrative
The observable turn was dominated by intelligence activity (13 of 31 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress.

## Named Operational Context
- Named actors: `Omega-Veil, Sovereign Nexus, Prime Construct, Admiral Selene Arcturus, Captain Alric Tann`
- Named organizations: `Prime Construct Polity, Galactic Union, Interceptor Squads, Office of Strategic Diplomacy, Tactical Enforcement Officers`
- Named locations: `GU-CORE-01, GU-FRONT-01, GU-LOG-01`
- Mobile assets: `Nemesis Prime, G.U.S. Judicator Prime, G.U.S. Umbra Stalker, G.U.S. Iron Vow, G.U.S. Resolute Bastion`
- Logistics hotspots: `GU-FRONT-01, GU-LOG-01`
- Pressure hotspots: `GU-FRONT-01`

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 201: population accounted for 9/31 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=9 intelligence=13 rebellion=9 technology=0 | event_type_counts POPULATION_MIGRATION=6 REFUGEE_CRISIS=3`
- Event refs: `EVT_0201_population_001_11dd80e573 (sha256:11dd80e5737fc82ba84abcd31cd5f2846abf468498980911e5f9d6db3ced337c) | EVT_0201_population_002_d1f12a8457 (sha256:d1f12a8457375c608b20412de6889187f64c55e4803ab2715a318418199dff58) | EVT_0201_population_003_91e3e26fb9 (sha256:91e3e26fb997b76e806af5f586bd26fc2289faacca7f47d6ad6c387b3653b4c5) | EVT_0201_population_004_0e269c096a (sha256:0e269c096a423db5fbfb3ce194529f1fc5bacd2849248d333872dcec3c0c8996) | EVT_0201_population_005_af57c32309 (sha256:af57c323097e1cd1ed5ff6ce30b07f29e00be627045e1ab7d10748ed55600604)`
- Falsifier: `This claim is false if recomputing turn 201 from ledger checkpoint sha256:162b30564012d5f9f4802844ec57d88102193d2ba1dace7faf69c50ea6cb6867 yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, galactic_union, kaelar_orders, separatist_confed.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.420, galactic_union territory=0.800 support=0.408, kaelar_orders territory=0.800 support=0.424, separatist_confed territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=4 STATE_FRAGMENTATION=4`
- Event refs: `EVT_0201_rebellion_007_651fe383ad (sha256:651fe383adca74029c7710992321e5f03dc3429320e0cc35dc0854c76623224a) | EVT_0201_rebellion_005_f17e3cb95b (sha256:f17e3cb95bc6a3731a4937110099791f29cd1af72afd6c62c039ad904922b6fe) | EVT_0201_rebellion_003_fc30bfcb2d (sha256:fc30bfcb2d0a7f430eb48bcb4fd2276fd896750ff469a16d3b4568edfce769ea) | EVT_0201_rebellion_001_ac342d3496 (sha256:ac342d349606367408a7d2318d30dc59347b1b6e3356984aefcdf8d9cd1b198a) | EVT_0201_rebellion_008_02ce737946 (sha256:02ce737946c21d7fb43e8f4ccf8e28407ad2d184d559efbaead9b5daa28aad3c)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 10 compromise events touching 8 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=13 | defending_factions=ai_warlord, crimson_pact, pmc_syndicate, separatist_confed, tharaxian_nomads, velar_imperium, vorran_clans, zyphari_compact | event_type_counts INTELLIGENCE_COMPROMISE=10 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0201_intelligence_009_f88394994f (sha256:f88394994f36f03c77cd3276a2df3ff15af1dfb76d65558dadb8afe41aa4ffc8) | EVT_0201_intelligence_003_a34399d705 (sha256:a34399d7054b88a132bc83f7f154a9757972d128ffaa02713e4ecceab2f0a175) | EVT_0201_intelligence_008_c7d04f7557 (sha256:c7d04f7557d5954f7d400bbdc3e55ef2ea33f3dcd355f90c3128483c4cf76987) | EVT_0201_intelligence_005_3f5e3bf49d (sha256:3f5e3bf49d0cee54a5881863808e8a9896e08b043427d19f177c051bf748477c) | EVT_0201_intelligence_010_eda2e4242d (sha256:eda2e4242dac14ae917f2cccf3b001e5c89c6e1dec1255b1f03fd9aa5247ec9f)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`

## Event Spotlights
- `EVT_0201_population_001_11dd80e573` galactic_union refugee stress=0.578 refugee_population=1.513 (type=REFUGEE_CRISIS, payload=sha256:11dd80e5737fc82ba84abcd31cd5f2846abf468498980911e5f9d6db3ced337c)
- `EVT_0201_rebellion_007_651fe383ad` kaelar_orders civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:651fe383adca74029c7710992321e5f03dc3429320e0cc35dc0854c76623224a)
- `EVT_0201_rebellion_005_f17e3cb95b` separatist_confed civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:f17e3cb95bc6a3731a4937110099791f29cd1af72afd6c62c039ad904922b6fe)
- `EVT_0201_rebellion_003_fc30bfcb2d` ai_warlord civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:fc30bfcb2d0a7f430eb48bcb4fd2276fd896750ff469a16d3b4568edfce769ea)
- `EVT_0201_rebellion_001_ac342d3496` galactic_union civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:ac342d349606367408a7d2318d30dc59347b1b6e3356984aefcdf8d9cd1b198a)

## Deterministic Samples
- `EVT_0201_intelligence_006_cdff444196` ai_warlord compromised by outer_colonies ci_strength=0.229 (type=INTELLIGENCE_COMPROMISE, payload=sha256:cdff4441961d23f9013dcd3975f8621971ab2f392ef86983cdfcb031971de569)
- `EVT_0201_rebellion_008_02ce737946` kaelar_orders fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:02ce737946c21d7fb43e8f4ccf8e28407ad2d184d559efbaead9b5daa28aad3c)
- `EVT_0201_rebellion_006_9f6c092695` separatist_confed fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:9f6c0926954ad969312e85ce1e89d81421f5c96c5f01c06b1f0e1b9ca90942ae)

## Drift From Prior Run
- Stability delta: `+0.002288`
- Risk delta: `-0.002307`
- Prior summary: `Turn 200: stability=0.355, risk=0.653, v3_events=40`

## Next Step
- Next automation run should resume from turn `201` and advance one additional turn.
