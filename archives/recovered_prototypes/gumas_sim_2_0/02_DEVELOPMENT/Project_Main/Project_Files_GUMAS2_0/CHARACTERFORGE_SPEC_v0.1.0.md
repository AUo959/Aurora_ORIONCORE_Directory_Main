# CHARACTERFORGE v0.1.0 — Non-Convergent Character Generation Engine
## Project Specification for GUMAS Research Lab

**doc-id:** ORION.L2.CHARACTERFORGE.0001  
**layer:** L2 (Simulation)  
**status:** draft  
**authority:** THREADCORE / Aurora  
**ethics:** PicardDelta3  
**related-docs:**  
- ORION.L2.ENGINE.SOURCEBUNDLE.0001  
- ORION.L2.PROCGEN.ANALYSIS.0001  
- ORION.L2.LANG.GENARCH.0001  
- ORION.PROJ.NARRLINT.0001  

---

## 0. Intent

Spin up **authentic, non-convergent character profiles almost instantly** from a seed +
optional constraints. Every character must be:

1. **Deterministic** — same seed → same character (reproducible for experiments & replay)
2. **Non-convergent** — measurably different from every other character in the active pool
3. **Behaviorally forecastable** — ships with a reaction genome, not a flat bio
4. **Memory-native** — born with a seeded MemoryStore so it diverges from turn 0
5. **Narratively auditable** — every trait traces back to genome + events (ORION R5 compliant)

---

## 1. Architecture Overview

```
SEED (64-bit)
  │
  ├─► [Layer 0] ConstraintResolver
  │     Merge user constraints with seed defaults
  │
  ├─► [Layer 1] PsychoCulturalVectorSampler
  │     16D vector via multi-octave noise
  │
  ├─► [Layer 2] PsychologyGenome
  │     Attachment, cognition, conflict, aesthetics, ethics
  │
  ├─► [Layer 3] LifeTopologyGenerator
  │     3–7 formative events (GDMC-style placement)
  │
  ├─► [Layer 4] AntiConvergenceGate
  │     Trope distance check against active pool
  │     REJECT → perturb Layer 1, retry (max 5)
  │
  ├─► [Layer 5] MemorySeedInjector
  │     3–10 seeded memories from Layer 3 events
  │
  └─► [Layer 6] SurfaceProjector
        Emit CharacterGenomeCapsule + text views
```

---

## 2. Data Models

### 2.1 PsychoCulturalVector (16 dimensions)

Each dimension ranges [-1.0, +1.0], sampled via seeded Perlin noise
with octave count varying per dimension (same principle as Minecraft's
5D biome space, extended to psychological terrain).

| Dim | Name | Low Pole (-1) | High Pole (+1) | Noise Octaves |
|-----|------|---------------|-----------------|---------------|
| 0 | `attachment_style` | Avoidant / dismissive | Anxious / enmeshed | 3 |
| 1 | `epistemic_mode` | Empiricist / skeptic | Intuitionist / faith-driven | 4 |
| 2 | `conflict_strategy` | Avoidant / freeze | Confrontational / escalate | 3 |
| 3 | `risk_tolerance` | Ultra-cautious | Reckless / thrill-seeking | 5 |
| 4 | `social_orientation` | Solitary / self-reliant | Communal / identity-in-group | 3 |
| 5 | `authority_stance` | Anti-authoritarian / anarchic | Hierarchical / deferential | 4 |
| 6 | `temporal_focus` | Past-anchored / nostalgic | Future-oriented / planning | 3 |
| 7 | `aesthetic_palette` | Austere / minimal | Ornate / maximalist | 2 |
| 8 | `moral_foundation` | Care/harm dominant | Loyalty/purity dominant | 4 |
| 9 | `cognitive_load_pref` | Low-stim / simplicity | High-stim / complexity | 3 |
| 10 | `spirituality` | Secular / materialist | Mystic / transcendent | 2 |
| 11 | `humor_mode` | Dry / deadpan / ironic | Warm / playful / absurdist | 3 |
| 12 | `information_sharing` | Guarded / strategic | Transparent / over-sharing | 4 |
| 13 | `change_response` | Conservative / stability | Adaptive / novelty-seeking | 5 |
| 14 | `power_orientation` | Egalitarian / power-averse | Acquisitive / dominance | 3 |
| 15 | `embodiment` | Cerebral / dissociated | Somatic / kinesthetic | 2 |

