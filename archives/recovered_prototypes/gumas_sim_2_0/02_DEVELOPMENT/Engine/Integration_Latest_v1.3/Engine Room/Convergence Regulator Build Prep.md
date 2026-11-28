
Timestamp: [2026-02-09 19:13 UTC-05]

---

# Convergence Regulator — Research Prep for Build

**Anchor:** EOS_SEED_ORION | **Ethics:** Picard_Delta_3  
**Layer:** L2 (GUMAS Engine) | **Doc-ID (proposed):** ORION.L2.CONVREG.0001  
**Status:** Research complete → ready for implementation spec

---

## Phase 0: Boot Receipts

| Source | Role |
|---|---|
| ORION.ARCH.CONTRACT.0001 | Layer boundary rules; L2 produces state deltas, does not overwrite L1 facts [^19] |
| ORION.TOOL.GUMASENGINE.0001 | Engine tech reference — phase lifecycle, formulas, determinism contract [^11] |
| ORION.TOOL.GUMASAPI.0001 | State model field map — FactionState, LeaderState, ConflictState, TickResult [^9] |
| ORION.L2.ENGINE.SOURCEBUNDLE.0001 | Exact implementation — hardcoded coefficients identified for modulation [^21] |
| ORION.L2.ENGINE.SOURCEGUIDE.0001 | Suggested entry points for engine modification [^22] |

---

## 1. Why a Convergence Regulator

The existing GUMAS engine uses a static probability model for emergent event generation (Phase 6). The Phase 6 code comment explicitly states: *"The galaxy must not converge to peace"* and enforces design ratios (constructive events 3–4× more frequent than destructive, destructive events 2–3× harder per hit, net slowly positive with sharp periodic reversals) [^21]. However, all base probabilities are **hardcoded constants**, meaning the engine has no feedback mechanism to detect or respond when the simulation enters a low-variance regime (stable peace or frozen war) [^21].

Research on agent-based model convergence confirms this is a common failure mode. Studies on complex agent-based systems show that most runs converge to pointwise steady states where all agents occupy a single region of state space, with 96% of runs producing point-like distributions in tested models [^23]. This is precisely the regime the Convergence Regulator aims to prevent.

A recent theoretical framework identifies "entropy collapse" as a universal failure mode in feedback-driven intelligent systems, where feedback amplification outpaces bounded novelty regeneration [^32]. The recommended countermeasure is multi-scale entropy monitoring from micro (agent strategies) to macro (system-wide diversity) levels [^32].

---

## 2. External Technique Survey

### 2.1 Convergence Detection

| Technique | Mechanism | Fit for GUMAS |
|---|---|---|
| **Effective Number of States** | \(N_{\text{eff}} = 2^{H}\) where \(H\) is Shannon entropy of state distribution | High — computable from conflict phase distribution [^23] |
| **Centroid distance + covariance** | Track spread of agent states over time via summary statistics | Medium — applicable to trust score and economic vectors [^23] |
| **Stationarity tests on moments** | Ergodicity tests on mean/variance/skewness across simulation runs | Medium — useful for multi-seed validation [^26] |
| **CUSUM / DAS-CUSUM** | Recursive cumulative sum for online change-point detection; constant memory | High — ideal for per-tick variance monitoring [^59][^65] |
| **Permutation Entropy** | Ordinal-pattern entropy as early warning of approaching tipping points | Medium — requires spatial extension not native to GUMAS [^49] |
| **Conditional Entropy of Ordinal Patterns** | Change-point detection from ordinal structure alone; minimal prior info needed | Medium — good for detecting regime shifts in scalar time series [^52] |

**Recommended primary approach:** A lightweight **CUSUM-inspired** detector operating on a composite variance signal, supplemented by **Shannon entropy** of the conflict phase distribution. Both are computable in stdlib-only Python with O(1) memory per tick [^59][^23].

### 2.2 Adaptive Control Models

