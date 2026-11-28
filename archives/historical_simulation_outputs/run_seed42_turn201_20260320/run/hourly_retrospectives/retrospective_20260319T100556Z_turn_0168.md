# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-19T06:05:56.583145-04:00`
- Generated at (UTC): `2026-03-19T10:05:56.583145+00:00`
- Seed: `42`
- Previous turn: `167`
- Current turn: `168`
- Snapshot path: `/sessions/optimistic-focused-wright/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/sessions/optimistic-focused-wright/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `6202`
- Ledger checkpoint hash: `sha256:2864567855f8730347b295d2f78b606b972291f8b8966a4539edc3d9794018a6`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/sessions/optimistic-focused-wright/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260319T100556Z_turn_0168.evidence.json`
- Latest evidence JSON path: `/sessions/optimistic-focused-wright/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 168: stability=0.358, risk=0.651, v3_events=32`
- Stability index: `0.357869`
- Risk index: `0.650742`
- V3 event count: `32`
- Turn event atoms: `32`

## Component Metrics
- Avg population stability: `0.092806`
- Avg leader legitimacy: `0.313286`
- Avg trust: `0.525605`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `0.001434`
- 3-turn risk slope: `-0.001129`
- 6-turn stability volatility: `0.002993`
- 6-turn risk volatility: `0.002599`
- 6-turn mean event count: `37.333333`

## Alerts
- [high] RISK_HIGH: `Risk index 0.651 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.358 is below threshold 0.480.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`

## L2 Narrative
The observable turn was dominated by population activity (14 of 32 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Named Operational Context
- Named actors: `none`
- Named organizations: `none`
- Named locations: `none`
- Mobile assets: `none`
- Logistics hotspots: `none`
- Pressure hotspots: `none`

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 168: population accounted for 14/32 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=14 intelligence=12 rebellion=5 technology=1 | event_type_counts POPULATION_MIGRATION=11 REFUGEE_CRISIS=3`
- Event refs: `EVT_0168_population_001_80e85b2a8b (sha256:80e85b2a8bff4dfd7c02d38aebd72e83d548609ad17e165205f6715a4f3d8253) | EVT_0168_population_002_9a67543983 (sha256:9a675439839695a9a486d781f3faad72168e92f42559145fea7bf9042176e569) | EVT_0168_population_003_2f4231f6ab (sha256:2f4231f6ab6564cf9fddaed1c9a768d12e4bbec5bcba26ef671d3ca85c07c414) | EVT_0168_population_004_16243f76f0 (sha256:16243f76f0b13e84ae4baaab54919ee08e449c5fca202eed32477c2ac808ef73) | EVT_0168_population_009_ff54746393 (sha256:ff5474639392c182ff6c4de4f4c377f7f4f6236b02388eb9f58291543b1ed6a4)`
- Falsifier: `This claim is false if recomputing turn 168 from ledger checkpoint sha256:2864567855f8730347b295d2f78b606b972291f8b8966a4539edc3d9794018a6 yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, galactic_union, kaelar_orders, separatist_confed.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.420, galactic_union territory=0.800 support=0.408, kaelar_orders territory=0.800 support=0.424, separatist_confed territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=0 STATE_FRAGMENTATION=4`
- Event refs: `EVT_0168_rebellion_004_db06c6df61 (sha256:db06c6df6106bb173e1a1cc036e72af4b3356958408cc61a8c9301e0ee594d7f) | EVT_0168_rebellion_003_8487608eaa (sha256:8487608eaac043be787a778c43966579d6a4c2cb91a65b7e0766e84859ddfe99) | EVT_0168_rebellion_002_6cf420f07c (sha256:6cf420f07cce7c72f2f79a0734690a20fbe2486232e911a9644ee55032dc990f) | EVT_0168_rebellion_001_fb568926a2 (sha256:fb568926a2a37a78b8150767371cccdeeecc3db082c20f699de4ac2ec0c11b5e)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 9 compromise events touching 6 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=12 | defending_factions=outer_colonies, pmc_syndicate, prime_construct, tharaxian_nomads, vorran_clans, zyphari_compact | event_type_counts INTELLIGENCE_COMPROMISE=9 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0168_intelligence_003_4acd85609f (sha256:4acd85609fa016e05d785e69dff3984b987138cf68eaf7ee7caa896e8bd21f9a) | EVT_0168_intelligence_006_565a6852de (sha256:565a6852ded7580c18cdbf13078371e2b164a52e0c7e4f1254008360e81f1df3) | EVT_0168_intelligence_007_9cf61237f6 (sha256:9cf61237f69abf5c1abdad3f5509e430fa5b8c12a269ffb1e4c926f82984ff7c) | EVT_0168_intelligence_005_0e4a2db556 (sha256:0e4a2db55690e640cc2b471d2ed41c6603093b958cc8756940990961dcebd343) | EVT_0168_intelligence_002_d56b3ff01d (sha256:d56b3ff01df28c634da7db63e438e0514c2afe538e502d3164dd3928dc71eb8c)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 1 diffusion events against 31 non-technology events.`
- Evidence: `phase_count technology=1 | event_type_count TECH_DIFFUSION=1`
- Event refs: `EVT_0168_technology_001_74f552113a (sha256:74f552113ae81d3188534554c5358a23a6660c07b80e3b2f839a8d159f76c4fd)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0168_population_001_80e85b2a8b` galactic_union refugee stress=0.573 refugee_population=1.513 (type=REFUGEE_CRISIS, payload=sha256:80e85b2a8bff4dfd7c02d38aebd72e83d548609ad17e165205f6715a4f3d8253)
- `EVT_0168_rebellion_004_db06c6df61` kaelar_orders fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:db06c6df6106bb173e1a1cc036e72af4b3356958408cc61a8c9301e0ee594d7f)
- `EVT_0168_rebellion_003_8487608eaa` separatist_confed fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:8487608eaac043be787a778c43966579d6a4c2cb91a65b7e0766e84859ddfe99)
- `EVT_0168_rebellion_002_6cf420f07c` ai_warlord fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:6cf420f07cce7c72f2f79a0734690a20fbe2486232e911a9644ee55032dc990f)
- `EVT_0168_rebellion_001_fb568926a2` galactic_union fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:fb568926a2a37a78b8150767371cccdeeecc3db082c20f699de4ac2ec0c11b5e)

## Deterministic Samples
- `EVT_0168_population_012_d6a2698415` kaelar_orders -> vorran_clans migration magnitude=0.0070 (type=POPULATION_MIGRATION, payload=sha256:d6a26984152fd1a0c85d8244e9f8b11d7cb53645e96853551275539bd449e310)
- `EVT_0168_technology_001_74f552113a` prime_construct -> crimson_pact computing amount=0.0163 (type=TECH_DIFFUSION, payload=sha256:74f552113ae81d3188534554c5358a23a6660c07b80e3b2f839a8d159f76c4fd)
- `EVT_0168_population_009_ff54746393` elari_ascendancy -> outer_colonies migration magnitude=0.0163 (type=POPULATION_MIGRATION, payload=sha256:ff5474639392c182ff6c4de4f4c377f7f4f6236b02388eb9f58291543b1ed6a4)

## Drift From Prior Run
- Stability delta: `+0.002079`
- Risk delta: `-0.001698`
- Prior summary: `Turn 167: stability=0.356, risk=0.652, v3_events=34`

## Next Step
- Next automation run should resume from turn `168` and advance one additional turn.