### 2.2 PsychologyGenome

```python
@dataclass
class PsychologyGenome:
    genome_id: str                         # e.g., "CHARGEN-<seed_hex>"
    seed: int                              # 64-bit seed
    vector: Dict[str, float]               # 16D PsychoCulturalVector

    # Derived from vector via rule mappings
    attachment_pattern: str                 # "secure" | "anxious" | "avoidant" | "disorganized"
    dominant_cognitive_bias: str            # e.g., "confirmation", "anchoring", "availability"
    conflict_style: str                     # "compete" | "accommodate" | "avoid" | "collaborate" | "compromise"
    decision_heuristic: str                 # "satisfice" | "maximize" | "delegate" | "defer"
    stress_response: str                    # "fight" | "flight" | "freeze" | "fawn"

    # Aesthetic/expressive
    speech_rhythm: Dict[str, float]         # pace, pause_freq, clause_depth
    vocabulary_register: str                # "formal" | "casual" | "technical" | "poetic" | "street"
    metaphor_domain: str                    # primary metaphor source: "mechanical", "organic", "spatial", etc.
```

### 2.3 FormativeEvent

```python
@dataclass
class FormativeEvent:
    event_id: str
    age_bracket: str                        # "childhood" | "adolescence" | "early_adult" | "mid_life" | "recent"
    event_type: str                         # "loss" | "triumph" | "betrayal" | "discovery" | "bond" | "rupture" | "shift"
    intensity: float                        # 0.0–1.0
    domain: str                             # "family" | "career" | "belief" | "body" | "community" | "solitude"
    vector_impact: Dict[str, float]         # which dimensions shifted and by how much
    memory_seed: Optional[str]              # becomes a seeded memory if intensity > 0.6
    narrative_hook: str                     # 1-sentence concrete description
```

### 2.4 CharacterGenomeCapsule

Packaged as a VECTORCHAIN capsule (Entangled topology) for Aurora integration.

```python
@dataclass
class CharacterGenomeCapsule:
    capsule_id: str                         # "VECTORCHAIN-CHARGEN-<seed_hex>"
    ethics_protocol: str                    # "PicardDelta3"
    trust_anchor: str                       # "SN1-AS3-TRUSTED"

    # Core genome
    genome: PsychologyGenome
    formative_events: List[FormativeEvent]  # 3–7 events

    # Anti-convergence metadata
    trope_vector: List[float]               # projection into archetype space
    nearest_neighbor_distance: float        # distance to closest existing character
    pool_id: str                            # which character pool this was validated against
    generation_attempts: int                # how many perturbations before acceptance

    # Memory shard
    seed_memories: List[MemoryItem]         # 3–10, from AuMemManager schema

    # Surface views (generated text)
    view_neutral_dossier: str               # third-person clinical
    view_self_introduction: str             # first-person voice
    view_hostile_assessment: str            # adversarial third-person

    # Forecast affordances
    scenario_predictions: Dict[str, str]    # scenario_name → predicted behavior
```

---

## 3. Core Algorithms

### 3.1 PsychoCulturalVectorSampler