| Model | Mechanism | Fit for GUMAS |
|---|---|---|
| **Thermostat / homeostatic control** | Augment dynamics with a gentle perturbation law targeting a thermodynamic state consistent with observations | High — directly analogous to modulating Phase 6 probabilities toward a target variance band [^55] |
| **NASA AAC (Augmenting Adaptive Control)** | Adjusts forward loop gain \(K_T\) within bounded range (±6 dB) based on reference model error | High — bounded gain adjustment maps to bounded probability multipliers [^44] |
| **Lyapunov-stable adaptation** | Candidate Lyapunov function \(V(t) = \frac{1}{2}e_t^2\); adaptation laws ensure \(\Delta V \leq 0\) when error exceeds threshold | High — provides theoretical framework for UUB (Uniformly Ultimately Bounded) error guarantees [^61] |
| **ADER (Adaptive Entropy Regularization)** | Learns proper exploration entropy per agent via disentangled value functions | Medium — conceptually relevant but requires RL infrastructure [^29] |
| **PID control** | Proportional + Integral + Derivative correction on error signal | High — simple, well-understood, maps directly to variance error correction [^42] |
| **Dynamic Difficulty Adjustment** | Game systems that modulate challenge parameters in real-time based on player state | High — exact analog: modulate simulation turbulence based on system state [^53][^54] |

**Recommended primary approach:** A **simplified PI (Proportional-Integral) controller** operating on the deviation of observed variance from a target band, with bounded output range (gain clamp). This preserves determinism (controller state is derived from RNG-seeded simulation state), is stdlib-compatible, and maps naturally to the thermostat/homeostatic model [^55][^42][^44].

---

## 3. Engine Gap Analysis — Modulation Targets

The following hardcoded parameters in the GUMAS engine are candidates for regulator modulation. Every one is a scalar coefficient that already feeds into a stochastic roll or a recovery rate, making it safe to perturb within bounds [^21].

### 3.1 Phase 6 — Emergent Event Base Probabilities

| Event Family | Current Base P | Code Location | Modulation Risk |
|---|---|---|---|
| Economic shock | `0.06 + (0.5 - popstab) * 0.2` | `generateemergentevents` | Low — already state-dependent |
| Diplomatic overture | `0.08` | `generateemergentevents` | Low |
| Military escalation | `0.10` | `generateemergentevents` | Medium — aggressive escalation if over-boosted |
| Low-trust friction | `0.04` | `generateemergentevents` | Low |
| Internal coup | `couprisk * 0.05` | `generateemergentevents` | Medium |
| Trade agreement | `max(0.0, trust - 0.35) * 0.12` | `generateemergentevents` | Low |
| Economic boom | `0.025` | `generateemergentevents` | Low |
| Tech breakthrough | `0.02` | `generateemergentevents` | Low |
| Cultural movement | `0.04` | `generateemergentevents` | Low |
| Infrastructure invest | `0.04 + tech * 0.02` | `generateemergentevents` | Low |

### 3.2 Phase 4.5 — Recovery Coefficients

| Parameter | Current Value | Effect |
|---|---|---|
| Population stability drift (peace) | `+0.003` / tick | Slow upward pull |
| War pressure bleed (peace) | `−0.02` / tick | Leader stress relief |
| War losses healing | `−1` every 5 turns | Gradual leader recovery |
| War-weariness accrual (war) | `+0.02` / tick | Stress buildup |
| Post-resolution trust cap | `min(0.55, trust + 0.02)` | Peace dividend ceiling |

### 3.3 Phase 5 — Diplomacy

| Parameter | Current Value | Effect |
|---|---|---|
| Trust mean-reversion rate | `(0.5 - trust) * 0.01` | Slow drift toward 0.5 |
| Espionage risk base probability | `risk * 0.1` | Low-trust espionage trigger |

### 3.4 Phase 2 — Leader Bias

| Parameter | Current Value | Effect |
|---|---|---|
| Economic shock decay | `−0.02` / tick | Stressor relief |
| War pressure decay | `−0.01` / tick | Stressor relief |

---

## 4. Proposed Signal Architecture

### 4.1 Observable Signals (computed from existing state, no new fields)

**Signal 1 — Trust Flatness** \(\sigma_{\text{trust}}\):
Variance of all pairwise trust scores across factions. Low variance → convergence toward uniform trust [^9].
```
trust_values = [f.trustscores[other] for f in factions for other in f.trustscores]
sigma_trust = variance(trust_values)
```

**Signal 2 — Conflict Entropy** \(H_{\text{conflict}}\):
Shannon entropy over the distribution of conflict phases (PEACE, TENSION, ESCALATION, OPEN_CONFLICT, STALEMATE, etc.). Low entropy → regime lock-in [^23][^9].
```
phase_counts = Counter(c.phase for c in conflicts.values())
H_conflict = -sum(p * log2(p) for p in normalized(phase_counts))
```

**Signal 3 — Event Spectrum Diversity** \(D_{\text{events}}\):
Shannon entropy over event types in a trailing window (e.g., last 20 ticks). Low diversity → repetitive dynamics [^32][^9].
```
event_types = [e.eventtype for tick in recent_history for e in tick.eventsgenerated]
D_events = shannon_entropy(Counter(event_types))
```

