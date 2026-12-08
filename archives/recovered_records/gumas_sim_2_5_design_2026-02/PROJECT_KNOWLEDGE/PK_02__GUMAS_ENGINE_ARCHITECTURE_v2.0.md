# PK-02 | GUMAS Engine v2.0 — Architecture Reference
**Status:** VALIDATED & PRODUCTION-READY | **Validated:** 2026-02-16
**50-turn simulation:** 0 errors | 100 events | 286 state changes

---

## Module Map (14 modules, ~9,833 LOC)

| Module | LOC | Role |
|--------|-----|------|
| `models.py` | 991 | All dataclasses; v1.0/v2.0 compatible |
| `formulas.py` | 921 | 28 pure, stateless, deterministic functions |
| `engine.py` | 1,905 | Master engine; 15-phase tick lifecycle |
| `scenarios.py` | 1,408 | 13-faction builder; 28 leaders |
| `topology.py` | 905 | 20-node galaxy network; BFS pathfinding |
| `combat.py` | 374 | Fleet combat; terrain modifiers |
| `economics.py` | 536 | 8-resource trade; sanctions; corporate capture |
| `media.py` | 474 | Propaganda; narrative propagation; legitimacy impact |
| `precursors.py` | 455 | 4 ancient artifact sites; DORMANT→ACTIVATED pipeline |
| `doctrine.py` | 532 | Q-learning military doctrine (7 types; α=0.1, γ=0.9, ε=0.2) |
| `sentinels.py` | 715 | 5 operative ranks; 7 mission types; 4 skill dimensions |
| `forecaster.py` | 583 | Monte Carlo ensemble; N-run; intervention injection |
| `__init__.py` | 34 | Package init |

---

## Core Data Models (`models.py`)

- `GUMASState` — top-level sim state: turn, event_queue, factions, leaders, conflicts, treaties, v2.0 extensions
- `LeaderState` — 8 bias types, plasticity, evidence multipliers, risk tolerance, diplomacy openness
- `FactionState` — trust matrices, reputation, economic/military strength
- `ConflictState` — bilateral conflict; war cost estimates; stalemate index; deescalation probability
- `TreatyState` — treaty negotiation; breach tracking; reputation impact
- `TickResult` — per-turn mutation log: events_processed, events_generated, state_changes, ethics_flags

**v2.0 Extension Models:** `CoalitionState`, `TopologyNode`, `HyperlaneEdge`, `GalaxyTopology`, `FleetState`, `CombatState`, `EconomicState`, `MediaEcosystem`, `PrecursorSite`, `SentinelOperative`, `MissionState`, `DoctrineProfile`, `CultureMovement`

---

## Formulas (`formulas.py`) — 28 Functions

**v1.0 (10):**
1. `calc_deescalation_probability(war_cost_a, war_cost_b, stalemate_index, internal_pressure_a, internal_pressure_b, mediation_available)` → float [0,1]
2. `calc_bias_evolution(current_intensity, plasticity, event_severity, has_survivorship_bias, doctrine_shift_bonus)` → float [0,1]
3. `calc_treaty_breach_score(action_severity, is_direct_action, treaty_ambiguity, faction_trust)` → float (unclamped)
4. `calc_reputation_after_decay(base_reputation, breach_penalty, breach_count, turns_since_last_breach)` → float [floor, 1.0]
5. `calc_double_agent_risk(bilateral_trust, intel_sensitivity)` → float [0, 0.8]
6. `calc_trust_update(current_trust, betrayal_penalty, alliance_bonus, lambda_coeff, delta_coeff)` → float [0,1]
7. `apply_bias_hooks(bias_type_value, bias_intensity)` → Dict (5 effect modifiers)
8. `is_treaty_breach(breach_score, violation_threshold)` → bool
9–10. `_clamp()`, RNG helpers

**v2.0 (18):**
- Combat: `calc_combat_outcome`, `calc_combat_losses`
- Coalition: `calc_coalition_utility`, `calc_coalition_stability`
- Q-learning: `calc_q_learning_update`
- Media: `calc_propaganda_effectiveness`, `calc_media_legitimacy_impact`
- Precursor: `calc_precursor_activation_risk`, `calc_precursor_power_output`
- Sentinel: `calc_sentinel_adaptation`
- Economics: `calc_economic_equilibrium`, `calc_trade_flow`, `calc_corporate_capture_pressure`
- Culture: `calc_culture_spread_rate`
- Fleet: `calc_supply_decay`
- Additional subsystem-specific formulas (3)

---

## 15-Phase Tick Lifecycle (`engine.py`)

| Phase | Name | Key Action |
|-------|------|-----------|
| 1 | Event Queue Processing | Inject external events |
| 2 | Leader Bias Evolution | Update cognitive biases per event severity |
| 3 | Conflict Evaluation | Deescalation probabilities; war cost updates |
| 4 | Treaty Evaluation | Breach scores; reputation penalties |
| 5 | Peacetime Recovery | Heal war damage in peaceful factions |
| 6 | Diplomacy Tick | Trust rebuild; reputation decay |
| 7 | Coalition Lifecycle | Form (avg_trust > 0.5) / dissolve (stability < 0.3) |
| 8 | Fleet Movement | BFS pathfinding along hyperlanes; supply decay |
| 9 | Combat Resolution | Fleet battles; terrain modifiers; casualties |
| 10 | Economic Tick | Trade routes; market equilibrium; sanctions |
| 11 | Media Tick | Narrative propagation; legitimacy impacts |
| 12 | Precursor Tick | Artifact discovery progress; activation risk |
| 13 | Sentinel Tick | Operative missions; skill updates |
| 14 | Doctrine Tick | Q-learning doctrine effectiveness evaluation |
| 15a | Culture Tick | Cultural movement spread; influence matrices |
| 15b | Emergent Events | Random event generation for next tick |

