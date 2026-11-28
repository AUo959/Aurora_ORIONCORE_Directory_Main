# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-18T16:04:42.327207-04:00`
- Generated at (UTC): `2026-03-18T20:04:42.327207+00:00`
- Seed: `42`
- Previous turn: `155`
- Current turn: `156`
- Snapshot path: `/sessions/funny-wizardly-meitner/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/sessions/funny-wizardly-meitner/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `5728`
- Ledger checkpoint hash: `sha256:f045f28c12c0c98e04225bf56532488b63798dbcd9adecc593241df1da032a8d`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/sessions/funny-wizardly-meitner/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260318T200442Z_turn_0156.evidence.json`
- Latest evidence JSON path: `/sessions/funny-wizardly-meitner/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 156: stability=0.354, risk=0.654, v3_events=36`
- Stability index: `0.354228`
- Risk index: `0.654130`
- V3 event count: `36`
- Turn event atoms: `36`

## Component Metrics
- Avg population stability: `0.087105`
- Avg leader legitimacy: `0.305619`
- Avg trust: `0.528224`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `-0.000386`
- 3-turn risk slope: `0.000565`
- 6-turn stability volatility: `0.001521`
- 6-turn risk volatility: `0.001598`
- 6-turn mean event count: `37.500000`

## Alerts
- [high] RISK_HIGH: `Risk index 0.654 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.354 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 36 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`

## L2 Narrative
The observable turn was dominated by intelligence activity (15 of 36 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress.

## Named Operational Context
- Named actors: `none`
- Named organizations: `none`
- Named locations: `none`
- Mobile assets: `none`
- Logistics hotspots: `none`
- Pressure hotspots: `none`

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 156: population accounted for 14/36 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=14 intelligence=15 rebellion=7 technology=0 | event_type_counts POPULATION_MIGRATION=11 REFUGEE_CRISIS=3`
- Event refs: `EVT_0156_population_001_de64154811 (sha256:de64154811a0c860f9bcf829246748a56bd21e7302f63cc05c3e96f0f11e6942) | EVT_0156_population_002_c995b69ebb (sha256:c995b69ebbd444b86e040c3ea64f4109d97b47cc290d2bd26b5621444150a332) | EVT_0156_population_003_a2a6f927f4 (sha256:a2a6f927f47aefb091932382803d719d6cf52f01a9a88c177418e38a28b47e86) | EVT_0156_population_006_a9560519dc (sha256:a9560519dcb5cdc902fb16f4ffb8fbd8ddbed28584de01f456dbeb84765dc67b) | EVT_0156_population_011_dc7e12ceca (sha256:dc7e12ceca42916b21ee3c925fa260502b03bdbae1b3ad85673f6df3e0d517cd)`
- Falsifier: `This claim is false if recomputing turn 156 from ledger checkpoint sha256:f045f28c12c0c98e04225bf56532488b63798dbcd9adecc593241df1da032a8d yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, galactic_union, kaelar_orders, separatist_confed.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.420, galactic_union territory=0.800 support=0.408, kaelar_orders territory=0.800 support=0.424, separatist_confed territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=4 STATE_FRAGMENTATION=2`
- Event refs: `EVT_0156_rebellion_006_4b6f5978e6 (sha256:4b6f5978e6081e0d5467bb61590b5e22e39a441aa94a41684c87246b9ab410c9) | EVT_0156_rebellion_005_edd48c23df (sha256:edd48c23dfa586eb12f91089cda7d00649be6ac05ae57ed42d82324533db190b) | EVT_0156_rebellion_003_3d7f9c5c15 (sha256:3d7f9c5c15a342f99ca937e5d7a95751955cc89a70b70e8e63dff1f104df993c) | EVT_0156_rebellion_001_693bd66349 (sha256:693bd6634935649462066e2bd33eca65ce1287a62c4a2bb7558b6dd496c56d99) | EVT_0156_rebellion_004_b58a85be98 (sha256:b58a85be98294bdc650121c28b0871adc7121a7c7c65868e1d5867bec57f6ac6)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 12 compromise events touching 10 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=15 | defending_factions=crimson_pact, galactic_union, kaelar_orders, outer_colonies, pmc_syndicate, prime_construct, separatist_confed, tharaxian_nomads, velar_imperium, vorran_clans | event_type_counts INTELLIGENCE_COMPROMISE=12 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0156_intelligence_009_c2815a0d02 (sha256:c2815a0d021e90425ebc16918ee7bd4926d28c5ada7b3a575a1afb04b6d08650) | EVT_0156_intelligence_001_e9087bd913 (sha256:e9087bd913b99e61ff7802a2776189bbe43a3b4462cc30fa10859b6a1044a912) | EVT_0156_intelligence_006_f4525a912f (sha256:f4525a912f6cefad84ec20fe631b7f365573710f159f50b497db9cf798973c8b) | EVT_0156_intelligence_011_5339a25414 (sha256:5339a254145ec90cd484051bfbaae35fa3f890aad87e965db3984027e79cbb1e) | EVT_0156_intelligence_002_3d595cb2e1 (sha256:3d595cb2e1eb71a1affc269cf490275021d813dd27db42e0b681abe0e57bb196)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`

## Event Spotlights
- `EVT_0156_population_001_de64154811` galactic_union refugee stress=0.561 refugee_population=1.513 (type=REFUGEE_CRISIS, payload=sha256:de64154811a0c860f9bcf829246748a56bd21e7302f63cc05c3e96f0f11e6942)
- `EVT_0156_rebellion_006_4b6f5978e6` kaelar_orders civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:4b6f5978e6081e0d5467bb61590b5e22e39a441aa94a41684c87246b9ab410c9)
- `EVT_0156_rebellion_005_edd48c23df` separatist_confed civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:edd48c23dfa586eb12f91089cda7d00649be6ac05ae57ed42d82324533db190b)
- `EVT_0156_rebellion_003_3d7f9c5c15` ai_warlord civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:3d7f9c5c15a342f99ca937e5d7a95751955cc89a70b70e8e63dff1f104df993c)
- `EVT_0156_rebellion_001_693bd66349` galactic_union civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:693bd6634935649462066e2bd33eca65ce1287a62c4a2bb7558b6dd496c56d99)

## Deterministic Samples
- `EVT_0156_rebellion_003_3d7f9c5c15` ai_warlord civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:3d7f9c5c15a342f99ca937e5d7a95751955cc89a70b70e8e63dff1f104df993c)
- `EVT_0156_intelligence_015_76cc15ef2a` ai_warlord surveillance=totalitarian legitimacy_penalty=-0.025 (type=SURVEILLANCE_EXPANSION, payload=sha256:76cc15ef2aef201db99773a62102397abc930fc2e7633c5c3df504ab5aeb6ac4)
- `EVT_0156_population_012_7ec1165778` crimson_pact -> vorran_clans migration magnitude=0.0079 (type=POPULATION_MIGRATION, payload=sha256:7ec116577861ef2e6b63a1b5b9690513636afd0dc6790b928cd645ac51aa7829)

## Drift From Prior Run
- Stability delta: `-0.000371`
- Risk delta: `+0.000426`
- Prior summary: `Turn 155: stability=0.355, risk=0.654, v3_events=39`

## Next Step
- Next automation run should resume from turn `156` and advance one additional turn.
