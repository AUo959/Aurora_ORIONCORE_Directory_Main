# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-19T04:05:06.163028-04:00`
- Generated at (UTC): `2026-03-19T08:05:06.163028+00:00`
- Seed: `42`
- Previous turn: `165`
- Current turn: `166`
- Snapshot path: `/sessions/wizardly-epic-davinci/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/sessions/wizardly-epic-davinci/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `6136`
- Ledger checkpoint hash: `sha256:82e7a3b002d9bb07c8a9595ec69ab81acd15b6b5948aca111452c8544276ec45`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/sessions/wizardly-epic-davinci/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260319T080506Z_turn_0166.evidence.json`
- Latest evidence JSON path: `/sessions/wizardly-epic-davinci/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 166: stability=0.355, risk=0.653, v3_events=45`
- Stability index: `0.355481`
- Risk index: `0.652687`
- V3 event count: `45`
- Turn event atoms: `45`

## Component Metrics
- Avg population stability: `0.093539`
- Avg leader legitimacy: `0.304714`
- Avg trust: `0.525313`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `0.003241`
- 3-turn risk slope: `-0.002657`
- 6-turn stability volatility: `0.002314`
- 6-turn risk volatility: `0.002003`
- 6-turn mean event count: `39.500000`

## Alerts
- [high] RISK_HIGH: `Risk index 0.653 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.355 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 45 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`

