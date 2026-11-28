# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-16T02:05:21.948314-04:00`
- Generated at (UTC): `2026-03-16T06:05:21.948314+00:00`
- Seed: `42`
- Previous turn: `149`
- Current turn: `150`
- Snapshot path: `/sessions/sleepy-pensive-allen/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/sessions/sleepy-pensive-allen/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `5503`
- Ledger checkpoint hash: `sha256:d880fc353f21455ccbcf9c58091ca557e5a08d9af3a356cf9cb4e655783d109f`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/sessions/sleepy-pensive-allen/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260316T060521Z_turn_0150.evidence.json`
- Latest evidence JSON path: `/sessions/sleepy-pensive-allen/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 150: stability=0.359, risk=0.649, v3_events=32`
- Stability index: `0.359309`
- Risk index: `0.649393`
- V3 event count: `32`
- Turn event atoms: `32`

## Component Metrics
- Avg population stability: `0.096129`
- Avg leader legitimacy: `0.309714`
- Avg trust: `0.530999`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `0.000155`
- 3-turn risk slope: `-0.000303`
- 6-turn stability volatility: `0.004818`
- 6-turn risk volatility: `0.004656`
- 6-turn mean event count: `35.833333`

## Alerts
- [high] RISK_HIGH: `Risk index 0.649 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.359 is below threshold 0.480.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`

