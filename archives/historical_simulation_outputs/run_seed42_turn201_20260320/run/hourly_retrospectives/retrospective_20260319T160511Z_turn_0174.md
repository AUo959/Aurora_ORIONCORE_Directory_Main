# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-19T12:05:11.326048-04:00`
- Generated at (UTC): `2026-03-19T16:05:11.326048+00:00`
- Seed: `42`
- Previous turn: `173`
- Current turn: `174`
- Snapshot path: `/sessions/epic-eager-gauss/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/sessions/epic-eager-gauss/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `6442`
- Ledger checkpoint hash: `sha256:b0a75c715af61cd3dd092e751c96159750dbb514fdfcc135df202cc40c83e833`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/sessions/epic-eager-gauss/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260319T160511Z_turn_0174.evidence.json`
- Latest evidence JSON path: `/sessions/epic-eager-gauss/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 174: stability=0.352, risk=0.657, v3_events=40`
- Stability index: `0.351744`
- Risk index: `0.656636`
- V3 event count: `40`
- Turn event atoms: `40`

## Component Metrics
- Avg population stability: `0.079213`
- Avg leader legitimacy: `0.309048`
- Avg trust: `0.525220`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `0.000372`
- 3-turn risk slope: `-0.000182`
- 6-turn stability volatility: `0.002836`
- 6-turn risk volatility: `0.002881`
- 6-turn mean event count: `40.000000`

## Alerts
- [high] RISK_HIGH: `Risk index 0.657 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.352 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 40 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`

