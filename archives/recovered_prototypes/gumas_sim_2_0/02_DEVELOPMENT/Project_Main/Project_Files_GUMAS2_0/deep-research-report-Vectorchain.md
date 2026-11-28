# Persistent Character Identity System for entity["place","Orion Station","fictional space station"]

## Executive summary

A state-of-the-art persistence layer for simulated characters should separate **identity continuity** from **behavioral generation**, so you can (a) prove who an entity “is” across time, (b) reconstruct any prior state, and (c) quantify drift when engines, prompts, or canon rules change. The cleanest architecture is a three-tier chain:

**Immutable Entity ID → Canonical Event Ledger (CEL) → Derived Vectorchain (symbolic vector timeline)**

The Entity ID provides stable referential identity (including aliasing/name drift control). The CEL is an append-only, canonicalized, auditable log of promoted “truth events,” aligned with event-sourcing best practices—events are the source of truth and current state is a projection you can rebuild (including snapshots/checkpoints). citeturn0search3turn15search0 The Vectorchain is a deterministic projection from CEL entries into a **Vector Symbolic Architecture (VSA)** representation of evolving identity, using standard HDC/VSA operations (binding/superposition/permutation/cleanup). citeturn0search1turn0search2turn12search43turn12search6

Repos explicitly reviewed first (via the enabled entity["company","GitHub","code hosting platform"] connector):
- `AUo959/aurora-cloudbank-symbolic`
- `AUo959/zip_wizard`
- `AUo959/AuroraOS`
- `AUo959/cloudbank-quantum-en`

Key implementation leverage: `aurora-cloudbank-symbolic` already contains (1) an append-only, hash-chained “insight ledger” module that can be adapted into a CEL, and (2) a “vector_gen” module implementing symbolic vector chains (“VECTORCHAIN” capsules) that can be adapted into identity Vectorchains. (Repo inspection; file pointers provided below.)

## Goals and threat model

**Primary goals**

A. **Identity continuity**: an entity remains the same referent across renames, revised lore, model upgrades, and memory compression. This is the purpose of an immutable ID plus controlled aliasing. A DID-style conceptual model is useful: an identifier targets a “subject,” while mutable documents/metadata can evolve without changing the identifier. citeturn2search1

B. **Canonical replay**: you can reconstruct character state at any canonical time by replaying events (event sourcing) and optionally faster via snapshots. citeturn0search3turn15search1

C. **Measurable evolution**: canonical events should produce measurable deltas in identity vectors while preserving continuity signals (e.g., core values should remain stable, role/relationships may shift).

D. **Auditability and tamper evidence**: canonical event history should be detectably append-only and integrity-verifiable via canonicalization + hash chaining and/or Merkleized checkpoints. Canonical JSON hashing needs a stable canonicalization procedure. citeturn1search2turn1search0

**Threat model (representative)**

- **History rewriting / retcon attacks**: unauthorized deletion/reordering/modification of canon events (insider or external).
- **Confusable identity drift**: two entities converge in name/attributes; aliases collide; canonical name changes cause accidental merges.
- **Prompt/content injection into canon**: untrusted content changes an entity’s “truth” by sneaking into promoted events.
- **Model/engine drift**: upstream LLM behavior changes over time, so identical prompts yield diverging characterization; continuous monitoring is required. citeturn17search1turn15search1
- **Token explosion / representation collapse**: too many symbolic tokens without governance makes vectors uninterpretable or unstable; similarity becomes noisy.

## Core components and required schemas

This section specifies the minimum schemas and invariants needed for a production-grade system.

### Entity Registry schema

Entity Registry is the single authoritative mapping: `EntityID → canonical metadata → where to find the canonical history`.

**EntityID**  
Use a globally unique, immutable identifier; recommended formats:
- `eid:orion:<kind>:<uuidv7>` (UUIDv7 gives time-ordered IDs)
- or a DID-like format (`did:orion:<method>:<id>`) if you want explicit DID semantics. citeturn2search1

**Registry record (conceptual fields)**  
- `entity_id` (immutable)
- `entity_kind` (character/org/item/location)
- `canonical_name` (current preferred name; mutable via CEL “NAME_CHANGED” event)
- `name_history`: list of `(name, from_cel_id, to_cel_id?)`
- `aliases`: controlled synonyms + disambiguators
- `origin`: creator/system, creation time, initial “genesis” CEL pointer
- `cel_stream_ref`: where canonical events live (file path / stream name / DB key)
- `vectorchain_ref`: where derived chain and checkpoints live
- `baseline_bundle`: initial probe suite version + baseline behavior snapshot IDs (see probes section)
- `schema_versions`: {registry_schema, cel_schema, vectorchain_schema, token_dict_version, operator_version}