## L2 Narrative
The observable turn was dominated by population activity (12 of 32 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Named Operational Context
- Named actors: `none`
- Named organizations: `none`
- Named locations: `none`
- Mobile assets: `none`
- Logistics hotspots: `none`
- Pressure hotspots: `none`

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 150: population accounted for 12/32 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=12 intelligence=12 rebellion=6 technology=2 | event_type_counts POPULATION_MIGRATION=9 REFUGEE_CRISIS=3`
- Event refs: `EVT_0150_population_001_ff7ebde38e (sha256:ff7ebde38e6d220dfb381c57442f5047f806b3fde0d25dceccbea16be6b2d85f) | EVT_0150_population_002_0d8ef921b7 (sha256:0d8ef921b7e9ee0e3169cc822239d1ae1db7a4fd1e889459e5842abc67933204) | EVT_0150_population_003_e82629fd2c (sha256:e82629fd2c619b56eb76850202e343e8e4c7389aedd78859f7b806e872da60d7) | EVT_0150_population_008_35ff54bb83 (sha256:35ff54bb836a55641862ac4ab49970e5763c9b5bd3cebc6b4efb3416645c7ca8) | EVT_0150_population_005_c4bb027ac9 (sha256:c4bb027ac97ca4e5aaa4e51ba78dc13e55f60fca2bb8c0aeaaa1c2ad217a8d8b)`
- Falsifier: `This claim is false if recomputing turn 150 from ledger checkpoint sha256:d880fc353f21455ccbcf9c58091ca557e5a08d9af3a356cf9cb4e655783d109f yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, galactic_union, kaelar_orders, separatist_confed.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.420, galactic_union territory=0.800 support=0.408, kaelar_orders territory=0.800 support=0.424, separatist_confed territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=1 STATE_FRAGMENTATION=4`
- Event refs: `EVT_0150_rebellion_003_448545f63a (sha256:448545f63a98535f2290428fa2412c738d50cbdc85fd787882dec18bfa5e8eee) | EVT_0150_rebellion_005_31ab8d52d7 (sha256:31ab8d52d7d5c5223d3a2cf1310350a98c287c1f03a5372538bfad892e8dd551) | EVT_0150_rebellion_004_6d0e0654d9 (sha256:6d0e0654d9dcb7e7fb44253865dfa781b6611a89d9e84c7c29b6a1a9517447c9) | EVT_0150_rebellion_002_a912175783 (sha256:a91217578313e373e42a252097797948a4976929e423a4e77d101b794fa47395) | EVT_0150_rebellion_001_b65b243ef5 (sha256:b65b243ef5ce781f0a9bad2367c82536791e8ae004f1ac5acfab6ec5cd5c2373)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 9 compromise events touching 6 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=12 | defending_factions=crimson_pact, kaelar_orders, outer_colonies, velar_imperium, vorran_clans, zyphari_compact | event_type_counts INTELLIGENCE_COMPROMISE=9 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0150_intelligence_008_e5fe62de3a (sha256:e5fe62de3accbc55ed080cb5fb54ce2fd7bc61dfa93debada0a1b224100889e3) | EVT_0150_intelligence_006_b1c5e8d12a (sha256:b1c5e8d12a327ae460ac8f36377fcf80b43bc8d76249de8d92b8f0e0a93726f3) | EVT_0150_intelligence_004_04756ca3aa (sha256:04756ca3aa3895a25675729208b2a716edb284aa335ddc344a6608e35c0ccabe) | EVT_0150_intelligence_005_9999615253 (sha256:9999615253fa8b00454806b34a4271f1740d2016bc747f5caed38d1d339bf1ee) | EVT_0150_intelligence_002_57b21500c7 (sha256:57b21500c7be9e9291399bd846a401054677f9fe1c48f471e62001d8d11324fd)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 2 diffusion events against 30 non-technology events.`
- Evidence: `phase_count technology=2 | event_type_count TECH_DIFFUSION=2`
- Event refs: `EVT_0150_technology_001_4cfcc1f60b (sha256:4cfcc1f60b717ffc3c57d386744df883c51cf56ff5bc1f16a5e55dde91b78f26) | EVT_0150_technology_002_69420d07c1 (sha256:69420d07c1f5b51143ee01856afd3d5b37e45d3473f8cb599431b0ab9a835a2e)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0150_population_001_ff7ebde38e` galactic_union refugee stress=0.552 refugee_population=1.513 (type=REFUGEE_CRISIS, payload=sha256:ff7ebde38e6d220dfb381c57442f5047f806b3fde0d25dceccbea16be6b2d85f)
- `EVT_0150_rebellion_003_448545f63a` separatist_confed civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:448545f63a98535f2290428fa2412c738d50cbdc85fd787882dec18bfa5e8eee)
- `EVT_0150_rebellion_005_31ab8d52d7` kaelar_orders fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:31ab8d52d7d5c5223d3a2cf1310350a98c287c1f03a5372538bfad892e8dd551)
- `EVT_0150_rebellion_004_6d0e0654d9` separatist_confed fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:6d0e0654d9dcb7e7fb44253865dfa781b6611a89d9e84c7c29b6a1a9517447c9)
- `EVT_0150_rebellion_002_a912175783` ai_warlord fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:a91217578313e373e42a252097797948a4976929e423a4e77d101b794fa47395)

## Deterministic Samples
- `EVT_0150_population_007_0d76f2e06a` elari_ascendancy -> zyphari_compact migration magnitude=0.0097 (type=POPULATION_MIGRATION, payload=sha256:0d76f2e06aaafa1bcf8073f23805f65b3042df7aa63c3f2b3a191dd4e089b492)
- `EVT_0150_population_009_f715f079db` kaelar_orders -> elari_ascendancy migration magnitude=0.0064 (type=POPULATION_MIGRATION, payload=sha256:f715f079db81a62468ab70bed674011ca7dd0548ab09a52cad765203bc4f439b)
- `EVT_0150_population_010_ca5402c965` prime_construct -> kaelar_orders migration magnitude=0.0132 (type=POPULATION_MIGRATION, payload=sha256:ca5402c9653dd6f812058ccefd85d159b107cedbed10abd9f013d69956b4b572)

## Drift From Prior Run
- Stability delta: `+0.000669`
- Risk delta: `-0.000826`
- Prior summary: `Turn 149: stability=0.359, risk=0.650, v3_events=30`

## Next Step
- Next automation run should resume from turn `150` and advance one additional turn.