```python
def sample_psychocultural_vector(seed: int, constraints: Dict = None) -> Dict[str, float]:
    rng = random.Random(seed)
    vector = {}

    for dim in DIMENSIONS:  # 16 dimensions defined above
        # Multi-octave Perlin noise, unique phase per dimension
        phase = rng.random() * 1000
        raw = 0.0
        amplitude = 1.0
        frequency = 1.0

        for octave in range(dim.noise_octaves):
            raw += amplitude * perlin_1d(phase * frequency, seed + dim.index)
            amplitude *= 0.5       # persistence
            frequency *= 2.0       # lacunarity

        # Normalize to [-1, +1]
        raw = max(-1.0, min(1.0, raw))

        # Apply constraint nudge if provided
        if constraints and dim.name in constraints:
            target = constraints[dim.name]
            raw = raw * 0.3 + target * 0.7  # blend: 70% constraint, 30% noise

        vector[dim.name] = round(raw, 4)

    return vector
```

### 3.2 FormativeEventGenerator

Uses a settlement-placement analogy (GDMC-style): events are "placed" in a 
life-timeline terrain, where each event's placement depends on the vector state
*at that point* in the character's history.

```python
def generate_formative_events(seed: int, genome: PsychologyGenome, count: int = 5) -> List[FormativeEvent]:
    rng = random.Random(seed + 0xDEAD)
    events = []
    running_vector = dict(genome.vector)  # copy — events modify this

    brackets = ["childhood", "childhood", "adolescence", "early_adult", "mid_life", "recent"]

    for i in range(count):
        bracket = brackets[min(i, len(brackets) - 1)]

        # Event type weighted by current vector state
        type_weights = compute_event_type_weights(running_vector)
        event_type = weighted_choice(EVENT_TYPES, type_weights, rng)

        # Domain weighted by which dimensions are most extreme
        extreme_dims = sorted(running_vector.items(), key=lambda x: abs(x[1]), reverse=True)
        domain = DIMENSION_TO_DOMAIN[extreme_dims[rng.randint(0, 2)][0]]

        # Intensity: higher for mid-life events, lower for childhood
        base_intensity = {"childhood": 0.4, "adolescence": 0.6, "early_adult": 0.7, "mid_life": 0.8, "recent": 0.9}
        intensity = max(0.1, min(1.0, base_intensity[bracket] + rng.gauss(0, 0.15)))

        # Compute vector impact (event pushes 2–4 dimensions)
        impact = compute_event_impact(event_type, domain, intensity, running_vector, rng)

        # Apply impact to running vector for next event's context
        for dim, delta in impact.items():
            running_vector[dim] = max(-1.0, min(1.0, running_vector[dim] + delta))

        # Generate narrative hook
        hook = generate_event_hook(event_type, domain, bracket, intensity, rng)

        events.append(FormativeEvent(
            event_id=f"EVT-{seed:016x}-{i:02d}",
            age_bracket=bracket,
            event_type=event_type,
            intensity=intensity,
            domain=domain,
            vector_impact=impact,
            memory_seed=hook if intensity > 0.6 else None,
            narrative_hook=hook,
        ))

    return events
```

### 3.3 AntiConvergenceGate

The key innovation. Operates in two spaces simultaneously:

**A) Trope Space** — a learned/preconfigured embedding of known character archetypes
(the Mentor, the Trickster, the Reluctant Hero, the Stoic Warrior, etc.).
~40 canonical tropes encoded as 16D vectors.

**B) Pool Space** — the set of all previously generated characters in the current run.