## L2 Narrative
The observable turn was dominated by intelligence activity (19 of 45 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Named Operational Context
- Named actors: `none`
- Named organizations: `none`
- Named locations: `none`
- Mobile assets: `none`
- Logistics hotspots: `none`
- Pressure hotspots: `none`

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 166: population accounted for 16/45 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=16 intelligence=19 rebellion=8 technology=2 | event_type_counts POPULATION_MIGRATION=13 REFUGEE_CRISIS=3`
- Event refs: `EVT_0166_population_001_227fde26f5 (sha256:227fde26f55fc977ce259882ea5325b0f698cd938d24fefda79bb507a8b82042) | EVT_0166_population_002_6f0ce1d466 (sha256:6f0ce1d46652441db30a2f294ca495523fbe2ae20d9ea090865b9ea4bfb1f6f0) | EVT_0166_population_003_4f7cfa2606 (sha256:4f7cfa26067d754a22714217d7ad7dda80930e3967af0a548a9523e096ae6ca3) | EVT_0166_population_011_19224e11b9 (sha256:19224e11b9319d70391688955d4a150c8ad75d41ed8ada53ade7ea915f52fdf6) | EVT_0166_population_010_6e93e154b3 (sha256:6e93e154b3bf42554aff0084a868ece51d78f799f73f707c818987be3cf8ee98)`
- Falsifier: `This claim is false if recomputing turn 166 from ledger checkpoint sha256:82e7a3b002d9bb07c8a9595ec69ab81acd15b6b5948aca111452c8544276ec45 yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, galactic_union, kaelar_orders, separatist_confed.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.420, galactic_union territory=0.800 support=0.408, kaelar_orders territory=0.800 support=0.424, separatist_confed territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=1 STATE_FRAGMENTATION=4`
- Event refs: `EVT_0166_rebellion_003_6b7a75295f (sha256:6b7a75295f6795b33d244b4efa6dbc018a082f1961bae57593a36ffd3b618af4) | EVT_0166_rebellion_006_abb9414ec9 (sha256:abb9414ec90c6d2a79b3267acf90d7deafc13aea0921e524d813068a98c73f2f) | EVT_0166_rebellion_005_16ad89f34b (sha256:16ad89f34b263556a76ab2129cbae95b7ed56e9a345efb6d59d7e0834cb44712) | EVT_0166_rebellion_004_9faae55fbb (sha256:9faae55fbbe7c62c6f03d46a85851cdad13e463606b0cbd06b2a1b22efd63d6d) | EVT_0166_rebellion_001_2b836621ba (sha256:2b836621ba59b3408c31d300a10f6a6b3c07a0607aa66c29476c72f1c5d78e4e)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 16 compromise events touching 9 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=19 | defending_factions=ai_warlord, galactic_union, outer_colonies, pmc_syndicate, prime_construct, separatist_confed, velar_imperium, vorran_clans, zyphari_compact | event_type_counts INTELLIGENCE_COMPROMISE=16 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0166_intelligence_009_6703526536 (sha256:67035265366c5d8bb6da9e1f7743788595587584c9443fb1649300d062c2f74b) | EVT_0166_intelligence_008_66b9eb1516 (sha256:66b9eb15165569e96606005153b46ff7aa2c29b9449bcd2daa55bef05e0a8787) | EVT_0166_intelligence_012_82d73f5d03 (sha256:82d73f5d034ea2101bac97b6e2a3e2f170246777e6d668620acb2d6c50b7894d) | EVT_0166_intelligence_003_5334f1b1d6 (sha256:5334f1b1d6f5ca05ff14a62aa4f4c17c30d930ad4f68a7b7bbf54cfc1b6b3974) | EVT_0166_intelligence_001_85dbf42060 (sha256:85dbf420603a3d77643246c052a61af56824723f63772732291323a53ecc7f10)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 2 diffusion events against 43 non-technology events.`
- Evidence: `phase_count technology=2 | event_type_count TECH_DIFFUSION=2`
- Event refs: `EVT_0166_technology_001_96f1e3ba08 (sha256:96f1e3ba085e51c92184899b30671d977ffcd258a67f9cd185559b5dff81bf2b) | EVT_0166_technology_002_7701426551 (sha256:77014265517a294d03fc68e0f041253fcff05b725d22b4f0e4ae386b2f75a9b2)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0166_rebellion_002_bced9ec21f` SEPARATIST_DECLARATION (type=SEPARATIST_DECLARATION, payload=sha256:bced9ec21fb8e7ff61db6c92b05a9dbaedec2dc15a25341d942dfff91e239e97)
- `EVT_0166_population_001_227fde26f5` galactic_union refugee stress=0.570 refugee_population=1.513 (type=REFUGEE_CRISIS, payload=sha256:227fde26f55fc977ce259882ea5325b0f698cd938d24fefda79bb507a8b82042)
- `EVT_0166_rebellion_003_6b7a75295f` ai_warlord civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:6b7a75295f6795b33d244b4efa6dbc018a082f1961bae57593a36ffd3b618af4)
- `EVT_0166_intelligence_009_6703526536` prime_construct compromised by galactic_union ci_strength=0.199 (type=INTELLIGENCE_COMPROMISE, payload=sha256:67035265366c5d8bb6da9e1f7743788595587584c9443fb1649300d062c2f74b)
- `EVT_0166_rebellion_006_abb9414ec9` kaelar_orders fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:abb9414ec90c6d2a79b3267acf90d7deafc13aea0921e524d813068a98c73f2f)

## Deterministic Samples
- `EVT_0166_rebellion_007_174dbf54dc` ai_warlord mass conscription trigger=internal_conflict active_insurgencies=1 (type=MASS_CONSCRIPTION, payload=sha256:174dbf54dc7d03a055cae4605b5519e34121b3ae66606e585f7a145fd773496b)
- `EVT_0166_population_010_6e93e154b3` separatist_confed -> elari_ascendancy migration magnitude=0.0149 (type=POPULATION_MIGRATION, payload=sha256:6e93e154b3bf42554aff0084a868ece51d78f799f73f707c818987be3cf8ee98)
- `EVT_0166_intelligence_018_3c08d87388` prime_construct surveillance=totalitarian legitimacy_penalty=-0.025 (type=SURVEILLANCE_EXPANSION, payload=sha256:3c08d87388df5a6677430e967bde6caec3990e3e14df934e1a1b32faa059f70a)

## Drift From Prior Run
- Stability delta: `+0.004296`
- Risk delta: `-0.004172`
- Prior summary: `Turn 165: stability=0.351, risk=0.657, v3_events=31`

## Next Step
- Next automation run should resume from turn `166` and advance one additional turn.
