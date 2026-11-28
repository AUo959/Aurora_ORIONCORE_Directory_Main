# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-20T00:39:35.143797-04:00`
- Generated at (UTC): `2026-03-20T04:39:35.143797+00:00`
- Seed: `42`
- Previous turn: `194`
- Current turn: `195`
- Snapshot path: `/sessions/magical-tender-wozniak/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/sessions/magical-tender-wozniak/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `7257`
- Ledger checkpoint hash: `sha256:f70553094ff4c05c5cf0cd521df1e88215084cfadbd69f1a3dcd3bdc1aed227f`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/sessions/magical-tender-wozniak/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260320T043935Z_turn_0195.evidence.json`
- Latest evidence JSON path: `/sessions/magical-tender-wozniak/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 195: stability=0.354, risk=0.655, v3_events=30`
- Stability index: `0.353822`
- Risk index: `0.654673`
- V3 event count: `30`
- Turn event atoms: `30`

## Component Metrics
- Avg population stability: `0.083379`
- Avg leader legitimacy: `0.309952`
- Avg trust: `0.526615`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `0.000411`
- 3-turn risk slope: `-0.000664`
- 6-turn stability volatility: `0.001939`
- 6-turn risk volatility: `0.001819`
- 6-turn mean event count: `39.500000`

## Alerts
- [high] RISK_HIGH: `Risk index 0.655 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.354 is below threshold 0.480.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`
- [watch] L2_ACTOR_WATCH__VIREX_TALVAREN: `Lord Marshal Virex Tal'Varen (Velar Imperium) — escalation risk 0.288. Bias: zero_sum_thinking (treats all conflict as inherently competitive; no mutual-gain solution seen). esc_threshold=0.500, risk_tolerance=0.500.`
- [high] L2_ACTOR_HIGH__RHAEGON_TORR_KAI: `Supreme Commander Rhaegon Torr-Kai (Separatist Confederation) — escalation risk 0.380. Bias: sunk_cost_fallacy (committed prior losses raise psychological cost of de-escalation). esc_threshold=0.500, risk_tolerance=0.500.`
- [watch] L2_ACTOR_WATCH__MALRIK_VOSKA: `Supreme War-Chaplain Malrik Voska (Crimson Pact) — escalation risk 0.250. Bias: fear_based_decision_making (may preemptively escalate to forestall perceived imminent threat). esc_threshold=0.500, risk_tolerance=0.500.`
- [watch] L2_ACTOR_WATCH__DRENN_KORVATH: `Resonance Chief Drenn Korvath (Vorran Clans) — escalation risk 0.250. Bias: zero_sum_thinking (treats all conflict as inherently competitive; no mutual-gain solution seen). esc_threshold=0.500, risk_tolerance=0.500.`
- [high] L2_CIVIL_WAR_ACTOR__GALACTIC_UNION: `Chancellor Zylox Rhaegos (Galactic Union) is governing a faction in civil war (1 active civil war insurgency). Leader bias status_quo_bias: strong preference for present state dampens both escalation and de-escalation. Net escalation risk: 0.070.`
- [high] L2_CIVIL_WAR_ACTOR__KAELAR_ORDERS: `Elder Inscriber Thessa Nai-Oruun (Kaelar Monastic Orders) is governing a faction in civil war (1 active civil war insurgency). Leader bias status_quo_bias: strong preference for present state dampens both escalation and de-escalation. Net escalation risk: 0.060.`
- [high] L2_CIVIL_WAR_ACTOR__SEPARATIST_CONFED: `Supreme Commander Rhaegon Torr-Kai (Separatist Confederation) is governing a faction in civil war (1 active civil war insurgency). Leader bias sunk_cost_fallacy: committed prior losses raise psychological cost of de-escalation. Net escalation risk: 0.380.`
- [high] L2_CIVIL_WAR_ACTOR__AI_WARLORD: `Nemesis Core Intelligence (AI-Warlord Collective) is governing a faction in civil war (1 active civil war insurgency). Leader bias hyper_rationalism_bias: analytically weighs odds; willing to withdraw from a losing position. Net escalation risk: 0.140.`
- [watch] L2_BIAS_WATCH__UNION_IMPERIUM_BORDER__VELAR_IMPERIUM: `Conflict union_imperium_border (phase: resolution): Lord Marshal Virex Tal'Varen (Velar Imperium) holds zero_sum_thinking — treats all conflict as inherently competitive; no mutual-gain solution seen (modifier: +0.25).`
- [watch] L2_BIAS_WATCH__SEPARATIST_TENSION__SEPARATIST_CONFED: `Conflict separatist_tension (phase: resolution): Supreme Commander Rhaegon Torr-Kai (Separatist Confederation) holds sunk_cost_fallacy — committed prior losses raise psychological cost of de-escalation (modifier: +0.18).`
- [watch] L2_BIAS_WATCH__CONFLICT_GALACTIC_UNION_CRIMSON_PACT_133__CRIMSON_PACT: `Conflict conflict_galactic_union_crimson_pact_133 (phase: resolution): Supreme War-Chaplain Malrik Voska (Crimson Pact) holds fear_based_decision_making — may preemptively escalate to forestall perceived imminent threat (modifier: +0.22).`
- [high] L2_ESCALATION_PRECONDITION: `Stability 0.354 below 0.40 while 4 high-aggression-bias leader(s) hold power: Lord Marshal Virex Tal'Varen (Velar Imperium, zero_sum_thinking), Supreme Commander Rhaegon Torr-Kai (Separatist Confederation, sunk_cost_fallacy), Supreme War-Chaplain Malrik Voska (Crimson Pact, fear_based_decision_making), Resonance Chief Drenn Korvath (Vorran Clans, zero_sum_thinking). Pre-crisis escalation window open.`

