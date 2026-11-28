# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-19T05:04:57.714214-04:00`
- Generated at (UTC): `2026-03-19T09:04:57.714214+00:00`
- Seed: `42`
- Previous turn: `166`
- Current turn: `167`
- Snapshot path: `/sessions/confident-gifted-maxwell/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/sessions/confident-gifted-maxwell/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `6170`
- Ledger checkpoint hash: `sha256:432e91d828f77701fe8baccd745204b8f578879494c882cfe9cf0944eaf5eab5`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/sessions/confident-gifted-maxwell/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260319T090457Z_turn_0167.evidence.json`
- Latest evidence JSON path: `/sessions/confident-gifted-maxwell/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 167: stability=0.356, risk=0.652, v3_events=34`
- Stability index: `0.355790`
- Risk index: `0.652440`
- V3 event count: `34`
- Turn event atoms: `34`

## Component Metrics
- Avg population stability: `0.093327`
- Avg leader legitimacy: `0.306190`
- Avg trust: `0.525074`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `0.002395`
- 3-turn risk slope: `-0.002280`
- 6-turn stability volatility: `0.002458`
- 6-turn risk volatility: `0.002139`
- 6-turn mean event count: `36.833333`

## Alerts
- [high] RISK_HIGH: `Risk index 0.652 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.356 is below threshold 0.480.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`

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
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 167: population accounted for 12/34 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=12 intelligence=13 rebellion=8 technology=1 | event_type_counts POPULATION_MIGRATION=9 REFUGEE_CRISIS=3`
- Event refs: `EVT_0167_population_001_8d0b1496e6 (sha256:8d0b1496e690733a1c778a0a546bc470f563ef4be147dd1f26b9ee9c2b355859) | EVT_0167_population_002_24520c79bf (sha256:24520c79bfd3ac34085603811298545a2d5a8a2409dbd9ccef7977fd2d4648cf) | EVT_0167_population_003_4daaa9cf1b (sha256:4daaa9cf1b97fa72a76a5f3cd6af162958e776b5c46c880cf84a89b5cfa3cc01) | EVT_0167_population_007_62c6fb2099 (sha256:62c6fb2099eabeb64537172bae27e5d9816d28af9fff0cfdf997dd45a6c6cffd) | EVT_0167_population_004_fd968d8167 (sha256:fd968d816701cb9cf80ea273a97e8b0e835f885e6aca858e694803537d583f75)`
- Falsifier: `This claim is false if recomputing turn 167 from ledger checkpoint sha256:432e91d828f77701fe8baccd745204b8f578879494c882cfe9cf0944eaf5eab5 yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, galactic_union, kaelar_orders, separatist_confed.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.420, galactic_union territory=0.800 support=0.408, kaelar_orders territory=0.800 support=0.424, separatist_confed territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=2 STATE_FRAGMENTATION=3`
- Event refs: `EVT_0167_rebellion_005_d719948e55 (sha256:d719948e556e265054c77d1ec1257460694afea80e121723f4abcd7eb6118c82) | EVT_0167_rebellion_002_e8b5eda717 (sha256:e8b5eda717b944976e92845df0ed1c1ebbb5f47fbf78d2cc2af07db25794fc85) | EVT_0167_rebellion_006_6959e7197b (sha256:6959e7197bdb7653a2491094137e0aaf97241f018999f82719f8d33d7608d665) | EVT_0167_rebellion_004_b8426c7f27 (sha256:b8426c7f277141a54905fd6a828be375f429291e2b2f38de2a5f8145ffbe88f2) | EVT_0167_rebellion_003_0df8dc9c4f (sha256:0df8dc9c4f45a91c99dcae31b16a9d33c273e8e4cd9405bb7538895431b0e5df)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 10 compromise events touching 8 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=13 | defending_factions=ai_warlord, elari_ascendancy, galactic_union, prime_construct, separatist_confed, tharaxian_nomads, vorran_clans, zyphari_compact | event_type_counts INTELLIGENCE_COMPROMISE=10 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0167_intelligence_004_72a600af4f (sha256:72a600af4f8f12dc2486d65bc8e3a08231a3a0839a1b2f69046625aad34a2f7d) | EVT_0167_intelligence_007_716a6f9638 (sha256:716a6f963899bbbbcd32b8e8c950014222be0f8d2ab2e41e51e9a2905fab1329) | EVT_0167_intelligence_005_8997ae7986 (sha256:8997ae79867ed8d196806553e19964046b4d1bd9c80c2d9819b634068b5dd93e) | EVT_0167_intelligence_008_1afa50cb3e (sha256:1afa50cb3ec8631577c570204da51ad3e1c619ab9c4830e907fb1ff41def5584) | EVT_0167_intelligence_003_abdeb21c36 (sha256:abdeb21c3663d5a2cc5645a840d762ee807da610cddcd578e0ba6c7e198e944b)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 1 diffusion events against 33 non-technology events.`
- Evidence: `phase_count technology=1 | event_type_count TECH_DIFFUSION=1`
- Event refs: `EVT_0167_technology_001_e465fb2cc1 (sha256:e465fb2cc18c675f4a7b6b4d4f23117c0a5914a5667a589a4ffa6cf266c3cdc8)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0167_population_001_8d0b1496e6` galactic_union refugee stress=0.570 refugee_population=1.513 (type=REFUGEE_CRISIS, payload=sha256:8d0b1496e690733a1c778a0a546bc470f563ef4be147dd1f26b9ee9c2b355859)
- `EVT_0167_rebellion_005_d719948e55` kaelar_orders civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:d719948e556e265054c77d1ec1257460694afea80e121723f4abcd7eb6118c82)
- `EVT_0167_rebellion_002_e8b5eda717` ai_warlord civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:e8b5eda717b944976e92845df0ed1c1ebbb5f47fbf78d2cc2af07db25794fc85)
- `EVT_0167_rebellion_001_fc4a997c33` SEPARATIST_DECLARATION (type=SEPARATIST_DECLARATION, payload=sha256:fc4a997c33b69271528ac5a296fe631223e67ed1403dc158d3c5e50170248eb6)
- `EVT_0167_rebellion_006_6959e7197b` kaelar_orders fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:6959e7197bdb7653a2491094137e0aaf97241f018999f82719f8d33d7608d665)

## Deterministic Samples
- `EVT_0167_intelligence_007_716a6f9638` tharaxian_nomads compromised by crimson_pact ci_strength=0.214 (type=INTELLIGENCE_COMPROMISE, payload=sha256:716a6f963899bbbbcd32b8e8c950014222be0f8d2ab2e41e51e9a2905fab1329)
- `EVT_0167_population_011_160fa88b0a` tharaxian_nomads -> vorran_clans migration magnitude=0.0146 (type=POPULATION_MIGRATION, payload=sha256:160fa88b0a976b14d0082abfbb00910763498b976a6ba640addf27737378a0bb)
- `EVT_0167_population_010_b1c8a92fc3` pmc_syndicate -> zyphari_compact migration magnitude=0.0059 (type=POPULATION_MIGRATION, payload=sha256:b1c8a92fc329c1f4f75ab0c6ebaa1d88a9d4ac1dadbe9387dbb1bc0442d1c45c)

## Drift From Prior Run
- Stability delta: `+0.000309`
- Risk delta: `-0.000247`
- Prior summary: `Turn 166: stability=0.355, risk=0.653, v3_events=45`

## Next Step
- Next automation run should resume from turn `167` and advance one additional turn.
