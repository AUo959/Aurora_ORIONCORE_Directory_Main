# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-20T23:05:33.967672-04:00`
- Generated at (UTC): `2026-03-21T03:05:33.967672+00:00`
- Seed: `42`
- Previous turn: `107`
- Current turn: `108`
- Snapshot path: `/sessions/upbeat-tender-dijkstra/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/sessions/upbeat-tender-dijkstra/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `3851`
- Ledger checkpoint hash: `sha256:b9b4ff9ed7b25173f12a2f2ae1318a408b556bca8c1b8a628c5e3f96b0db80eb`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/sessions/upbeat-tender-dijkstra/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260321T030533Z_turn_0108.evidence.json`
- Latest evidence JSON path: `/sessions/upbeat-tender-dijkstra/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 108: stability=0.356, risk=0.653, v3_events=36`
- Stability index: `0.355661`
- Risk index: `0.653133`
- V3 event count: `36`
- Turn event atoms: `36`

## Component Metrics
- Avg population stability: `0.084204`
- Avg leader legitimacy: `0.311048`
- Avg trust: `0.531500`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `-0.001170`
- 3-turn risk slope: `0.001067`
- 6-turn stability volatility: `0.001546`
- 6-turn risk volatility: `0.001516`
- 6-turn mean event count: `37.000000`

## Alerts
- [high] RISK_HIGH: `Risk index 0.653 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.356 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 36 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`
- [watch] L2_ACTOR_WATCH__VIREX_TALVAREN: `Lord Marshal Virex Tal'Varen (Velar Imperium) — escalation risk 0.280. Bias: zero_sum_thinking (treats all conflict as inherently competitive; no mutual-gain solution seen). esc_threshold=0.500, risk_tolerance=0.500.`
- [high] L2_ACTOR_HIGH__RHAEGON_TORR_KAI: `Supreme Commander Rhaegon Torr-Kai (Separatist Confederation) — escalation risk 0.380. Bias: sunk_cost_fallacy (committed prior losses raise psychological cost of de-escalation). esc_threshold=0.500, risk_tolerance=0.500.`
- [watch] L2_ACTOR_WATCH__MALRIK_VOSKA: `Supreme War-Chaplain Malrik Voska (Crimson Pact) — escalation risk 0.220. Bias: fear_based_decision_making (may preemptively escalate to forestall perceived imminent threat). esc_threshold=0.500, risk_tolerance=0.500.`
- [watch] L2_ACTOR_WATCH__DRENN_KORVATH: `Resonance Chief Drenn Korvath (Vorran Clans) — escalation risk 0.250. Bias: zero_sum_thinking (treats all conflict as inherently competitive; no mutual-gain solution seen). esc_threshold=0.500, risk_tolerance=0.500.`
- [high] L2_CIVIL_WAR_ACTOR__GALACTIC_UNION: `Chancellor Zylox Rhaegos (Galactic Union) is governing a faction in civil war (1 active civil war insurgency). Leader bias status_quo_bias: strong preference for present state dampens both escalation and de-escalation. Net escalation risk: 0.060.`
- [high] L2_CIVIL_WAR_ACTOR__AI_WARLORD: `Nemesis Core Intelligence (AI-Warlord Collective) is governing a faction in civil war (1 active civil war insurgency). Leader bias hyper_rationalism_bias: analytically weighs odds; willing to withdraw from a losing position. Net escalation risk: 0.140.`
- [high] L2_CIVIL_WAR_ACTOR__SEPARATIST_CONFED: `Supreme Commander Rhaegon Torr-Kai (Separatist Confederation) is governing a faction in civil war (1 active civil war insurgency). Leader bias sunk_cost_fallacy: committed prior losses raise psychological cost of de-escalation. Net escalation risk: 0.380.`
- [high] L2_CIVIL_WAR_ACTOR__KAELAR_ORDERS: `Elder Inscriber Thessa Nai-Oruun (Kaelar Monastic Orders) is governing a faction in civil war (1 active civil war insurgency). Leader bias status_quo_bias: strong preference for present state dampens both escalation and de-escalation. Net escalation risk: 0.060.`
- [watch] L2_BIAS_WATCH__UNION_IMPERIUM_BORDER__VELAR_IMPERIUM: `Conflict union_imperium_border (phase: resolution): Lord Marshal Virex Tal'Varen (Velar Imperium) holds zero_sum_thinking — treats all conflict as inherently competitive; no mutual-gain solution seen (modifier: +0.25).`
- [watch] L2_BIAS_WATCH__SEPARATIST_TENSION__SEPARATIST_CONFED: `Conflict separatist_tension (phase: resolution): Supreme Commander Rhaegon Torr-Kai (Separatist Confederation) holds sunk_cost_fallacy — committed prior losses raise psychological cost of de-escalation (modifier: +0.18).`
- [high] L2_ESCALATION_PRECONDITION: `Stability 0.356 below 0.40 while 4 high-aggression-bias leader(s) hold power: Lord Marshal Virex Tal'Varen (Velar Imperium, zero_sum_thinking), Supreme Commander Rhaegon Torr-Kai (Separatist Confederation, sunk_cost_fallacy), Supreme War-Chaplain Malrik Voska (Crimson Pact, fear_based_decision_making), Resonance Chief Drenn Korvath (Vorran Clans, zero_sum_thinking). Pre-crisis escalation window open.`

