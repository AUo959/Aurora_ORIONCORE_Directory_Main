# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-20T20:06:39.774315-04:00`
- Generated at (UTC): `2026-03-21T00:06:39.774315+00:00`
- Seed: `42`
- Previous turn: `104`
- Current turn: `105`
- Snapshot path: `/sessions/hopeful-tender-lamport/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/sessions/hopeful-tender-lamport/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `3738`
- Ledger checkpoint hash: `sha256:52cd17da2c9121619bbf113cf49ceab609405da39ce71f937d9b9fda19c9b2a7`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/sessions/hopeful-tender-lamport/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260321T000639Z_turn_0105.evidence.json`
- Latest evidence JSON path: `/sessions/hopeful-tender-lamport/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 105: stability=0.360, risk=0.649, v3_events=28`
- Stability index: `0.359784`
- Risk index: `0.648745`
- V3 event count: `28`
- Turn event atoms: `28`

## Component Metrics
- Avg population stability: `0.100544`
- Avg leader legitimacy: `0.305619`
- Avg trust: `0.531633`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `0.000892`
- 3-turn risk slope: `-0.000627`
- 6-turn stability volatility: `0.003406`
- 6-turn risk volatility: `0.009397`
- 6-turn mean event count: `35.666667`

## Alerts
- [high] RISK_HIGH: `Risk index 0.649 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.360 is below threshold 0.480.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`
- [watch] L2_ACTOR_WATCH__VIREX_TALVAREN: `Lord Marshal Virex Tal'Varen (Velar Imperium) — escalation risk 0.280. Bias: zero_sum_thinking (treats all conflict as inherently competitive; no mutual-gain solution seen). esc_threshold=0.500, risk_tolerance=0.500.`
- [high] L2_ACTOR_HIGH__RHAEGON_TORR_KAI: `Supreme Commander Rhaegon Torr-Kai (Separatist Confederation) — escalation risk 0.380. Bias: sunk_cost_fallacy (committed prior losses raise psychological cost of de-escalation). esc_threshold=0.500, risk_tolerance=0.500.`
- [watch] L2_ACTOR_WATCH__MALRIK_VOSKA: `Supreme War-Chaplain Malrik Voska (Crimson Pact) — escalation risk 0.220. Bias: fear_based_decision_making (may preemptively escalate to forestall perceived imminent threat). esc_threshold=0.500, risk_tolerance=0.500.`
- [watch] L2_ACTOR_WATCH__DRENN_KORVATH: `Resonance Chief Drenn Korvath (Vorran Clans) — escalation risk 0.250. Bias: zero_sum_thinking (treats all conflict as inherently competitive; no mutual-gain solution seen). esc_threshold=0.500, risk_tolerance=0.500.`
- [high] L2_CIVIL_WAR_ACTOR__AI_WARLORD: `Nemesis Core Intelligence (AI-Warlord Collective) is governing a faction in civil war (1 active civil war insurgency). Leader bias hyper_rationalism_bias: analytically weighs odds; willing to withdraw from a losing position. Net escalation risk: 0.140.`
- [high] L2_CIVIL_WAR_ACTOR__GALACTIC_UNION: `Chancellor Zylox Rhaegos (Galactic Union) is governing a faction in civil war (1 active civil war insurgency). Leader bias status_quo_bias: strong preference for present state dampens both escalation and de-escalation. Net escalation risk: 0.072.`
- [high] L2_CIVIL_WAR_ACTOR__KAELAR_ORDERS: `Elder Inscriber Thessa Nai-Oruun (Kaelar Monastic Orders) is governing a faction in civil war (1 active civil war insurgency). Leader bias status_quo_bias: strong preference for present state dampens both escalation and de-escalation. Net escalation risk: 0.060.`
- [high] L2_CIVIL_WAR_ACTOR__SEPARATIST_CONFED: `Supreme Commander Rhaegon Torr-Kai (Separatist Confederation) is governing a faction in civil war (1 active civil war insurgency). Leader bias sunk_cost_fallacy: committed prior losses raise psychological cost of de-escalation. Net escalation risk: 0.380.`
- [watch] L2_BIAS_WATCH__UNION_IMPERIUM_BORDER__VELAR_IMPERIUM: `Conflict union_imperium_border (phase: resolution): Lord Marshal Virex Tal'Varen (Velar Imperium) holds zero_sum_thinking — treats all conflict as inherently competitive; no mutual-gain solution seen (modifier: +0.25).`
- [watch] L2_BIAS_WATCH__SEPARATIST_TENSION__SEPARATIST_CONFED: `Conflict separatist_tension (phase: resolution): Supreme Commander Rhaegon Torr-Kai (Separatist Confederation) holds sunk_cost_fallacy — committed prior losses raise psychological cost of de-escalation (modifier: +0.18).`
- [high] L2_ESCALATION_PRECONDITION: `Stability 0.360 below 0.40 while 4 high-aggression-bias leader(s) hold power: Lord Marshal Virex Tal'Varen (Velar Imperium, zero_sum_thinking), Supreme Commander Rhaegon Torr-Kai (Separatist Confederation, sunk_cost_fallacy), Supreme War-Chaplain Malrik Voska (Crimson Pact, fear_based_decision_making), Resonance Chief Drenn Korvath (Vorran Clans, zero_sum_thinking). Pre-crisis escalation window open.`

