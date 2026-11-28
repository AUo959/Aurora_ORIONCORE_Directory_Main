# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-20T00:34:53.983459-04:00`
- Generated at (UTC): `2026-03-20T04:34:53.983459+00:00`
- Seed: `42`
- Previous turn: `192`
- Current turn: `193`
- Snapshot path: `/sessions/sharp-happy-meitner/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/sessions/sharp-happy-meitner/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `7177`
- Ledger checkpoint hash: `sha256:e201b51fcb6495c7bce870e47373955a7358d81bc8a40bfa15d2114b8736586d`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/sessions/sharp-happy-meitner/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260320T043453Z_turn_0193.evidence.json`
- Latest evidence JSON path: `/sessions/sharp-happy-meitner/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 193: stability=0.353, risk=0.656, v3_events=41`
- Stability index: `0.352938`
- Risk index: `0.655506`
- V3 event count: `41`
- Turn event atoms: `41`

## Component Metrics
- Avg population stability: `0.081699`
- Avg leader legitimacy: `0.309095`
- Avg trust: `0.526460`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `-0.002031`
- 3-turn risk slope: `0.001753`
- 6-turn stability volatility: `0.002082`
- 6-turn risk volatility: `0.001880`
- 6-turn mean event count: `40.333333`

## Alerts
- [high] RISK_HIGH: `Risk index 0.656 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.353 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 41 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`
- [watch] L2_ACTOR_WATCH__VIREX_TALVAREN: `Lord Marshal Virex Tal'Varen (Velar Imperium) — escalation risk 0.280. Bias: zero_sum_thinking (treats all conflict as inherently competitive; no mutual-gain solution seen). esc_threshold=0.500, risk_tolerance=0.500.`
- [high] L2_ACTOR_HIGH__RHAEGON_TORR_KAI: `Supreme Commander Rhaegon Torr-Kai (Separatist Confederation) — escalation risk 0.380. Bias: sunk_cost_fallacy (committed prior losses raise psychological cost of de-escalation). esc_threshold=0.500, risk_tolerance=0.500.`
- [watch] L2_ACTOR_WATCH__MALRIK_VOSKA: `Supreme War-Chaplain Malrik Voska (Crimson Pact) — escalation risk 0.257. Bias: fear_based_decision_making (may preemptively escalate to forestall perceived imminent threat). esc_threshold=0.500, risk_tolerance=0.500.`
- [watch] L2_ACTOR_WATCH__DRENN_KORVATH: `Resonance Chief Drenn Korvath (Vorran Clans) — escalation risk 0.254. Bias: zero_sum_thinking (treats all conflict as inherently competitive; no mutual-gain solution seen). esc_threshold=0.500, risk_tolerance=0.500.`
- [high] L2_CIVIL_WAR_ACTOR__GALACTIC_UNION: `Chancellor Zylox Rhaegos (Galactic Union) is governing a faction in civil war (1 active civil war insurgency). Leader bias status_quo_bias: strong preference for present state dampens both escalation and de-escalation. Net escalation risk: 0.063.`
- [high] L2_CIVIL_WAR_ACTOR__AI_WARLORD: `Nemesis Core Intelligence (AI-Warlord Collective) is governing a faction in civil war (1 active civil war insurgency). Leader bias hyper_rationalism_bias: analytically weighs odds; willing to withdraw from a losing position. Net escalation risk: 0.147.`
- [high] L2_CIVIL_WAR_ACTOR__SEPARATIST_CONFED: `Supreme Commander Rhaegon Torr-Kai (Separatist Confederation) is governing a faction in civil war (1 active civil war insurgency). Leader bias sunk_cost_fallacy: committed prior losses raise psychological cost of de-escalation. Net escalation risk: 0.380.`
- [high] L2_CIVIL_WAR_ACTOR__KAELAR_ORDERS: `Elder Inscriber Thessa Nai-Oruun (Kaelar Monastic Orders) is governing a faction in civil war (1 active civil war insurgency). Leader bias status_quo_bias: strong preference for present state dampens both escalation and de-escalation. Net escalation risk: 0.065.`
- [watch] L2_BIAS_WATCH__UNION_IMPERIUM_BORDER__VELAR_IMPERIUM: `Conflict union_imperium_border (phase: resolution): Lord Marshal Virex Tal'Varen (Velar Imperium) holds zero_sum_thinking — treats all conflict as inherently competitive; no mutual-gain solution seen (modifier: +0.25).`
- [watch] L2_BIAS_WATCH__SEPARATIST_TENSION__SEPARATIST_CONFED: `Conflict separatist_tension (phase: resolution): Supreme Commander Rhaegon Torr-Kai (Separatist Confederation) holds sunk_cost_fallacy — committed prior losses raise psychological cost of de-escalation (modifier: +0.18).`
- [watch] L2_BIAS_WATCH__CONFLICT_GALACTIC_UNION_CRIMSON_PACT_133__CRIMSON_PACT: `Conflict conflict_galactic_union_crimson_pact_133 (phase: resolution): Supreme War-Chaplain Malrik Voska (Crimson Pact) holds fear_based_decision_making — may preemptively escalate to forestall perceived imminent threat (modifier: +0.22).`
- [high] L2_ESCALATION_PRECONDITION: `Stability 0.353 below 0.40 while 4 high-aggression-bias leader(s) hold power: Lord Marshal Virex Tal'Varen (Velar Imperium, zero_sum_thinking), Supreme Commander Rhaegon Torr-Kai (Separatist Confederation, sunk_cost_fallacy), Supreme War-Chaplain Malrik Voska (Crimson Pact, fear_based_decision_making), Resonance Chief Drenn Korvath (Vorran Clans, zero_sum_thinking). Pre-crisis escalation window open.`

