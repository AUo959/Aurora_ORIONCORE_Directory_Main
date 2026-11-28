# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-20T00:20:14.535784-04:00`
- Generated at (UTC): `2026-03-20T04:20:14.535784+00:00`
- Seed: `42`
- Previous turn: `188`
- Current turn: `189`
- Snapshot path: `/sessions/eloquent-ecstatic-carson/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/sessions/eloquent-ecstatic-carson/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `7020`
- Ledger checkpoint hash: `sha256:5d752e1f6f670cf942bb6ba7a267c2778827b346ec9a14e1749a64415543c04b`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/sessions/eloquent-ecstatic-carson/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260320T042014Z_turn_0189.evidence.json`
- Latest evidence JSON path: `/sessions/eloquent-ecstatic-carson/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 189: stability=0.351, risk=0.657, v3_events=44`
- Stability index: `0.351096`
- Risk index: `0.657219`
- V3 event count: `44`
- Turn event atoms: `44`

## Component Metrics
- Avg population stability: `0.078563`
- Avg leader legitimacy: `0.307095`
- Avg trust: `0.525882`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `-0.003452`
- 3-turn risk slope: `0.003610`
- 6-turn stability volatility: `0.002953`
- 6-turn risk volatility: `0.002862`
- 6-turn mean event count: `38.833333`

## Alerts
- [high] RISK_HIGH: `Risk index 0.657 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.351 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 44 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`
- [medium] RISK_UPTREND_3: `3-turn risk slope +0.0036 exceeds +0.0025.`
- [medium] STABILITY_DOWNTREND_3: `3-turn stability slope -0.0035 is below -0.0025.`
- [watch] L2_ACTOR_WATCH__VIREX_TALVAREN: `Lord Marshal Virex Tal'Varen (Velar Imperium) — escalation risk 0.292. Bias: zero_sum_thinking (treats all conflict as inherently competitive; no mutual-gain solution seen). esc_threshold=0.500, risk_tolerance=0.500.`
- [high] L2_ACTOR_HIGH__RHAEGON_TORR_KAI: `Supreme Commander Rhaegon Torr-Kai (Separatist Confederation) — escalation risk 0.380. Bias: sunk_cost_fallacy (committed prior losses raise psychological cost of de-escalation). esc_threshold=0.500, risk_tolerance=0.500.`
- [watch] L2_ACTOR_WATCH__MALRIK_VOSKA: `Supreme War-Chaplain Malrik Voska (Crimson Pact) — escalation risk 0.254. Bias: fear_based_decision_making (may preemptively escalate to forestall perceived imminent threat). esc_threshold=0.500, risk_tolerance=0.500.`
- [watch] L2_ACTOR_WATCH__DRENN_KORVATH: `Resonance Chief Drenn Korvath (Vorran Clans) — escalation risk 0.250. Bias: zero_sum_thinking (treats all conflict as inherently competitive; no mutual-gain solution seen). esc_threshold=0.500, risk_tolerance=0.500.`
- [high] L2_CIVIL_WAR_ACTOR__GALACTIC_UNION: `Chancellor Zylox Rhaegos (Galactic Union) is governing a faction in civil war (1 active civil war insurgency). Leader bias status_quo_bias: strong preference for present state dampens both escalation and de-escalation. Net escalation risk: 0.060.`
- [high] L2_CIVIL_WAR_ACTOR__AI_WARLORD: `Nemesis Core Intelligence (AI-Warlord Collective) is governing a faction in civil war (1 active civil war insurgency). Leader bias hyper_rationalism_bias: analytically weighs odds; willing to withdraw from a losing position. Net escalation risk: 0.146.`
- [high] L2_CIVIL_WAR_ACTOR__SEPARATIST_CONFED: `Supreme Commander Rhaegon Torr-Kai (Separatist Confederation) is governing a faction in civil war (1 active civil war insurgency). Leader bias sunk_cost_fallacy: committed prior losses raise psychological cost of de-escalation. Net escalation risk: 0.380.`
- [high] L2_CIVIL_WAR_ACTOR__KAELAR_ORDERS: `Elder Inscriber Thessa Nai-Oruun (Kaelar Monastic Orders) is governing a faction in civil war (1 active civil war insurgency). Leader bias status_quo_bias: strong preference for present state dampens both escalation and de-escalation. Net escalation risk: 0.060.`
- [watch] L2_BIAS_WATCH__UNION_IMPERIUM_BORDER__VELAR_IMPERIUM: `Conflict union_imperium_border (phase: resolution): Lord Marshal Virex Tal'Varen (Velar Imperium) holds zero_sum_thinking — treats all conflict as inherently competitive; no mutual-gain solution seen (modifier: +0.25).`
- [watch] L2_BIAS_WATCH__SEPARATIST_TENSION__SEPARATIST_CONFED: `Conflict separatist_tension (phase: resolution): Supreme Commander Rhaegon Torr-Kai (Separatist Confederation) holds sunk_cost_fallacy — committed prior losses raise psychological cost of de-escalation (modifier: +0.18).`
- [watch] L2_BIAS_WATCH__CONFLICT_GALACTIC_UNION_CRIMSON_PACT_133__CRIMSON_PACT: `Conflict conflict_galactic_union_crimson_pact_133 (phase: resolution): Supreme War-Chaplain Malrik Voska (Crimson Pact) holds fear_based_decision_making — may preemptively escalate to forestall perceived imminent threat (modifier: +0.22).`
- [high] L2_ESCALATION_PRECONDITION: `Stability 0.351 below 0.40 while 4 high-aggression-bias leader(s) hold power: Lord Marshal Virex Tal'Varen (Velar Imperium, zero_sum_thinking), Supreme Commander Rhaegon Torr-Kai (Separatist Confederation, sunk_cost_fallacy), Supreme War-Chaplain Malrik Voska (Crimson Pact, fear_based_decision_making), Resonance Chief Drenn Korvath (Vorran Clans, zero_sum_thinking). Pre-crisis escalation window open.`

