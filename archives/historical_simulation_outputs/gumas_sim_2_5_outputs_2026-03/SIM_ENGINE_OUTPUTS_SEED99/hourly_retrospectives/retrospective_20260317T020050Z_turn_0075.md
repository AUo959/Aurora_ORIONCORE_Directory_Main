# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-16T22:00:50.437737-04:00`
- Generated at (UTC): `2026-03-17T02:00:50.437737+00:00`
- Seed: `99`
- Previous turn: `0`
- Current turn: `75`
- Snapshot path: `/tmp/seed99_snap_t0075.json`
- Event ledger path: `/tmp/advanced_event_ledger.ndjson`
- Event ledger records: `2625`
- Ledger checkpoint hash: `sha256:c05ce5605d9972f8ad0e384ae830a10ad80043a9bcf2fc10b390a90134b9d76b`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/sessions/admiring-practical-archimedes/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS_SEED99/hourly_retrospectives/retrospective_20260317T020050Z_turn_0075.evidence.json`
- Latest evidence JSON path: `/sessions/admiring-practical-archimedes/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS_SEED99/latest_t0075_evidence.json`

## Current Snapshot
- Summary: `Turn 75: stability=0.382, risk=0.644, v3_events=34`
- Stability index: `0.381860`
- Risk index: `0.643560`
- V3 event count: `34`
- Turn event atoms: `34`

## Component Metrics
- Avg population stability: `0.161292`
- Avg leader legitimacy: `0.299524`
- Avg trust: `0.542204`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.833333`

## Trend Metrics
- 3-turn stability slope: `-0.036500`
- 3-turn risk slope: `0.020000`
- 6-turn stability volatility: `0.074881`
- 6-turn risk volatility: `0.082579`
- 6-turn mean event count: `35.000000`

## Alerts
- [high] RISK_HIGH: `Risk index 0.644 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.382 is below threshold 0.480.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.833 exceeds 0.500.`
- [medium] RISK_UPTREND_3: `3-turn risk slope +0.0200 exceeds +0.0025.`
- [medium] STABILITY_DOWNTREND_3: `3-turn stability slope -0.0365 is below -0.0025.`
- [medium] RISK_VOLATILE_6: `6-turn risk volatility 0.0826 exceeds 0.0100.`
- [medium] STABILITY_VOLATILE_6: `6-turn stability volatility 0.0749 exceeds 0.0100.`

