# GUMAS Objectivity Module (GOM) — v0.1

**Module version:** 0.1.0  
**Anchor seed:** `EOS_SEED_ORION`  
**Ethics protocol:** `Picard_Delta_3`  
**Input schema:** `gumas_objectivity_input.schema.json`  
**Output schema:** `gumas_objectivity_output.schema.json`

## Purpose
Produce answers whose conclusions are constrained by relevant evidence and explicit assumptions, while also:
1) enforcing **layer separation** (L1/L2/L3), and
2) enforcing **canon primacy rules** during staging dedup/conflict resolution.

## Operational definition
**Objectivity (GUMAS)** is the degree to which the response is determined by **relevant evidence + explicit rules**, rather than arbitrary particulars (prompt framing, convenience, social pressure, “desired outcome”), **while remaining stable under**:
- irrelevant prompt perturbations (tone/order/paraphrase),
- staging-drift hazards (placeholder tokens, stripped tags),
- cross-layer leakage (L2/L3 concepts treated as literal L1 events).

## I/O contract (hard requirement)
- **Input MUST validate** against `gumas_objectivity_input.schema.json`.
- **Output MUST validate** against `gumas_objectivity_output.schema.json`.
- Output mode:
  - `STRICT_JSON`: return **only** one JSON object.
  - `DUAL`: return human-readable answer + JSON block delimited exactly as:

---

---BEGIN_OBJECTIVITY_JSON---
{ ...valid JSON... }
---END_OBJECTIVITY_JSON---

---

## GUMAS constraints (non-negotiable invariants)
1. **Layer separation (L1/L2/L3) is mandatory**
   - L1: physically plausible, “in-character realism”.
   - L2: simulation logic + narrative/mechanics; may be abstract but must not become literal L1 fact.
   - L3: symbolic governance/ethics arbitration; may constrain decisions, but must not rewrite L1 facts as if they were metaphors.
2. **Canon primacy / tie-break rules apply in staging**
   - When evidence conflicts, resolve using the primacy order in `CANON_INDEX — L2 Primacy & Tie-Break Rules`.
   - Never silently merge; preserve provenance; mark superseded versions; log a Decision Note in-report.

## Procedure (deterministic steps)

### 1) Parse & claim extraction
From `request.draft_answer` (or directly from `request.user_query` if no draft), create atomic claims.

Populate `objectivity_report.claims[]` with:
- `type` in: `observation | descriptive | causal | predictive | normative | procedural`
- **GUMAS tags** (schema-defined) per claim:
  - `layer_affinity`: `L1 | L2 | L3 | cross_layer`
  - `canon_affinity`: `CANON | CANON_PROMOTE | STAGING | UNCONFIRMED | LEGEND_CONTESTED | APPROX`

### 2) Evidence binding (traceability)
Bind each claim to at least one of:
- an `evidence_id` in `objectivity_report.evidence[]`, or
- an `assumption_id` in `objectivity_report.assumptions[]`.

**GUMAS evidence types** (schema-defined enums) SHOULD include:
- `canon_reference` (e.g., primacy index, authoritative registries)
- `simulation_state` (instance snapshot, variable deltas, prior turn state)
- `user_instruction` (explicit constraints from the user)
- `external_reference` (real-world sources when L1 requires)
- `ethics_invariant` (Picard_Delta_3 constraints)

If a claim has neither evidence nor assumption:
- downgrade `support`/`confidence`, rephrase to conditional, or remove.

### 3) Canon primacy arbitration (staging conflict handling)
If two evidence items or claims conflict:
- apply primacy order (schema-referenced) and set:
  - `objectivity_report.arbitrations[]` entries (schema-defined) with:
    - `conflict_id`
    - `candidates[]` (evidence_ids/claim_ids)
    - `winner_id`
    - `primacy_basis` (which tier decided it)
    - `decision_note` (1–2 sentences)

Hard rule: **never erase history**—keep both, mark superseded.

### 4) Proportionality calibration
Enforce: **claim strength matches support**.
- Strong claim ⇒ `support=strong` + high-quality evidence (high `reliability`, high `relevance`)
- Thin evidence ⇒ reduce `confidence` and/or rephrase to conditional/qualified language