## L2 Narrative
The observable turn was dominated by population activity (19 of 44 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Named Operational Context
- Named actors: `Admiral Selene Arcturus, Captain Alric Tann, Chancellor Zylox, Chief Engineer Rhen Kailo, Chief Marshal Vael Saros`
- Named organizations: `Galactic Union, Interceptor Squads, Office of Strategic Diplomacy, Tactical Enforcement Officers, The Black Hand`
- Named locations: `ZY-TRADE-01, GU-CORE-01, GU-FRONT-01, GU-LOG-01`
- Mobile assets: `G.U.S. Judicator Prime, G.U.S. Umbra Stalker, G.U.S. Iron Vow, G.U.S. Resolute Bastion, G.U.S. Ordinance Swift`
- Logistics hotspots: `ZY-TRADE-01, GU-FRONT-01, GU-LOG-01`
- Pressure hotspots: `GU-FRONT-01`

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 189: population accounted for 19/44 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=19 intelligence=14 rebellion=7 technology=4 | event_type_counts POPULATION_MIGRATION=18 REFUGEE_CRISIS=1`
- Event refs: `EVT_0189_population_001_c1cbccbb3b (sha256:c1cbccbb3b2270d1755b7ad0bbca1af75b11d471d9b37127ae4ab8b3dcd17e4f) | EVT_0189_population_002_d6640611f7 (sha256:d6640611f7f6bb27f205e08d305b12ba3d80826250d511567cdb9e5072ff3f2b) | EVT_0189_population_007_f2549d4635 (sha256:f2549d4635b6ee16b0183de7a05491161027ffb3dc8242095a5734ad76f6efbd) | EVT_0189_population_015_dcba2a372b (sha256:dcba2a372ba245232a6f763e2f285c351b53f730290a952e7a2e87aa20ddad81) | EVT_0189_population_012_ae1afebd63 (sha256:ae1afebd6362edc216a329213721953cd457b9f0fe987270a5aca73d42ef2055)`
- Falsifier: `This claim is false if recomputing turn 189 from ledger checkpoint sha256:5d752e1f6f670cf942bb6ba7a267c2778827b346ec9a14e1749a64415543c04b yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, galactic_union, kaelar_orders, separatist_confed.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.420, galactic_union territory=0.800 support=0.408, kaelar_orders territory=0.800 support=0.424, separatist_confed territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=3 STATE_FRAGMENTATION=4`
- Event refs: `EVT_0189_rebellion_006_0f90cc76a5 (sha256:0f90cc76a536039b9283b3b195a73f590016dd839f8e9c28ac6b77aaa7dacce2) | EVT_0189_rebellion_004_cf1824973a (sha256:cf1824973aa8d7f7b5e8a4eaa7f0d0f925894a6e8202ed19fc9ecfb9879be311) | EVT_0189_rebellion_001_0187f2b81c (sha256:0187f2b81c6a6e308df323891b279154da8e12068e869d67223c092b784942b6) | EVT_0189_rebellion_007_3d9a03842c (sha256:3d9a03842c62c2dd278c7d4de126e97430160ac99aab30c101130732d155213c) | EVT_0189_rebellion_005_4fcf93fdd9 (sha256:4fcf93fdd95fe2f5394197445bafa14c98c9a945012608646fe95ec27b77c194)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 11 compromise events touching 7 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=14 | defending_factions=ai_warlord, galactic_union, pmc_syndicate, separatist_confed, velar_imperium, vorran_clans, zyphari_compact | event_type_counts INTELLIGENCE_COMPROMISE=11 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0189_intelligence_003_bc1822e616 (sha256:bc1822e616da33404e02d0ff0b4cac0af85f692b72b6efc4207ecfcb11dda3bf) | EVT_0189_intelligence_002_0a54c99f71 (sha256:0a54c99f71f74418d2ec48f0bd43282b5b62e5163c9c4fd0bed366c9b073aa4c) | EVT_0189_intelligence_011_f01b1c5738 (sha256:f01b1c57384b2a5a63d5a8d15b286e07a4c9d24e765060ebaaeafdd88b93d2ee) | EVT_0189_intelligence_005_e108fc2cd0 (sha256:e108fc2cd0f49e705c2ad3afbf64fbe62224d12c778a10de922f7cc26258854e) | EVT_0189_intelligence_010_7dc4275e4a (sha256:7dc4275e4ad87ce61841235598d2ecc73f29340838dca0ddc560b0f79fccd636)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 4 diffusion events against 40 non-technology events.`
- Evidence: `phase_count technology=4 | event_type_count TECH_DIFFUSION=4`
- Event refs: `EVT_0189_technology_002_4c456b1e49 (sha256:4c456b1e4997c5510b45ce12c7e56043e095723aa369284e1390c21b36c80cf0) | EVT_0189_technology_001_fed4cd4b8a (sha256:fed4cd4b8a7a166970646a4372bb98cfbcd56d79ff796b9a4baecb1ef9d7950c) | EVT_0189_technology_004_5f144a3687 (sha256:5f144a36871de0e12ce2faf5fd26f2df8bca9e81dca01ad795e4201b3ea3793a) | EVT_0189_technology_003_8e04ae786e (sha256:8e04ae786eeb83a9298275572ef3ceff78476869a5e735ce663b42fc8bef7fc7)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0189_population_001_c1cbccbb3b` galactic_union refugee stress=0.578 refugee_population=1.513 (type=REFUGEE_CRISIS, payload=sha256:c1cbccbb3b2270d1755b7ad0bbca1af75b11d471d9b37127ae4ab8b3dcd17e4f)
- `EVT_0189_rebellion_006_0f90cc76a5` kaelar_orders civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:0f90cc76a536039b9283b3b195a73f590016dd839f8e9c28ac6b77aaa7dacce2)
- `EVT_0189_rebellion_004_cf1824973a` separatist_confed civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:cf1824973aa8d7f7b5e8a4eaa7f0d0f925894a6e8202ed19fc9ecfb9879be311)
- `EVT_0189_rebellion_001_0187f2b81c` galactic_union civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:0187f2b81c6a6e308df323891b279154da8e12068e869d67223c092b784942b6)
- `EVT_0189_rebellion_007_3d9a03842c` kaelar_orders fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:3d9a03842c62c2dd278c7d4de126e97430160ac99aab30c101130732d155213c)

## Deterministic Samples
- `EVT_0189_population_011_47a14db36e` separatist_confed -> zyphari_compact migration magnitude=0.0056 (type=POPULATION_MIGRATION, payload=sha256:47a14db36ed9eab0b3f6eafcf37661dd4e576010f61262a7ca6683825046a7b3)
- `EVT_0189_population_009_ae231aaea0` kaelar_orders -> zyphari_compact migration magnitude=0.0057 (type=POPULATION_MIGRATION, payload=sha256:ae231aaea0374a3db53fa5aa25778bee6204ebc43b5bf6fb3e8a00a35b1c54fa)
- `EVT_0189_intelligence_012_59e429e799` velar_imperium surveillance=authoritarian legitimacy_penalty=-0.012 (type=SURVEILLANCE_EXPANSION, payload=sha256:59e429e799b07aae134016cb2ed94ae559ca81564a299e69e8d402d84a8a9d23)

## Drift From Prior Run
- Stability delta: `-0.002995`
- Risk delta: `+0.003062`
- Prior summary: `Turn 188: stability=0.354, risk=0.654, v3_events=41`

## Next Step
- Next automation run should resume from turn `189` and advance one additional turn.
