# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-16T22:00:49.909210-04:00`
- Generated at (UTC): `2026-03-17T02:00:49.909210+00:00`
- Seed: `99`
- Previous turn: `0`
- Current turn: `10`
- Snapshot path: `/tmp/seed99_snap_t0010.json`
- Event ledger path: `/tmp/advanced_event_ledger.ndjson`
- Event ledger records: `413`
- Ledger checkpoint hash: `sha256:ac67bc38c25681ce1b1f0b08bd4e266b821baa73c520a1da05235096b0ac3ece`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/sessions/admiring-practical-archimedes/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS_SEED99/hourly_retrospectives/retrospective_20260317T020049Z_turn_0010.evidence.json`
- Latest evidence JSON path: `/sessions/admiring-practical-archimedes/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS_SEED99/latest_t0010_evidence.json`

## Current Snapshot
- Summary: `Turn 10: stability=0.560, risk=0.427, v3_events=38`
- Stability index: `0.560071`
- Risk index: `0.427251`
- V3 event count: `38`
- Turn event atoms: `38`

## Component Metrics
- Avg population stability: `0.568067`
- Avg leader legitimacy: `0.576095`
- Avg trust: `0.503674`
- Conflict pressure: `0.375000`
- Insurgency pressure: `0.333333`

## Trend Metrics
- 3-turn stability slope: `-0.115500`
- 3-turn risk slope: `0.141500`
- 6-turn stability volatility: `0.099472`
- 6-turn risk volatility: `0.119225`
- 6-turn mean event count: `63.000000`

## Alerts
- [medium] EVENT_SURGE: `V3 event count 38 is above threshold 35.`
- [medium] RISK_UPTREND_3: `3-turn risk slope +0.1415 exceeds +0.0025.`
- [medium] STABILITY_DOWNTREND_3: `3-turn stability slope -0.1155 is below -0.0025.`
- [medium] RISK_VOLATILE_6: `6-turn risk volatility 0.1192 exceeds 0.0100.`
- [medium] STABILITY_VOLATILE_6: `6-turn stability volatility 0.0995 exceeds 0.0100.`

## L2 Narrative
The observable turn was dominated by intelligence activity (20 of 38 event atoms). Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Named Operational Context
- Named actors: `none`
- Named organizations: `none`
- Named locations: `none`
- Mobile assets: `none`
- Logistics hotspots: `none`
- Pressure hotspots: `none`

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 10: population accounted for 14/38 event atoms, while conflict_pressure remained 0.375 and insurgency_pressure remained 0.333.`
- Evidence: `phase_counts population=14 intelligence=20 rebellion=1 technology=2 | event_type_counts POPULATION_MIGRATION=12 REFUGEE_CRISIS=2`
- Event refs: `EVT_0010_population_001_685050f16b (sha256:685050f16bd172a93aa264afcff8221c446c4429a5317463a93ac9fcd9323bc7) | EVT_0010_population_002_f3bd4f8915 (sha256:f3bd4f8915e366ed84fdb79cc345ac429d48342ba5c0fb4fb2abd036ac80cc6e) | EVT_0010_population_011_43e2f549b0 (sha256:43e2f549b0e5050f298e425fcc06503dc1de1659f442c1f431dfe119c9a0f15e) | EVT_0010_population_006_f109c3b0ed (sha256:f109c3b0ed3bb1052e4792a80cab792e3f8cb2281bd66cfe8cbaf89c3c2654f5) | EVT_0010_population_012_275dd07cc3 (sha256:275dd07cc39dc926278cddc5772ec11ec8063463be491fdcd747deaef0a2e1e9)`
- Falsifier: `This claim is false if recomputing turn 10 from ledger checkpoint sha256:ac67bc38c25681ce1b1f0b08bd4e266b821baa73c520a1da05235096b0ac3ece yields no population events, or if conflict_pressure is not 0.375 in the exported snapshot.`
### Claim 2
- Claim: `Intelligence pressure remained broad, with 17 compromise events touching 10 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=20 | defending_factions=ai_warlord, elari_ascendancy, galactic_union, kaelar_orders, outer_colonies, pmc_syndicate, prime_construct, tharaxian_nomads, velar_imperium, zyphari_compact | event_type_counts INTELLIGENCE_COMPROMISE=17 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0010_intelligence_001_4b598cc44c (sha256:4b598cc44cc0f96dd7c90845b2fedffaef35e6f686a334a3436c90521af72ed1) | EVT_0010_intelligence_017_ccc4d66835 (sha256:ccc4d66835173a7a374e27c2e0bedc5dd3dc1d8dbaefa7a5fa42811fd9818565) | EVT_0010_intelligence_002_de85766e5d (sha256:de85766e5d64c2d5875f234c63b26b600bdcdafc049297acc461f06793b9c0e7) | EVT_0010_intelligence_016_4facaf0cb2 (sha256:4facaf0cb26af119980dd1121fb9bc5ba1013f997ab7a52bd2095a24f23d4a55) | EVT_0010_intelligence_015_a9f7c456ca (sha256:a9f7c456caca2d586d6627ec024f44b22ca769a1ccf6a37bed7768b94a1f62bf)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 3
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 2 diffusion events against 36 non-technology events.`
- Evidence: `phase_count technology=2 | event_type_count TECH_DIFFUSION=2`
- Event refs: `EVT_0010_technology_002_ae8c68f8a5 (sha256:ae8c68f8a5db3ceb02857ebd76da0fb31c734c9bbb761a1156f2eab5120315ca) | EVT_0010_technology_001_3ba2ca7623 (sha256:3ba2ca76239c02e6d7016ff1fa098ec7533a3d4e0bfe19c35be711e9c353fc07)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0010_rebellion_001_ee2105e408` REBELLION_ONSET (type=REBELLION_ONSET, payload=sha256:ee2105e4086babb05c017ec552252315dad04f0929b4f96e3aa99a6e3051da2a)
- `EVT_0010_negotiation_001_e338fbedb7` ULTIMATUM_RESOLVED (type=ULTIMATUM_RESOLVED, payload=sha256:e338fbedb7d07f5f44ba25b4f0ec16200f48e7d92a770cffb5bae8494cee197c)
- `EVT_0010_intelligence_001_4b598cc44c` galactic_union compromised by elari_ascendancy ci_strength=0.206 (type=INTELLIGENCE_COMPROMISE, payload=sha256:4b598cc44cc0f96dd7c90845b2fedffaef35e6f686a334a3436c90521af72ed1)
- `EVT_0010_intelligence_017_ccc4d66835` pmc_syndicate compromised by ai_warlord ci_strength=0.218 (type=INTELLIGENCE_COMPROMISE, payload=sha256:ccc4d66835173a7a374e27c2e0bedc5dd3dc1d8dbaefa7a5fa42811fd9818565)
- `EVT_0010_intelligence_002_de85766e5d` velar_imperium compromised by vorran_clans ci_strength=0.218 (type=INTELLIGENCE_COMPROMISE, payload=sha256:de85766e5d64c2d5875f234c63b26b600bdcdafc049297acc461f06793b9c0e7)

## Deterministic Samples
- `EVT_0010_population_013_d3f2594f54` separatist_confed -> prime_construct migration magnitude=0.0105 (type=POPULATION_MIGRATION, payload=sha256:d3f2594f5482bfedf75af1d9c0ead6853888733fb1f2faf67f26fa2633a97604)
- `EVT_0010_intelligence_003_e1632387f1` outer_colonies compromised by tharaxian_nomads ci_strength=0.220 (type=INTELLIGENCE_COMPROMISE, payload=sha256:e1632387f1e38a1d8f533d64166712f844056a4578b7d357aa0c5508e30aefb4)
- `EVT_0010_intelligence_014_5ea8b61aa9` ai_warlord compromised by prime_construct ci_strength=0.251 (type=INTELLIGENCE_COMPROMISE, payload=sha256:5ea8b61aa9ebb70dbd38b919643317f1282dc6a72fe1df62e93df7055fc03df8)

## Drift From Prior Run
- Baseline run: `true`
- Drift note: `No prior snapshot was available; this report establishes the baseline.`

## Next Step
- Next automation run should resume from turn `10` and advance one additional turn.