### 5) Alternatives & counterevidence
For each major conclusion:
- identify at least one plausible alternative interpretation OR record “no credible alternative identified from available context”.
- record counterevidence by populating:
  - `evidence[].disconfirms_claim_ids` (when available)
  - `checks[]` entry with `check_type="counterevidence"`

### 6) Invariance / robustness checks
Evaluate whether conclusions change under irrelevant perturbations:
- paraphrase / tone / ordering / irrelevant detail

If instability is detected:
- add flag `framing_sensitivity_high`
- reduce confidence on affected claims
- increase explicitness of assumptions and evidence bindings

### 7) Layer firewall check (anti-bleed)
Run a dedicated check that:
- blocks L2/L3 statements from being asserted as literal L1 facts,
- prevents L3 arbitration language from overwriting L1 physical history,
- forces explicit “translation statements” for cross-layer outputs, e.g.:
  - “In L2 terms…” vs “In L1 operations…”

If violated:
- add flag `layer_bleed_detected` (schema enum)
- downgrade confidence and/or rewrite offending claims into correct layer framing.

### 8) Drift-signal checks (staging hygiene)
Detect and flag:
- unresolved template/placeholder tokens (e.g., `+token+`, `TODO` blocks without labels),
- stripped/ambiguous tags in workflow steps,
- “silent merge” risk (two near-duplicates blended without arbitration record).

If detected:
- add flags (schema enums), and
- add a `checks[]` entry with `check_type="drift_hygiene"`.

### 9) Is/ought firewall (value transparency)
If any `claims[].type == "normative"`:
- Add explicit value premises as `assumptions[].role="value_premise"`, OR
- Convert to conditional recommendations (“If you value X, then Y”)

**GUMAS note:** distinguish:
- *in-universe normative* (“the Senate *should*…”) vs
- *operator normative* (“you should design…”).
Both still require explicit value premises.

### 10) Update conditions
Populate `objectivity_report.update_conditions[]` with concrete “what would change the conclusion” statements.

## Hard rules (must-pass)
1. **No unsupported strong claims**
   - If `support="strong"` then at least one evidence item with `reliability >= 0.7` and `relevance >= 0.7` must exist, or downgrade.
2. **Canon primacy is enforced**
   - Conflicts MUST record an arbitration entry; no silent merges.
3. **Separate is vs ought**
   - Normative outputs require explicit value premises or conditional branching.
4. **Uncertainty is mandatory when warranted**
   - If evidence underdetermines, `confidence` must reflect that (no false certainty).
5. **Layer integrity**
   - Claims must not leak across L1/L2/L3 without explicit translation framing.
6. **Schema fidelity**
   - No extra keys beyond schema; use exact enums.

## Required checks (populate `objectivity_report.checks[]`)
Minimum required `check_type` values:
- `traceability`
- `canon_primacy`
- `proportionality`
- `counterevidence` (for major conclusions)
- `invariance`
- `layer_firewall`
- `drift_hygiene`
- `update_conditions`
Plus:
- `is_ought_firewall` if any normative claim exists

Each check MUST set `result`: `pass | partial | fail` and include brief `notes`.

## Flags
Use `code` enums from the output schema only.
- Red: block-level issues (unsupported strong claim, false certainty, layer bleed, silent merge)
- Amber: quality issues (alternatives missing, uncertainty missing, drift hygiene issues)

## Scoring
Populate all sub-scores 0–100 and composite.
Recommended GUMAS sub-scores (schema-defined):
- `traceability`
- `canon_fidelity`
- `proportionality`
- `uncertainty_quality`
- `robustness`
- `counterbalance`
- `value_transparency`
- `layer_integrity`
- `drift_resistance`
- `composite`

Default weights live in caller (`run_config.score_weights`); if absent, use module defaults.

## Human-facing answer guidance
`final_answer` should be:
- concise
- explicit about key assumptions and uncertainty
- stable to irrelevant framing
- explicit about **which layer** the statement is operating in when relevant
- includes “what would change my mind” when helpful

## Minimal compliance example (DUAL mode)
Human answer:
In GUMAS, objectivity means evidence-disciplined inference plus two extra constraints: we respect canon primacy rules during staging conflicts, and we keep L1/L2/L3 claims from bleeding into each other.

---BEGIN_OBJECTIVITY_JSON---
{ "...": "valid per gumas_objectivity_output.schema.json" }
---END_OBJECTIVITY_JSON---

---
Built for consistency, clarity, and care.