## L2 Narrative
The observable turn was dominated by population activity (14 of 36 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Named Operational Context
- Named actors: `Omega-Veil, Sovereign Nexus, Prime Construct`
- Named organizations: `Prime Construct Polity`
- Named locations: `none`
- Mobile assets: `Nemesis Prime, Khar'Thyrix`
- Logistics hotspots: `Vel-Surak, Rethos IV, Union Gradient Frontier, GU-FRONT-01, Dyson Sphere Frontier`
- Pressure hotspots: `Xyphos Prime ruins, Hollow Expanse, Kaelor's Rift, Veil Nebula, Rethos IV`

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 108: population accounted for 14/36 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=14 intelligence=13 rebellion=7 technology=2 | event_type_counts POPULATION_MIGRATION=13 REFUGEE_CRISIS=1`
- Event refs: `EVT_0108_population_001_310000a458 (sha256:310000a45829e1ab7d900ec9f897a957a5da26709488420dad7ffe6027dbfd5b) | EVT_0108_population_002_18994886d7 (sha256:18994886d7d50e4edb5b100b52673c6715fda1c26630ac6543f44bfff5aa5271) | EVT_0108_population_004_2aca572146 (sha256:2aca572146a48947aac30c28997a8992fea6b3f244b0104c99c4996ea807c2e1) | EVT_0108_population_011_1a80a9ba78 (sha256:1a80a9ba78f4594a74ab77e1d11d581c1cf6122319695f92dde929b1c03d1e4f) | EVT_0108_population_007_ba108ec570 (sha256:ba108ec570756cb37d005da27b7bffa96a9205e619ce91528c730c9352451070)`
- Falsifier: `This claim is false if recomputing turn 108 from ledger checkpoint sha256:b9b4ff9ed7b25173f12a2f2ae1318a408b556bca8c1b8a628c5e3f96b0db80eb yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, galactic_union, kaelar_orders, separatist_confed.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.420, galactic_union territory=0.800 support=0.408, kaelar_orders territory=0.800 support=0.424, separatist_confed territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=3 STATE_FRAGMENTATION=4`
- Event refs: `EVT_0108_rebellion_006_535228e69f (sha256:535228e69f9b02e32c7bf48dcbf31c5298c8d633ef208a10b14b898b080511bb) | EVT_0108_rebellion_003_922688e25f (sha256:922688e25f3ac08c585e672eb0e9ba94c8b72f565235046d24165a2bbcfb5fe8) | EVT_0108_rebellion_001_fb21657a7b (sha256:fb21657a7b96d4597a8c4d082c0070943d8e70d8f835121801c8d8f598db28a0) | EVT_0108_rebellion_007_db6ed3fc8d (sha256:db6ed3fc8d16bf8ba50ad17f088555e805fd010af0bef19f141bd5bea3cd8ee6) | EVT_0108_rebellion_005_45b24b1dbf (sha256:45b24b1dbf2e8f6555feb3efabe9536ed934998fd31ad6d9ddb54c022dc7230c)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 10 compromise events touching 9 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=13 | defending_factions=ai_warlord, elari_ascendancy, outer_colonies, prime_construct, separatist_confed, tharaxian_nomads, velar_imperium, vorran_clans, zyphari_compact | event_type_counts INTELLIGENCE_COMPROMISE=10 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0108_intelligence_004_2ecd75dc7d (sha256:2ecd75dc7d631ec8fb5c972f27c6ae116755402112a04bbda508c744a881a59b) | EVT_0108_intelligence_005_61e4ec23ed (sha256:61e4ec23ed8cf185bb7bf1381970ea701f204816740db88bafffe28196c20dfa) | EVT_0108_intelligence_009_2b27f756c5 (sha256:2b27f756c5a7d2de08a40241a1c0682fe715ec07b9f1d5779f9e34d833661171) | EVT_0108_intelligence_006_05a51aac40 (sha256:05a51aac404de32aa2e521584de9626ff49babdfe8455ab9224effc461dfc80f) | EVT_0108_intelligence_002_02fa357bb4 (sha256:02fa357bb463ed6c004b4dc47a40dd1bcdf4f4fe097888e52598bba2edfbf08f)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 2 diffusion events against 34 non-technology events.`
- Evidence: `phase_count technology=2 | event_type_count TECH_DIFFUSION=2`
- Event refs: `EVT_0108_technology_001_6098822f0e (sha256:6098822f0e2a83e08a022e624b265354e36b53112a8a80756c9a3afcd0d67863) | EVT_0108_technology_002_3270840c6a (sha256:3270840c6ad6891a637b9c27bb2cc4c668f43a1ac97facd93773bf6535e96431)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0108_rebellion_006_535228e69f` kaelar_orders civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:535228e69f9b02e32c7bf48dcbf31c5298c8d633ef208a10b14b898b080511bb)
- `EVT_0108_rebellion_003_922688e25f` ai_warlord civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:922688e25f3ac08c585e672eb0e9ba94c8b72f565235046d24165a2bbcfb5fe8)
- `EVT_0108_rebellion_001_fb21657a7b` galactic_union civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:fb21657a7b96d4597a8c4d082c0070943d8e70d8f835121801c8d8f598db28a0)
- `EVT_0108_population_001_310000a458` galactic_union refugee stress=0.497 refugee_population=0.890 (type=REFUGEE_CRISIS, payload=sha256:310000a45829e1ab7d900ec9f897a957a5da26709488420dad7ffe6027dbfd5b)
- `EVT_0108_rebellion_007_db6ed3fc8d` kaelar_orders fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:db6ed3fc8d16bf8ba50ad17f088555e805fd010af0bef19f141bd5bea3cd8ee6)

## Deterministic Samples
- `EVT_0108_population_004_2aca572146` elari_ascendancy -> outer_colonies migration magnitude=0.0198 (type=POPULATION_MIGRATION, payload=sha256:2aca572146a48947aac30c28997a8992fea6b3f244b0104c99c4996ea807c2e1)
- `EVT_0108_intelligence_002_02fa357bb4` outer_colonies compromised by elari_ascendancy ci_strength=0.217 (type=INTELLIGENCE_COMPROMISE, payload=sha256:02fa357bb463ed6c004b4dc47a40dd1bcdf4f4fe097888e52598bba2edfbf08f)
- `EVT_0108_intelligence_001_0bf13cbb63` velar_imperium compromised by kaelar_orders ci_strength=0.218 (type=INTELLIGENCE_COMPROMISE, payload=sha256:0bf13cbb63560304de5e0c5ba284d78c2eea7c409ab94dc52dc39d845aafe1a7)

## Drift From Prior Run
- Stability delta: `-0.000154`
- Risk delta: `+0.000028`
- Prior summary: `Turn 107: stability=0.356, risk=0.653, v3_events=33`

## Next Step
- Next automation run should resume from turn `108` and advance one additional turn.