**Signal 4 — Economic Volatility** \(V_{\text{econ}}\):
Rolling variance of per-faction economic strength changes over a trailing window [^9].

**Signal 5 — CUSUM Detector** \(S_t\):
Cumulative sum of deviations from expected composite variance. A CUSUM exceeding threshold flags regime onset [^59][^65].
```
S_t = max(0, S_{t-1} + (composite_signal - target_variance) - slack)
```

### 4.2 Composite Score

Weighted combination into a single **Convergence Index** \(C_t\):

\[
C_t = w_1 \cdot (1 - \hat{\sigma}_{\text{trust}}) + w_2 \cdot (1 - \hat{H}_{\text{conflict}}) + w_3 \cdot (1 - \hat{D}_{\text{events}}) + w_4 \cdot (1 - \hat{V}_{\text{econ}})
\]

Where \(\hat{x}\) denotes normalization to [0,1] and weights sum to 1. High \(C_t\) → system is converging → regulator activates [^23][^32].

---

## 5. Proposed Control Loop

### 5.1 Controller Type: Bounded PI

A Proportional-Integral controller operating on the convergence error:

\[
e_t = C_t - C_{\text{target}}
\]

where \(C_{\text{target}}\) is the desired convergence index (e.g., 0.3 — moderately dynamic).

\[
u_t = \text{clamp}\!\big(K_p \cdot e_t + K_i \cdot \textstyle\sum_{\tau=0}^{t} e_\tau,\; u_{\min},\; u_{\max}\big)
\]

