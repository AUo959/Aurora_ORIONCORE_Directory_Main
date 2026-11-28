# Hourly Sim Retrospective

## Run Context
- Generated at (ET): `2026-03-19T16:05:08.022819-04:00`
- Generated at (UTC): `2026-03-19T20:05:08.022819+00:00`
- Seed: `42`
- Previous turn: `177`
- Current turn: `178`
- Snapshot path: `/sessions/gallant-festive-cannon/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_skill_output.json`
- Event ledger path: `/sessions/gallant-festive-cannon/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/advanced_event_ledger.ndjson`
- Event ledger records: `6601`
- Ledger checkpoint hash: `sha256:3d93cd05e67bb02a696566b6e6615aea418d7c7b2becbe719073082433058363`
- Run anchor hash: `sha256:78de30a891c0d5068af78cc484cbe390e0c4933c7e6820a6a62e54d88f622366`
- Evidence JSON path: `/sessions/gallant-festive-cannon/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospectives/retrospective_20260319T200508Z_turn_0178.evidence.json`
- Latest evidence JSON path: `/sessions/gallant-festive-cannon/mnt/Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/hourly_retrospective_latest_evidence.json`

## Current Snapshot
- Summary: `Turn 178: stability=0.353, risk=0.655, v3_events=40`
- Stability index: `0.353289`
- Risk index: `0.654983`
- V3 event count: `40`
- Turn event atoms: `40`

## Component Metrics
- Avg population stability: `0.085451`
- Avg leader legitimacy: `0.307095`
- Avg trust: `0.525010`
- Conflict pressure: `0.000000`
- Insurgency pressure: `0.666667`

## Trend Metrics
- 3-turn stability slope: `-0.002355`
- 3-turn risk slope: `0.001991`
- 6-turn stability volatility: `0.002209`
- 6-turn risk volatility: `0.002000`
- 6-turn mean event count: `39.166667`

## Alerts
- [high] RISK_HIGH: `Risk index 0.655 is above threshold 0.540.`
- [high] STABILITY_LOW: `Stability index 0.353 is below threshold 0.480.`
- [medium] EVENT_SURGE: `V3 event count 40 is above threshold 35.`
- [medium] INSURGENCY_PRESSURE_HIGH: `Insurgency pressure 0.667 exceeds 0.500.`

## L2 Narrative
The observable turn was dominated by intelligence activity (16 of 40 event atoms). Civil-war state persisted across 4 factions, so L2 instability is still being carried by insurgency rather than interstate conflict. Intelligence compromise remained systemic, with compromise/surveillance activity concentrated in the same turn as civilian stress. Technology transfer continued, but only as a secondary background signal.

## Named Operational Context
- Named actors: `none`
- Named organizations: `none`
- Named locations: `none`
- Mobile assets: `none`
- Logistics hotspots: `none`
- Pressure hotspots: `none`

