# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-18T20:04:44.476525-04:00`
- Generated at (UTC): `2026-03-19T00:04:44.476525+00:00`
- Seed: `42`
- Previous turn: `157`
- Current turn: `158`
- Snapshot path: `/sessions/charming-vibrant-goodall/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/sessions/charming-vibrant-goodall/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `5814`
- Ledger checkpoint hash: `sha256:72984b10b6b614efa780336899b29b894b9d270b455696f43faf75960bc021d8`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/sessions/charming-vibrant-goodall/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260319T000444Z_turn_0158.evidence.json`
- Latest evidence JSON path: `/sessions/charming-vibrant-goodall/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 158: stability=0.354, risk=0.653, v3_events=37`
- Stability index: `0.354458`
- Risk index: `0.653488`
- V3 event count: `37`
- Turn event atoms: `37`

## Component Metrics
- Avg population stability: `0.094810`
- Avg leader legitimacy: `0.297524`
- Avg trust: `0.528071`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `0.000229`
- 3-turn risk slope: `-0.000256`
- 6-turn stability volatility: `0.000995`
- 6-turn risk volatility: `0.001095`
- 6-turn mean event count: `38.333333`

## Alerts
- [high] RISK_HIGH: `Risk index 0.653 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.354 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 37 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`

## L2 Narrative
The observable turn was dominated by intelligence activity (15 of 37 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Named Operational Context
- Named actors: `none`
- Named organizations: `none`
- Named locations: `none`
- Mobile assets: `none`
- Logistics hotspots: `none`
- Pressure hotspots: `none`

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 158: population accounted for 14/37 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=14 intelligence=15 rebellion=7 technology=1 | event_type_counts POPULATION_MIGRATION=11 REFUGEE_CRISIS=3`
- Event refs: `EVT_0158_population_001_caee6e551b (sha256:caee6e551bc6aac85dcf121676b7ddacfccb296f7554b889473b77cd24670d31) | EVT_0158_population_002_3be415c99b (sha256:3be415c99bdd1fe0924dc1c758f35922d2c9a20cb3d88933def21ac9db8a75eb) | EVT_0158_population_003_ec513e3e50 (sha256:ec513e3e5048ff335158f8d450892da0e6bf5f0ef2566584028193a6761fd725) | EVT_0158_population_004_e84bac8bbf (sha256:e84bac8bbf0bf6e550eb2ff56c5f695ca77cbefadef83e060ac1144a490a3eed) | EVT_0158_population_007_b728794ad2 (sha256:b728794ad21ebe8238d6a2fbf1568670cb4943501257287536bd761b038d1107)`
- Falsifier: `This claim is false if recomputing turn 158 from ledger checkpoint sha256:72984b10b6b614efa780336899b29b894b9d270b455696f43faf75960bc021d8 yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, galactic_union, kaelar_orders, separatist_confed.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.420, galactic_union territory=0.800 support=0.408, kaelar_orders territory=0.800 support=0.424, separatist_confed territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=3 STATE_FRAGMENTATION=3`
- Event refs: `EVT_0158_rebellion_005_b71a590651 (sha256:b71a5906512ad78fda29d24e4cc21ba425e6b449aecf2e8a296f31501390851c) | EVT_0158_rebellion_004_aa7b504a4e (sha256:aa7b504a4e3baf5c7a3bdb45c18b4012ba85f481dbe3abd878e5cfe9075cc8d0) | EVT_0158_rebellion_001_d3ae734467 (sha256:d3ae7344678924f03dc16bc852aad6900496140748d874a4df8bc824119a2a01) | EVT_0158_rebellion_006_742ba06468 (sha256:742ba064688fc2e1832e0be8d8abe0221991c913947bac780685e19bae440bdf) | EVT_0158_rebellion_003_5a20777fa9 (sha256:5a20777fa9747579f7c5f487a4e9507ac410b174f0e5c3e3f127c613a36cb5c7)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 12 compromise events touching 8 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=15 | defending_factions=ai_warlord, crimson_pact, elari_ascendancy, galactic_union, pmc_syndicate, prime_construct, separatist_confed, tharaxian_nomads | event_type_counts INTELLIGENCE_COMPROMISE=12 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0158_intelligence_010_077a882e05 (sha256:077a882e055ebc8c811acea2caf651d3092c1005344539f4503369b0201b9515) | EVT_0158_intelligence_006_9938e92041 (sha256:9938e920418df6b77d07d759e709e0e15597059b15bf5b49ccce0020ee6a47f1) | EVT_0158_intelligence_011_270a705244 (sha256:270a7052443e83ce11bd15bf9e5142e54a3cb1be3dc47c9dbe0f804d8376f592) | EVT_0158_intelligence_005_160dd3fdcf (sha256:160dd3fdcfa9559c746c05b47feb461d7c813c511a858ee34f11158e7d6dc30e) | EVT_0158_intelligence_012_8b66713595 (sha256:8b667135957e5c2e9416831f45f25f67a54103cebfab886ed4e77c4020dca60d)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 1 diffusion events against 36 non-technology events.`
- Evidence: `phase_count technology=1 | event_type_count TECH_DIFFUSION=1`
- Event refs: `EVT_0158_technology_001_d0a628508e (sha256:d0a628508e80f01332934654cc2d62993aa6dce5605813780cd11360d30ccc02)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0158_population_001_caee6e551b` galactic_union refugee stress=0.561 refugee_population=1.513 (type=REFUGEE_CRISIS, payload=sha256:caee6e551bc6aac85dcf121676b7ddacfccb296f7554b889473b77cd24670d31)
- `EVT_0158_rebellion_005_b71a590651` kaelar_orders civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:b71a5906512ad78fda29d24e4cc21ba425e6b449aecf2e8a296f31501390851c)
- `EVT_0158_rebellion_004_aa7b504a4e` separatist_confed civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:aa7b504a4e3baf5c7a3bdb45c18b4012ba85f481dbe3abd878e5cfe9075cc8d0)
- `EVT_0158_rebellion_001_d3ae734467` galactic_union civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:d3ae7344678924f03dc16bc852aad6900496140748d874a4df8bc824119a2a01)
- `EVT_0158_rebellion_006_742ba06468` kaelar_orders fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:742ba064688fc2e1832e0be8d8abe0221991c913947bac780685e19bae440bdf)

## Deterministic Samples
- `EVT_0158_intelligence_014_1462d5fec3` prime_construct surveillance=totalitarian legitimacy_penalty=-0.025 (type=SURVEILLANCE_EXPANSION, payload=sha256:1462d5fec3cf2784b4c736a07824f411564df5688c596b557edb53af155da715)
- `EVT_0158_rebellion_001_d3ae734467` galactic_union civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:d3ae7344678924f03dc16bc852aad6900496140748d874a4df8bc824119a2a01)
- `EVT_0158_intelligence_004_9ac20026ab` tharaxian_nomads compromised by vorran_clans ci_strength=0.217 (type=INTELLIGENCE_COMPROMISE, payload=sha256:9ac20026abd8981b6c995e9dab50af1e83d1402ca2bce1b060568cca93294e10)

## Drift From Prior Run
- Stability delta: `-0.001679`
- Risk delta: `+0.001493`
- Prior summary: `Turn 157: stability=0.356, risk=0.652, v3_events=49`

## Next Step
- Next automation run should resume from turn `158` and advance one additional turn.