## L2 Narrative
The observable turn was dominated by intelligence activity (16 of 40 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Named Operational Context
- Named actors: `none`
- Named organizations: `none`
- Named locations: `none`
- Mobile assets: `none`
- Logistics hotspots: `none`
- Pressure hotspots: `none`

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 174: population accounted for 14/40 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=14 intelligence=16 rebellion=7 technology=3 | event_type_counts POPULATION_MIGRATION=11 REFUGEE_CRISIS=3`
- Event refs: `EVT_0174_population_001_9c457e81e2 (sha256:9c457e81e29fcdfdaaf502b5d02d22bfee960f907ad9d819df6e7a36a908c790) | EVT_0174_population_003_3792a69963 (sha256:3792a6996312e05c3b93aefd8971231e3d59efc80209399b1c8213164f9b8a3c) | EVT_0174_population_002_ab304e7590 (sha256:ab304e7590fe77c3c603fbeee9655071e1f046a3ed908b26500e83d34650a03f) | EVT_0174_population_004_da83f75e0b (sha256:da83f75e0b41271208153f9cb7c077fd9e9e1ab5b1689ce05f7d398e974bf176) | EVT_0174_population_005_dcc0d6a712 (sha256:dcc0d6a712dcb113659e1b669a1bd4def099b1c1ac9587116799288756b6c35a)`
- Falsifier: `This claim is false if recomputing turn 174 from ledger checkpoint sha256:b0a75c715af61cd3dd092e751c96159750dbb514fdfcc135df202cc40c83e833 yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, galactic_union, kaelar_orders, separatist_confed.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.420, galactic_union territory=0.800 support=0.408, kaelar_orders territory=0.800 support=0.424, separatist_confed territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=3 STATE_FRAGMENTATION=4`
- Event refs: `EVT_0174_rebellion_006_1a51ff867c (sha256:1a51ff867c0273ad342e90d5569da2253d82752fca25a2f428115bcbeebf304c) | EVT_0174_rebellion_004_3e458c97d9 (sha256:3e458c97d94f4f18d06b29ee9e83e7a4fc680c2d06f42028e97d6a961c300cc3) | EVT_0174_rebellion_002_dd578bf678 (sha256:dd578bf678ab23f3f7806a877a9608bae92bf9793bf4154b1003fc5fd557088d) | EVT_0174_rebellion_007_86302f8b07 (sha256:86302f8b075274c2c2e9749e42f7356d1d9ae73b6d9abbc2006716849f1fe00e) | EVT_0174_rebellion_005_c03bd9d420 (sha256:c03bd9d42059000172ec6ad293354b70656bda31371da50213bdf7965e8cdb40)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 13 compromise events touching 8 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=16 | defending_factions=ai_warlord, crimson_pact, kaelar_orders, outer_colonies, pmc_syndicate, prime_construct, separatist_confed, zyphari_compact | event_type_counts INTELLIGENCE_COMPROMISE=13 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0174_intelligence_013_661255bf43 (sha256:661255bf43a1763552b1e2b865c59798f6ae9cb22ee84afb9f78063c6d844b95) | EVT_0174_intelligence_006_b37f505cd8 (sha256:b37f505cd86388844103b2cd4d4f3d505cf033a94a813c8d8d48674501d743a9) | EVT_0174_intelligence_001_43cfc79be4 (sha256:43cfc79be4eac443f972b825c905ef6e5168e7c0285e08ba91a95a57ff2700de) | EVT_0174_intelligence_011_ade493e3de (sha256:ade493e3de2a89faa9354bd1ddfe9644379cdaf37a465bb6a62ffb2665530104) | EVT_0174_intelligence_007_df1e1a9fb7 (sha256:df1e1a9fb7420a412c06462848eac485ab49fcc6829f4605b877c3a1d831d52a)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 3 diffusion events against 37 non-technology events.`
- Evidence: `phase_count technology=3 | event_type_count TECH_DIFFUSION=3`
- Event refs: `EVT_0174_technology_001_2ced42b5a6 (sha256:2ced42b5a688b43fa78b7308d80830427cd87f92186d57e6b4eea2ec722a07fa) | EVT_0174_technology_002_68febf4741 (sha256:68febf4741d3d5940a8843330314ee49f4f23a40c3761518f82ce547f9e8f340) | EVT_0174_technology_003_7a8308336f (sha256:7a8308336f7f530453010a027d3cdcb2733f239315bcf9f4449fa1254b0ce8f2)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0174_population_001_9c457e81e2` galactic_union refugee stress=0.581 refugee_population=1.513 (type=REFUGEE_CRISIS, payload=sha256:9c457e81e29fcdfdaaf502b5d02d22bfee960f907ad9d819df6e7a36a908c790)
- `EVT_0174_rebellion_006_1a51ff867c` kaelar_orders civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:1a51ff867c0273ad342e90d5569da2253d82752fca25a2f428115bcbeebf304c)
- `EVT_0174_rebellion_004_3e458c97d9` separatist_confed civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:3e458c97d94f4f18d06b29ee9e83e7a4fc680c2d06f42028e97d6a961c300cc3)
- `EVT_0174_rebellion_002_dd578bf678` ai_warlord civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:dd578bf678ab23f3f7806a877a9608bae92bf9793bf4154b1003fc5fd557088d)
- `EVT_0174_rebellion_007_86302f8b07` kaelar_orders fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:86302f8b075274c2c2e9749e42f7356d1d9ae73b6d9abbc2006716849f1fe00e)

## Deterministic Samples
- `EVT_0174_population_004_da83f75e0b` velar_imperium -> galactic_union migration magnitude=0.0297 (type=POPULATION_MIGRATION, payload=sha256:da83f75e0b41271208153f9cb7c077fd9e9e1ab5b1689ce05f7d398e974bf176)
- `EVT_0174_rebellion_005_c03bd9d420` separatist_confed fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:c03bd9d42059000172ec6ad293354b70656bda31371da50213bdf7965e8cdb40)
- `EVT_0174_intelligence_008_68a1067d1f` ai_warlord compromised by outer_colonies ci_strength=0.229 (type=INTELLIGENCE_COMPROMISE, payload=sha256:68a1067d1f444424d35ef7d4bbd66f3620d5eef067e1b7d8561fc3bf6f687873)

## Drift From Prior Run
- Stability delta: `+0.000608`
- Risk delta: `-0.000476`
- Prior summary: `Turn 173: stability=0.351, risk=0.657, v3_events=36`

## Next Step
- Next automation run should resume from turn `174` and advance one additional turn.