- \(K_p\): proportional gain (response to current convergence)
- \(K_i\): integral gain (response to accumulated convergence)
- \(u_{\min}, u_{\max}\): output clamps (e.g., 0.5× to 2.0× multiplier, matching NASA AAC's ±6dB pattern) [^44]
- The integral term has anti-windup: clamped sum, reset on sign change [^42]

### 5.2 Output Mapping

The scalar output \(u_t\) maps to parameter multipliers:

| Regime | \(u_t\) Range | Phase 6 Effect | Phase 4.5 Effect |
|---|---|---|---|
| Over-converged (stable peace) | \(u_t > 0\) | Boost destabilizer probabilities (econ shock, friction, espionage) by \(1 + u_t\); slightly dampen constructive probabilities | Dampen recovery rates (slower warpressure bleed, slower pop stability drift) |
| Over-turbulent (locked war) | \(u_t < 0\) | Boost constructive event probabilities (trade, boom, culture, infra) by \(1 + |u_t|\); dampen escalation probabilities | Boost recovery rates (faster trust recovery, faster leader healing) |
| Balanced | \(u_t \approx 0\) | No modulation — use baseline parameters | No modulation — use baseline parameters |

### 5.3 Determinism Preservation

The regulator computes its state entirely from `GUMASState` and `TickResult.history`. It produces no new RNG draws — it only modifies probability thresholds that existing `self.rng.random()` rolls are compared against. Given the same seed and same history, the regulator produces identical outputs. Determinism is preserved [^11][^21].

### 5.4 Lyapunov Stability Argument

Following the framework in recent adaptive control literature [^61]:

- **Axiom 1 (Bounded drift):** The exogenous perturbation from the regulator is bounded by \(|u_t| \leq u_{\max}\), so the system's parameter space shift per tick is bounded.
- **Axiom 2 (Bounded error):** The convergence index \(C_t \in [0,1]\) by construction, so the error \(e_t\) is bounded.
- **Axiom 3 (Lipschitz-like dynamics):** Small changes in Phase 6 probabilities produce proportionally bounded changes in event counts and state evolution (each event handler applies bounded deltas to bounded state fields).

Under these axioms, the Lyapunov candidate \(V(t) = \frac{1}{2}e_t^2\) satisfies UUB (Uniformly Ultimately Bounded) convergence: the system error eventually remains within a bounded neighborhood of zero, with the bound determined by the target tolerance and gain parameters [^61].

---

## 6. Integration Plan

### 6.1 New Files

| File | Layer | Contents |
|---|---|---|
| `modules/gumas/convergence_regulator.py` | L2 | `ConvergenceRegulator` class, signal functions, PI controller, output mapper |
| `tests/test_convergence_regulator.py` | L2 | Unit tests for signals, controller, determinism, bounds |

### 6.2 Modified Files

| File | Change |
|---|---|
| `modules/gumas/engine.py` | Add optional `convergence_regulator` parameter to `__init__`; call regulator at start of `step()` to get parameter multipliers; pass multipliers to Phase 4.5 and Phase 6 methods |
| `modules/gumas/models.py` | Add `RegulatorState` dataclass (integral accumulator, last signals, current multiplier) — serializable for export/replay |

### 6.3 Feature Flag

```python
class GUMASEngine:
    def __init__(self, seed=42, ethics_callback=None,
                 enable_convergence_regulator=False,  # NEW
                 convergence_config=None):            # NEW
```

When `enable_convergence_regulator=False` (default), existing behavior is unchanged. All 44 existing tests pass without modification [^21].

### 6.4 Ethics Integration

Every regulator action is routed through the existing `check_ethics` callback with action type `"convergence_regulation"` and explicit parameters (affected probabilities, direction, magnitude). If vetoed by Picard_Delta_3, the engine logs a `convergence_regulator_veto` state change and reverts to baseline dynamics [^21][^19].

### 6.5 L3 Governance

- Each regulator activation produces a state change entry in `TickResult.statechanges` with type `convergence_regulator_adjustment`, including all signal values, composite index, controller output, and affected parameters [^9].
- Regulator activations are auditable in exported state JSON.
- Persistent drift in regulator output (e.g., consistently high \(u_t\) for >20 turns) should trigger a drift log entry per ORION.LOG.DRIFT.0001 [^14].

---

## 7. Proposed Test Matrix

| Test | Validates |
|---|---|
| `test_signals_from_known_state` | Each signal function returns correct value for hand-crafted GUMASState |
| `test_composite_index_bounds` | \(C_t \in [0,1]\) for all edge cases |
| `test_pi_controller_clamp` | Output never exceeds \(u_{\min}, u_{\max}\) |
| `test_anti_windup` | Integral accumulator resets on sign change |
| `test_baseline_unmodified` | With regulator disabled, engine produces identical output to v1.0 |
| `test_determinism_with_regulator` | Same seed → same result with regulator enabled |
| `test_over_converged_regime` | After 50 turns of injected peace, regulator boosts turbulence probabilities |
| `test_over_turbulent_regime` | After 50 turns of injected war, regulator boosts constructive probabilities |
| `test_ethics_veto` | When ethics callback rejects, regulator reverts to baseline |
| `test_state_change_logging` | Every regulator activation produces auditable state change entry |

---

## 8. Candidate Tuning Parameters

| Parameter | Suggested Default | Rationale |
|---|---|---|
| \(C_{\text{target}}\) | 0.3 | Mid-range dynamism; calibrate via A/B runs |
| \(K_p\) | 0.5 | Moderate proportional response |
| \(K_i\) | 0.05 | Slow integral correction (prevents oscillation) |
| \(u_{\min}\) | −0.5 (i.e., 0.5× multiplier) | No more than halving any probability |
| \(u_{\max}\) | +0.5 (i.e., 1.5× multiplier) | No more than 50% boost, matching NASA AAC ±6dB philosophy [^44] |
| Trailing window | 20 ticks | Balance between responsiveness and noise smoothing |
| Signal weights \(w_{1..4}\) | Equal (0.25 each) | Start uniform; tune based on sensitivity analysis |
| CUSUM slack \(k\) | 0.1 | Standard choice for moderate sensitivity [^59] |
| CUSUM threshold \(h\) | 4.0 | Standard ARL balance [^65] |

---

## 9. Promotion Queue Note

**Item:** Convergence Regulator research prep (this document)  
**Status:** Draft — not canon  
**Proposed next step:** Implement behind feature flag, run 10 A/B seed comparisons (50-turn and 200-turn), analyze variance, conflict lifetimes, and constructive/destructive balance, then propose for canon promotion with quantitative results [^17][^18].

---

*Built for consistency, clarity, and care.*


---

## References

9. [L2_GUMAS_ENGINE__API_REFERENCE__v1.0.md]([pre-signed S3 URL redacted 2026-11-28]) - --- title L2 GUMAS Engine API Reference docid ORION.TOOL.GUMASAPI.0001 doctype reference version 1.0...

11. [L2_GUMAS_ENGINE__TECH_REFERENCE__v1.0.md]([pre-signed S3 URL redacted 2026-11-28]) - --- title L2 GUMAS Engine Technical Reference docid ORION.TOOL.GUMASENGINE.0001 doctype reference ve...

14. [LOG__DRIFT_LOG__v1.1.md]([pre-signed S3 URL redacted 2026-11-28]) - --- title Drift Log docid ORION.LOG.DRIFT.0001 doctype log version 1.1.0 lastupdated 2026-02-07 auth...

17. [LOG__L2_RUN_LOG__v1.0.md]([pre-signed S3 URL redacted 2026-11-28]) - --- title L2 Run Log docid ORION.LOG.L2RUN.0001 doctype log version 1.0.0 lastupdated 2026-02-07 aut...

18. [LOG__PROMOTION_QUEUE__v1.1.md]([pre-signed S3 URL redacted 2026-11-28])

19. [ORION__ARCHITECTURE_CONTRACT__L1_L2_L3__v1.0.md]([pre-signed S3 URL redacted 2026-11-28]) - --- title ORION Architecture Contract L1L2L3 Boundaries Runtime Seed docid ORION.ARCH.CONTRACT.0001 ...

21. [ORION__L2_GUMAS_ENGINE__SOURCE_BUNDLE__v1.0.md]([pre-signed S3 URL redacted 2026-11-28]) - --- title L2 GUMAS Engine Source Bundle Markdown-Embedded docid ORION.L2.ENGINE.SOURCEBUNDLE.0001 do...

22. [ORION__L2_GUMAS_ENGINE__SOURCE_GUIDE__v1.0.md]([pre-signed S3 URL redacted 2026-11-28]) - --- title L2 GUMAS Engine Reading Guide docid ORION.L2.ENGINE.SOURCEGUIDE.0001 doctype reference ver...

23. [New Methods for the Steady-State Analysis of Complex Agent ...](https://www.frontiersin.org/journals/physics/articles/10.3389/fphy.2020.00103/full) - We use the tools introduced here to perform a thorough analysis of the model for small system sizes,...

26. [The Complexities of Agent-Based Modeling Output Analysis - JASSS](https://www.jasss.org/18/4/4.html) - In this article, we offer an overview of the state-of-the-art approaches in analysing and reporting ...

29. [An Adaptive Entropy-Regularization Framework for Multi ...](https://pure.kaist.ac.kr/en/publications/an-adaptive-entropy-regularization-framework-for-multi-agent-rein/)

32. [Entropy Collapse: A Universal Failure Mode of Intelligent Systems](https://arxiv.org/html/2512.12381v1) - We identify entropy collapse as a universal dynamical failure mode arising when feedback amplificati...

42. [an adaptive control system based on pid, i](https://mdh.diva-portal.org/smash/get/diva2:1107041/FULLTEXT01.pdf)

44. [[PDF] Demonstration of the Space Launch System Augmenting Adaptive ...](https://ntrs.nasa.gov/api/citations/20190000429/downloads/20190000429.pdf)

49. [Entropy-based early detection of critical transitions in spatial ...](https://pmc.ncbi.nlm.nih.gov/articles/PMC9910486/) - Ecosystems can display abrupt regime shifts that oftentimes are irreversible. Anticipating these cha...

52. [Change-Point Detection Using the Conditional Entropy of Ordinal ...](https://pmc.ncbi.nlm.nih.gov/articles/PMC7513234/) - This paper is devoted to change-point detection using only the ordinal structure of a time series. A...

53. [Dynamic game difficulty balancing - Wikipedia](https://en.wikipedia.org/wiki/Dynamic_game_difficulty_balancing) - The goal of dynamic difficulty balancing is to keep the user interested from the beginning to the en...

54. [[PDF] AI for Dynamic Difficulty Adjustment in Games](https://users.cs.northwestern.edu/~hunicke/pubs/Hamlet.pdf) - Hamlet is a Dynamic Difficulty Adjustment (DDA) system built using Valve's Half Life game engine. Us...

55. [Observation-based correction of dynamical models using thermostats](https://pmc.ncbi.nlm.nih.gov/articles/PMC5312133/) - In this work, we augment a given approximate model with a control law (a 'thermostat') that gently p...

59. [Neural network-based CUSUM for online change-point detection](https://arxiv.org/abs/2210.17312) - Change-point detection, detecting an abrupt change in the data distribution from sequential data, is...

61. [Lyapunov-Stable Adaptive Control for Multimodal Concept Drift - arXiv](https://arxiv.org/html/2510.15944v1)

65. [Data-Adaptive Symmetric CUSUM for Sequential Change ...](https://pmc.ncbi.nlm.nih.gov/articles/PMC12002415/) - Detecting change points sequentially in a streaming setting, especially when both the mean and the v...