**Critical invariants**
- EntityID never changes.
- Names are not IDs; names are projections plus aliases.
- Every alias addition or canonical-name change must be represented as a CEL event (append-only).

### Canonical Event Ledger entry schema

Use event-sourcing: store immutable events, project state from events. citeturn0search3turn15search0

**CEL entry (conceptual fields)**  
- `cel_id` (UUIDv7)
- `entity_ids`: set of involved entity IDs (1..N)
- `event_type`: controlled vocabulary (promoted)
- `canonical_summary`: stable short text (human-facing)
- `payload`: structured JSON (domain-specific)
- `world_time`: in-world timestamp (optional)
- `system_time`: real timestamp
- `provenance`: {author, tool/model, source artifacts}
- `promotion`: {promoted_by, promoted_at, policy_version}
- `schema_version`
- `prev_entry_fingerprint` (optional but recommended)
- `entry_fingerprint` (hash over canonicalized entry)
- `signature` (HMAC or asymmetric signature)

**Canonicalization rule**
- Canonicalize `payload` and the signable fields using JSON Canonicalization Scheme (JCS) so hashing/signing is stable cross-language, cross-runtime. citeturn1search2

**Append-only integrity models**
- Hash chain (simple): `entry_fingerprint = H(canonical(entry) || prev_entry_fingerprint)`
- Merkle checkpoint (scalable): periodically publish checkpoint manifests (Merkle root + size + timestamp), inspired by append-only transparency logs. citeturn1search0

### Vectorchain slot schema

Vectorchain is a deterministic projection from CEL to VSA vectors. It is not a second “truth,” but a **measurement surface**: a symbolic-vector timeline encoding identity evolution.

A robust design uses **slots**: separate vectors per facet, so updates are interpretable and drift can be localized.

**Slot record (conceptual fields)**  
- `slot_name` (e.g., `core_values`, `role_status`, `relationships`, `skills`, `memory_scar_tissue`)
- `dim` (e.g., 4096–16384 for strong HDC/VSA robustness; 512 can work for prototypes but has lower capacity)
- `vector` (float or bipolar/binary representation)
- `normalization`: {l2, none, sign, majority}
- `decay_lambda` (0..1) for “forgetting” / stabilization
- `last_cel_id_applied`
- `operator_version`, `token_dict_version`
- `checkpoint_interval` policy

HDC/VSA systems rely on high-dimensional random vectors and algebraic operations to represent structured symbolic information. citeturn12search43turn0search1turn0search2

### Token dictionary, operators, normalization, versioning

**Token dictionary (TD)** provides deterministic base vectors for symbolic tokens. This must be governed like an API.

- `token_string` (e.g., `EVENT:PROMOTION`, `ROLE:CHIEF_ENGINEER`, `REL:ALLY`, `TRAIT:CAUTIOUS`)
- `token_id` (hash of token_string + TD version)
- `generation_method`: deterministic RNG seed or quantum circuit seed (see algorithm section)
- `vector` (bipolar, binary, or float)
- `td_version` (immutable; append-only versions)

**Recommended core operators (VSA/HDC)**
- `bind(a,b)` for role–filler binding (e.g., circular convolution in HRR; XOR in BSC)
- `superpose(Σ)` for set-like accumulation
- `permute(a, key)` for position/temporal encoding
- `normalize(v)` (L2 for float; sign/majority for bipolar/binary)
- `cleanup(v)` to snap noisy vectors to nearest known tokens (cleanup memory) citeturn12search6turn0search1turn12search43

**Versioning rules**
- Any change to TD generation, operator semantics, or normalization is an explicit `operator_version` bump.
- Vectorchains are reproducible: `{CEL stream, TD version, operator version, slot schema} → deterministic chain`.
- Comparisons across versions are first-class: store both versions and compute drift deltas (not overwrite).

## Vectorchain derivation algorithms and chaining math

This is the concrete mechanism: how promoted canon events become identity-vector deltas, and how a “vector blockchain” emerges without claiming separate truth.

### Event-to-delta algorithm

