# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-13T05:29:00.491551-04:00`
- Generated at (UTC): `2026-03-13T09:29:00.491551+00:00`
- Seed: `42`
- Previous turn: `129`
- Current turn: `130`
- Snapshot path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `4700`
- Ledger checkpoint hash: `sha256:646a64a56fe41cc18896f8780e45573f22f303453a176b0114242dffe3db6df5`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260313T092900Z_turn_0130.evidence.json`
- Latest evidence JSON path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 130: stability=0.348, risk=0.660, v3_events=37`
- Stability index: `0.348450`
- Risk index: `0.659894`
- V3 event count: `37`
- Turn event atoms: `37`

## Component Metrics
- Avg population stability: `0.072085`
- Avg leader legitimacy: `0.296667`
- Avg trust: `0.536881`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `-0.000275`
- 3-turn risk slope: `-0.000053`
- 6-turn stability volatility: `0.002290`
- 6-turn risk volatility: `0.002340`
- 6-turn mean event count: `43.000000`

## Alerts
- [high] RISK_HIGH: `Risk index 0.660 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.348 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 37 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`

## L2 Narrative
The observable turn was dominated by population activity (17 of 37 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 130: population accounted for 17/37 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=17 intelligence=13 rebellion=4 technology=3 | event_type_counts POPULATION_MIGRATION=15 REFUGEE_CRISIS=2`
- Event refs: `EVT_0130_population_001_765f532a37 (sha256:765f532a3763f6e58eb81320f2c23582a7779380dddd2e3e44632c67d5cd2a53) | EVT_0130_population_002_2ea3bf3120 (sha256:2ea3bf3120079ca78c8063b420fb0bc997dd3dc651836e9f5a355e31fb4e2437) | EVT_0130_population_004_b4976e28f6 (sha256:b4976e28f68beaf8e561c73c3332161a4403a06dd277ec43a5820f17a7ec7db9) | EVT_0130_population_011_128a54fec4 (sha256:128a54fec45eeecbee182f8676afe7ea043e6fdc277d762789914bb1463d4dcc) | EVT_0130_population_010_d33c964f5b (sha256:d33c964f5bff9d43f71afb10dbf5ddb5151804d9d213418c442546c73d8d5a12)`
- Falsifier: `This claim is false if recomputing turn 130 from ledger checkpoint sha256:646a64a56fe41cc18896f8780e45573f22f303453a176b0114242dffe3db6df5 yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, elari_ascendancy, galactic_union, outer_colonies.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.432, elari_ascendancy territory=0.800 support=0.359, galactic_union territory=0.800 support=0.358, outer_colonies territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=2 STATE_FRAGMENTATION=2`
- Event refs: `EVT_0130_rebellion_002_36ba215be6 (sha256:36ba215be6d504d30488957d583033dcd2eeeebf3ed406f9ea6a1ad0f08e66e0) | EVT_0130_rebellion_001_9b7b588971 (sha256:9b7b588971d2ea2b7423a0f5e9618470911d547d67b71e86628a8fc26e308957) | EVT_0130_rebellion_004_b43bb1dd2f (sha256:b43bb1dd2fffbc0fd825ab6ec95c14b6881abe51a801af97c8b679e150478b37) | EVT_0130_rebellion_003_de538cca5a (sha256:de538cca5a1673f7d46eaf1ce054a63f6de86d8d132128ffa4ec93893c269c7c)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 10 compromise events touching 7 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=13 | defending_factions=elari_ascendancy, pmc_syndicate, separatist_confed, tharaxian_nomads, velar_imperium, vorran_clans, zyphari_compact | event_type_counts INTELLIGENCE_COMPROMISE=10 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0130_intelligence_005_9b91d01919 (sha256:9b91d019198b573e61742296475551ae26b3c2688cd6a38bc9decd3e5d5e5df3) | EVT_0130_intelligence_007_db4f6a08f6 (sha256:db4f6a08f63371d04705aafad432153625692d79707ebefa79bedff58e241fb2) | EVT_0130_intelligence_008_8445d84e4b (sha256:8445d84e4bcbb2260975a2f8417bfdb6827cb16e9dcd2cd86ea45692cafca199) | EVT_0130_intelligence_009_f2999626d7 (sha256:f2999626d7ae9619b676dd45cac51d1aff93ef57cb38cb8b1adaabeeac646615) | EVT_0130_intelligence_004_6f2e5d30ba (sha256:6f2e5d30baf9a2c399ae6d1851027b4e5a1f3f5aa5b0e3242c6a23c76885efcf)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 3 diffusion events against 34 non-technology events.`
- Evidence: `phase_count technology=3 | event_type_count TECH_DIFFUSION=3`
- Event refs: `EVT_0130_technology_001_1f6f40b6a8 (sha256:1f6f40b6a84d71860f3aec7db16c0f32e2e83d88db5862d9e8f8e5b255a44481) | EVT_0130_technology_002_40d5eb9fe7 (sha256:40d5eb9fe7a16b01ecae912b77f26e689931e0260d2ffdbd9bf5e6f190c57f63) | EVT_0130_technology_003_5cff9e3afe (sha256:5cff9e3afe1e6e4a1af088a509ef4a92a34c8bff5bd30df5f40aaaf8205e9b5e)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0130_rebellion_002_36ba215be6` galactic_union civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:36ba215be6d504d30488957d583033dcd2eeeebf3ed406f9ea6a1ad0f08e66e0)
- `EVT_0130_rebellion_001_9b7b588971` ai_warlord civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:9b7b588971d2ea2b7423a0f5e9618470911d547d67b71e86628a8fc26e308957)
- `EVT_0130_population_001_765f532a37` galactic_union refugee stress=0.477 refugee_population=0.894 (type=REFUGEE_CRISIS, payload=sha256:765f532a3763f6e58eb81320f2c23582a7779380dddd2e3e44632c67d5cd2a53)
- `EVT_0130_rebellion_004_b43bb1dd2f` elari_ascendancy fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:b43bb1dd2fffbc0fd825ab6ec95c14b6881abe51a801af97c8b679e150478b37)
- `EVT_0130_rebellion_003_de538cca5a` galactic_union fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:de538cca5a1673f7d46eaf1ce054a63f6de86d8d132128ffa4ec93893c269c7c)

## Deterministic Samples
- `EVT_0130_intelligence_011_2a107b2790` velar_imperium surveillance=authoritarian legitimacy_penalty=-0.012 (type=SURVEILLANCE_EXPANSION, payload=sha256:2a107b2790eadb966cd17b74ee8f5560495ff02ac82a2047a892f3e3ed8e28ac)
- `EVT_0130_intelligence_002_6301c37c21` zyphari_compact compromised by kaelar_orders ci_strength=0.219 (type=INTELLIGENCE_COMPROMISE, payload=sha256:6301c37c21a435ff82dffbe9549a41254ed634be4d1cbb2a164c8939e6708bd1)
- `EVT_0130_population_004_b4976e28f6` elari_ascendancy -> velar_imperium migration magnitude=0.0186 (type=POPULATION_MIGRATION, payload=sha256:b4976e28f68beaf8e561c73c3332161a4403a06dd277ec43a5820f17a7ec7db9)

## Drift From Prior Run
- Stability delta: `-0.001636`
- Risk delta: `+0.001393`
- Prior summary: `Turn 129: stability=0.350, risk=0.659, v3_events=42`

## Next Step
- Next automation run should resume from turn `130` and advance one additional turn.
