# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-16T22:00:49.997668-04:00`
- Generated at (UTC): `2026-03-17T02:00:49.997668+00:00`
- Seed: `99`
- Previous turn: `0`
- Current turn: `20`
- Snapshot path: `/tmp/seed99_snap_t0020.json`
- Event ledger path: `/tmp/advanced_event_ledger.ndjson`
- Event ledger records: `710`
- Ledger checkpoint hash: `sha256:ffe3ce43b5469d185559aeedc88cf3fb6aca86a082dbf6e4b7ed1bc64fe324ab`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/sessions/admiring-practical-archimedes/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS_SEED99/hourly_retrospectives/retrospective_20260317T020049Z_turn_0020.evidence.json`
- Latest evidence JSON path: `/sessions/admiring-practical-archimedes/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS_SEED99/latest_t0020_evidence.json`

## Current Snapshot
- Summary: `Turn 20: stability=0.526, risk=0.489, v3_events=27`
- Stability index: `0.525842`
- Risk index: `0.488888`
- V3 event count: `27`
- Turn event atoms: `27`

## Component Metrics
- Avg population stability: `0.502404`
- Avg leader legitimacy: `0.443714`
- Avg trust: `0.517544`
- Conflict pressure: `0.125000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `-0.101000`
- 3-turn risk slope: `0.112000`
- 6-turn stability volatility: `0.088969`
- 6-turn risk volatility: `0.107777`
- 6-turn mean event count: `55.800000`

## Alerts
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`
- [medium] RISK_UPTREND_3: `3-turn risk slope +0.1120 exceeds +0.0025.`
- [medium] STABILITY_DOWNTREND_3: `3-turn stability slope -0.1010 is below -0.0025.`
- [medium] RISK_VOLATILE_6: `6-turn risk volatility 0.1078 exceeds 0.0100.`
- [medium] STABILITY_VOLATILE_6: `6-turn stability volatility 0.0890 exceeds 0.0100.`

## L2 Narrative
The observable turn was dominated by population activity (14 of 27 event atoms). Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Named Operational Context
- Named actors: `none`
- Named organizations: `none`
- Named locations: `none`
- Mobile assets: `none`
- Logistics hotspots: `none`
- Pressure hotspots: `none`

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 20: population accounted for 14/27 event atoms, while conflict_pressure remained 0.125 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=14 intelligence=11 rebellion=0 technology=1 | event_type_counts POPULATION_MIGRATION=11 REFUGEE_CRISIS=3`
- Event refs: `EVT_0020_population_001_4ae49fbe50 (sha256:4ae49fbe508958f59750ce99300c58c69566fd12b40d1f948e4ed7e61d849665) | EVT_0020_population_002_760f46cd28 (sha256:760f46cd284cbfa58a7263e41941cf2c13c9496e2098ba77709c2d24278c3fd4) | EVT_0020_population_003_ee0dd11f34 (sha256:ee0dd11f34493edf13b193d9575829a35671dc96a44951c9bd22066689c2dfb4) | EVT_0020_population_010_2be9edc751 (sha256:2be9edc75190f28108c8a4e48b026ad7ca083143253461bf0acae5acf16cd572) | EVT_0020_population_006_c5143df942 (sha256:c5143df942b7db3059c4bf1350766369d63579b632e675e8d1a1a7da1021d4bb)`
- Falsifier: `This claim is false if recomputing turn 20 from ledger checkpoint sha256:ffe3ce43b5469d185559aeedc88cf3fb6aca86a082dbf6e4b7ed1bc64fe324ab yields no population events, or if conflict_pressure is not 0.125 in the exported snapshot.`
### Claim 2
- Claim: `Intelligence pressure remained broad, with 8 compromise events touching 6 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=11 | defending_factions=ai_warlord, crimson_pact, elari_ascendancy, outer_colonies, separatist_confed, zyphari_compact | event_type_counts INTELLIGENCE_COMPROMISE=8 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0020_intelligence_003_9a8c2e6393 (sha256:9a8c2e6393dc9b54da98486fdda305308befe7db97ba3750d24b1a23e06ef9c8) | EVT_0020_intelligence_001_b412b732aa (sha256:b412b732aa8c50ab6c8fec6802171495fc4085822b0d041072c17355ddb94d39) | EVT_0020_intelligence_008_241af82155 (sha256:241af821555b27190df79fa58a755c3159257bab647437bb68e54ab1e5136ef8) | EVT_0020_intelligence_007_2fc1d50ea7 (sha256:2fc1d50ea7d042b564aedc3f043c72321c2ee622390eddbc716ef5d7e40451f7) | EVT_0020_intelligence_006_d9affb8f78 (sha256:d9affb8f782871181915a254ee1b89325539abc15f28309a3b43f2de3b2c43ae)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 3
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 1 diffusion events against 26 non-technology events.`
- Evidence: `phase_count technology=1 | event_type_count TECH_DIFFUSION=1`
- Event refs: `EVT_0020_technology_001_1cc4915c1f (sha256:1cc4915c1fe3cde239464f761ff9e1a685e85be9f13a5d9efd390b49055b881d)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0020_population_001_4ae49fbe50` galactic_union refugee stress=0.511 refugee_population=0.862 (type=REFUGEE_CRISIS, payload=sha256:4ae49fbe508958f59750ce99300c58c69566fd12b40d1f948e4ed7e61d849665)
- `EVT_0020_intelligence_003_9a8c2e6393` zyphari_compact compromised by pmc_syndicate ci_strength=0.212 (type=INTELLIGENCE_COMPROMISE, payload=sha256:9a8c2e6393dc9b54da98486fdda305308befe7db97ba3750d24b1a23e06ef9c8)
- `EVT_0020_intelligence_001_b412b732aa` outer_colonies compromised by vorran_clans ci_strength=0.218 (type=INTELLIGENCE_COMPROMISE, payload=sha256:b412b732aa8c50ab6c8fec6802171495fc4085822b0d041072c17355ddb94d39)
- `EVT_0020_intelligence_008_241af82155` crimson_pact compromised by ai_warlord ci_strength=0.220 (type=INTELLIGENCE_COMPROMISE, payload=sha256:241af821555b27190df79fa58a755c3159257bab647437bb68e54ab1e5136ef8)
- `EVT_0020_intelligence_007_2fc1d50ea7` separatist_confed compromised by vorran_clans ci_strength=0.220 (type=INTELLIGENCE_COMPROMISE, payload=sha256:2fc1d50ea7d042b564aedc3f043c72321c2ee622390eddbc716ef5d7e40451f7)

## Deterministic Samples
- `EVT_0020_population_014_aeeca91e05` crimson_pact -> pmc_syndicate migration magnitude=0.0133 (type=POPULATION_MIGRATION, payload=sha256:aeeca91e05606f5c0d6643a7f5b50454853d042b2fc9940d57b1443b41e7ca69)
- `EVT_0020_population_002_760f46cd28` prime_construct refugee stress=0.429 refugee_population=0.511 (type=REFUGEE_CRISIS, payload=sha256:760f46cd284cbfa58a7263e41941cf2c13c9496e2098ba77709c2d24278c3fd4)
- `EVT_0020_intelligence_002_b74e425f15` zyphari_compact compromised by prime_construct ci_strength=0.220 (type=INTELLIGENCE_COMPROMISE, payload=sha256:b74e425f15e51fe790e5aafba92888d6a3a235eebfd1827a5c2343b27d0e326e)

## Drift From Prior Run
- Baseline run: `true`
- Drift note: `No prior snapshot was available; this report establishes the baseline.`

## Next Step
- Next automation run should resume from turn `20` and advance one additional turn.
