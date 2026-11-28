# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-20T19:06:53.517013-04:00`
- Generated at (UTC): `2026-03-20T23:06:53.517013+00:00`
- Seed: `42`
- Previous turn: `103`
- Current turn: `104`
- Snapshot path: `/sessions/fervent-beautiful-mayer/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/sessions/fervent-beautiful-mayer/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `3710`
- Ledger checkpoint hash: `sha256:62e0a57f507f1b082dd340c0d646510263a0f92e0474e056b7782e566283cda1`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/sessions/fervent-beautiful-mayer/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260320T230653Z_turn_0104.evidence.json`
- Latest evidence JSON path: `/sessions/fervent-beautiful-mayer/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 104: stability=0.356, risk=0.652, v3_events=42`
- Stability index: `0.355808`
- Risk index: `0.652395`
- V3 event count: `42`
- Turn event atoms: `42`

## Component Metrics
- Avg population stability: `0.094703`
- Avg leader legitimacy: `0.299571`
- Avg trust: `0.531163`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `-0.000096`
- 3-turn risk slope: `-0.000302`
- 6-turn stability volatility: `0.003739`
- 6-turn risk volatility: `0.010293`
- 6-turn mean event count: `37.200000`

## Alerts
- [high] RISK_HIGH: `Risk index 0.652 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.356 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 42 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`
- [medium] RISK_VOLATILE_6: `6-turn risk volatility 0.0103 exceeds 0.0100.`
- [watch] L2_ACTOR_WATCH__VIREX_TALVAREN: `Lord Marshal Virex Tal'Varen (Velar Imperium) — escalation risk 0.285. Bias: zero_sum_thinking (treats all conflict as inherently competitive; no mutual-gain solution seen). esc_threshold=0.500, risk_tolerance=0.500.`
- [high] L2_ACTOR_HIGH__RHAEGON_TORR_KAI: `Supreme Commander Rhaegon Torr-Kai (Separatist Confederation) — escalation risk 0.383. Bias: sunk_cost_fallacy (committed prior losses raise psychological cost of de-escalation). esc_threshold=0.500, risk_tolerance=0.500.`
- [watch] L2_ACTOR_WATCH__MALRIK_VOSKA: `Supreme War-Chaplain Malrik Voska (Crimson Pact) — escalation risk 0.220. Bias: fear_based_decision_making (may preemptively escalate to forestall perceived imminent threat). esc_threshold=0.500, risk_tolerance=0.500.`
- [watch] L2_ACTOR_WATCH__DRENN_KORVATH: `Resonance Chief Drenn Korvath (Vorran Clans) — escalation risk 0.250. Bias: zero_sum_thinking (treats all conflict as inherently competitive; no mutual-gain solution seen). esc_threshold=0.500, risk_tolerance=0.500.`
- [high] L2_CIVIL_WAR_ACTOR__KAELAR_ORDERS: `Elder Inscriber Thessa Nai-Oruun (Kaelar Monastic Orders) is governing a faction in civil war (1 active civil war insurgency). Leader bias status_quo_bias: strong preference for present state dampens both escalation and de-escalation. Net escalation risk: 0.060.`
- [high] L2_CIVIL_WAR_ACTOR__AI_WARLORD: `Nemesis Core Intelligence (AI-Warlord Collective) is governing a faction in civil war (1 active civil war insurgency). Leader bias hyper_rationalism_bias: analytically weighs odds; willing to withdraw from a losing position. Net escalation risk: 0.140.`
- [high] L2_CIVIL_WAR_ACTOR__GALACTIC_UNION: `Chancellor Zylox Rhaegos (Galactic Union) is governing a faction in civil war (1 active civil war insurgency). Leader bias status_quo_bias: strong preference for present state dampens both escalation and de-escalation. Net escalation risk: 0.060.`
- [high] L2_CIVIL_WAR_ACTOR__SEPARATIST_CONFED: `Supreme Commander Rhaegon Torr-Kai (Separatist Confederation) is governing a faction in civil war (1 active civil war insurgency). Leader bias sunk_cost_fallacy: committed prior losses raise psychological cost of de-escalation. Net escalation risk: 0.383.`
- [watch] L2_BIAS_WATCH__UNION_IMPERIUM_BORDER__VELAR_IMPERIUM: `Conflict union_imperium_border (phase: resolution): Lord Marshal Virex Tal'Varen (Velar Imperium) holds zero_sum_thinking — treats all conflict as inherently competitive; no mutual-gain solution seen (modifier: +0.25).`
- [watch] L2_BIAS_WATCH__SEPARATIST_TENSION__SEPARATIST_CONFED: `Conflict separatist_tension (phase: resolution): Supreme Commander Rhaegon Torr-Kai (Separatist Confederation) holds sunk_cost_fallacy — committed prior losses raise psychological cost of de-escalation (modifier: +0.18).`
- [high] L2_ESCALATION_PRECONDITION: `Stability 0.356 below 0.40 while 4 high-aggression-bias leader(s) hold power: Lord Marshal Virex Tal'Varen (Velar Imperium, zero_sum_thinking), Supreme Commander Rhaegon Torr-Kai (Separatist Confederation, sunk_cost_fallacy), Supreme War-Chaplain Malrik Voska (Crimson Pact, fear_based_decision_making), Resonance Chief Drenn Korvath (Vorran Clans, zero_sum_thinking). Pre-crisis escalation window open.`

