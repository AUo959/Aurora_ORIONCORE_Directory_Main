# ORION Narrative Linter & Output Pipeline — Project Specification

---
title: ORION Narrative Linter & Output Pipeline
doc_id: ORION.PROJ.NARRLINT.0001
doctype: project_spec
version: 0.1.2
last_updated: 2026-02-07
authority: draft
layer: L3
domain: governance
source_protocol: ORION.L3.NARRSTYLE.STRICT.0001
owner: THREADCORE / Aurora
status: planning
tags:
  - project
  - narrative
  - linting
  - automation
  - governance
related_docs:
  - ORION.L3.NARRSTYLE.STRICT.0001
  - ORION.GOV.DRIFTPROTOCOL.0002
  - ORION.GOV.RUNBOOK.0002
  - ORION.GOV.CANONPOLICY.0002
  - ORION.LOG.DRIFT.0001
  - ORION.LOG.PROMOTION.0001
summary: >
  Project specification for designing, implementing, and deploying
  an automated narrative linting and style-enforcement module that
  enforces ORION.L3.NARRSTYLE.STRICT.0001 across MODE_LOG and MODE_RECAP
  outputs, with governance integration for drift detection and canon control.
---

## 0. Project Charter

**Intent:**  
Design, implement, and deploy an ORION narrative linting and output pipeline that enforces ORION.L3.NARRSTYLE.STRICT.0001 across all MODE_LOG and MODE_RECAP narrative outputs. The system will automatically detect violations of anti-flourish constraints, flag stylistic drift, integrate with existing governance workflows (Drift Log, Promotion Queue, Canon Policy), and provide operators with actionable lint reports and suggested rewrites.

Narrative outputs MUST be readable by technically literate non-specialists with zero prior knowledge of station codes or internal protocols, and they MUST be reusable across genres (technical brief, operator recap, documentary script) from the same underlying objective event base.

For each simulation round, the system MUST support a dual-layer narrative: a **Story Track** (plain-language recap for humans) and a **Data Track** (event ledger suitable for replay, probabilistic analysis, and downstream tooling).

**Success criteria:**
- All narrative outputs from L1, L2, L3 are routed through the linter before logging or canon consideration.
- Violation rate measurably decreases over time (baseline vs. post-deployment).
- Zero violating outputs promoted to canon.
- Operator feedback loop established with override/annotation capability.

**Authority:**  
This project operates under L3 THREADCORE governance. Protocol source: ORION.L3.NARRSTYLE.STRICT.0001.

---

## 1. Background & Motivation

### 1.1 Problem Statement

AI-generated narrative recaps and logs across ORION layers (L1 station ops, L2 GUMAS sim, L3 governance mesh) often contain:
- Meta-narration ("history will remember this as...")
- Empty rhetorical scaffolds ("not just X, but Y" with no new state)
- Atmospheric padding ("quietly", "beneath the surface") without operational meaning
- Vague depth claims that resist auditability

