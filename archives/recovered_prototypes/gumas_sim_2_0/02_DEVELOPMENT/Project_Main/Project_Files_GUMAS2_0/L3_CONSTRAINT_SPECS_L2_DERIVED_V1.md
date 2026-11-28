
# L3 Constraint Specifications for L1 Reality Wrapper
## Derived from GUMAS L2 Engine v1.0.0 — Tested Patterns
### Anchor: L3-CONSTRAINTS-L2DERIVED-V1
### Ethics: Picard_Delta_3
### DLP: L3_CONSTRAINT_SPEC_V1

---

## SPEC 1: ASYMMETRIC TRUST DYNAMICS
### L3 Framework Owner: Sentari (Affective Stabilization)
### Source: engine.py → _adjust_trust()

#### Mathematical Constraint:

    effective_delta(raw_delta, current_trust):
        if raw_delta < 0:
            # Erosion: full strength, always
            return raw_delta  # multiplier = 1.0
        else:
            # Building: attenuated
            base_attenuation = 0.6  # 60% of raw positive delta
            ceiling_drag = 0.5 if current_trust > 0.7 else 1.0
            return raw_delta * base_attenuation * ceiling_drag

#### Effective Multipliers:
    - Negative delta: 1.0x (full strength)
    - Positive delta, trust ≤ 0.7: 0.6x
    - Positive delta, trust > 0.7: 0.3x (0.6 × 0.5)

#### L1 Narrative Constraint:
    - Trust damage between any two entities (persons, factions,
      organizations) applies immediately and at full narrative weight.
    - Trust recovery takes 3-5x the narrative time/events as the
      damage that caused it.
    - Relationships above 0.7 trust ("deep trust") resist further
      improvement — the last 30% is the hardest.
    - Violations: A character forgiving instantly after betrayal.
      A broken supply chain trust restoring in one interaction.

#### Test Validation:
    - test_negative_delta_full_strength: PASS
    - test_positive_delta_attenuated: PASS (0.2 raw → 0.12 effective)
    - test_high_trust_ceiling_drag: PASS (0.2 raw → 0.06 effective)
    - test_trust_state_change_records_both_deltas: PASS

#### Application to Current Sim:
    - Northrop-Shimizu furnace issue: trust erosion = full strength
    - Rebuilding after Northrop response: 0.6x recovery rate
    - Carmen/Marcus (already high trust): ceiling drag applies —
      their partnership deepens slowly, not in one dramatic moment
    - Garrett/Olivia: trust starts near zero, builds at 0.6x —
      the lettuce deal is step 1 of many

---

## SPEC 2: EVENT PROVENANCE CHAINS
### L3 Framework Owner: Caelion (Provenance Tracking)
### Source: engine.py → _stamp_provenance()

#### Data Structure:

    provenance = {
        "event_id": str,          # unique identifier
        "parent_event_id": str,   # immediate cause (None if root)
        "cascade_root_id": str,   # ultimate origin (self if root)
        "turn": int,              # when it occurred
        "source": str,            # who/what generated it
        "description": str        # human-readable
    }

#### Rules:
    1. Every narrative event MUST have a cascade_root_id.
    2. Root events (no parent) set cascade_root_id = event_id.
    3. Cascaded events inherit cascade_root_id from parent.
    4. The chain must be traversable: any event → parent → ... → root.
    5. No orphan events. If something happens, it has a cause.

#### L1 Narrative Constraint:
    - Every station event traces back to a root cause.
    - When presenting a briefing or summary, the provenance chain
      is available for inspection.
    - Characters who "see the chain" (Marcus, Ekström) are doing
      provenance traversal — following parent links to root.
    - The 18:00 briefing packet IS a provenance tree rendered
      as a human-readable document.

#### Test Validation:
    - test_all_emergent_events_have_provenance: PASS (100% coverage)
    - test_root_events_self_reference: PASS
    - test_coup_cascades_have_provenance: PASS

