# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-20T00:38:14.672371-04:00`
- Generated at (UTC): `2026-03-20T04:38:14.672371+00:00`
- Seed: `42`
- Previous turn: `193`
- Current turn: `194`
- Snapshot path: `/sessions/fervent-adoring-mayer/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/sessions/fervent-adoring-mayer/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `7227`
- Ledger checkpoint hash: `sha256:d4c8ac494f3d22f2e87fd4a52aad162673c5ca9db9d0bfc7adbadfa543051756`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/sessions/fervent-adoring-mayer/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260320T043814Z_turn_0194.evidence.json`
- Latest evidence JSON path: `/sessions/fervent-adoring-mayer/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 194: stability=0.352, risk=0.657, v3_events=50`
- Stability index: `0.351580`
- Risk index: `0.656507`
- V3 event count: `50`
- Turn event atoms: `50`

## Component Metrics
- Avg population stability: `0.083961`
- Avg leader legitimacy: `0.301810`
- Avg trust: `0.526603`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `-0.000210`
- 3-turn risk slope: `-0.000246`
- 6-turn stability volatility: `0.002083`
- 6-turn risk volatility: `0.001790`
- 6-turn mean event count: `41.833333`

## Alerts
- [high] RISK_HIGH: `Risk index 0.657 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.352 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 50 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`
- [watch] L2_ACTOR_WATCH__VIREX_TALVAREN: `Lord Marshal Virex Tal'Varen (Velar Imperium) — escalation risk 0.280. Bias: zero_sum_thinking (treats all conflict as inherently competitive; no mutual-gain solution seen). esc_threshold=0.500, risk_tolerance=0.500.`
- [high] L2_ACTOR_HIGH__RHAEGON_TORR_KAI: `Supreme Commander Rhaegon Torr-Kai (Separatist Confederation) — escalation risk 0.380. Bias: sunk_cost_fallacy (committed prior losses raise psychological cost of de-escalation). esc_threshold=0.500, risk_tolerance=0.500.`
- [watch] L2_ACTOR_WATCH__MALRIK_VOSKA: `Supreme War-Chaplain Malrik Voska (Crimson Pact) — escalation risk 0.251. Bias: fear_based_decision_making (may preemptively escalate to forestall perceived imminent threat). esc_threshold=0.500, risk_tolerance=0.500.`
- [watch] L2_ACTOR_WATCH__DRENN_KORVATH: `Resonance Chief Drenn Korvath (Vorran Clans) — escalation risk 0.250. Bias: zero_sum_thinking (treats all conflict as inherently competitive; no mutual-gain solution seen). esc_threshold=0.500, risk_tolerance=0.500.`
- [high] L2_CIVIL_WAR_ACTOR__KAELAR_ORDERS: `Elder Inscriber Thessa Nai-Oruun (Kaelar Monastic Orders) is governing a faction in civil war (1 active civil war insurgency). Leader bias status_quo_bias: strong preference for present state dampens both escalation and de-escalation. Net escalation risk: 0.060.`
- [high] L2_CIVIL_WAR_ACTOR__AI_WARLORD: `Nemesis Core Intelligence (AI-Warlord Collective) is governing a faction in civil war (1 active civil war insurgency). Leader bias hyper_rationalism_bias: analytically weighs odds; willing to withdraw from a losing position. Net escalation risk: 0.141.`
- [high] L2_CIVIL_WAR_ACTOR__GALACTIC_UNION: `Chancellor Zylox Rhaegos (Galactic Union) is governing a faction in civil war (1 active civil war insurgency). Leader bias status_quo_bias: strong preference for present state dampens both escalation and de-escalation. Net escalation risk: 0.060.`
- [high] L2_CIVIL_WAR_ACTOR__SEPARATIST_CONFED: `Supreme Commander Rhaegon Torr-Kai (Separatist Confederation) is governing a faction in civil war (1 active civil war insurgency). Leader bias sunk_cost_fallacy: committed prior losses raise psychological cost of de-escalation. Net escalation risk: 0.380.`
- [watch] L2_BIAS_WATCH__UNION_IMPERIUM_BORDER__VELAR_IMPERIUM: `Conflict union_imperium_border (phase: resolution): Lord Marshal Virex Tal'Varen (Velar Imperium) holds zero_sum_thinking — treats all conflict as inherently competitive; no mutual-gain solution seen (modifier: +0.25).`
- [watch] L2_BIAS_WATCH__SEPARATIST_TENSION__SEPARATIST_CONFED: `Conflict separatist_tension (phase: resolution): Supreme Commander Rhaegon Torr-Kai (Separatist Confederation) holds sunk_cost_fallacy — committed prior losses raise psychological cost of de-escalation (modifier: +0.18).`
- [watch] L2_BIAS_WATCH__CONFLICT_GALACTIC_UNION_CRIMSON_PACT_133__CRIMSON_PACT: `Conflict conflict_galactic_union_crimson_pact_133 (phase: resolution): Supreme War-Chaplain Malrik Voska (Crimson Pact) holds fear_based_decision_making — may preemptively escalate to forestall perceived imminent threat (modifier: +0.22).`
- [high] L2_ESCALATION_PRECONDITION: `Stability 0.352 below 0.40 while 4 high-aggression-bias leader(s) hold power: Lord Marshal Virex Tal'Varen (Velar Imperium, zero_sum_thinking), Supreme Commander Rhaegon Torr-Kai (Separatist Confederation, sunk_cost_fallacy), Supreme War-Chaplain Malrik Voska (Crimson Pact, fear_based_decision_making), Resonance Chief Drenn Korvath (Vorran Clans, zero_sum_thinking). Pre-crisis escalation window open.`