```python
def anti_convergence_check(
    candidate: CharacterGenomeCapsule,
    active_pool: List[CharacterGenomeCapsule],
    trope_library: List[Dict],
    min_trope_distance: float = 0.35,       # must be this far from any trope
    min_pool_distance: float = 0.25,         # must be this far from any pool member
) -> Tuple[bool, Optional[str]]:

    candidate_vec = np.array(list(candidate.genome.vector.values()))

    # Check trope distance
    for trope in trope_library:
        trope_vec = np.array(trope["vector"])
        dist = np.linalg.norm(candidate_vec - trope_vec)
        if dist < min_trope_distance:
            return False, f"Too close to trope '{trope['name']}' (dist={dist:.3f})"

    # Check pool distance
    for existing in active_pool:
        existing_vec = np.array(list(existing.genome.vector.values()))
        dist = np.linalg.norm(candidate_vec - existing_vec)
        if dist < min_pool_distance:
            return False, f"Too close to existing '{existing.capsule_id}' (dist={dist:.3f})"

    # Check behavioral non-convergence (scenario simulation)
    if len(active_pool) > 0:
        scenarios = sample_test_scenarios(3)
        candidate_responses = predict_responses(candidate, scenarios)
        for existing in active_pool:
            existing_responses = predict_responses(existing, scenarios)
            behavioral_overlap = compute_response_similarity(candidate_responses, existing_responses)
            if behavioral_overlap > 0.7:
                return False, f"Behavioral convergence with '{existing.capsule_id}' (overlap={behavioral_overlap:.2f})"

    return True, None
```

### 3.4 Perturbation Strategy (on rejection)

```python
def perturb_and_retry(seed, constraints, pool, trope_lib, max_attempts=5):
    for attempt in range(max_attempts):
        effective_seed = seed + attempt * 0x1337

        vector = sample_psychocultural_vector(effective_seed, constraints)
        genome = derive_psychology_genome(vector, effective_seed)
        events = generate_formative_events(effective_seed, genome)
        capsule = build_capsule(genome, events, effective_seed)

        passed, reason = anti_convergence_check(capsule, pool, trope_lib)

        if passed:
            capsule.generation_attempts = attempt + 1
            return capsule

        # Targeted perturbation: shift the 3 dimensions closest to the violation
        if "trope" in reason:
            # Push away from the offending trope
            constraints = push_away_from(constraints or {}, trope_lib, vector)
        elif "existing" in reason:
            # Maximize distance from the nearest pool member
            constraints = push_away_from_pool(constraints or {}, pool, vector)
        elif "Behavioral" in reason:
            # Shift conflict_strategy and decision_heuristic dimensions
            constraints = perturb_behavioral_dims(constraints or {}, vector)

    raise ConvergenceError(f"Could not generate non-convergent character after {max_attempts} attempts")
```

---

## 4. Memory Seed Injection

Characters are born with pre-loaded memories, bridging to AuMemManager's
existing 3-tier architecture (active/compressed/archive).

```python
def inject_seed_memories(events: List[FormativeEvent], seed: int) -> List[MemoryItem]:
    memories = []
    rng = random.Random(seed + 0xBEEF)

    for event in events:
        if event.memory_seed is None:
            continue

        # Determine memory status — not all memories are reliable
        status_weights = {
            "vivid": 0.4,       # clear, trusted
            "reconstructed": 0.25, # real but details shifted
            "disputed": 0.15,    # character questions it
            "cherished": 0.15,   # emotionally preserved, possibly idealized
            "suppressed": 0.05,  # exists but character avoids it
        }
        status = weighted_choice(list(status_weights.keys()), list(status_weights.values()), rng)

        # Tags reflect the event's domain and emotional coloring
        tags = [event.domain, event.event_type]
        if event.intensity > 0.8:
            tags.append("defining")
        if status == "disputed":
            tags.append("biased")

        memories.append(MemoryItem(
            memory_type="personal",
            owner=f"CHAR-{seed:016x}",
            content=event.memory_seed,
            importance=int(event.intensity * 10),
            tags=tags,
            status=status,
            timestamp=f"formative_{event.age_bracket}",
        ))

    return memories
```

---

## 5. Surface Projector — Three Views