#### Current Sim Provenance Tree (Root: TA-BATCH):
    ROOT: OMC-7 Furnace Recalibration (Oct 2023)
    ├── TA-batch 0438-0445 manufactured with thermal defect
    │   ├── J-12 delamination (repaired 2026-02-07 AM)
    │   │   └── Marcus flags 12-Bravo correlation
    │   │       └── Carmen scans K-14 → confirmed
    │   │           └── Carmen scans M-08 → confirmed (incipient)
    │   │               └── Batch defect declared
    │   │                   ├── Gamma autonomous mission authorized
    │   │                   │   ├── D-11 active delamination confirmed
    │   │                   │   └── E-15 clean
    │   │                   ├── Northrop-Shimizu data request sent
    │   │                   ├── Ekström woken → finds QC note
    │   │                   └── 18:00 briefing upgraded
    │   └── 8-Alpha B-03/C-07 (scan pending — Gamma in transit)
    └── NSA-QC-2023-0847 (internal, never published externally)
        └── Ekström's bible entry (Oct 2023)
            └── Retrieved 2026-02-07 16:30

---

## SPEC 3: BIAS EVOLUTION UNDER STRESS
### L3 Framework Owner: Glyphon (Semantic Drift Alignment)
### Source: engine.py → _update_leader_hooks() + calc_bias_evolution()

#### Mathematical Model:

    stressor_load = clamp(0, 1,
        war_losses * 0.1 +
        betrayals * 0.15 +
        scandals * 0.1 +
        economic_shock * 0.2 +
        sustained_pressure * 0.3
    )

    if stressor_load > 0.05:
        new_intensity = calc_bias_evolution(
            current_intensity,
            plasticity,          # how changeable the person is
            stressor_load,       # accumulated pressure
            survivorship_bias,   # does past success reinforce rigidity?
            doctrine_shift_bonus # has repeated failure opened a crack?
        )

#### Stressor Decay:
    - economic_shock decays at -0.02 per tick (pressure bleeds off)
    - sustained_pressure decays at -0.01 per tick (slower)
    - This means: acute stress changes people fast, but they
      recover slowly. Chronic stress changes people permanently.

#### L1 Narrative Constraint:
    - Characters have a dominant operating mode (bias type) and
      an intensity score (how rigidly they adhere to it).
    - Stressor events accumulate and shift the intensity.
    - High plasticity characters (young, adaptable) shift faster.
    - Low plasticity characters (experienced, doctrine-committed)
      shift slower but more dramatically when they finally do.
    - Bias evolution is VISIBLE in behavior: changed decision
      patterns, journal entries, verbal shifts, risk tolerance.
    - Stressor decay means characters recover between crises —
      but not instantly. The station's rhythm matters.

#### Application to Current Sim Characters:

    Carmen Rivas:
        dominant_bias: METHODOLOGICAL_RIGOR
        intensity: 0.72 → evolving toward PATTERN_RECOGNITION
        plasticity: 0.45 (experienced but self-aware)
        stressor_load: 0.38 (3 delaminations + active propagation)
        evidence: journal entry acknowledging Marcus saw the pattern

    Commander Thorne:
        dominant_bias: INSTITUTIONAL_AUTHORITY
        intensity: 0.65 (stable)
        plasticity: 0.30 (low — senior command, doctrine-committed)
        stressor_load: 0.22 (hull issue escalating but manageable)
        evidence: delegating well, not micromanaging — holding

    Marcus Chen:
        dominant_bias: SYSTEMS_THINKING
        intensity: 0.78 (strong and strengthening)
        plasticity: 0.55 (mid-career, high adaptability)
        stressor_load: 0.15 (engaged, not stressed — this is
                        his element)
        evidence: seeing the 12-Bravo correlation before anyone

    Ensign Torres:
        dominant_bias: DUTY_COMPLIANCE
        intensity: 0.60
        plasticity: 0.70 (young, high plasticity)
        stressor_load: 0.35 (elevated — personal issues,
                        isolation, overwork)
        evidence: 40% HALO increase, social withdrawal