Let:
- `φ(e)` = tokenization function mapping a CEL event `e` to a set of `(role, token, weight)` triples.
- `T(token)` = base token vector from TD (dimension `D`).
- `R(role)` = role vector (also from TD; treat roles as tokens with prefix `ROLEKEY:`).
- `⊗` = binding operator.

**Delta vector**
\[
\Delta \mathbf{v}_e = \sum_{(r,t,w)\in \phi(e)} w \cdot \big( R(r)\ ⊗\ T(t) \big)
\]

**Slot update rule (stable + incremental)**
\[
\mathbf{V}_{slot} \leftarrow \mathrm{Norm}\Big((1-\lambda_{slot})\cdot \mathbf{V}_{slot}\ +\ \alpha_{slot}(e)\cdot \Delta \mathbf{v}_e\Big)
\]

Where:
- `λ_slot` is a decay/stabilization factor (e.g., low for “core_values,” higher for “mood”).
- `α_slot(e)` is event impact scaling (promotion > casual dialogue).

**Temporal chaining**
To encode order without making vectors dependent on wall-clock positions, use event-anchored permutations:
\[
\Delta \mathbf{v}_e^{(time)} = \pi_{\mathrm{hash}(cel\_id)}(\Delta \mathbf{v}_e)
\]
Then apply slot update with the permuted delta. This makes replays deterministic and event-specific.

### Concrete example

CEL event: `PROMOTION` (entity becomes Chief Engineer)

`φ(e)` might emit tokens:
- `(slot=role_status, role=EVENT_TYPE, token=EVENT:PROMOTION, w=1.0)`
- `(slot=role_status, role=ROLE, token=ROLE:CHIEF_ENGINEER, w=1.2)`
- `(slot=relationships, role=ORG, token=ORG:ENGINEERING_DEPT, w=0.6)`
- `(slot=core_values, role=VALENCE, token=VALENCE:POSITIVE, w=0.2)`

Only promoted events enter CEL; only CEL events affect Vectorchain. That keeps the chain canon-aligned.

### Quantum-assisted token generation option

For TD vectors, deterministic RNG is standard and well supported in HDC/VSA literature. citeturn12search43  
If you want a “quantum flavor” without sacrificing determinism, constrain it to TD generation (not runtime updates): seed a quantum circuit by `hash(token_string)` and sample a bipolar vector once. This yields reproducible pseudo-random bipolar vectors, while remaining auditable (token → seed → circuit spec → sampled bits). (Based on your uploaded `quantum_vsa.py` prototype.)

### Mermaid data-flow diagram

```mermaid
flowchart LR
  ER[Entity Registry\n(entity_id, canonical_name, aliases)] --> CEL[Canonical Event Ledger\nappend-only promoted events]
  CEL -->|deterministic projection\n(TD+operators+versions)| VC[Vectorchain Builder\nslot vectors + checkpoints]
  VC --> PROBES[Probe Suite\nbehavior snapshots + drift scorecards]
  CEL --> PROJ[Materialized State Projections\nruntime character sheet]
  PROJ --> RUNTIME[Simulation Runtime\nLLM + rules + memory]
  PROBES --> GOV[Governance\npromotion + version bumps]
  GOV --> CEL
```

### Mermaid timeline diagram

```mermaid
timeline
  title Entity Vectorchain with CEL checkpoints
  section Genesis
    CEL_0001 : GENESIS event (entity created)
    VC_0001 : slot vectors initialized
  section Early Canon
    CEL_0100 : PROMOTION event
    VC_0100 : delta vector appended, slot updates
    CEL_0200 : LOSS event
    VC_0200 : delta vector appended, slot updates
  section Checkpointing
    CEL_0500 : CHECKPOINT_MANIFEST published
    VC_SNAP_0500 : cumulative slot vectors stored
```

## Probe suite templates and evaluation metrics

You need two complementary instruments: (1) **identity-vector drift** (Vectorchain comparisons), and (2) **behavioral drift** (probe scenarios). Behavioral testing frameworks like CheckList emphasize systematic test matrices rather than ad-hoc spot checks. citeturn2search0

### Probe suite templates

Each entity gets a stable, versioned probe pack:

- **Voice probes**: same situation, measure stylistic invariants (syntax, formality, metaphor density).
- **Values probes**: moral dilemmas mapped to expected qualitative choices.
- **Relationship probes**: interaction with key entities; expect stable stance/affect signatures.
- **Competence probes**: domain tasks for in-world role.
- **Stress probes**: reactions under pressure (should evolve after canon trauma events).

