# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-13T07:28:57.849941-04:00`
- Generated at (UTC): `2026-03-13T11:28:57.849941+00:00`
- Seed: `42`
- Previous turn: `131`
- Current turn: `132`
- Snapshot path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `4790`
- Ledger checkpoint hash: `sha256:fb6bcba927fb70ab83098c8ad4ed14fdaddd67fb433e8384056bd815c28909f0`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260313T112857Z_turn_0132.evidence.json`
- Latest evidence JSON path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 132: stability=0.346, risk=0.662, v3_events=47`
- Stability index: `0.346340`
- Risk index: `0.661957`
- V3 event count: `47`
- Turn event atoms: `47`

## Component Metrics
- Avg population stability: `0.066747`
- Avg leader legitimacy: `0.296476`
- Avg trust: `0.536145`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `-0.000830`
- 3-turn risk slope: `0.000979`
- 6-turn stability volatility: `0.002675`
- 6-turn risk volatility: `0.002441`
- 6-turn mean event count: `42.000000`

## Alerts
- [high] RISK_HIGH: `Risk index 0.662 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.346 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 47 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`

## L2 Narrative
The observable turn was dominated by intelligence activity (19 of 47 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 132: population accounted for 17/47 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=17 intelligence=19 rebellion=8 technology=3 | event_type_counts POPULATION_MIGRATION=14 REFUGEE_CRISIS=3`
- Event refs: `EVT_0132_population_001_dbfcb4b0eb (sha256:dbfcb4b0eb170e52749adbfb0153cabdfc61e1f504e6524c55192140c5e49255) | EVT_0132_population_002_91fe0881a0 (sha256:91fe0881a0e3e1119ae4320c9ca0ea5ef11a821613b9c2d48e0551d23c6c61cc) | EVT_0132_population_003_8dbe5541b2 (sha256:8dbe5541b26d45f29fb120ad1c664c1581a19ef7f3d2155852be101184bd5e5d) | EVT_0132_population_011_42cdaf9340 (sha256:42cdaf93408b962f7ebc468671fbb7a7e96a08f44870bb206ed2af1d07e028e3) | EVT_0132_population_012_d9c4fb3de0 (sha256:d9c4fb3de012cf12e9ff53ce4e3dce731b8274676375f581592ed1cd1e6e05e9)`
- Falsifier: `This claim is false if recomputing turn 132 from ledger checkpoint sha256:fb6bcba927fb70ab83098c8ad4ed14fdaddd67fb433e8384056bd815c28909f0 yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, elari_ascendancy, galactic_union, outer_colonies.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.432, elari_ascendancy territory=0.800 support=0.359, galactic_union territory=0.800 support=0.358, outer_colonies territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=3 STATE_FRAGMENTATION=3`
- Event refs: `EVT_0132_rebellion_006_9d9605e4e9 (sha256:9d9605e4e9ef00e8f7333b473d7217d3791b8ba0ec898d0cc8d204fbaec7e8d2) | EVT_0132_rebellion_004_86996cfa93 (sha256:86996cfa93a340f89a797fb53980fca42cb1e928b675ecce0a3b55eba3414939) | EVT_0132_rebellion_001_93d03b2468 (sha256:93d03b2468d12d44fd4485b71b16985978942c10cefb99f78807643a15bed3ed) | EVT_0132_rebellion_007_cb4425ea46 (sha256:cb4425ea46ed72152fea4bb2ac06701ee3ab5659cb5095111952ee4fe0d4d222) | EVT_0132_rebellion_005_bbf1c5055d (sha256:bbf1c5055d81540f9e6ead2b228118ba59201dff31dac014d58d499992558e06)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 16 compromise events touching 8 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=19 | defending_factions=elari_ascendancy, galactic_union, kaelar_orders, outer_colonies, pmc_syndicate, prime_construct, separatist_confed, zyphari_compact | event_type_counts INTELLIGENCE_COMPROMISE=16 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0132_intelligence_013_b6c2d342df (sha256:b6c2d342df9b2ab0018616a9c1a113b3a98ce5d17bd745ec8c67b0d1b7f48802) | EVT_0132_intelligence_012_b0d58fc6cd (sha256:b0d58fc6cd107eb2326b03cc8b68ef3852311f5c3335bbe0f5805d74392f3e8b) | EVT_0132_intelligence_006_f968e3c27d (sha256:f968e3c27d97bbb53479455f632e2dcf654ca2f204e16390225dee999309d042) | EVT_0132_intelligence_001_ce9d1d9920 (sha256:ce9d1d9920ac391a74a2dbcf174a5593c573b54ed4e63ad644b187781fdaea06) | EVT_0132_intelligence_010_8b0396d58e (sha256:8b0396d58ee0e3d7f764d989a76607db1f0660bb59f3cbe4ba04d364cd13822f)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 3 diffusion events against 44 non-technology events.`
- Evidence: `phase_count technology=3 | event_type_count TECH_DIFFUSION=3`
- Event refs: `EVT_0132_technology_001_5e502f4441 (sha256:5e502f444109c5a3f3834535131d5b697cbb7154d7ebe3aadf838e40c996226b) | EVT_0132_technology_002_21cd79a585 (sha256:21cd79a585b1bebdeec490f5b91362dcee8ff6dfccdbe94b29d6826c8e121c76) | EVT_0132_technology_003_49639052f1 (sha256:49639052f1266aca1d6167bd1e672e3903c438bd3884870c89196e4825711962)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0132_rebellion_003_805542c69d` SEPARATIST_DECLARATION (type=SEPARATIST_DECLARATION, payload=sha256:805542c69d1add1569b205bd29dc4d0a6c12aba8a027cd909edf49baeed2ee11)
- `EVT_0132_rebellion_006_9d9605e4e9` outer_colonies civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:9d9605e4e9ef00e8f7333b473d7217d3791b8ba0ec898d0cc8d204fbaec7e8d2)
- `EVT_0132_rebellion_004_86996cfa93` elari_ascendancy civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:86996cfa93a340f89a797fb53980fca42cb1e928b675ecce0a3b55eba3414939)
- `EVT_0132_rebellion_001_93d03b2468` ai_warlord civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:93d03b2468d12d44fd4485b71b16985978942c10cefb99f78807643a15bed3ed)
- `EVT_0132_population_001_dbfcb4b0eb` galactic_union refugee stress=0.478 refugee_population=0.894 (type=REFUGEE_CRISIS, payload=sha256:dbfcb4b0eb170e52749adbfb0153cabdfc61e1f504e6524c55192140c5e49255)

## Deterministic Samples
- `EVT_0132_population_007_87a614a6a6` vorran_clans -> outer_colonies migration magnitude=0.0120 (type=POPULATION_MIGRATION, payload=sha256:87a614a6a6880be04961d32bfb32032e33760d72c4f7fd9bbc1c482b63747817)
- `EVT_0132_rebellion_005_bbf1c5055d` elari_ascendancy fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:bbf1c5055d81540f9e6ead2b228118ba59201dff31dac014d58d499992558e06)
- `EVT_0132_intelligence_007_f7baa99909` elari_ascendancy compromised by velar_imperium ci_strength=0.218 (type=INTELLIGENCE_COMPROMISE, payload=sha256:f7baa99909301dc1cb365093286b5a10d36767b82baf034b473f254b3b5a55cc)

## Drift From Prior Run
- Stability delta: `-0.003400`
- Risk delta: `+0.002993`
- Prior summary: `Turn 131: stability=0.350, risk=0.659, v3_events=43`

## Next Step
- Next automation run should resume from turn `132` and advance one additional turn.
