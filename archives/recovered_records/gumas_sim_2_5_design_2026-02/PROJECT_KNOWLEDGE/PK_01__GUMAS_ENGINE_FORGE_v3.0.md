# PK-01 | GUMAS Engine v3.0 — FORGE Manifest
**Anchor:** GUMAS-ENGINE-FORGE-V3 | **Seed:** EOS_SEED_ORION | **Ethics:** Picard_Delta_3
**Date:** 2026-02-19 | **Status:** COMPLETE — 45/45 tests passing

---

## Delivered Modules (v3.0 additions ~4,196 LOC; total with v2.0 base ~14,029)

| File | Role | LOC |
|------|------|-----|
| `population.py` | Phase 16 — Population & Demographics | ~380 |
| `technology.py` | Phase 17 — Technology Development Tree | ~530 |
| `negotiation.py` | Phase 18 — Advanced Diplomacy & Negotiation | ~450 |
| `intelligence.py` | Phase 19 — Intelligence Network | ~440 |
| `rebellion.py` | Phase 20 — Rebellion & State Fragmentation | ~420 |
| `models_v3_ext.py` | GUMASStateV3Extension + TickResultV3 + scenario init | ~200 |
| `engine_v3_patch.py` | GUMASEngineV3Mixin + GUMASEngineV3 (20-phase integration) | ~340 |
| `validate_v3.py` | 45-test validation suite | ~814 |
| `charforge.py` | CharForge — ORION Capsule Bundle v0.2.0 generator/loader | ~1,076 |

---

## New Subsystems (Phases 16–20)

**Phase 16 — Population (`population.py`)**
Logistic growth (Verhulst), cross-faction migration, refugee generation, demographic stress index, conscription capacity.
Formulas: `calc_population_growth`, `calc_migration_pressure`, `calc_conscription_capacity`, `calc_demographic_stress`, `calc_refugee_generation`, `calc_war_casualties`

**Phase 17 — Technology (`technology.py`)**
R&D with diminishing returns (0–5.0 scale), 20-node canonical tech tree (8 domains), passive diffusion between high-trust factions, combat/economic multipliers, tech espionage yield.
Formulas: `calc_tech_advance_rate`, `calc_tech_diffusion`, `calc_military_tech_advantage`, `calc_civilian_tech_multiplier`, `calc_tech_espionage_yield`

**Phase 18 — Negotiation (`negotiation.py`)**
Multi-round treaty negotiation, BATNA modeling, concession exchange, back-channel diplomacy, ultimatum mechanics.
Formulas: `calc_negotiation_success`, `calc_concession_threshold`, `calc_batna_strength`, `calc_diplomatic_crisis_severity`, `calc_back_channel_trust_boost`, `calc_ultimatum_compliance`

**Phase 19 — Intelligence (`intelligence.py`)**
SIGINT/HUMINT/IMINT/OSINT/CYBINT collection, multi-source fusion synergy, counter-intelligence, surveillance state levels (Open→Totalitarian) with legitimacy penalties, inter-ally sharing.
Formulas: `calc_sigint_yield`, `calc_humint_penetration`, `calc_intelligence_fusion`, `calc_counter_intel_pressure`, `calc_surveillance_legitimacy_penalty`

**Phase 20 — Rebellion (`rebellion.py`)**
Insurgency onset (demographic stress + low legitimacy), insurgency strength vs. repression, civil war escalation (quadratic model), state fragmentation (Picard_Delta_3 gated), separatist declarations.
Formulas: `calc_rebellion_onset_probability`, `calc_insurgency_strength`, `calc_state_fragmentation_risk`, `calc_repression_effectiveness`, `calc_civil_war_escalation`

---

## New Event Types (18)

```
POPULATION_MIGRATION, REFUGEE_CRISIS, MASS_CONSCRIPTION
TECH_BREAKTHROUGH_ADVANCED, TECH_DIFFUSION, TECH_NODE_UNLOCKED
DIPLOMATIC_AGREEMENT, DIPLOMATIC_CRISIS, BACK_CHANNEL_DEAL
ULTIMATUM_ISSUED, ULTIMATUM_RESOLVED
INTELLIGENCE_SHARING, INTELLIGENCE_COMPROMISE, SURVEILLANCE_EXPANSION
REBELLION_ONSET, CIVIL_WAR_ONSET, STATE_FRAGMENTATION, SEPARATIST_DECLARATION
```

---

## Cross-Module Feedback Writes (`engine_v3_patch.py`)