**Probe record (conceptual)**
- `probe_id`, `entity_id`, `probe_version`
- `prompt_template` + controlled situational variables
- `expected_traits` (soft constraints)
- `baseline_output_bundle` (text + embeddings + classifier labels)
- `evaluation_policy` (metrics + thresholds)
- `last_run`, `run_history`

### Metrics and thresholds

**Vector similarity**
- Cosine similarity for float vectors (slot-wise and aggregate).
- Hamming similarity for binary/bipolar vectors (if using sign/majority normalization). citeturn12search43turn0search1

**Event-aligned expectation checks**
- After certain event types, expect *minimum* delta magnitude in targeted slots:
  - `PROMOTION` must move `role_status` slot by ≥ δ_min.
  - `BETRAYAL` must move `relationships` slot by ≥ δ_min.

**Behavioral drift scorecard**
- `voice_consistency_score` (0–100)
- `value_consistency_score`
- `relationship_stance_score`
- `competence_score`
- `overall_identity_divergence` (weighted)

Continuous monitoring matters because even “same” hosted LLM services can exhibit substantial drift over short periods, motivating stable probes and time-aware comparisons. citeturn17search1turn15search1

### Probe-based drift detection beyond outputs

If you have access to model internals (self-hosted), activation-based drift detection can be unusually powerful: “activation deltas” (difference before/after untrusted context) can detect task drift with simple linear probes, without relying on generated text. citeturn16search1turn16search6turn16search9  
If you do *not* have internal access (hosted APIs), emulate this with output-level guardrails and evaluation harnesses (e.g., safety guardrails and structured “tripwire” checks). citeturn14search0turn14search1

## Governance, change control, and integrity options

### Canon promotion rules

Treat canon promotion like a release process:
- Only specific roles (or automated pipelines under policy) can “promote” an event into CEL.
- Promotion requires:
  - Valid `entity_id` references
  - Schema-valid payload
  - Canonicalization pass (JCS)
  - Optional human review for high-impact events
- Retcons are modeled as new events (`EVENT_CORRECTION`, `EVENT_ANNULMENT`) rather than edits.

Event sourcing systems preserve history; corrections are appended and projections adapt. citeturn0search3turn15search0

### Aliasing rules

- Canonical name change is a CEL event.
- Aliases are never “free text.” They are structured, disambiguated, and (ideally) scoped by era/time window (`alias valid from CEL_x to CEL_y`).
- Allow “soft collisions” (same alias for multiple entities) only with explicit disambiguators.

### Storage choices and integrity tradeoffs

| Option | Strengths | Weaknesses | When to choose |
|---|---|---|---|
| JSONL append-only files + hash chain | Simple, durable, easy diff/backup | Harder concurrency; limited subscriptions | Early phases, single-writer, prototypes |
| EventStoreDB-style streams (one stream per entity) | Built for append-only event streams; metadata streams; optimistic concurrency | Operational overhead; new infra | Production, multi-writer, replay/subscriptions citeturn5search5turn5search3turn5search4 |
| Merkle checkpoint manifests (CT-like) | Strong tamper evidence at scale; third-party audit patterns | More complexity than hash chains | High assurance auditability citeturn1search0 |

If you use a DB that supports vector indexing (e.g., pgvector), note modern support for large vectors and binary vectors; this can be relevant if you persist slot vectors for queries. citeturn11search3

### Checkpoints and snapshots

To avoid replaying thousands of events per read, store periodic snapshots (“materialized state”) while keeping events authoritative—this is standard guidance when combining CQRS/event sourcing to reduce replay costs. citeturn15search1  
Vectorchain should follow the same logic: store **slot snapshots** alongside per-event deltas.

## Rollout plan, repo-linked implementation notes, risks, and deliverables

### Rollout phases

**Phase Alpha: IDs + minimal CEL**
- Implement Entity Registry + immutable IDs + alias governance.
- Implement CEL as append-only JSONL + JCS hashing + hash chain.
- Minimal events: `GENESIS`, `NAME_CHANGED`, `PROMOTION`, `RELATIONSHIP_CHANGED`, `CHECKPOINT`.

**Phase Beta: Derived Vectorchain**
- Build TD v1 + operator v1.
- Implement slot schema (start with 3 slots: `core_values`, `role_status`, `relationships`).
- Add checkpoints every N promoted events.