## L2 Narrative
The observable turn was dominated by population activity (20 of 41 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Named Operational Context
- Named actors: `Admiral Selene Arcturus, Captain Alric Tann, Chancellor Zylox, Chief Engineer Rhen Kailo, Chief Marshal Vael Saros`
- Named organizations: `Galactic Union, Interceptor Squads, Office of Strategic Diplomacy, Tactical Enforcement Officers, The Black Hand`
- Named locations: `GU-CORE-01, GU-FRONT-01, GU-LOG-01`
- Mobile assets: `G.U.S. Judicator Prime, G.U.S. Umbra Stalker, G.U.S. Iron Vow, G.U.S. Resolute Bastion, G.U.S. Ordinance Swift`
- Logistics hotspots: `GU-FRONT-01, GU-LOG-01`
- Pressure hotspots: `GU-FRONT-01`

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 193: population accounted for 20/41 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=20 intelligence=12 rebellion=8 technology=1 | event_type_counts POPULATION_MIGRATION=17 REFUGEE_CRISIS=3`
- Event refs: `EVT_0193_population_001_7cbf132c86 (sha256:7cbf132c864257003c46061aa6a766be7537dfad43435980aadec3510f7a4f58) | EVT_0193_population_003_f3765b1473 (sha256:f3765b1473c4fa5ba8507790f01ab96770a7e88172f80e278f113c93d994212a) | EVT_0193_population_002_17a018b6d9 (sha256:17a018b6d93b0b07b841d7c59c3d773b1a5f64b39ccb9d416f810215f6df3e2f) | EVT_0193_population_009_a4d7c5ab49 (sha256:a4d7c5ab498a7c41fde0d27083029db32de82193733c44b2043c3682d7c86e18) | EVT_0193_population_011_01266279a8 (sha256:01266279a8e63abf50d50e16ad03b3bb8b110f036a9b07f8c3e68e690576a7c6)`
- Falsifier: `This claim is false if recomputing turn 193 from ledger checkpoint sha256:e201b51fcb6495c7bce870e47373955a7358d81bc8a40bfa15d2114b8736586d yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, galactic_union, kaelar_orders, separatist_confed.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.420, galactic_union territory=0.800 support=0.408, kaelar_orders territory=0.800 support=0.424, separatist_confed territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=3 STATE_FRAGMENTATION=3`
- Event refs: `EVT_0193_rebellion_006_77d03a5aaa (sha256:77d03a5aaae44b15f5b2a2d5c7444fb6554c5857930dcdf98f9f269773e22c56) | EVT_0193_rebellion_003_b05c2d43c4 (sha256:b05c2d43c402e8928f5504b64c9d52f947a1067fe2ad61e57777ce7bf4274c57) | EVT_0193_rebellion_001_25ee5fb473 (sha256:25ee5fb4738bfa9cac1080047a436de4bcb3fdcbf2c2054990093151562be5aa) | EVT_0193_rebellion_005_4219bf3ebe (sha256:4219bf3ebe006c9a536179e04cba8a907f31d8a2d9ffbbf40effc0521082f565) | EVT_0193_rebellion_004_7f3d9dfb17 (sha256:7f3d9dfb17a44d496b45ce83452456e1eebb5fb31bdf4dd0db523881d2953ae9)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 9 compromise events touching 9 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=12 | defending_factions=ai_warlord, crimson_pact, elari_ascendancy, galactic_union, kaelar_orders, prime_construct, separatist_confed, vorran_clans, zyphari_compact | event_type_counts INTELLIGENCE_COMPROMISE=9 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0193_intelligence_004_cc746fb300 (sha256:cc746fb3008e8788ee9a36e3105d62bab37530e3422a8f10b5e21588a6cf84cb) | EVT_0193_intelligence_009_de3cf26b6d (sha256:de3cf26b6d80226b6c94b96b5a9a5c9d046f3f2fb20296864b3fd428e4cdb839) | EVT_0193_intelligence_001_10900064e1 (sha256:10900064e122f1d08eebbfd8f4b485f74f9ba7ecde362feaced05077c1f42a21) | EVT_0193_intelligence_006_dd087af3fd (sha256:dd087af3fd2bcb67af4f05cfdaf692c98e7e6425e3923f5e91b1e3dfe9fb23c5) | EVT_0193_intelligence_003_d043c4d858 (sha256:d043c4d858d9942409cf614fbf046225bfc52835e7c2f0592f37efc415148903)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 1 diffusion events against 40 non-technology events.`
- Evidence: `phase_count technology=1 | event_type_count TECH_DIFFUSION=1`
- Event refs: `EVT_0193_technology_001_afa055ba18 (sha256:afa055ba18cd17c4897c0622141ab5575be5b97ddce0f6bee18e819f5b2c79cf)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0193_population_001_7cbf132c86` galactic_union refugee stress=0.578 refugee_population=1.513 (type=REFUGEE_CRISIS, payload=sha256:7cbf132c864257003c46061aa6a766be7537dfad43435980aadec3510f7a4f58)
- `EVT_0193_rebellion_006_77d03a5aaa` kaelar_orders civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:77d03a5aaae44b15f5b2a2d5c7444fb6554c5857930dcdf98f9f269773e22c56)
- `EVT_0193_rebellion_003_b05c2d43c4` ai_warlord civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:b05c2d43c402e8928f5504b64c9d52f947a1067fe2ad61e57777ce7bf4274c57)
- `EVT_0193_rebellion_001_25ee5fb473` galactic_union civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:25ee5fb4738bfa9cac1080047a436de4bcb3fdcbf2c2054990093151562be5aa)
- `EVT_0193_rebellion_005_4219bf3ebe` separatist_confed fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:4219bf3ebe006c9a536179e04cba8a907f31d8a2d9ffbbf40effc0521082f565)

## Deterministic Samples
- `EVT_0193_population_004_29f190dbd6` ai_warlord -> galactic_union migration magnitude=0.0066 (type=POPULATION_MIGRATION, payload=sha256:29f190dbd6eb2bf7bec8eebe9ac6da46ec7026d596c5fd6d1aaaf19a9181c782)
- `EVT_0193_population_017_4dadaf49a4` pmc_syndicate -> kaelar_orders migration magnitude=0.0143 (type=POPULATION_MIGRATION, payload=sha256:4dadaf49a454fc02698ffdccc2d80eb156ec3bbd54e22b231c299aa1ab43a03b)
- `EVT_0193_rebellion_003_b05c2d43c4` ai_warlord civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:b05c2d43c402e8928f5504b64c9d52f947a1067fe2ad61e57777ce7bf4274c57)

## Drift From Prior Run
- Stability delta: `+0.001079`
- Risk delta: `-0.001045`
- Prior summary: `Turn 192: stability=0.352, risk=0.657, v3_events=40`

## Next Step
- Next automation run should resume from turn `193` and advance one additional turn.
