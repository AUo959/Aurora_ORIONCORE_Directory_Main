# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-19T00:04:59.880151-04:00`
- Generated at (UTC): `2026-03-19T04:04:59.880151+00:00`
- Seed: `42`
- Previous turn: `161`
- Current turn: `162`
- Snapshot path: `/sessions/vigilant-gracious-gates/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/sessions/vigilant-gracious-gates/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `5978`
- Ledger checkpoint hash: `sha256:6149dcea38b218edacb168dd29fa3f30fa5248214c36d0074788e647158fdcb2`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/sessions/vigilant-gracious-gates/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260319T040459Z_turn_0162.evidence.json`
- Latest evidence JSON path: `/sessions/vigilant-gracious-gates/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 162: stability=0.355, risk=0.653, v3_events=29`
- Stability index: `0.355090`
- Risk index: `0.653094`
- V3 event count: `29`
- Turn event atoms: `29`

## Component Metrics
- Avg population stability: `0.092553`
- Avg leader legitimacy: `0.302238`
- Avg trust: `0.528100`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `-0.000455`
- 3-turn risk slope: `0.000547`
- 6-turn stability volatility: `0.001379`
- 6-turn risk volatility: `0.000966`
- 6-turn mean event count: `41.666667`

## Alerts
- [high] RISK_HIGH: `Risk index 0.653 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.355 is below threshold 0.480.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`

## L2 Narrative
The observable turn was dominated by population activity (11 of 29 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Named Operational Context
- Named actors: `none`
- Named organizations: `none`
- Named locations: `none`
- Mobile assets: `none`
- Logistics hotspots: `none`
- Pressure hotspots: `none`

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 162: population accounted for 11/29 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=11 intelligence=11 rebellion=5 technology=2 | event_type_counts POPULATION_MIGRATION=8 REFUGEE_CRISIS=3`
- Event refs: `EVT_0162_population_001_55292c950c (sha256:55292c950c33a7eea9557a5fa76b4f8e80916bd8d4068512dc42b0e20d8ca1bb) | EVT_0162_population_002_c917163bc5 (sha256:c917163bc5b35d84d412ee210dda9ad4fc679d0239c8d0d5def5e8e60ce9aa94) | EVT_0162_population_003_fd0bc978a7 (sha256:fd0bc978a711922a4bd46594f5e6594c975881e1ab3a9edca78ae7bd1b560637) | EVT_0162_population_006_9c54924c9a (sha256:9c54924c9af8b1495b2cd03700863343247dd74dcf3426e89924b1ce3113de5e) | EVT_0162_population_004_ff61dfd624 (sha256:ff61dfd62474ac5c6cbe470d0e603e6d0ee5389163b2c0701093fc0b2679b77b)`
- Falsifier: `This claim is false if recomputing turn 162 from ledger checkpoint sha256:6149dcea38b218edacb168dd29fa3f30fa5248214c36d0074788e647158fdcb2 yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, galactic_union, kaelar_orders, separatist_confed.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.420, galactic_union territory=0.800 support=0.408, kaelar_orders territory=0.800 support=0.424, separatist_confed territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=1 STATE_FRAGMENTATION=3`
- Event refs: `EVT_0162_rebellion_001_75b80e1531 (sha256:75b80e15318d463dc8450d5096392a3f7547bedc85e111e156dace990ae4da21) | EVT_0162_rebellion_004_47cb7b2699 (sha256:47cb7b2699b80c15a908564159c52e2e17f12540893bc6fe71dbe9d4c2b3ab64) | EVT_0162_rebellion_003_b2471ca610 (sha256:b2471ca6108bf484af607401b360ce0757ea3c779d1949c63fade16335942739) | EVT_0162_rebellion_002_9404e18af4 (sha256:9404e18af496caad5dace8ad50aa5bd3f47baa591835288910bd1af229425278)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 8 compromise events touching 7 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=11 | defending_factions=elari_ascendancy, pmc_syndicate, prime_construct, tharaxian_nomads, velar_imperium, vorran_clans, zyphari_compact | event_type_counts INTELLIGENCE_COMPROMISE=8 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0162_intelligence_003_c101aa227a (sha256:c101aa227af312168dae393c87d70230bb403467b7d7c3600a9567751ba40d44) | EVT_0162_intelligence_006_0d19292403 (sha256:0d19292403519dfd419f957724e4f349f659dda8bfb3dbfa15677c31ca934442) | EVT_0162_intelligence_007_c730179704 (sha256:c7301797043c99def583be02fa8fd1737b8dbd3dc2a01973a6c1c9ee03265688) | EVT_0162_intelligence_008_79aa5a48e1 (sha256:79aa5a48e134ddcc0c991ba580c9415555f2a127c09bad0b58b1f8f90cf6f6ab) | EVT_0162_intelligence_001_c7c6a1153a (sha256:c7c6a1153a9bd6cbbe6f7c931d0f47d67b64320f6f77e2adecda76125cf4e1da)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 2 diffusion events against 27 non-technology events.`
- Evidence: `phase_count technology=2 | event_type_count TECH_DIFFUSION=2`
- Event refs: `EVT_0162_technology_002_cbc50df2ab (sha256:cbc50df2ab4d880fda0729e99a1a3dc3ce3bd02298c4d5263f70280394d53de6) | EVT_0162_technology_001_ed1337921e (sha256:ed1337921e22f8c5c0a8ef9232f64ebe23964f9ac159d809284fbfc3d8ca8527)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0162_population_001_55292c950c` galactic_union refugee stress=0.564 refugee_population=1.513 (type=REFUGEE_CRISIS, payload=sha256:55292c950c33a7eea9557a5fa76b4f8e80916bd8d4068512dc42b0e20d8ca1bb)
- `EVT_0162_rebellion_001_75b80e1531` galactic_union civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:75b80e15318d463dc8450d5096392a3f7547bedc85e111e156dace990ae4da21)
- `EVT_0162_rebellion_004_47cb7b2699` kaelar_orders fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:47cb7b2699b80c15a908564159c52e2e17f12540893bc6fe71dbe9d4c2b3ab64)
- `EVT_0162_rebellion_003_b2471ca610` separatist_confed fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:b2471ca6108bf484af607401b360ce0757ea3c779d1949c63fade16335942739)
- `EVT_0162_rebellion_002_9404e18af4` ai_warlord fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:9404e18af496caad5dace8ad50aa5bd3f47baa591835288910bd1af229425278)

## Deterministic Samples
- `EVT_0162_intelligence_009_91a4607251` velar_imperium surveillance=authoritarian legitimacy_penalty=-0.012 (type=SURVEILLANCE_EXPANSION, payload=sha256:91a46072512c7e8f6658c5cd1368712c719b29dc4e92aaf287b308fa042519f4)
- `EVT_0162_intelligence_002_0e9f65dd59` zyphari_compact compromised by kaelar_orders ci_strength=0.220 (type=INTELLIGENCE_COMPROMISE, payload=sha256:0e9f65dd595d38b5c85ab6fe623e6d82d7fe7909b2579a9e140ba4a835c61478)
- `EVT_0162_intelligence_003_c101aa227a` elari_ascendancy compromised by tharaxian_nomads ci_strength=0.214 (type=INTELLIGENCE_COMPROMISE, payload=sha256:c101aa227af312168dae393c87d70230bb403467b7d7c3600a9567751ba40d44)

## Drift From Prior Run
- Stability delta: `+0.000956`
- Risk delta: `-0.000746`
- Prior summary: `Turn 161: stability=0.354, risk=0.654, v3_events=50`

## Next Step
- Next automation run should resume from turn `162` and advance one additional turn.