## L2 Narrative
The observable turn was dominated by intelligence activity (21 of 42 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Named Operational Context
- Named actors: `Omega-Veil, Sovereign Nexus, Prime Construct, Commander Lyra Voss, Darek Voss`
- Named organizations: `Prime Construct Polity`
- Named locations: `VEL-BORDER-01, VEL-CORE-01, Vel-Surak, Vel-Surak megacity infrastructure (gravity/atmosphere districts), Velar Crescent (Post‑Imperial Fault Line)`
- Mobile assets: `Nemesis Prime`
- Logistics hotspots: `Vel-Surak`
- Pressure hotspots: `Xyphos Prime ruins, Hollow Expanse, Kaelor's Rift, Veil Nebula, Rethos IV`

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 104: population accounted for 13/42 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=13 intelligence=21 rebellion=7 technology=1 | event_type_counts POPULATION_MIGRATION=11 REFUGEE_CRISIS=2`
- Event refs: `EVT_0104_population_001_d906c86d9b (sha256:d906c86d9b3b11354dfebce91b5934f1775cf0104543885993bf1983b08087f0) | EVT_0104_population_002_dcd500d848 (sha256:dcd500d84809bfb0015d245258e889ac596b7352427b9890e40f5d447035881a) | EVT_0104_population_008_2559516023 (sha256:255951602330f41c2d87a58aa3332c7177aacdde7ec0d40dfe2cb6897ff7524f) | EVT_0104_population_005_bbf0790938 (sha256:bbf0790938b67d26b1782bf41ae464a8e0fb6abcc1f4868a7163e7d65ffaf81c) | EVT_0104_population_004_c2625db3fc (sha256:c2625db3fcb4c3444a9cb4d0719b8f12174f2311b62d3f580a9827d33f06fe8b)`
- Falsifier: `This claim is false if recomputing turn 104 from ledger checkpoint sha256:62e0a57f507f1b082dd340c0d646510263a0f92e0474e056b7782e566283cda1 yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, galactic_union, kaelar_orders, separatist_confed.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.420, galactic_union territory=0.800 support=0.408, kaelar_orders territory=0.800 support=0.424, separatist_confed territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=4 STATE_FRAGMENTATION=3`
- Event refs: `EVT_0104_rebellion_007_f0f6405aed (sha256:f0f6405aede2047c07fa0ee72c30ea2453f5e500acb2c0f7bf37ab063d880963) | EVT_0104_rebellion_005_a27b10a8ab (sha256:a27b10a8ab877b60344481f37ceb4d37cb9f3050bcd1fc7abbab343ca43cb8aa) | EVT_0104_rebellion_003_30edb0631d (sha256:30edb0631da2b7fb4b039fe2eff057284396d5ff6bd64b6ec9fa626475a33a7d) | EVT_0104_rebellion_001_ff05fde30a (sha256:ff05fde30a171ce4eaf4027ac5bc285a1aacb4670eb449e02cbf3f7754b86c33) | EVT_0104_rebellion_006_3777ed0566 (sha256:3777ed0566d04afcc65778da6bc223c36d23cc97f297904ab33b6af263a01683)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 18 compromise events touching 11 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=21 | defending_factions=ai_warlord, crimson_pact, elari_ascendancy, kaelar_orders, outer_colonies, pmc_syndicate, prime_construct, separatist_confed, tharaxian_nomads, velar_imperium, vorran_clans | event_type_counts INTELLIGENCE_COMPROMISE=18 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0104_intelligence_012_9873fb0443 (sha256:9873fb04431edc62ff684d3e9bb31d43c8dfb702c9033aea5a4b1b8130bfba5a) | EVT_0104_intelligence_003_4773ba2ff7 (sha256:4773ba2ff775a6b30267de4124f5c3b3628b4498539cf4b3b3279e3f8f0118cd) | EVT_0104_intelligence_018_4170a9ad40 (sha256:4170a9ad408d91762d280699cde149971a3929152e63d3229c178abe219dd66f) | EVT_0104_intelligence_016_bbd2be67c8 (sha256:bbd2be67c8e6da85b3f0aa5e325fb86dcce208e23de9c6da5c3b4182e179221a) | EVT_0104_intelligence_015_a07e2e2ac5 (sha256:a07e2e2ac59948dfaa652684005f1348b75ffd937a12d9f927aeae54c6e53e5e)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 1 diffusion events against 41 non-technology events.`
- Evidence: `phase_count technology=1 | event_type_count TECH_DIFFUSION=1`
- Event refs: `EVT_0104_technology_001_08796347e9 (sha256:08796347e9e1aab80ff5b6502d865a50578af31e712b4da4e7362506be402ea9)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0104_rebellion_007_f0f6405aed` kaelar_orders civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:f0f6405aede2047c07fa0ee72c30ea2453f5e500acb2c0f7bf37ab063d880963)
- `EVT_0104_rebellion_005_a27b10a8ab` separatist_confed civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:a27b10a8ab877b60344481f37ceb4d37cb9f3050bcd1fc7abbab343ca43cb8aa)
- `EVT_0104_rebellion_003_30edb0631d` ai_warlord civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:30edb0631da2b7fb4b039fe2eff057284396d5ff6bd64b6ec9fa626475a33a7d)
- `EVT_0104_rebellion_001_ff05fde30a` galactic_union civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:ff05fde30a171ce4eaf4027ac5bc285a1aacb4670eb449e02cbf3f7754b86c33)
- `EVT_0104_population_001_d906c86d9b` galactic_union refugee stress=0.496 refugee_population=0.890 (type=REFUGEE_CRISIS, payload=sha256:d906c86d9b3b11354dfebce91b5934f1775cf0104543885993bf1983b08087f0)

## Deterministic Samples
- `EVT_0104_population_008_2559516023` separatist_confed -> elari_ascendancy migration magnitude=0.0145 (type=POPULATION_MIGRATION, payload=sha256:255951602330f41c2d87a58aa3332c7177aacdde7ec0d40dfe2cb6897ff7524f)
- `EVT_0104_rebellion_002_9bd3688f7e` galactic_union fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:9bd3688f7e3b8917a31863b15100c2a96ffad3faae7404803ece3ad2cdc6161d)
- `EVT_0104_intelligence_011_2d45bb7424` prime_construct compromised by tharaxian_nomads ci_strength=0.218 (type=INTELLIGENCE_COMPROMISE, payload=sha256:2d45bb74247140e18319138e2ac6d9129813bd9ae3d58928a3964b08df3dcb70)

## Drift From Prior Run
- Stability delta: `-0.002021`
- Risk delta: `+0.002008`
- Prior summary: `Turn 103: stability=0.358, risk=0.650, v3_events=39`

## Next Step
- Next automation run should resume from turn `104` and advance one additional turn.