These patterns constitute **narrative drift** and degrade:
- Causal traceability (can't map prose back to state deltas)
- Auditability (can't extract decisions or triggers from text)
- Canon integrity (thematic fluff gets promoted alongside operational facts)

### 1.2 Solution Approach

Build an automated linting pipeline that:
1. Accepts narrative text + metadata (mode, layer, run ID, actor)
2. Applies pattern-based and semantic checks defined in ORION.L3.NARRSTYLE.STRICT.0001
3. Returns lint status (accept, warn, reject) with rule violations and matched spans
4. Integrates with governance: writes to Drift Log on violations, blocks canon promotion per Canon Policy


### 1.3 Protocol Rules Summary (R1–R6)

The linter enforces the following protocol rules at the narrative surface level:

- **R1 (Information Density):** Each sentence should convey concrete, extractable information (events, state deltas, decisions, measurements). Minimize filler.
- **R2 (No Meta-Narration):** Avoid commentary about the log, history, or the act of telling (“the logs will remember…”).
- **R3 (No Fake-Depth Devices):** Ban vague “depth” gestures that imply meaning without stating measurable stakes (“beneath the surface…”, “quietly…”) unless they encode observable state.
- **R4 (Concrete Closers):** Paragraph endings must land on an operational fact (what changed, what was decided, what is now true), not a thematic flourish.
- **R5 (Traceable Claims):** Claims must be traceable to an underlying event or state delta (via metadata or a paired ledger), so auditing and replay remain possible.
- **R6 (Audience Clarity):** Story Track text MUST be intelligible to a technically literate reader with zero prior knowledge of station codes or internal identifiers. Any non-obvious identifier (acronym, plate ID, clearance code) MUST be either self-describing or explained in-line on first use; subsequent references SHOULD prefer human-legible names or roles where available.

---

## 2. Requirements

### 2.1 Functional Requirements

| ID | Requirement | Source |
|----|-------------|--------|
| **FR-001** | All narrative generation calls MUST declare mode ∈ {MODE_LOG, MODE_RECAP, MODE_SCENE}. Calls with missing/invalid mode MUST be rejected. | §0 of ORION.L3.NARRSTYLE.STRICT.0001 |
| **FR-002** | Linter MUST enforce R1–R5 (Information Density, No Meta-Narration, No Fake-Depth Devices, Concrete Closers, Traceable Claims). | §2 of ORION.L3.NARRSTYLE.STRICT.0001 |
| **FR-003** | Linter MUST implement hard-banned phrases as errors in STRICT modes (MODE_LOG, MODE_RECAP). | §4.1 of ORION.L3.NARRSTYLE.STRICT.0001 |
| **FR-004** | Linter MUST flag warn_tokens contextually and escalate to error when combined with vague-depth patterns. | §4.2 of ORION.L3.NARRSTYLE.STRICT.0001 |
| **FR-005** | Linter MUST apply regex-based pattern checks for meta_narration, thematic_closer, empty_contrast_scaffold. | §4.3 of ORION.L3.NARRSTYLE.STRICT.0001 |
| **FR-006** | Linter MUST implement proxy-new-state test for contrast scaffolds: second clause must contain new named entity, numeric change, tag-like identifier, or concrete object+action pair. | §3.2 of ORION.L3.NARRSTYLE.STRICT.0001 |
| **FR-007** | Linter MUST exempt code blocks, quoted examples, and direct dialogue from pattern checks. | §6 of ORION.L3.NARRSTYLE.STRICT.0001 |
| **FR-008** | On violation, system MUST write entry to Drift Log referencing ORION.L3.NARRSTYLE.STRICT.0001 and triggered lint rule IDs. | §7 of ORION.L3.NARRSTYLE.STRICT.0001 |
| **FR-009** | Violating outputs MUST be quarantined as draft and MUST NOT be promoted to canon. | §7 of ORION.L3.NARRSTYLE.STRICT.0001 + ORION.GOV.CANONPOLICY.0002 |
| **FR-010** | System MUST provide lint report with: status, rule IDs, matched spans, severity, and suggested rewrites (when available). | Derived from §4.4 |
| **FR-011** | MODE_RECAP is the default mode for L2 sim round summaries; every MODE_RECAP output MUST include both (a) a Story Track (1–3 paragraphs of recap prose) and (b) a link in metadata to its paired MODE_LOG output or event ledger. | Derived from ORION.L3.NARRSTYLE.STRICT.0001 plus L2 GUMAS event structures. |
| **FR-012** | In MODE_SCENE, the model MAY include richer sensory description, but each paragraph MUST reference at least one concrete event or measurable state change in metadata (no paragraphs without an underlying event or state delta). | ORION.L3.NARRSTYLE.STRICT.0001 §5.2 |
| **FR-013** | Every MODE_LOG / MODE_RECAP output MUST declare a paired `event_ledger_id`, and every sentence in the Story Track MUST be traceable in metadata to at least one underlying event or state delta in the event ledger. | ORION.L3.NARRSTYLE.STRICT.0001 plus L2 GUMAS event API. |


### 2.2 Non-Functional Requirements

| ID | Requirement |
|----|-------------|
| **NFR-001** | Linter MUST process typical recap text (500–2000 tokens) in <500ms to avoid blocking generation pipeline. |
| **NFR-002** | Lint rules MUST be defined in machine-readable config (YAML or similar) to allow updates without code changes. |
| **NFR-003** | System MUST log all lint decisions (accept/warn/reject) with timestamps, run IDs, and rule IDs for audit trail. |
| **NFR-004** | Operators MUST be able to override lint decisions with annotation/justification (logged for review). |
| **NFR-005** | System MUST provide metrics dashboard: violation rate by mode/layer, top triggered rules, false positive rate. |
| **NFR-006** | Story Track text MUST be intelligible to a technically literate reader with no prior knowledge of station codes; any identifier used MUST be either self-explanatory or explained in-line on first use, while the Data Track preserves full IDs and protocol names for tooling. |


---

## 3. Architecture & Interfaces

### 3.1 System Context

```
┌─────────────────────────────────────────────────────────────┐
│                  ORION Narrative Generation                 │
│  (L1 ops logs, L2 GUMAS recaps, L3 governance summaries)   │
└──────────────────┬──────────────────────────────────────────┘
                   │ raw_text + metadata
                   ▼
         ┌──────────────────────┐
         │  NarrativeLinter     │◄──── lint_rules.yaml
         │  (pattern + semantic)│
         └──────────┬───────────┘
                    │ lint_result
                    ▼
         ┌──────────────────────┐
         │  GovernanceSink      │
         │  (drift log,         │
         │   promotion queue)   │
         └──────────┬───────────┘
                    │
         ┌──────────┴───────────┐
         ▼                      ▼
  ┌────────────┐        ┌────────────────┐
  │ Drift Log  │        │ Promotion Queue│
  │ (violations)│        │ (blocked canon)│
  └────────────┘        └────────────────┘
```


In **MODE_RECAP**, the system produces a dual-layer output: a **Story Track** (human-readable recap prose) and a **Data Track** (a paired MODE_LOG entry or event ledger). The Story Track MUST be derivable from the Data Track: each sentence is traceable in metadata to one or more underlying events or state deltas, preserving a clean separation between narrative surface and machine-readable simulation history.

### 3.2 Core Components

#### 3.2.1 NarrativeLinter

**Responsibility:** Apply pattern-based and semantic lint rules to narrative text.

**Interface:**
```python
class NarrativeLinter:
    def __init__(self, rules_config: Path):
        """Load lint rules from YAML config."""
        pass

    def lint(
        self,
        text: str,
        mode: OutputMode,  # MODE_LOG | MODE_RECAP | MODE_SCENE
        metadata: dict,    # layer, run_id, actor, timestamp; required in MODE_RECAP: event_ledger_id, paired_output_id, trace_map, story_nodes
    ) -> LintResult:
        """
        Returns:
            LintResult with:
              - status: 'accept' | 'warn' | 'reject'
              - violations: List[Violation]
              - annotated_text: str (with inline markers)
              - suggested_rewrites: Optional[List[str]]
        """
        pass
```

**Key methods:**
- `_check_hard_bans(text) -> List[Violation]`
- `_check_warn_tokens(text) -> List[Violation]`
- `_check_patterns(text) -> List[Violation]`  
  Applies regex patterns for meta_narration, thematic_closer, empty_contrast_scaffold.
- `_proxy_new_state_test(clause) -> bool`  
- `_entity_registry_resolve(token, metadata) -> Optional[str]`  
  Consults the Entity Registry to map IDs/acronyms to human-readable names (used by LINT-NARR-005).
- `_check_unexplained_identifiers(text, metadata) -> List[Violation]`  
  Flags uppercase identifiers in Story Track that are not explained in-line and do not resolve via registry.
- `_check_story_graph(metadata) -> Optional[Violation]`  
  Validates `story_nodes` metadata for at least one stake and one decision reference (used by LINT-NARR-006).
- `_check_trace_map(story_track, metadata) -> Optional[Violation]`  
  Ensures each Story Track sentence maps to ≥1 underlying event or state delta (supports FR-013).
  Heuristic check for new entity, numeric change, tag-like ID, or concrete object+action.

#### 3.2.2 GovernanceSink

**Responsibility:** Handle lint violations by writing to governance logs and blocking canon promotion.

**Interface:**
```python
class GovernanceSink:
    def __init__(self, drift_log_path: Path, promotion_queue_path: Path):
        pass

    def handle_violations(
        self,
        violations: List[Violation],
        context: dict,  # source doc_id, layer, run_id, timestamp
    ) -> GovernanceActions:
        """
        Returns:
            GovernanceActions with:
              - logged_entries: List[DriftLogEntry]
              - blocked_promotions: List[str]  # doc_ids
              - actions: List[str]  # operator instructions
        """
        pass
```

**Key methods:**
- `_write_drift_entry(violation, context)`
- `_block_canon_promotion(doc_id, reason)`
- `_generate_operator_instructions(violations) -> List[str]`

#### 3.2.3 LintRulesConfig (YAML)

**Format:**
```yaml
hard_banned_phrases:
  - "in the lived frame"
  - "beneath the surface"
  - "deep down"
  - "at some quieter level"

warn_tokens:
  - quietly
  - silently
  - subtly
  - wordlessly
  - "in the background"

patterns:
  meta_narration:
    description: Meta-commentary about logs/history
    regex:
      - '(logs?|history|record) (will|would) (remember|record|see)'
      - 'this (scene|moment|day) (is|was) (really )?about'
      - 'what we are seeing here is'
    severity: error

  thematic_closer:
    description: Paragraph-final "this was a day when..." closers
    regex:
      - 'It (was|became) (a|the) (day|moment|scene) when'
      - 'In the end, this (was|became)'
    severity: error

  empty_contrast_scaffold:
    description: Contrast scaffolds likely lacking new state
    regex:
      - 'not (just|only) [^,.]+, (but|also)'
      - 'not only [^,.]+, (but|also)'
      - 'both [^,.]+ and [^,.]+(?!.*\d)'  # negative lookahead for digit
    severity: error
    requires_proxy_test: true


  unexplained_identifier:
    description: All-caps identifiers or acronyms in Story Track that do not resolve to a known entity name and lack an in-line explanation.
    # Simple heuristic: 2–6 uppercase letters/numbers without lowercase.
    regex:
      - '\\b[A-Z0-9]{2,6}\\b'
    severity: warn
    story_track_only: true
    requires_entity_registry_check: true

  missing_stakes_or_decisions:
    description: MODE_RECAP recap text that lacks at least one explicit stake (risk, opportunity, or cost) and one decision reference in metadata.
    # This check is primarily metadata/semantic; regex serves as a weak proxy.
    regex: []
    severity: warn
    recap_only: true
    requires_story_graph_check: true

lint_rules:
  - id: LINT-NARR-001
    modes: [MODE_LOG, MODE_RECAP]
    severity: error
    triggers: [meta_narration, thematic_closer]
    action: reject_output

  - id: LINT-NARR-002
    modes: [MODE_LOG, MODE_RECAP]
    severity: error
    triggers: [empty_contrast_scaffold]
    requires_proxy_test: true
    action: reject_output

  - id: LINT-NARR-003
    modes: [MODE_LOG, MODE_RECAP]
    severity: warn
    triggers: [warn_tokens]
    action: annotate_output

  - id: LINT-NARR-004
    modes: [MODE_LOG, MODE_RECAP]
    severity: error
    triggers: [hard_banned_phrases]
    action: reject_output

  # New: Audience clarity – unexplained identifiers in Story Track
  - id: LINT-NARR-005
    modes: [MODE_LOG, MODE_RECAP]
    severity: warn
    triggers: [unexplained_identifier]
    story_track_only: true
    requires_entity_registry_check: true
    action: annotate_output

  # New: Story structure – missing stakes/decisions in MODE_RECAP
  - id: LINT-NARR-006
    modes: [MODE_RECAP]
    severity: warn
    triggers: [missing_stakes_or_decisions]
    requires_story_graph_check: true
    action: annotate_output
```

### 3.3 Data Models

```python
from enum import Enum
from dataclasses import dataclass
from typing import List, Optional

class OutputMode(Enum):
    MODE_LOG = "MODE_LOG"
    MODE_RECAP = "MODE_RECAP"
    MODE_SCENE = "MODE_SCENE"

class Severity(Enum):
    ERROR = "error"
    WARN = "warn"

@dataclass
class Violation:
    rule_id: str           # e.g., "LINT-NARR-001"
    severity: Severity
    pattern: str           # e.g., "meta_narration"
    matched_span: str      # actual text that triggered rule
    start_pos: int
    end_pos: int
    suggestion: Optional[str] = None

@dataclass
class LintResult:
    status: str            # 'accept' | 'warn' | 'reject'
    violations: List[Violation]
    annotated_text: str
    suggested_rewrites: Optional[List[str]] = None

@dataclass
class DriftLogEntry:
    timestamp: str
    doc_id: str
    layer: str
    run_id: str
    protocol_ref: str      # ORION.L3.NARRSTYLE.STRICT.0001
    rule_ids: List[str]
    description: str

@dataclass
class GovernanceActions:
    logged_entries: List[DriftLogEntry]
    blocked_promotions: List[str]
    actions: List[str]
```

**Extended output contract models (Story Track / Data Track):**

```python
from dataclasses import dataclass
from typing import Dict, Any, Literal, Tuple

@dataclass
class StateDelta:
    """A measurable state change suitable for replay and audit."""
    entity_id: str               # canonical entity identifier
    path: str                    # e.g., "power.grid.load_kw" or "crew.status[AlexThorne].stress"
    before: Any
    after: Any
    units: str = ""              # optional

@dataclass
class SentenceTrace:
    """Traceability link from Story Track sentences to objective history."""
    sentence_index: int
    event_ids: list[str]         # underlying event IDs from the event ledger
    state_deltas: list[StateDelta] = None

@dataclass
class StakeRef:
    stake_id: str
    kind: Literal["risk", "opportunity", "cost"]
    description: str
    linked_event_ids: list[str] = None
    linked_state_paths: list[str] = None

@dataclass
class DecisionRef:
    decision_id: str
    description: str
    taken_by: str                # actor/entity id
    linked_event_ids: list[str] = None
    linked_state_paths: list[str] = None

@dataclass
class StoryNodes:
    """Lightweight story-graph metadata for MODERECAP."""
    stakes: list[StakeRef]
    decisions: list[DecisionRef]

@dataclass
class NarrativeMetadata:
    output_id: str
    mode: OutputMode
    layer: str
    run_id: str
    timestamp: str
    event_ledger_id: str
    paired_output_id: str = ""   # MODE_RECAP ↔ MODE_LOG pairing
    trace_map: list[SentenceTrace] = None
    story_nodes: StoryNodes = None
    links: Dict[str, str] = None # optional cross-doc refs (registry, drift log, etc.)

@dataclass
class NarrativeOutput:
    metadata: NarrativeMetadata
    story_track: str             # human-readable recap/scene text
    data_track_ref: str          # MODE_LOG id or ledger URI/ref
```

**Minimal `story_nodes` + `trace_map` example (for MODE_RECAP):**

```json
{
  "event_ledger_id": "LEDGER-2026-02-07T2051Z-RND014",
  "paired_output_id": "MODE_LOG-2026-02-07T2052Z-RND014",
  "story_nodes": {
    "stakes": [
      {
        "stake_id": "STAKE-01",
        "kind": "risk",
        "description": "Thermal load approached safe margin on Deck 3 cooling loop.",
        "linked_event_ids": ["EVT-014-003"],
        "linked_state_paths": ["env.cooling.deck3.margin_pct"]
      }
    ],
    "decisions": [
      {
        "decision_id": "DEC-01",
        "description": "Shifted non-essential compute jobs to off-peak profile.",
        "taken_by": "AU",
        "linked_event_ids": ["EVT-014-005"],
        "linked_state_paths": ["compute.scheduler.profile"]
      }
    ]
  },
  "trace_map": [
    { "sentence_index": 0, "event_ids": ["EVT-014-001"] },
    { "sentence_index": 1, "event_ids": ["EVT-014-003"], "state_deltas": [{"entity_id":"SYS-ENV","path":"env.cooling.deck3.margin_pct","before":12.4,"after":7.9,"units":"%"}] }
  ]
}
```

**Lint binding note:** `LINT-NARR-006` is satisfied when `story_nodes.stakes` contains ≥1 entry **and** `story_nodes.decisions` contains ≥1 entry. If `story_nodes` is missing entirely (early integration), the linter SHOULD downgrade to a warning that the recap is “unstructured” rather than guessing from prose.


### 3.4 Integration Points

| Integration | Description | Files |
|-------------|-------------|-------|
| **L1 Run Log** | L1 ops logs routed through linter before appending to LOG__L1_RUN_LOG__v1.0.md | LOG__L1_RUN_LOG__v1.0.md |
| **L2 Run Log** | L2 GUMAS recaps linted before entry in LOG__L2_RUN_LOG__v1.0.md | LOG__L2_RUN_LOG__v1.0.md, L2_GUMAS_ENGINE__* |
| **Drift Log** | Violations written as entries to LOG__DRIFT_LOG__v1.1.md | LOG__DRIFT_LOG__v1.1.md |
| **Promotion Queue** | Violating docs blocked from promotion per Canon Policy | LOG__PROMOTION_QUEUE__v1.1.md, ORION__CANON_POLICY__v1.1.md |
| **Aurora Runbook** | Operators follow runbook steps for handling lint rejections | ORION__RUNBOOK (to be created) |

---

## 4. Implementation Plan

### 4.1 Milestones

| # | Milestone | Deliverables | Estimated Effort |
|---|-----------|--------------|------------------|
| **M1** | Baseline Spec | Finalize this project doc, requirements, and interfaces. | 1 week |
| **M2** | Linter MVP | Implement NarrativeLinter with regex + phrase rules (LINT-NARR-001..004) and unit tests using examples from protocol §3–§4. | 2 weeks |
| **M3** | Config & Rules | Externalize lint rules to YAML, load dynamically, validate schema. | 1 week |
| **M4** | Governance Wiring | Implement GovernanceSink: write to Drift Log, block Promotion Queue entries, integrate with Canon Policy enforcement. | 2 weeks |
| **M5** | L2 Integration | Route L2 GUMAS recap/log generation through linter before entries hit run logs. Test with seeded scenarios. | 1 week |
| **M6** | L1 Integration | Route L1 ops logs through linter, test with sample station events. | 1 week |
| **M7** | Evaluation & Tuning | Define metrics (violation rate, false positive rate, operator override count), run evaluation across 20+ seeded scenarios, tune patterns. | 2 weeks |
| **M8** | Operator Runbook | Write L3 runbook for operators: when to run linter, interpreting rule IDs, handling rejections. | 1 week |
| **M9** | Deployment | Deploy to production, monitor for 2 weeks, iterate based on operator feedback. | 2 weeks |

**Total estimated timeline:** ~13 weeks (3 months)

### 4.2 Deliverables by Milestone

**M1: Baseline Spec**
- `ORION.PROJ.NARRLINT.0001` (this document) finalized and promoted to active status
- Requirements review with THREADCORE stakeholders

**M2: Linter MVP**
- `narrative_linter.py` with NarrativeLinter class
- Unit tests covering:
  - Hard-banned phrases detection
  - Warn tokens contextual flagging
  - Meta-narration pattern matching
  - Thematic closer detection
  - Empty contrast scaffold with proxy test
- Test corpus: 20+ positive/negative examples from protocol doc

**M3: Config & Rules**
- `lint_rules.yaml` with all patterns, phrases, tokens
- Config loader with schema validation
- Unit tests for config parsing

**M4: Governance Wiring**
- `governance_sink.py` with GovernanceSink class
- Integration tests with mock Drift Log and Promotion Queue
- Documented file format updates for LOG__DRIFT_LOG__v1.1.md

**M5: L2 Integration**
- Modified L2 GUMAS recap generation to call linter
- Integration tests with 5+ seeded L2 scenarios
- Verified: violations logged, clean outputs accepted

**M6: L1 Integration**
- Modified L1 ops log pipeline to route through linter
- Integration tests with 3+ sample station events
- Verified: MODE_LOG enforcement, concrete action recording

**M7: Evaluation & Tuning**
- Metrics dashboard (violation rate, top rules, false positives)
- Evaluation report with 20+ scenarios tested
- Pattern tuning changelog

**M8: Operator Runbook**
- `ORION.L3.RUNBOOK.NARRLINT.0001.md` created
- Sections: when to lint, interpreting reports, handling rejections, override protocol

**M9: Deployment**
- Production deployment checklist
- 2-week monitoring period
- Post-deployment report with lessons learned

---

## 5. Testing Strategy

### 5.1 Unit Tests

**Target:** Individual linter methods and pattern checks.

**Examples:**
- `test_hard_banned_phrases_detection()`: Assert "in the lived frame" triggers LINT-NARR-004.
- `test_meta_narration_pattern()`: Assert "The logs will remember this as" triggers LINT-NARR-001.
- `test_empty_contrast_scaffold_with_new_state()`: Assert "not just X, but Y" passes when Y contains new entity.
- `test_empty_contrast_scaffold_without_new_state()`: Assert "not just X, but Y" fails proxy test when Y is vague restatement.

**Coverage goal:** >90% line coverage on `narrative_linter.py`.

### 5.2 Integration Tests

**Target:** End-to-end flow from narrative generation → linter → governance sink → logs.

**Examples:**
- `test_l2_recap_with_violations()`: Generate L2 recap containing meta-narration, verify Drift Log entry created, Promotion Queue block applied.
- `test_l1_log_clean_accept()`: Generate clean L1 ops log, verify linter accepts, no governance actions.
- `test_mode_scene_reduced_strictness()`: Generate MODE_SCENE with atmospheric adverbs, verify only R2 violations flagged.

### 5.3 Evaluation Scenarios

**Target:** Real-world and edge cases.

**Corpus:**
- 10 historical L1 ops logs (pre-linter)
- 10 L2 GUMAS recaps (pre-linter)
- 5 hand-crafted edge cases (nested quotes, code blocks, multi-paragraph)

**Metrics:**
- Violation rate: % of texts triggering at least one error
- False positive rate: % of flagged violations that operators override as acceptable
- False negative rate: % of problematic texts that pass linter (manual review)
- Top triggered rules (frequency distribution)

---

## 6. Risks & Mitigations

| Risk | Impact | Likelihood | Mitigation |
|------|--------|------------|------------|
| **False positives:** Linter rejects acceptable narrative that uses allowed forms of contrast/depth. | High (operator frustration, override fatigue) | Medium | Tune regex patterns based on evaluation corpus. Provide clear override mechanism with annotation. |
| **Performance bottleneck:** Linter adds >500ms latency to generation pipeline. | Medium (slow feedback loops) | Low | Optimize regex compilation, cache patterns, profile critical paths. Target <100ms for typical inputs. |
| **Rule drift:** Operators request exceptions or new patterns, config gets cluttered. | Medium (maintenance burden) | High | Version lint_rules.yaml, log all config changes in Audit Trail, review quarterly. |
| **Semantic ambiguity:** Proxy-new-state test has false negatives (misses valid contrast scaffolds). | Medium (usability) | Medium | Iterate heuristic based on false positive/negative analysis. Consider lightweight NER or dependency parsing if needed. |
| **Integration complexity:** L2 GUMAS engine has multiple recap generation paths. | High (incomplete coverage) | Medium | Map all recap/log emission points, centralize linter call in shared utility. Add integration test per path. |
| **Operator resistance:** Team perceives linter as bureaucratic overhead. | High (adoption failure) | Medium | Frame as quality tool, not gate. Provide immediate value via suggestions. Gather feedback early and iterate. |

---

## 7. Success Metrics

| Metric | Target | Measurement |
|--------|--------|-------------|
| **Violation rate (post-deployment)** | <10% of MODE_LOG/MODE_RECAP outputs trigger errors | Automated log analysis |
| **False positive rate** | <5% of flagged violations overridden by operators | Override log analysis |
| **Canon contamination** | Zero violating outputs promoted to canon | Audit Trail review |
| **Operator override rate** | <15% of rejections overridden (indicates acceptable strictness) | Override log + operator survey |
| **Latency** | Linter processes 95th percentile input in <200ms | Performance profiling |
| **Traceability coverage** | 100% of Story Track sentences mapped to ≥1 event/state delta (MODE_RECAP) | Lint report aggregation |
| **Story graph completeness** | ≥95% of MODE_RECAP outputs include ≥1 stake and ≥1 decision in `story_nodes` | Metadata audit |
| **Adoption** | 100% of L1/L2 narrative outputs routed through linter within 4 weeks post-deployment | Integration audit |

---

## 8. Operator Runbook (Draft Outline)

**To be expanded in ORION.L3.RUNBOOK.NARRLINT.0001.md**

### 8.1 When to Run the Narrative Linter

- **Automatic:** All MODE_LOG and MODE_RECAP outputs from L1 ops logs, L2 GUMAS recaps, L3 governance summaries.
- **Manual (optional):** Operators can pre-lint draft narrative before submission using CLI tool.

### 8.2 Interpreting Lint Reports

**Example report:**
```yaml
status: reject
violations:
  - rule_id: LINT-NARR-001
    severity: error
    pattern: meta_narration
    matched_span: "The logs will remember this as a turning point"
    start_pos: 142
    end_pos: 189
    suggestion: "Thorne logged the D-11 EVA decision under mission-critical ops."
```

**Actions:**
- **Status: accept** → Output proceeds to run log, eligible for canon consideration.
- **Status: warn** → Output accepted with annotations. Review warnings for clarity improvements.
- **Status: reject** → Output quarantined as draft. Operator must rewrite or override.

### 8.3 Handling Rejections

**Step 1:** Review lint report, identify matched spans and rule IDs.  
**Step 2:** Rewrite flagged sections per suggestions, resubmit for re-lint.  
**Step 3:** If rewrite not feasible, operator may override with justification:
  - Override logged in Drift Log with reason + operator ID.
  - Overridden output marked as "operator_override" in metadata.
  - Overrides reviewed in weekly governance sync.

**Step 4:** If output is critical and time-sensitive, operator may apply emergency bypass (requires L3 approval, logged separately).

### 8.4 Override Protocol

**Criteria for legitimate override:**
- Linter flagged valid contrast scaffold with subtle new state (proxy test too strict).
- Historical/cultural reference requires specific phrasing for accuracy.
- MODE_SCENE narrative where atmospheric detail encodes observable state.

**Criteria for rejection of override:**
- Meta-narration or thematic closer with no operational content.
- Vague depth claims that resist causal tracing.

---

## 9. Future Enhancements

| Enhancement | Description | Priority |
|-------------|-------------|----------|
| **Semantic density scoring** | Use NLP embeddings to compute information density per sentence (R1 enforcement beyond pattern matching). | Medium |
| **Automated rewrite suggestions** | Train lightweight model to propose concrete rewrites for flagged spans. | High |
| **Multi-mode linting** | Extend linter to handle MODE_SCENE with nuanced strictness (sensory detail vs. vague depth). | Medium |
| **Real-time linting in editor** | Integrate linter as LSP (Language Server Protocol) for live feedback during narrative authoring. | Low |
| **Cross-layer consistency checks** | Detect when L1 log contradicts L2 sim state or L3 governance invariants. | High |
| **Ethical transparency audit** | Integrate Axiomera/Velatrix/Glyphon checks (referenced in protocol §7) for semantic drift alignment. | Medium |

---

## 10. References

| Doc ID | Title | Relevance |
|--------|-------|-----------|
| ORION.L3.NARRSTYLE.STRICT.0001 | ORION Narrative Output Protocol — Anti-Flourish Constraints | Source protocol defining all lint rules and constraints |
| ORION.GOV.DRIFTPROTOCOL.0002 | Drift Protocol | Defines drift detection, containment, and logging procedures |
| ORION.GOV.CANONPOLICY.0002 | Canon Policy | Defines canon promotion rules and conflict resolution |
| ORION.GOV.RUNBOOK.0002 | ORION Runbook (general) | Operational procedures for ORION governance |
| ORION.LOG.DRIFT.0001 | Drift Log | Ledger for tracking detected drift events |
| ORION.LOG.PROMOTION.0001 | Promotion Queue Log | Ledger for tracking items ready for canon review |
| LOG__L1_RUN_LOG__v1.0.md | L1 Run Log | Target integration point for L1 ops logs |
| LOG__L2_RUN_LOG__v1.0.md | L2 Run Log | Target integration point for L2 GUMAS recaps |
| L2_GUMAS_ENGINE__API_REFERENCE__v1.0.md | L2 GUMAS Engine API | Technical reference for L2 simulation integration |

---

## 11. Changelog

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 0.1.2 | 2026-02-07 | Aurora | Define `story_nodes` + `trace_map` metadata schema, bind LINT-NARR-006 semantics, and add success metrics for traceability/story-graph coverage. |
| 0.1.1 | 2026-02-07 | Aurora | Add Story/Data Track contract, audience-clarity rule (R6), FR-011..013 + NFR-006, and lint rule hooks LINT-NARR-005..006. |
| 0.1.0 | 2026-02-07 | Aurora | Initial draft project specification based on ORION.L3.NARRSTYLE.STRICT.0001 |

---

## 12. Approval & Sign-off

| Role | Name | Status | Date |
|------|------|--------|------|
| **Protocol Author** | THREADCORE / Aurora | Draft | 2026-02-07 |
| **L3 Governance Lead** | [Pending] | Pending | — |
| **Technical Lead** | [Pending] | Pending | — |
| **Operator Representative** | [Pending] | Pending | — |

---

Built for consistency, clarity, and care.