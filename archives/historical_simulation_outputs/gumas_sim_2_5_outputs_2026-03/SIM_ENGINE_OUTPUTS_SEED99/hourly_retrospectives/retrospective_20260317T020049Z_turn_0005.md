# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-16T22:00:49.826918-04:00`
- Generated at (UTC): `2026-03-17T02:00:49.826918+00:00`
- Seed: `99`
- Previous turn: `0`
- Current turn: `5`
- Snapshot path: `/tmp/seed99_snap_t0005.json`
- Event ledger path: `/tmp/advanced_event_ledger.ndjson`
- Event ledger records: `269`
- Ledger checkpoint hash: `sha256:1e22c7906b94b16323cb5186195c192726830cae1128afe84f1fc262e624adb3`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/sessions/admiring-practical-archimedes/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS_SEED99/hourly_retrospectives/retrospective_20260317T020049Z_turn_0005.evidence.json`
- Latest evidence JSON path: `/sessions/admiring-practical-archimedes/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS_SEED99/latest_t0005_evidence.json`

## Current Snapshot
- Summary: `Turn 5: stability=0.589, risk=0.368, v3_events=32`
- Stability index: `0.589427`
- Risk index: `0.367731`
- V3 event count: `32`
- Turn event atoms: `32`

## Component Metrics
- Avg population stability: `0.596791`
- Avg leader legitimacy: `0.645238`
- Avg trust: `0.497915`
- Conflict pressure: `0.375000`
- Insurgency pressure: `0.000000`

## Trend Metrics
- 3-turn stability slope: `-0.123500`
- 3-turn risk slope: `0.148500`
- 6-turn stability volatility: `0.112945`
- 6-turn risk volatility: `0.136886`
- 6-turn mean event count: `71.333333`

## Alerts
- [medium] RISK_UPTREND_3: `3-turn risk slope +0.1485 exceeds +0.0025.`
- [medium] STABILITY_DOWNTREND_3: `3-turn stability slope -0.1235 is below -0.0025.`
- [medium] RISK_VOLATILE_6: `6-turn risk volatility 0.1369 exceeds 0.0100.`
- [medium] STABILITY_VOLATILE_6: `6-turn stability volatility 0.1129 exceeds 0.0100.`

## L2 Narrative
The observable turn was dominated by intelligence activity (17 of 32 event atoms). Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Named Operational Context
- Named actors: `none`
- Named organizations: `none`
- Named locations: `none`
- Mobile assets: `none`
- Logistics hotspots: `none`
- Pressure hotspots: `none`

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 5: population accounted for 12/32 event atoms, while conflict_pressure remained 0.375 and insurgency_pressure remained 0.000.`
- Evidence: `phase_counts population=12 intelligence=17 rebellion=1 technology=1 | event_type_counts POPULATION_MIGRATION=10 REFUGEE_CRISIS=2`
- Event refs: `EVT_0005_population_001_72665e8a41 (sha256:72665e8a4162fc278dd2fce546eba6b5802cea7ccb299ece77201e00d296571f) | EVT_0005_population_002_98ebca42c1 (sha256:98ebca42c155fe5c938958ef96e938cdc92f96d1845c5e86a833898d0d593d8e) | EVT_0005_population_007_a6c9b44807 (sha256:a6c9b44807e91ee80301df224816070f80f803dff48d57e94081a16b3f455e31) | EVT_0005_population_011_8728135342 (sha256:8728135342187e7f20cd31a90004311bcf9ef16920b9efc4c51760e5cde47ea3) | EVT_0005_population_012_e437b8eb6d (sha256:e437b8eb6da4b27e22227206c485b4c80cb499936c27237b16dc011c43f4bdf4)`
- Falsifier: `This claim is false if recomputing turn 5 from ledger checkpoint sha256:1e22c7906b94b16323cb5186195c192726830cae1128afe84f1fc262e624adb3 yields no population events, or if conflict_pressure is not 0.375 in the exported snapshot.`
### Claim 2
- Claim: `Intelligence pressure remained broad, with 14 compromise events touching 7 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=17 | defending_factions=ai_warlord, elari_ascendancy, galactic_union, kaelar_orders, pmc_syndicate, separatist_confed, zyphari_compact | event_type_counts INTELLIGENCE_COMPROMISE=14 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0005_intelligence_005_38dd8b1646 (sha256:38dd8b1646660ab0366bbe72289f27e20894d8d33788263e6857d95cfbecfd6e) | EVT_0005_intelligence_013_13347224e3 (sha256:13347224e3f9a43f00f61b8d00372e5deb49c4ef4bc364bd7996302547b74aae) | EVT_0005_intelligence_007_30b8aac3e3 (sha256:30b8aac3e33068f3f41f1d86c239b407821e974d13310954cdd873e8466646b0) | EVT_0005_intelligence_003_7514d6e668 (sha256:7514d6e668c5bdef7a4ce5111e86f3ff5aae0528dacc5c57f4d7ccfd0961d14d) | EVT_0005_intelligence_006_5854dcc34a (sha256:5854dcc34a2fdc32be17521792c23cfe3905a40718f6034c3483f27a58e1f049)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 3
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 1 diffusion events against 31 non-technology events.`
- Evidence: `phase_count technology=1 | event_type_count TECH_DIFFUSION=1`
- Event refs: `EVT_0005_technology_001_9412b4ade0 (sha256:9412b4ade01943d5ba3a8c252b5ac5996318165f2f530a9d66cf3c367f6ee55d)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0005_rebellion_001_b9d298655e` REBELLION_ONSET (type=REBELLION_ONSET, payload=sha256:b9d298655e9c6197442fcbcaa24a49edcc3562256b61382ed239f4dc9db7d5a7)
- `EVT_0005_intelligence_005_38dd8b1646` elari_ascendancy compromised by vorran_clans ci_strength=0.201 (type=INTELLIGENCE_COMPROMISE, payload=sha256:38dd8b1646660ab0366bbe72289f27e20894d8d33788263e6857d95cfbecfd6e)
- `EVT_0005_intelligence_013_13347224e3` pmc_syndicate compromised by zyphari_compact ci_strength=0.210 (type=INTELLIGENCE_COMPROMISE, payload=sha256:13347224e3f9a43f00f61b8d00372e5deb49c4ef4bc364bd7996302547b74aae)
- `EVT_0005_intelligence_007_30b8aac3e3` kaelar_orders compromised by tharaxian_nomads ci_strength=0.210 (type=INTELLIGENCE_COMPROMISE, payload=sha256:30b8aac3e33068f3f41f1d86c239b407821e974d13310954cdd873e8466646b0)
- `EVT_0005_intelligence_003_7514d6e668` zyphari_compact compromised by pmc_syndicate ci_strength=0.210 (type=INTELLIGENCE_COMPROMISE, payload=sha256:7514d6e668c5bdef7a4ce5111e86f3ff5aae0528dacc5c57f4d7ccfd0961d14d)

## Deterministic Samples
- `EVT_0005_intelligence_003_7514d6e668` zyphari_compact compromised by pmc_syndicate ci_strength=0.210 (type=INTELLIGENCE_COMPROMISE, payload=sha256:7514d6e668c5bdef7a4ce5111e86f3ff5aae0528dacc5c57f4d7ccfd0961d14d)
- `EVT_0005_negotiation_001_5660260b22` DIPLOMATIC_AGREEMENT (type=DIPLOMATIC_AGREEMENT, payload=sha256:5660260b22fdf9efb12c987b72bebc1e7d4bd2f2f0ecae88a2d7b30c96dde8ec)
- `EVT_0005_intelligence_017_27880006b6` ai_warlord surveillance=totalitarian legitimacy_penalty=-0.025 (type=SURVEILLANCE_EXPANSION, payload=sha256:27880006b6ebf383a33c02825cd532157422e74b9a79a0c6719cb79dc3d052a2)

## Drift From Prior Run
- Baseline run: `true`
- Drift note: `No prior snapshot was available; this report establishes the baseline.`

## Next Step
- Next automation run should resume from turn `5` and advance one additional turn.