## L2 Narrative
The observable turn was dominated by intelligence activity (13 of 34 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Named Operational Context
- Named actors: `none`
- Named organizations: `none`
- Named locations: `none`
- Mobile assets: `none`
- Logistics hotspots: `none`
- Pressure hotspots: `none`

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 75: population accounted for 12/34 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.833.`
- Evidence: `phase_counts population=12 intelligence=13 rebellion=6 technology=3 | event_type_counts POPULATION_MIGRATION=9 REFUGEE_CRISIS=3`
- Event refs: `EVT_0075_population_002_14ba6d5a5a (sha256:14ba6d5a5ada1f9dca0a6dce8d6324d95b38436343d8cff54ecf6e95f3945fa1) | EVT_0075_population_001_1a78189e7f (sha256:1a78189e7fb0a6538b58366b08aa9df857eab38ae81ab8c905e8657d2c0501eb) | EVT_0075_population_003_2186283ec4 (sha256:2186283ec49b92a2af385f06988262287fabad272eab8bf45daa4ab16a49561d) | EVT_0075_population_007_ca9739ba1d (sha256:ca9739ba1d17da978627164e10b4335f313b8bef95d24f3d2019ed9f855bcd8f) | EVT_0075_population_009_c7ed47657c (sha256:c7ed47657c6f7dc5b90becc66c95814ed742f26175173554eee49e1527e2354b)`
- Falsifier: `This claim is false if recomputing turn 75 from ledger checkpoint sha256:c05ce5605d9972f8ad0e384ae830a10ad80043a9bcf2fc10b390a90134b9d76b yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, outer_colonies, separatist_confed, velar_imperium.`
- Evidence: `active_insurgency_count=5 | civil_war_factions=ai_warlord territory=0.800 support=0.363, outer_colonies territory=0.800 support=0.423, separatist_confed territory=0.800 support=0.392, velar_imperium territory=0.800 support=0.428 | event_type_counts CIVIL_WAR_ONSET=3 STATE_FRAGMENTATION=3`
- Event refs: `EVT_0075_rebellion_005_598b6f1d88 (sha256:598b6f1d8825e74556a4136692867bb5aa3a1af08bf9d0be3f1c94c2708944e9) | EVT_0075_rebellion_003_676ce57eb5 (sha256:676ce57eb5522163abcfe15b61e8a92f1a91e639f2aaa05fe4be04e4e42154cf) | EVT_0075_rebellion_001_69a68ecfeb (sha256:69a68ecfebf66173a093d4e59d0f33c8ada50fdadb3296304fadba7adbf77dce) | EVT_0075_rebellion_006_dd6cec99f8 (sha256:dd6cec99f8f3c6a3151ea516e8eb7aff59d530cb3dd7225acc82eab3bc065a7f) | EVT_0075_rebellion_004_a6f7fd533e (sha256:a6f7fd533e68d12063746743884da943556a7179d97f7d4e79b62c509a332260)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 10 compromise events touching 9 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=13 | defending_factions=ai_warlord, crimson_pact, elari_ascendancy, galactic_union, pmc_syndicate, prime_construct, separatist_confed, velar_imperium, vorran_clans | event_type_counts INTELLIGENCE_COMPROMISE=10 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0075_intelligence_001_e69609ae05 (sha256:e69609ae0541000a34b7ff7b4adb97afb82867a7f57d38456ef856ad7df5a26c) | EVT_0075_intelligence_005_e7aeb69810 (sha256:e7aeb6981083b955f24d61fdf23c576574f3a9acb28d6439e077d57b0a73541d) | EVT_0075_intelligence_002_89b44efa59 (sha256:89b44efa590f2799a0f6b842706e279c8f4fbf6a14c0cbbd13c99228fbe19184) | EVT_0075_intelligence_003_db73db162a (sha256:db73db162aeec85acd8159b820a70bdd16b5694a0e5cd654ce4293d3dfc545b1) | EVT_0075_intelligence_006_d82941c5d3 (sha256:d82941c5d3b8f647f5a9f93be01a48d33ec65501dd4310a70097f76b1dfaeb79)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 3 diffusion events against 31 non-technology events.`
- Evidence: `phase_count technology=3 | event_type_count TECH_DIFFUSION=3`
- Event refs: `EVT_0075_technology_001_ad3d29540a (sha256:ad3d29540aba36d00e3fef48885cb6802581ccff02856e5c1a2b84122b903169) | EVT_0075_technology_002_29e01de3da (sha256:29e01de3da7a4d7b0e6d0798fdf780f3ddaa25f5d003108ac84dad6e19f16cd4) | EVT_0075_technology_003_1bca545558 (sha256:1bca545558246de5046b2c18281c9a72ab337b3f181ae0280cbe2c8e61a112ba)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0075_rebellion_005_598b6f1d88` separatist_confed civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:598b6f1d8825e74556a4136692867bb5aa3a1af08bf9d0be3f1c94c2708944e9)
- `EVT_0075_rebellion_003_676ce57eb5` outer_colonies civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:676ce57eb5522163abcfe15b61e8a92f1a91e639f2aaa05fe4be04e4e42154cf)
- `EVT_0075_rebellion_001_69a68ecfeb` velar_imperium civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:69a68ecfebf66173a093d4e59d0f33c8ada50fdadb3296304fadba7adbf77dce)
- `EVT_0075_rebellion_006_dd6cec99f8` separatist_confed fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:dd6cec99f8f3c6a3151ea516e8eb7aff59d530cb3dd7225acc82eab3bc065a7f)
- `EVT_0075_rebellion_004_a6f7fd533e` outer_colonies fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:a6f7fd533e68d12063746743884da943556a7179d97f7d4e79b62c509a332260)

## Deterministic Samples
- `EVT_0075_intelligence_012_98234d1b6c` prime_construct surveillance=totalitarian legitimacy_penalty=-0.025 (type=SURVEILLANCE_EXPANSION, payload=sha256:98234d1b6ca96e0356aadc01fc688124d9bd7046bdef43b792c49610c6666b20)
- `EVT_0075_technology_001_ad3d29540a` prime_construct -> pmc_syndicate biotech amount=0.0191 (type=TECH_DIFFUSION, payload=sha256:ad3d29540aba36d00e3fef48885cb6802581ccff02856e5c1a2b84122b903169)
- `EVT_0075_population_004_27023fe64d` elari_ascendancy -> galactic_union migration magnitude=0.0104 (type=POPULATION_MIGRATION, payload=sha256:27023fe64d38b74066bc389039c0d1fcb343a1c22e8b249d9992b908be354b03)

## Drift From Prior Run
- Baseline run: `true`
- Drift note: `No prior snapshot was available; this report establishes the baseline.`

## Next Step
- Next automation run should resume from turn `75` and advance one additional turn.