## L2 Narrative
The observable turn was dominated by population activity (15 of 28 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Named Operational Context
- Named actors: `Prime Construct`
- Named organizations: `Prime Construct Polity`
- Named locations: `ZY-TRADE-01`
- Mobile assets: `none`
- Logistics hotspots: `ZY-TRADE-01`
- Pressure hotspots: `Xyphos Prime ruins, Hollow Expanse, Kaelor's Rift, Veil Nebula, Rethos IV`

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 105: population accounted for 15/28 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=15 intelligence=8 rebellion=4 technology=1 | event_type_counts POPULATION_MIGRATION=13 REFUGEE_CRISIS=2`
- Event refs: `EVT_0105_population_001_c58a228167 (sha256:c58a228167a5a072b253fd856ec460bcd1b27ab016825b9d8c05e0dd2ce03f74) | EVT_0105_population_002_096ba7d274 (sha256:096ba7d274b2644f8aaa8e839d6a50856bc961a1e4075b10c42561cbf82a1fcc) | EVT_0105_population_005_296be7c2f7 (sha256:296be7c2f7c7360929159b01fa5aa3b1c391ad2f8f91fb278fd69769b7443094) | EVT_0105_population_006_63e9bf2767 (sha256:63e9bf27679f8186a2561cd3f7861d60d7e8b2d10924cc7d2fe6c96bf68e0864) | EVT_0105_population_015_2759a7807a (sha256:2759a7807a971bc2964682e12c885d7c04b4b7db8ff82c7e6d83d9bed61d01d2)`
- Falsifier: `This claim is false if recomputing turn 105 from ledger checkpoint sha256:52cd17da2c9121619bbf113cf49ceab609405da39ce71f937d9b9fda19c9b2a7 yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, galactic_union, kaelar_orders, separatist_confed.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.420, galactic_union territory=0.800 support=0.408, kaelar_orders territory=0.800 support=0.424, separatist_confed territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=1 STATE_FRAGMENTATION=3`
- Event refs: `EVT_0105_rebellion_003_98eea1b173 (sha256:98eea1b173e26affd06aeb0889d3c9c30de4f2aca95ff8232b92605691f6289c) | EVT_0105_rebellion_004_f112cff277 (sha256:f112cff27786e5d6e51d47a0a47df971135872f8625b5c2b6b22d7bf83b34cc1) | EVT_0105_rebellion_002_07e81b1327 (sha256:07e81b13271f06bafb3834175d476b64b407f408c0a3c5bd8d5725acb6036517) | EVT_0105_rebellion_001_e3a01411df (sha256:e3a01411df74d08af488ba0c88d2519552d4805beda628a3b1f752af04859714)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 5 compromise events touching 4 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=8 | defending_factions=elari_ascendancy, separatist_confed, vorran_clans, zyphari_compact | event_type_counts INTELLIGENCE_COMPROMISE=5 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0105_intelligence_002_4dde583726 (sha256:4dde58372640a1ff83a24b7abd9e007220afd039039e1dfbb11a36bede2a59e9) | EVT_0105_intelligence_003_3f5df551a1 (sha256:3f5df551a16ff3b12a3d2f7e3f13037eec7a8415155de04a67b8641ec42d482c) | EVT_0105_intelligence_001_f5af9eac80 (sha256:f5af9eac806e9e6887b74534a5c88f4fe299c85e18aaf9d6ce7b28cd2a1d29b6) | EVT_0105_intelligence_005_566e7b0365 (sha256:566e7b03650fd89fc0a188d902e09d8efc72e46191050e2253caf5b752ef0d85) | EVT_0105_intelligence_004_1b1c6e2963 (sha256:1b1c6e29639132e8e20f50557f2d5009f833550bae88086a0ab867abde5342c1)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 1 diffusion events against 27 non-technology events.`
- Evidence: `phase_count technology=1 | event_type_count TECH_DIFFUSION=1`
- Event refs: `EVT_0105_technology_001_8bdaa69a2c (sha256:8bdaa69a2c8070840f6eee7be46b3387c435122b96a9afeaf3d56a6568e7b26f)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0105_rebellion_003_98eea1b173` kaelar_orders civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:98eea1b173e26affd06aeb0889d3c9c30de4f2aca95ff8232b92605691f6289c)
- `EVT_0105_population_001_c58a228167` galactic_union refugee stress=0.496 refugee_population=0.890 (type=REFUGEE_CRISIS, payload=sha256:c58a228167a5a072b253fd856ec460bcd1b27ab016825b9d8c05e0dd2ce03f74)
- `EVT_0105_rebellion_004_f112cff277` kaelar_orders fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:f112cff27786e5d6e51d47a0a47df971135872f8625b5c2b6b22d7bf83b34cc1)
- `EVT_0105_rebellion_002_07e81b1327` separatist_confed fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:07e81b13271f06bafb3834175d476b64b407f408c0a3c5bd8d5725acb6036517)
- `EVT_0105_rebellion_001_e3a01411df` ai_warlord fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:e3a01411df74d08af488ba0c88d2519552d4805beda628a3b1f752af04859714)

## Deterministic Samples
- `EVT_0105_population_009_50e2722ae3` prime_construct -> vorran_clans migration magnitude=0.0055 (type=POPULATION_MIGRATION, payload=sha256:50e2722ae360869859efca79ac2d375eed8919110d49e415756cccd0ef76a18c)
- `EVT_0105_intelligence_003_3f5df551a1` elari_ascendancy compromised by velar_imperium ci_strength=0.217 (type=INTELLIGENCE_COMPROMISE, payload=sha256:3f5df551a16ff3b12a3d2f7e3f13037eec7a8415155de04a67b8641ec42d482c)
- `EVT_0105_population_001_c58a228167` galactic_union refugee stress=0.496 refugee_population=0.890 (type=REFUGEE_CRISIS, payload=sha256:c58a228167a5a072b253fd856ec460bcd1b27ab016825b9d8c05e0dd2ce03f74)

## Drift From Prior Run
- Stability delta: `+0.003976`
- Risk delta: `-0.003650`
- Prior summary: `Turn 104: stability=0.356, risk=0.652, v3_events=42`

## Next Step
- Next automation run should resume from turn `105` and advance one additional turn.
