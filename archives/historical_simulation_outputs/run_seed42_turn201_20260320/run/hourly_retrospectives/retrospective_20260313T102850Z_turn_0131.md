# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-13T06:28:50.813094-04:00`
- Generated at (UTC): `2026-03-13T10:28:50.813094+00:00`
- Seed: `42`
- Previous turn: `130`
- Current turn: `131`
- Snapshot path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `4743`
- Ledger checkpoint hash: `sha256:e9d6bf0194ef3abefc940b15301e180ddac60bc233ceb98ca77ea8bbf9622dde`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260313T102850Z_turn_0131.evidence.json`
- Latest evidence JSON path: `/Users/travisstreets/Library/Mobile Documents/com~apple~CloudDocs/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 131: stability=0.350, risk=0.659, v3_events=43`
- Stability index: `0.349740`
- Risk index: `0.658964`
- V3 event count: `43`
- Turn event atoms: `43`

## Component Metrics
- Avg population stability: `0.069647`
- Avg leader legitimacy: `0.303476`
- Avg trust: `0.537284`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `-0.000130`
- 3-turn risk slope: `-0.000018`
- 6-turn stability volatility: `0.002229`
- 6-turn risk volatility: `0.002053`
- 6-turn mean event count: `44.000000`

## Alerts
- [high] RISK_HIGH: `Risk index 0.659 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.350 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 43 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`

## L2 Narrative
The observable turn was dominated by population activity (19 of 43 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 131: population accounted for 19/43 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=19 intelligence=14 rebellion=9 technology=1 | event_type_counts POPULATION_MIGRATION=15 REFUGEE_CRISIS=4`
- Event refs: `EVT_0131_population_001_fed72a709d (sha256:fed72a709d0a6edabd63ed2b759a016e87c04ea41679560ea9cf650a4138bacb) | EVT_0131_population_003_f485b5291e (sha256:f485b5291e0b0252e0bf557387f12b635d16984222bfe685dae71da8420dba0b) | EVT_0131_population_004_9e4b07fb71 (sha256:9e4b07fb71151b4652582848bad819884a181cfc00593c4e0c8d1c84f5cb2e34) | EVT_0131_population_002_5183b32c6e (sha256:5183b32c6ec222086a341a3d50db35f82fb9ab89b37333471e606d0ff1215da2) | EVT_0131_population_005_be84a5858b (sha256:be84a5858bc72f470e5578394aafdea74d2ce27985d679b6713d61583583a8fe)`
- Falsifier: `This claim is false if recomputing turn 131 from ledger checkpoint sha256:e9d6bf0194ef3abefc940b15301e180ddac60bc233ceb98ca77ea8bbf9622dde yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, elari_ascendancy, galactic_union, outer_colonies.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.432, elari_ascendancy territory=0.800 support=0.359, galactic_union territory=0.800 support=0.358, outer_colonies territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=4 STATE_FRAGMENTATION=4`
- Event refs: `EVT_0131_rebellion_007_0bd4054da3 (sha256:0bd4054da369be0c81bacddb9a846eb54dceecf05a01d75eba5b1c1c45a080ba) | EVT_0131_rebellion_005_cdd3be75f2 (sha256:cdd3be75f243e8377e08ec52b64349a681d989743310ffc4ecbbacac7d35e741) | EVT_0131_rebellion_003_7c4a09a0e5 (sha256:7c4a09a0e53c89890541d056ffd868bcdffd4df8d4c88a41ad5da2f52e93e0da) | EVT_0131_rebellion_001_3ed1b3853c (sha256:3ed1b3853c547533abc9a83c589e4406fd2d9c1a19a30759661b921afc16029b) | EVT_0131_rebellion_008_89f81ab2be (sha256:89f81ab2bede353568920d9cbdbacf024b7d8210e4ca6f1d4e85d3a1e7756a4e)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 11 compromise events touching 8 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=14 | defending_factions=ai_warlord, crimson_pact, galactic_union, kaelar_orders, pmc_syndicate, tharaxian_nomads, velar_imperium, zyphari_compact | event_type_counts INTELLIGENCE_COMPROMISE=11 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0131_intelligence_002_de9b11778b (sha256:de9b11778b68a50c5bb93e3bb45c9ad228a518ffafebd4264ebaf224cdd768e4) | EVT_0131_intelligence_008_26688a5262 (sha256:26688a5262ef91ddae592c51ef28b17afbe99f55e19c4a7314e798b3f676b9a8) | EVT_0131_intelligence_005_e84036ffb1 (sha256:e84036ffb1cb3d09e2ae73580cf1b660bdaa99b16d79ee89d3c881e1df1c5b40) | EVT_0131_intelligence_009_4bc707c908 (sha256:4bc707c908394985c6644023fe92f1483ac93db5f4c198e76f665e6b8b0d2966) | EVT_0131_intelligence_006_8ae2123c20 (sha256:8ae2123c20181644bca374eb2518f9fcb43cedc096b8bbaf7a4c14bbe3bacc5d)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 1 diffusion events against 42 non-technology events.`
- Evidence: `phase_count technology=1 | event_type_count TECH_DIFFUSION=1`
- Event refs: `EVT_0131_technology_001_5e7c59bab3 (sha256:5e7c59bab353edf9a26aed61aae2e985004ccda2f696862747b3fbed8608ca58)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0131_rebellion_007_0bd4054da3` outer_colonies civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:0bd4054da369be0c81bacddb9a846eb54dceecf05a01d75eba5b1c1c45a080ba)
- `EVT_0131_rebellion_005_cdd3be75f2` elari_ascendancy civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:cdd3be75f243e8377e08ec52b64349a681d989743310ffc4ecbbacac7d35e741)
- `EVT_0131_rebellion_003_7c4a09a0e5` galactic_union civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:7c4a09a0e53c89890541d056ffd868bcdffd4df8d4c88a41ad5da2f52e93e0da)
- `EVT_0131_rebellion_001_3ed1b3853c` ai_warlord civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:3ed1b3853c547533abc9a83c589e4406fd2d9c1a19a30759661b921afc16029b)
- `EVT_0131_population_001_fed72a709d` galactic_union refugee stress=0.477 refugee_population=0.894 (type=REFUGEE_CRISIS, payload=sha256:fed72a709d0a6edabd63ed2b759a016e87c04ea41679560ea9cf650a4138bacb)

## Deterministic Samples
- `EVT_0131_population_016_5b028c4a97` ai_warlord -> vorran_clans migration magnitude=0.0069 (type=POPULATION_MIGRATION, payload=sha256:5b028c4a97fc5ddfcf8b4b8c52fd8e36d10cdab1dfb0ab1f7ed0257884733674)
- `EVT_0131_intelligence_002_de9b11778b` galactic_union compromised by ai_warlord ci_strength=0.211 (type=INTELLIGENCE_COMPROMISE, payload=sha256:de9b11778b68a50c5bb93e3bb45c9ad228a518ffafebd4264ebaf224cdd768e4)
- `EVT_0131_intelligence_001_ffadf668e1` galactic_union compromised by zyphari_compact ci_strength=0.224 (type=INTELLIGENCE_COMPROMISE, payload=sha256:ffadf668e10b4de36b8e647ef6982bf8f0134d5618db5eac546b3996f261c491)

## Drift From Prior Run
- Stability delta: `+0.001290`
- Risk delta: `-0.000930`
- Prior summary: `Turn 130: stability=0.348, risk=0.660, v3_events=37`

## Next Step
- Next automation run should resume from turn `131` and advance one additional turn.