| v3.0 Source | v2.0 Target | Effect |
|-------------|-------------|--------|
| `tech_combat_multipliers` | `FactionState.military_strength` | Soft pull toward tech-boosted ceiling |
| `tech_economic_multipliers` | `FactionState.economic_potential` | Raises economic ceiling |
| `calc_civilian_tech_multiplier` | `FactionState.economic_strength` | Direct per-turn boost |
| `insurgency.territory_controlled` | military, economic, population_stability | Drag reduction per insurgency |
| `surveillance_legitimacy_penalty` | `LeaderState.public_legitimacy` | Per-turn legitimacy drain |
| Concluded negotiations `trust_delta` | `FactionState.trust_scores` | Trust update on deal |

---

## CharForge — ORION Capsule Bundle Standard v0.2.0

Every GUMAS character (leader/faction pair) generates a portable 7-file capsule.

### Seven-File Capsule Invariant

| File | Content | Source |
|------|---------|--------|
| `identity.json` | capsule_id, declared_layer (L2), ethics_protocol, anchor_seed, role | `LeaderState` |
| `traits.json` | voice (tone/cadence/avoid), values, constraints | `BiasType` + `FactionType` |
| `knowledge.jsonl` | identity synopsis, bias pattern, faction posture, stressor history, trust relationships | `LeaderState` + `FactionState` |
| `cns.yaml` | tool_policy, retrieval config (tag_overlap, top_k=5), self_checks | Calibrated from `oversight_resistance` |
| `state.bin` | 21 × float16 little-endian state vector | Encoded from `LeaderState` + `FactionState` |
| `runtime.py` | stdlib-only validate/compile/state CLI | Spec-verbatim |
| `manifest.json` | SHA-256 records for all six non-manifest files | Computed by `_build_manifest()` |

### State Vector Layout (21 × float16)

```
[0]  bias_intensity              [7]  public_legitimacy
[1]  plasticity                  [8]  elite_support
[2]  evidence_gain_multiplier/2  [9]  institutional_control
[3]  risk_tolerance             [10]  war_pressure
[4]  diplomacy_openness         [11]  economic_shock (abs)
[5]  escalation_threshold       [12]  military_strength
[6]  oversight_resistance       [13]  economic_strength
                                [14]  technology_level
                                [15]  population_stability
                                [16]  reputation
                                [17]  verification_demand
                                [18]  deal_discount
                                [19]  coalition_invite_weight
                                [20]  economic_potential
```

### CharForge Public API

| Function | Purpose |
|----------|---------|
| `generate_capsule(leader, faction, output_dir)` | Generate full 7-file bundle + BUILD_RECEIPT |
| `load_capsule(bundle_path)` | Reconstruct `(LeaderState, FactionState)` from bundle |
| `tick_update_state_bin(leader, faction, bundle_path)` | Sync state.bin + manifest after each tick |
| `verify_capsule(bundle_path)` | SHA-256 integrity check; True/False |
| `capsule_summary(bundle_path)` | Diagnostic dict without model import |
| `generate_all_capsules(world_state, output_dir)` | Batch-generate for all leaders in GUMASState |

`style_ctl` activates automatically when `oversight_resistance > 0.4` to suppress authoritarian tone-bleed into the narrative layer.

---

## Validation

```
45/45 tests passed
Sections: Population (6) | Technology (5) | Negotiation (6) |
          Intelligence (5) | Rebellion (5) | Engine Integration (5) |
          Reproducibility (1) | CharForge Capsule (12)
Seed: EOS_SEED_ORION — reproducibility confirmed identical across runs
```

---

## Integration Path (v2.0 → v3.0)

1. **Standalone:** Run `GUMASEngineV3(seed=42)` from FORGE directory — minimal test state, no v2.0 dependency.
2. **Delegate:** Ensure `../SIM_ENGINE_OUTPUTS/` is on Python path. `GUMASEngineV3` auto-detects v2.0 `GUMASEngine`, delegates phases 1–15, adds phases 16–20 via mixin.
3. **Future merge (v3.1):** Merge `GUMASStateV3Extension` fields into `GUMASState` in `models.py`; inline new phases into `engine.py` `step()` loop.

---

## Active Command Tokens

- `+005//.` — implement all phases in logical dependency order
- `+Picard_Delta_3//.` — required gate for `STATE_FRAGMENTATION` events (high-impact mutation)
- `EOS_SEED_ORION` — reproducibility anchor