**Phase Gamma: Probes + drift dashboards**
- Per-entity probe packs (v1).
- Automated scorecards, regression thresholds.
- Promotion workflow integrating probe outcomes (e.g., “promotion blocked if drift exceeds policy”).

### Implementation notes with repo pointers

Primary implementation home should be `AUo959/aurora-cloudbank-symbolic` because it already contains:
- A ledger module suitable as a CEL foundation: `modules/insight_ledger/` (append-only entries, hash-chain logic, integrity verification).  
- A symbolic vector chain foundation: `modules/vector_gen/` (vector generation, chain topologies including temporal/sequential, capsule packaging).

**Suggested prototypes to add (aurora-cloudbank-symbolic)**
- `modules/entity_registry/registry.py` (EntityID issuance, alias rules, lookup, schema validation)
- `modules/canonical_event_ledger/cel.py` (adapt from insight ledger; add `entity_ids`, `event_type`, JCS canonicalization, promotion metadata)
- `modules/vectorchain_identity/builder.py` (TD + operators + slot updates + checkpointing)
- `api/routes/entities.py` and `api/routes/cel.py` and `api/routes/vectorchain.py` (create/list entities, promote events, render timeline, compute diffs)

**How to reuse existing modules**
- Use ledger_core-style append-only persistence patterns for CEL, but swap “insight_type/content” for “event_type/payload” and enforce JCS canonicalization for hashing/signing. citeturn1search2
- Use vector_gen’s `TEMPORAL`/`SEQUENTIAL` chain topology concepts as the backbone for “delta-per-event + snapshot checkpoints.” This matches event-sourcing replay semantics. citeturn0search3

`AUo959/zip_wizard` can be leveraged as a visualization/inspection UI pattern:
- Add an “Entity Package Viewer” pane: load an entity’s CEL + Vectorchain capsule and render a navigable timeline (already strong at tree views, audit logs, and structured navigation workflows per its README). (Repo inspection.)

`AUo959/AuroraOS` and `AUo959/cloudbank-quantum-en` appear lighter-weight / template-oriented in the inspected surfaces; treat them as integration targets rather than sources of the persistence core (e.g., hosting dashboards and demo apps).

### Principal risks and mitigations

**Embedding/vector drift**
- Risk: changing TD/operator versions invalidates comparisons.
- Mitigation: immutable versioning; recompute chains for both versions; compare cross-version deltas rather than overwrite. citeturn0search1turn0search2

**Token explosion**
- Risk: too many low-level tokens reduces interpretability.
- Mitigation: controlled vocabulary + hierarchical token namespaces; periodic “token review” governance; slot separation; cleanup memory. citeturn0search1

**Interpretability loss**
- Risk: identity vectors become opaque.
- Mitigation: slot-based design; event-to-token mapping is logged and replayable; store per-event tokenization artifacts in CEL payload.

**Canonical event corruption via untrusted context**
- Risk: prompt injection contaminates promoted events.
- Mitigation: separate “candidate events” from “promoted events”; apply guardrails and drift checks before promotion; adopt task-drift or prompt-injection detection layers where feasible. citeturn16search6turn14search0turn13search1

### Recommended deliverables

| Artifact | Owner | Definition of done | Target phase |
|---|---|---|---|
| Entity Registry v1 schema + validator | Simulation platform | CRUD + alias rules + ID issuance tests | Alpha |
| CEL v1 (append-only) | Platform + lore governance | JCS hashing, hash chain, integrity verifier | Alpha citeturn1search2turn1search0 |
| Vectorchain TD v1 + operators v1 | Identity/ML | Deterministic rebuild from CEL; slot snapshots | Beta citeturn0search1turn12search43 |
| Probe Suite v1 | Narrative QA | 20–50 probes per key entity; automated scorecards | Gamma citeturn2search0turn17search1 |
| Governance playbook | Lore team | Promotion policy, retcon rules, version bump rules | Gamma |
| Visualization dashboard | Tools/UI | Timeline + diff view + drift trends per entity | Gamma |

**Core conceptual framing**: the CEL is your canonical “chain of custody” for identity history (event sourcing). The Vectorchain is your measurable, recomputable “identity shape” derived from that history (HDC/VSA). Together, they let you tell the story of growth *and* prove that growth is consistent, auditable, and comparable across engine versions. citeturn0search3turn0search1turn15search1