## L2 Narrative
The observable turn was dominated by intelligence activity (12 of 30 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Named Operational Context
- Named actors: `Prime Construct, Omega-Veil, Sovereign Nexus`
- Named organizations: `Prime Construct Polity`
- Named locations: `VEL-BORDER-01, VEL-CORE-01, Vel-Surak, Vel-Surak megacity infrastructure (gravity/atmosphere districts), Velar Crescent (Post‑Imperial Fault Line)`
- Mobile assets: `Nemesis Prime`
- Logistics hotspots: `Vel-Surak`
- Pressure hotspots: `Xyphos Prime ruins, Hollow Expanse, Kaelor's Rift, Veil Nebula, Rethos IV`

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 195: population accounted for 11/30 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=11 intelligence=12 rebellion=5 technology=2 | event_type_counts POPULATION_MIGRATION=8 REFUGEE_CRISIS=3`
- Event refs: `EVT_0195_population_001_5e35b89b6c (sha256:5e35b89b6ccfd98e90e4bbea0fb7f8d577beacf1bb3a1e2843ba35241ee8b57d) | EVT_0195_population_002_6d5f4769aa (sha256:6d5f4769aa51610aa205033fa60d28ff47b67fea090a555e0dd6b01ada95befb) | EVT_0195_population_003_febd8f3b8e (sha256:febd8f3b8e2563611a009ccf69588ece7a73a54e0927d71a920e4f292febd36c) | EVT_0195_population_010_97c19e9d44 (sha256:97c19e9d4423947279228bece9fe008735a27c0c00f7ce8fac12c357eb320595) | EVT_0195_population_006_434edbd4ec (sha256:434edbd4ecb17f71d6d765260067dfa410a378e1c99e097272032b768e1db13c)`
- Falsifier: `This claim is false if recomputing turn 195 from ledger checkpoint sha256:f70553094ff4c05c5cf0cd521df1e88215084cfadbd69f1a3dcd3bdc1aed227f yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, galactic_union, kaelar_orders, separatist_confed.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.420, galactic_union territory=0.800 support=0.408, kaelar_orders territory=0.800 support=0.424, separatist_confed territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=1 STATE_FRAGMENTATION=2`
- Event refs: `EVT_0195_rebellion_002_f82c29ff43 (sha256:f82c29ff43af35c4f0795276264347407f39bd78f4c24f8b7e9a6388360ebd1d) | EVT_0195_rebellion_003_ee692bdc3d (sha256:ee692bdc3d258f1c1c2300a58271ce0692a8bc3621b313041c45c203788484e9) | EVT_0195_rebellion_001_c9b328a88f (sha256:c9b328a88fbfa5cad1c46909620d40627072b934c5e95ef8630076720b8769c8)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 9 compromise events touching 8 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=12 | defending_factions=ai_warlord, galactic_union, kaelar_orders, pmc_syndicate, tharaxian_nomads, velar_imperium, vorran_clans, zyphari_compact | event_type_counts INTELLIGENCE_COMPROMISE=9 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0195_intelligence_009_817cb751de (sha256:817cb751de024fa6ec0c39121061e52d4b507e465312ff85a0293bea90eed199) | EVT_0195_intelligence_007_a817c34e95 (sha256:a817c34e95823d30ce8a7e9f28be15e9c127340149cbe3a0dd3147c363835f49) | EVT_0195_intelligence_004_35b34c01ab (sha256:35b34c01abc76a64053532d3e238cd1cdcad9153b58d105b90fdee8370702ecd) | EVT_0195_intelligence_002_436ace973b (sha256:436ace973bbb24013f3e1049170a82bef640baa0145242592a8e7607e284a5cc) | EVT_0195_intelligence_006_46cfb8b7b4 (sha256:46cfb8b7b495f4fec99f007b33067c6c94dbf74d46d2c128427b32cad9311a73)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 2 diffusion events against 28 non-technology events.`
- Evidence: `phase_count technology=2 | event_type_count TECH_DIFFUSION=2`
- Event refs: `EVT_0195_technology_001_6e06b241e3 (sha256:6e06b241e375d199dad8d4b9f38c57424016b3d319d4459ca64d2d0c73edc5c5) | EVT_0195_technology_002_9d7f242452 (sha256:9d7f24245286973ca27696721432970a8fd96ec17de64a0369b97786ee803c5e)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0195_population_001_5e35b89b6c` galactic_union refugee stress=0.578 refugee_population=1.513 (type=REFUGEE_CRISIS, payload=sha256:5e35b89b6ccfd98e90e4bbea0fb7f8d577beacf1bb3a1e2843ba35241ee8b57d)
- `EVT_0195_rebellion_002_f82c29ff43` separatist_confed civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:f82c29ff43af35c4f0795276264347407f39bd78f4c24f8b7e9a6388360ebd1d)
- `EVT_0195_rebellion_003_ee692bdc3d` separatist_confed fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:ee692bdc3d258f1c1c2300a58271ce0692a8bc3621b313041c45c203788484e9)
- `EVT_0195_rebellion_001_c9b328a88f` galactic_union fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:c9b328a88fbfa5cad1c46909620d40627072b934c5e95ef8630076720b8769c8)
- `EVT_0195_intelligence_009_817cb751de` pmc_syndicate compromised by ai_warlord ci_strength=0.216 (type=INTELLIGENCE_COMPROMISE, payload=sha256:817cb751de024fa6ec0c39121061e52d4b507e465312ff85a0293bea90eed199)

## Deterministic Samples
- `EVT_0195_rebellion_001_c9b328a88f` galactic_union fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:c9b328a88fbfa5cad1c46909620d40627072b934c5e95ef8630076720b8769c8)
- `EVT_0195_technology_001_6e06b241e3` prime_construct -> pmc_syndicate biotech amount=0.0116 (type=TECH_DIFFUSION, payload=sha256:6e06b241e375d199dad8d4b9f38c57424016b3d319d4459ca64d2d0c73edc5c5)
- `EVT_0195_intelligence_006_46cfb8b7b4` kaelar_orders compromised by zyphari_compact ci_strength=0.218 (type=INTELLIGENCE_COMPROMISE, payload=sha256:46cfb8b7b495f4fec99f007b33067c6c94dbf74d46d2c128427b32cad9311a73)

## Drift From Prior Run
- Stability delta: `+0.002242`
- Risk delta: `-0.001835`
- Prior summary: `Turn 194: stability=0.352, risk=0.657, v3_events=50`

## Next Step
- Next automation run should resume from turn `195` and advance one additional turn.