Each character emits three textual projections from the same underlying genome.
This is where the LLM gets involved (via Aurora's AI Core).

```python
def generate_surface_views(capsule: CharacterGenomeCapsule) -> Dict[str, str]:
    genome_summary = serialize_genome_for_prompt(capsule.genome)
    event_summary = serialize_events_for_prompt(capsule.formative_events)

    views = {}

    # View 1: Neutral dossier (clinical third-person)
    views["neutral_dossier"] = ai_generate(
        mode="MODELOG",
        prompt=f"""Write a 150-word clinical psychological profile for this character.
        Use third person. No flourish. Every sentence must encode a concrete behavioral
        prediction or measurable trait. No vague mood descriptors.

        GENOME: {genome_summary}
        FORMATIVE EVENTS: {event_summary}""",
    )

    # View 2: Self-introduction (first-person voice)
    views["self_introduction"] = ai_generate(
        mode="MODESCENE",
        prompt=f"""Write a 100-word self-introduction as this character would deliver it
        in a casual but honest setting. Reflect their speech rhythm, vocabulary register,
        and metaphor domain. Do NOT list traits — demonstrate them through voice.

        GENOME: {genome_summary}
        FORMATIVE EVENTS: {event_summary}""",
    )

    # View 3: Hostile assessment (adversarial third-person)
    views["hostile_assessment"] = ai_generate(
        mode="MODELOG",
        prompt=f"""Write a 100-word assessment of this character by someone who
        dislikes them. Identify their real weaknesses through the lens of a critic.
        Must reference at least 2 specific formative events as evidence.

        GENOME: {genome_summary}
        FORMATIVE EVENTS: {event_summary}""",
    )

    return views
```

---

## 6. Scenario Prediction Engine

Before a character is accepted, it runs through 3 micro-scenarios to
generate behavioral forecasts. These forecasts serve double duty:

1. Anti-convergence validation (do characters respond differently?)
2. Runtime affordance (sim engine knows what to expect)

```python
CANONICAL_SCENARIOS = [
    {
        "id": "SCEN-BETRAYAL",
        "prompt": "A trusted ally has secretly been working against you. You just found proof.",
        "response_axes": ["action", "emotional_display", "timeline", "who_they_tell"],
    },
    {
        "id": "SCEN-WINDFALL",
        "prompt": "An unexpected resource windfall lands in your lap. No strings visible.",
        "response_axes": ["first_action", "suspicion_level", "sharing_behavior", "planning_horizon"],
    },
    {
        "id": "SCEN-MORAL-DILEMMA",
        "prompt": "Saving one group requires sacrificing another. You have 60 seconds to decide.",
        "response_axes": ["decision_speed", "framework_invoked", "emotional_cost", "regret_pattern"],
    },
]

def predict_responses(capsule: CharacterGenomeCapsule, scenarios: List[Dict]) -> Dict[str, Dict]:
    predictions = {}
    for scenario in scenarios:
        # Rule-based fast prediction from genome (no LLM call)
        prediction = {}
        for axis in scenario["response_axes"]:
            prediction[axis] = genome_predict(capsule.genome, scenario["id"], axis)
        predictions[scenario["id"]] = prediction
    return predictions
```

---

## 7. Integration Points

### 7.1 QUANTUMFORGE

CharacterGenomeCapsules are packaged as VECTORCHAIN capsules with **Entangled**
topology when characters have relational bonds (parent-child, rivals, mentors).

### 7.2 AuMemManager

Seed memories are injected via `POST /aumem/memory/create` at character birth.
Status flags (disputed, cherished, suppressed) use existing MemoryItem schema.

### 7.3 ORION Narrative Linter

All three surface views are routed through NarrativeLinter before acceptance:
- Neutral dossier → MODELOG mode, R1 (information density), R5 (traceable claims)
- Self-introduction → MODESCENE mode, R6 (audience clarity)
- Hostile assessment → MODELOG mode, R4 (concrete closers)

### 7.4 G.S.O.P.

Each CharacterGenomeCapsule is a G.S.O.P.-compatible knowledge capsule with
full anchor chains from seed → vector → genome → events → memories → views.

### 7.5 Ethics Monitoring

PicardDelta3 validates:
- No real-person resemblance (name/bio collision check)
- No harmful stereotype reinforcement (dimension clusters flagged)
- Consent-aware memory seeds (no fabricated trauma without narrative justification)

### 7.6 CASK (Cultural Awareness Simulation Kit)

Cultural constraints feed into Layer 0 as soft nudges on relevant dimensions
(spirituality, authority_stance, social_orientation, aesthetic_palette).
CASK does NOT hard-lock any dimension — it shifts the noise center, preserving
individual variation within cultural tendencies.

---

## 8. Performance Targets

| Metric | Target | Notes |
|--------|--------|-------|
| Generation latency (genome + events) | < 50ms | Pure algorithmic, no LLM |
| Surface view generation (3 views) | < 3s | Parallel LLM calls |
| Anti-convergence check | < 20ms | NumPy vector ops |
| Pool capacity before slowdown | 10,000 | KD-tree for nearest neighbor |
| Rejection rate (well-seeded) | < 15% | Higher if pool is large |
| Memory injection | < 5ms | AuMemManager active tier |
| Full pipeline (seed → capsule) | < 5s | Including LLM views |

---

## 9. Trope Library (sample entries)

| Trope Name | Key Dimensions (high/low) | Archetype |
|------------|--------------------------|-----------|
| The Stoic Sentinel | conflict:-0.8, risk:-0.6, embodiment:-0.7 | Quiet protector, suppresses emotion |
| The Charismatic Rogue | risk:+0.9, humor:+0.8, authority:-0.7 | Charming rule-breaker |
| The Wounded Healer | attachment:+0.7, moral:+0.9, change:-0.3 | Empathic but self-neglecting |
| The Systems Architect | epistemic:-0.8, cognitive:+0.9, aesthetic:-0.7 | Rational builder, emotionally sparse |
| The True Believer | epistemic:+0.9, spirituality:+0.9, authority:+0.7 | Faith-driven, resistant to doubt |
| The Reluctant Leader | authority:-0.4, social:+0.6, conflict:-0.5 | Capable but avoids power |
| The Provocateur | conflict:+0.9, humor:+0.7, information:+0.8 | Stirs things up deliberately |

Characters that land too close to these are perturbed until they occupy
the interstitial space *between* archetypes — where real people live.

---

## 10. Example Output

**Seed:** `0xA7F3B2C901DE4567`  
**Constraints:** `{"domain": "urban_planner", "age_bracket": "late_30s", "cultural_hint": "Ghanaian_diaspora"}`  
**Generation attempts:** 1 (passed anti-convergence on first try)

**Genome excerpt:**
```json
{
  "attachment_style": 0.3241,
  "epistemic_mode": -0.1872,
  "conflict_strategy": -0.4103,
  "risk_tolerance": 0.5544,
  "social_orientation": 0.6012,
  "authority_stance": -0.2891,
  "temporal_focus": 0.7233,
  "aesthetic_palette": 0.4518,
  "moral_foundation": 0.1204,
  "cognitive_load_pref": 0.3892,
  "spirituality": 0.2710,
  "humor_mode": 0.5102,
  "information_sharing": 0.1843,
  "change_response": 0.6677,
  "power_orientation": -0.3455,
  "embodiment": 0.4190
}
```

**Derived traits:** secure-leaning attachment, availability bias, collaborative conflict style, satisficing decision heuristic, fawn stress response. Speech: moderate pace with frequent clause nesting. Register: casual-technical hybrid. Metaphor domain: spatial/architectural.

**Formative events (3 of 5):**
- [childhood/bond/0.72] "Grandmother's courtyard in Kumasi where every argument ended with someone drawing a floor plan in the dirt."
- [adolescence/rupture/0.81] "Family relocated to Brixton; spent two years refusing to unpack the last box."
- [early_adult/triumph/0.67] "Won a community design competition with a proposal nobody else would touch — a mixed-use block on a flood plain."

**Seed memories injected:** 4 (2 vivid, 1 reconstructed, 1 cherished)