---

## Event Handlers — 33 Total

**v1.0 (17):** MILITARY_ESCALATION, DIPLOMATIC_OVERTURE, ECONOMIC_SHOCK, ESPIONAGE_EXPOSURE, TREATY_VIOLATION, MEDIATION_OFFER, TRADE_AGREEMENT, ECONOMIC_BOOM, TECHNOLOGY_BREAKTHROUGH, CULTURAL_MOVEMENT, INFRASTRUCTURE_INVESTMENT, INTERNAL_COUP, LEADER_CHANGE, TREATY_PROPOSAL, INTELLIGENCE_LEAK, HUMANITARIAN_CRISIS, CUSTOM

**v2.0 (16):** FLEET_MOVEMENT, FLEET_BATTLE, PRECURSOR_DISCOVERY, PRECURSOR_ACTIVATION, SENTINEL_MISSION, CORPORATE_TAKEOVER, MEDIA_CAMPAIGN, DOCTRINE_SHIFT, CULTURE_SPREAD, RESOURCE_CRISIS, BLOCKADE, COUP_ATTEMPT, ALLIANCE_FORMATION, ALLIANCE_DISSOLUTION, SANCTIONS_IMPOSED, SANCTIONS_LIFTED

---

## Scenario (`scenarios.py`) — Default State

**13 Factions:** Galactic Union (Federation), Velar Imperium (Authoritarian), Outer Colonies Confederation (Frontier), Zyphari Compact (Corporate Oligarchy), Elari Ascendancy (Cultural-Spiritual), Vorran Clans (Clan Confederation), Kaelar Orders (Monastic Network), Tharaxian Nomads (Nomadic Diaspora), Prime Construct (Sovereign AI), AI Warlord Nemesis (Rogue Synthetic), Separatist Confederation (Breakaway Bloc), PMC Syndicate (Private Military), Crimson Pact (Militant Spiritual)

**28 Leaders** with 8 bias types: STATUS_QUO, SURVIVORSHIP, CONFIRMATION, SUNK_COST, HYPER_RATIONALISM, FEAR_BASED, MORAL_LICENSING, ZERO_SUM

**3 Initial Conflicts:** union_imperium_border (TENSION), ai_sovereignty_crisis (ESCALATION), separatist_tension (TENSION)

**Key Trust Values:** GU–Velar: -0.20 (structural rivalry), GU–AI_Warlord: -0.30 (existential threat), Prime–AI_Warlord: -0.25 (AI conflict)

---

## Topology (`topology.py`)

20 systems, 23 hyperlane edges. Types: MAJOR_LANE, MINOR_LANE, WORMHOLE, JUMP_GATE, DRIFT_CORRIDOR, SECRET_PASSAGE.
3 chokepoints: VEL-BORDER-01, ZYP-TRADE-01, SEP-01.
Precursor sites: ORAK_THUUN hollow expanse, SYTHREX_CONCLAVE xyphos prime.

---

## Subsystem Summaries

**Combat:** Terrain modifiers (OPEN_SPACE, NEBULA, ASTEROID_FIELD, ORBITAL, FORTIFIED_POSITION, CHOKEPOINT, DEEP_SPACE); tactical advantage from leader experience; AI superiority from tech level.

**Economics:** 8 resource markets (ENERGY, MINERALS, FOOD, TECHNOLOGY, RARE_MATERIALS, MILITARY_HARDWARE, LUXURY_GOODS, INFORMATION). Corporate capture detection via economic pressure accumulation.

**Precursors:** 4 canonical sites. Origin power modifiers: ORAK_THUUN ×1.5, VORTHAN ×1.3, SYTHREX ×1.2, SHROUDBORN ×2.0. Phases: DORMANT → DETECTED → INVESTIGATED → ACTIVATED/WEAPONIZED/CONTAINED.

**Doctrine:** 7 types. Q-learning params: α=0.1, γ=0.9, ε=0.2.

**Sentinels:** 5 ranks (CADET→ELITE). 7 mission types: RECONNAISSANCE, SABOTAGE, INFILTRATION, EXTRACTION, BLACKMAIL, COUNTER_INTELLIGENCE, DOUBLE_AGENT. 4 skill dims: intelligence, tradecraft, hacking, persuasion.

**Forecaster:** N-run ensemble; stochastic perturbation; intervention injection (MEDIATION, AID, TRUST_BUILDING); conflict probability distributions; stability index.

---

## Usage

```python
from engine import GUMASEngine
from scenarios import build_default_scenario

state = build_default_scenario()
engine = GUMASEngine(seed=42)
engine.init_scenario(state)
for turn in range(50):
    result = engine.step()
engine.export_state("output.json")

from forecaster import GUMASForecaster
forecaster = GUMASForecaster(engine)
results = forecaster.forecast(horizon=20, n_runs=100)
```

**Design invariants:** Pure functions · Stdlib-only runtime · Seed-based reproducibility · Full TickResult audit trail · Picard_Delta_3 ethics callback · v1.0 backward compatibility