---

## SPEC 4: COALITION LIFECYCLE
### L3 Framework Owner: Axiomera (Ethics Arbitration)
### Source: engine.py → _coalition_lifecycle(), _form_coalition(),
###         _dissolve_coalition()

#### Formation Conditions (ALL required):
    1. bilateral_trust > 0.6 between potential members
    2. shared_threat exists (a common adversary or problem)
    3. coalition_utility > 0.0 (combined strength vs threat,
       weighted by trust and partner balance)

#### Stability Formula:

    stability = f(
        avg_bilateral_trust,    # how much members trust each other
        shared_threat_level,    # how active/severe the shared threat
        time_in_coalition,      # institutional inertia (slow build)
        members_at_war = False  # instant dissolution if True
    )

    dissolution_threshold = 0.3
    if stability < dissolution_threshold:
        dissolve()

#### L1 Narrative Constraint:
    - Working alliances between characters require both trust AND
      a shared problem. Trust alone produces friendships, not
      operational coalitions.
    - When the shared threat resolves, coalitions don't vanish
      instantly (inertia) but they weaken over time.
    - Coalitions between balanced partners (similar capability)
      are more stable than asymmetric ones.
    - If coalition members come into conflict with each other,
      the coalition dissolves immediately — no gradual decay.

#### Active Coalitions in Current Sim:

    COALITION: Carmen-Marcus Hull Investigation
        members: [Carmen Rivas, Marcus Chen]
        shared_threat: TA-batch delamination
        bilateral_trust: 0.82
        stability: 0.78
        formation_turn: ~13:45 (Marcus's 12-Bravo correlation)
        note: Will persist as long as batch investigation active.
              After resolution, decays to baseline professional trust
              unless new shared purpose emerges.

    COALITION: Thorne-Tanaka Intelligence Alliance
        members: [Thorne, Tanaka, Ekström (junior member)]
        shared_threat: TA-batch + Northrop accountability
        bilateral_trust: 0.71
        stability: 0.62
        formation_turn: ~15:32 (Tanaka's furnace memory)
        note: FRAGILE — Tanaka departs tomorrow 08:00.
              Ekström stays as intelligence anchor but coalition
              loses primary member. Stability will drop below 0.5
              after departure unless tether maintained.

    PROTO-COALITION: Okafor-Aurora Crew Wellness
        members: [Dr. Okafor, Aurora/Featherwatcher]
        shared_threat: crew psychological risk (Torres, Kowalski)
        bilateral_trust: 0.75
        stability: 0.70
        note: Quiet, persistent. Neither party has named it.
              Operates through behavioral baselines and
              departmental wellness checks. The most important
              coalition nobody talks about.

---

## SPEC 5: EMERGENT EVENT GENERATION
### L3 Framework Owner: Harmion (Lossless Compression) +
###                      Velatrix (Anti-Obfuscation)
### Source: engine.py → _generate_emergent_events()

#### Mechanism:
    Each tick, the engine evaluates state conditions and generates
    events probabilistically. Events are NOT random — they fire
    based on specific preconditions in the world state.

#### Event Categories and Preconditions:

    DIPLOMATIC_OVERTURE:
        precondition: two factions with trust > 0.4 and no
                      active conflict between them
        probability: scaled by leader diplomacy_openness

    ECONOMIC_SHOCK:
        precondition: faction with economic_strength < 0.3
                      OR external dependency failure
        probability: inversely scaled by stability

    TRADE_AGREEMENT:
        precondition: peace between parties, trust > 0.4,
                      economic_strength gap < 0.3
        probability: modest — trade builds slowly

    TECHNOLOGY_BREAKTHROUGH:
        precondition: faction technology_level > 0.5,
                      no active conflict consuming resources
        probability: low but impactful when it fires

    CULTURAL_MOVEMENT:
        precondition: population_stability > 0.4,
                      extended peace period
        probability: background hum — stabilizing force

    ESPIONAGE:
        precondition: low trust + high capability differential
        probability: scaled by institutional_control deficit

#### L1 Narrative Constraint:
    - Station-life events (bread, coffee maker, lettuce, chess,
      Zero-G Soccer arguments) are NOT random color. They fire
      because preconditions in the state are met.
    - Bread cascade: precondition = off-duty crew + galley
      production event + social proximity network.
    - Coffee maker resolution: precondition = Rodriguez's
      procrastination stressor decaying below action threshold.
    - Torres behavioral flag: precondition = stress accumulation
      exceeding Aurora's baseline detection threshold.
    - These events are the CULTURAL_MOVEMENT and ECONOMIC_BOOM
      equivalents of the L2 engine — stabilizing background
      events that maintain the population (crew) stability score.

#### Station-Life Event Precondition Map:

    SOURDOUGH_CASCADE:
        precondition: galley_production + off_duty_crew > 8 +
                      morale_seeking_behavior (elevated work stress)
        effect: +0.03 crew_morale, social_network_activation
        note: The bread is infrastructure investment for the crew

    COFFEE_MAKER_RESOLUTION:
        precondition: Rodriguez.procrastination_stressor < 0.2 +
                      Marcus.social_pressure (PAT message) +
                      fabrication_lab.available
        effect: +0.02 observation_lounge_morale (pending install)
        note: 21-day resolution cycle. Trust test: will it work?

    LETTUCE_DÉTENTE:
        precondition: Olivia.investigation_complete +
                      Garrett.guilt_threshold_exceeded +
                      physical_proximity (corridor encounter)
        effect: trust(Olivia, Garrett) initialized at 0.15,
                hydroponics_security +0.1
        note: New relationship. Asymmetric trust applies —
              the favor owed is a trust accelerator

    TORRES_BEHAVIORAL_FLAG:
        precondition: Torres.stress_accumulation > baseline * 1.4 +
                      social_isolation_duration > 14 days +
                      duty_hours_deviation > 0.3
        effect: Okafor.awareness_triggered,
                wellness_check_scheduled
        note: Featherwatcher detected. Picard_Delta_3 privacy
              protocol shapes the intervention method.

---

## META: HOW THESE SPECS INTERACT

The five specs are not independent. They form a coupled system:

1. ASYMMETRIC TRUST feeds into COALITION STABILITY
   (trust changes → coalition stability recalculation)

2. EVENT PROVENANCE tracks WHY trust changed
   (every trust delta has a traceable cause)

3. BIAS EVOLUTION determines HOW characters respond to events
   (a high-plasticity character under stress changes faster)

4. COALITION LIFECYCLE shapes WHO works with whom
   (formations and dissolutions change the social graph)

5. EMERGENT EVENTS fire based on the STATE that 1-4 produce
   (the world generates new events from the conditions
    the other four specs create)

This is a feedback loop. The L2 engine runs it mechanically.
The L1 wrapper runs it narratively. The L3 constraints ensure
both do it the same way.

---

## VALIDATION

These specs are derived from:
- engine.py: 17 event handlers, 7 tick phases, ~2200 lines
- test_gumas_integration_v1_1.py: 44+ tests covering all
  four v1.1 features plus six new event handlers
- All tests PASS (seed-deterministic, reproducible)

L3 Framework Integration:
- Sentari: owns trust asymmetry (affective stabilization)
- Caelion: owns provenance (tracking)
- Glyphon: owns bias evolution (semantic drift alignment)
- Axiomera: owns coalition ethics (arbitration)
- Harmion + Velatrix: own emergent events
  (compression + anti-obfuscation — events are signal, not noise)

Picard_Delta_3 Compliance:
- All specs respect privacy protocols (Torres flag → departmental
  check, not individual targeting)
- Ethics gating preserved (Sato clearances for autonomous operations)
- Provenance chains enable accountability without surveillance

---
End of Specification