## L2 Narrative
The observable turn was dominated by population activity (20 of 50 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Named Operational Context
- Named actors: `Prime Construct, Omega-Veil, Sovereign Nexus`
- Named organizations: `Prime Construct Polity`
- Named locations: `VEL-BORDER-01, VEL-CORE-01, Vel-Surak, Vel-Surak megacity infrastructure (gravity/atmosphere districts), Velar Crescent (Post‑Imperial Fault Line)`
- Mobile assets: `Nemesis Prime`
- Logistics hotspots: `Vel-Surak, ZY-TRADE-01`
- Pressure hotspots: `Xyphos Prime ruins, Hollow Expanse, Kaelor's Rift, Veil Nebula, Rethos IV`

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 194: population accounted for 20/50 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=20 intelligence=20 rebellion=7 technology=3 | event_type_counts POPULATION_MIGRATION=16 REFUGEE_CRISIS=4`
- Event refs: `EVT_0194_population_001_8c101fd0cc (sha256:8c101fd0cc504ded8840dbe58b2f28051c71a4ea254bdc2bb2b64d88361bd3c1) | EVT_0194_population_002_1d95b25564 (sha256:1d95b25564369db1800766328ff9216d87d303edcf10122b900be2386ee7ff20) | EVT_0194_population_003_16462abf2d (sha256:16462abf2d3ce7e599a594871467829394c14e12aaa24acec8e2ea0b3d920724) | EVT_0194_population_004_2e94cef656 (sha256:2e94cef6563ddc9028ae6071f50913b75a71b6847fd4235d25cda8de81249baf) | EVT_0194_population_005_2c2aa309ba (sha256:2c2aa309baa67cdc0d7a1bfcc26f2f9ce8d8d5ed25a7060c3e74e8d795283da2)`
- Falsifier: `This claim is false if recomputing turn 194 from ledger checkpoint sha256:d4c8ac494f3d22f2e87fd4a52aad162673c5ca9db9d0bfc7adbadfa543051756 yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, galactic_union, kaelar_orders, separatist_confed.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.420, galactic_union territory=0.800 support=0.408, kaelar_orders territory=0.800 support=0.424, separatist_confed territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=2 STATE_FRAGMENTATION=3`
- Event refs: `EVT_0194_rebellion_004_2593ae4997 (sha256:2593ae49970b4ed981d5540187cce34ee5297383cb309efa9cd6c71e1eada579) | EVT_0194_rebellion_002_f03bc5ef35 (sha256:f03bc5ef35316f795f5756bf38fe758e0f82db1adc9c370e9848500e90db4088) | EVT_0194_rebellion_005_50688db44a (sha256:50688db44a95942da40710f38c64ff509e243f9d642389f575d6caee708a6c68) | EVT_0194_rebellion_003_e92d1fffaf (sha256:e92d1fffafe146f3d4c7cf10067f1711eef12c0242e4017da127b1befe8650ac) | EVT_0194_rebellion_001_d9beb1315f (sha256:d9beb1315f2abb59bf728f50faeecaca9542cf07bd1518d433308b73a4c1c924)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 17 compromise events touching 10 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=20 | defending_factions=ai_warlord, crimson_pact, galactic_union, kaelar_orders, outer_colonies, pmc_syndicate, separatist_confed, velar_imperium, vorran_clans, zyphari_compact | event_type_counts INTELLIGENCE_COMPROMISE=17 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0194_intelligence_011_f896c2e4ed (sha256:f896c2e4ed03ca525e52b43c9cdeac51388545b4c542b880b8f9f33587d4564e) | EVT_0194_intelligence_014_0c9d546f55 (sha256:0c9d546f55cafed27eb13fb68667880f45f063eabb4281d0bfd8c8f8c412d207) | EVT_0194_intelligence_009_ce297baea9 (sha256:ce297baea9265ddc49d4afcee0d20f85f71a419632ab816f91f1e0fc9dd919e9) | EVT_0194_intelligence_008_2bc199a4fa (sha256:2bc199a4fad779d8179a8b518539a5db330128d9fbcfa4c4d2cb40f3fc83394f) | EVT_0194_intelligence_002_14a714e9fb (sha256:14a714e9fb07160d64defa230f426cdf0f383f2dda074153f762f3f7fd56bef5)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 3 diffusion events against 47 non-technology events.`
- Evidence: `phase_count technology=3 | event_type_count TECH_DIFFUSION=3`
- Event refs: `EVT_0194_technology_002_11c18d3e06 (sha256:11c18d3e0685981d8155a17b6088e5767da043ad2934a08537ebe35a55e68c49) | EVT_0194_technology_001_16caf55fae (sha256:16caf55faeea6ce1f1be9592c6dda945ca07e5706498e1f730b8b42e56c6951a) | EVT_0194_technology_003_9c94f303ab (sha256:9c94f303abbbdbe57c214459d162aba6d03d3d3961c5a73817a0a55fdd079682)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0194_population_001_8c101fd0cc` galactic_union refugee stress=0.578 refugee_population=1.513 (type=REFUGEE_CRISIS, payload=sha256:8c101fd0cc504ded8840dbe58b2f28051c71a4ea254bdc2bb2b64d88361bd3c1)
- `EVT_0194_rebellion_004_2593ae4997` kaelar_orders civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:2593ae49970b4ed981d5540187cce34ee5297383cb309efa9cd6c71e1eada579)
- `EVT_0194_rebellion_002_f03bc5ef35` ai_warlord civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:f03bc5ef35316f795f5756bf38fe758e0f82db1adc9c370e9848500e90db4088)
- `EVT_0194_rebellion_005_50688db44a` kaelar_orders fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:50688db44a95942da40710f38c64ff509e243f9d642389f575d6caee708a6c68)
- `EVT_0194_rebellion_003_e92d1fffaf` separatist_confed fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:e92d1fffafe146f3d4c7cf10067f1711eef12c0242e4017da127b1befe8650ac)

## Deterministic Samples
- `EVT_0194_population_009_833caa73b2` prime_construct -> velar_imperium migration magnitude=0.0103 (type=POPULATION_MIGRATION, payload=sha256:833caa73b232300f33f97c9be6c329f93de07c66ff92940b1746c733b3ec0d31)
- `EVT_0194_rebellion_002_f03bc5ef35` ai_warlord civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:f03bc5ef35316f795f5756bf38fe758e0f82db1adc9c370e9848500e90db4088)
- `EVT_0194_population_011_a404f44d09` zyphari_compact -> outer_colonies migration magnitude=0.0203 (type=POPULATION_MIGRATION, payload=sha256:a404f44d09592eb1aa20b45a95fe948facedb3a2be31a6848b739e76de3761f4)

## Drift From Prior Run
- Stability delta: `-0.001359`
- Risk delta: `+0.001001`
- Prior summary: `Turn 193: stability=0.353, risk=0.656, v3_events=41`

## Next Step
- Next automation run should resume from turn `194` and advance one additional turn.