## Falsifiable L2 Claims
### Claim 1
- Claim: `Civilian stress and displacement remained a major pressure vector in turn 178: population accounted for 15/40 event atoms, while conflict_pressure remained 0.000 and insurgency_pressure remained 0.667.`
- Evidence: `phase_counts population=15 intelligence=16 rebellion=7 technology=2 | event_type_counts POPULATION_MIGRATION=13 REFUGEE_CRISIS=2`
- Event refs: `EVT_0178_population_001_4fe6f78b77 (sha256:4fe6f78b776369990061a09c732dcffb0259f60e369f563e70ebe5233db30507) | EVT_0178_population_002_fac17d4226 (sha256:fac17d42262c577747650f44284f4ac44eae23e28329f553509eed0724024d1a) | EVT_0178_population_006_252d22f96b (sha256:252d22f96b0651bcdff3c3d251fca17fbcfddd7d4b94e005cd67ea0c149166c6) | EVT_0178_population_011_0f5b326c28 (sha256:0f5b326c28412954afdef61e1d32e8b23c86b27fc5912e115f20051673957cf5) | EVT_0178_population_010_78d2cd296f (sha256:78d2cd296f657a6f45e426f0ec257cc3a555c519a697d70d66aadaf4e34ef987)`
- Falsifier: `This claim is false if recomputing turn 178 from ledger checkpoint sha256:3d93cd05e67bb02a696566b6e6615aea418d7c7b2becbe719073082433058363 yields no population events, or if conflict_pressure is not 0.000 in the exported snapshot.`
### Claim 2
- Claim: `Civil-war conditions persisted in 4 factions: ai_warlord, galactic_union, kaelar_orders, separatist_confed.`
- Evidence: `active_insurgency_count=4 | civil_war_factions=ai_warlord territory=0.800 support=0.420, galactic_union territory=0.800 support=0.408, kaelar_orders territory=0.800 support=0.424, separatist_confed territory=0.800 support=0.434 | event_type_counts CIVIL_WAR_ONSET=2 STATE_FRAGMENTATION=3`
- Event refs: `EVT_0178_rebellion_005_681a0e3e18 (sha256:681a0e3e182ca38237c45e8511fe49c20ad4cb0af793478059a679236a707bc2) | EVT_0178_rebellion_001_21d18cb1cf (sha256:21d18cb1cf5d6bacaf1647c1ea4bb3ef3070eb25f75c6a5aa18cf12acf5e8d91) | EVT_0178_rebellion_006_e331e6a835 (sha256:e331e6a8359617f72e5d00731b1a1ed991daa4349f35818015f16b748348a243) | EVT_0178_rebellion_004_fd71ee7c87 (sha256:fd71ee7c87dc06b8a9fc7ded33b14da31aa66ff2a496675236927fa324790655) | EVT_0178_rebellion_002_6c32185440 (sha256:6c32185440ddc206364f065d64279701d7ae3d6c28f565715f759af72dc621b8)`
- Falsifier: `This claim is false if the exported `v3_state.insurgencies` list does not contain these factions with `phase=civil_war`, or if the rebellion events referenced above are absent from the same ledger checkpoint.`
### Claim 3
- Claim: `Intelligence pressure remained broad, with 13 compromise events touching 8 defending factions and 3 surveillance expansions.`
- Evidence: `phase_count intelligence=16 | defending_factions=ai_warlord, crimson_pact, elari_ascendancy, kaelar_orders, outer_colonies, prime_construct, velar_imperium, zyphari_compact | event_type_counts INTELLIGENCE_COMPROMISE=13 SURVEILLANCE_EXPANSION=3`
- Event refs: `EVT_0178_intelligence_011_f4a4639e49 (sha256:f4a4639e49a91700ee67b30de8c09d4cdae69792220a1242ac28d159770ed71a) | EVT_0178_intelligence_007_1948e56f22 (sha256:1948e56f2286859c71b7546e60252c79c4fd3333d95402147eb5a504917f384d) | EVT_0178_intelligence_012_41ff4905df (sha256:41ff4905dfc11642a305be8e34bfa8f1e8ea5841a8c1d6503cc2b5a2ae0eaa12) | EVT_0178_intelligence_003_c2f380eb6c (sha256:c2f380eb6c04a50de1939da1f331cc64df012997c4c5b26b81ac67c4ec5a355f) | EVT_0178_intelligence_009_6b2eadf14a (sha256:6b2eadf14a7e1d0930cacde454be00273038928b527ebbfd7f6d17e2a0cf18b6)`
- Falsifier: `This claim is false if replaying the same turn yields fewer intelligence events or a different defending-faction set from the same event IDs.`
### Claim 4
- Claim: `Technology diffusion remained a background channel rather than the dominant driver, with 2 diffusion events against 38 non-technology events.`
- Evidence: `phase_count technology=2 | event_type_count TECH_DIFFUSION=2`
- Event refs: `EVT_0178_technology_002_2adea234f1 (sha256:2adea234f1871a8cf902c370b8025876ab42f4b6923110a9e92f5b1aadf5df79) | EVT_0178_technology_001_c0bff32da0 (sha256:c0bff32da04df3e62453605be972d8e141c6795376f6dbafdc10558cc1ac9b88)`
- Falsifier: `This claim is false if technology becomes the dominant phase count for the same turn or if the listed diffusion events cannot be found in the ledger checkpoint.`

## Event Spotlights
- `EVT_0178_rebellion_003_ae5d288750` SEPARATIST_DECLARATION (type=SEPARATIST_DECLARATION, payload=sha256:ae5d288750f9ac53cdb8d4ca0456405ef9554061295cab52574cd5060f7fc93c)
- `EVT_0178_population_001_4fe6f78b77` galactic_union refugee stress=0.579 refugee_population=1.513 (type=REFUGEE_CRISIS, payload=sha256:4fe6f78b776369990061a09c732dcffb0259f60e369f563e70ebe5233db30507)
- `EVT_0178_rebellion_005_681a0e3e18` kaelar_orders civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:681a0e3e182ca38237c45e8511fe49c20ad4cb0af793478059a679236a707bc2)
- `EVT_0178_rebellion_001_21d18cb1cf` galactic_union civil war onset insurgent_strength=1.000 territory=0.800 (type=CIVIL_WAR_ONSET, payload=sha256:21d18cb1cf5d6bacaf1647c1ea4bb3ef3070eb25f75c6a5aa18cf12acf5e8d91)
- `EVT_0178_rebellion_006_e331e6a835` kaelar_orders fragmentation_risk=0.800 territory_split=0.800 (type=STATE_FRAGMENTATION, payload=sha256:e331e6a8359617f72e5d00731b1a1ed991daa4349f35818015f16b748348a243)

## Deterministic Samples
- `EVT_0178_intelligence_004_3f83936daf` outer_colonies compromised by tharaxian_nomads ci_strength=0.216 (type=INTELLIGENCE_COMPROMISE, payload=sha256:3f83936dafd16a5aae38bbe24a5b0f0c8a1b4720ab607ebf5a692d87388e7e2b)
- `EVT_0178_population_006_252d22f96b` elari_ascendancy -> velar_imperium migration magnitude=0.0192 (type=POPULATION_MIGRATION, payload=sha256:252d22f96b0651bcdff3c3d251fca17fbcfddd7d4b94e005cd67ea0c149166c6)
- `EVT_0178_population_004_27053b268f` tharaxian_nomads -> galactic_union migration magnitude=0.0085 (type=POPULATION_MIGRATION, payload=sha256:27053b268fc0fd5757e794c58ed01b3159d884aea644166f758aa5386b72ac58)

## Drift From Prior Run
- Stability delta: `+0.000203`
- Risk delta: `-0.000266`
- Prior summary: `Turn 177: stability=0.353, risk=0.655, v3_events=45`

## Next Step
- Next automation run should resume from turn `178` and advance one additional turn.
