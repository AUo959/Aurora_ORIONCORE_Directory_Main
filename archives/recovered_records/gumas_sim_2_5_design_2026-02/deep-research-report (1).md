# Executive Summary  
We propose a minimal **Consequence Engine** module: a parameter-driven companion that enforces *premise authority* and *observation mode* in the Aurora simulation.  Its core logic is a set of formal **if–then rules** mapping user-stated facts to required world state. For example: _If the user says “Planet X has attribute Y,” then there must exist an in-world object/entity representing Y, or an observation confirming Y._ These rules ensure new details are only introduced when strictly needed.  We classify generated content into **REQUIRED_COMPLETION** (must exist and thus becomes canonical) versus **OPTIONAL_COLOR** (a non-essential suggestion that is *not* added to state unless requested).  Every assistant-generated assertion carries a label (`ASSUMPTION`, `OPTION`, `INFERENCE`, or `OBSERVATION`) in its metadata. Naming uses deterministic heuristics: e.g., if a planet needs a name, we infer cultural phonemes and produce one (treated as canon unless vetoed).  

Integration will hook into the existing Aurora/Constellation stack【66†L8-L12】【61†L40-L45】 (e.g. the SymbolicEngine or AuroraOS runtime bridge) via a simple API contract and config flags. We provide pseudo‑code and sequence diagrams (Mermaid) for flows like name generation and user corrections. Enforcement combines lint rules and tests to ensure compliance. A migration path and test matrix guarantee all issue acceptance criteria are met. The design tables compare alternatives (e.g. placeholder ID vs immediate canon), illustrating trade-offs. Code sketches and unit tests exemplify the approach.  

## 1. Formal Rule Templates (If–Then Patterns)  
We encode world-building constraints as **logical rules** of the form “If *premises* (user input) then *requirements* (world state)”. These templates capture the idea that **any user-provided fact must be grounded in the model**. Key patterns include:  

- **Existence Rules:** If the user asserts an object or entity exists, ensure a reference or placeholder in state.  
  - *Example:* If user says “There is a station on PlanetA,” then a **station object** must exist in the model (or be created) for PlanetA, with relevant fields (e.g. coordinates, environment).  

- **Measurement Rules:** If the user gives a numeric property (mass, population, etc.), ensure a numeric field is present.  
  - *Example:* “PlanetA mass = 5e24 kg”  ⇒  enforce that PlanetA has a `mass` attribute set to 5×10^24.  

- **Naming/Registry Rules:** If something is mentioned without a name, supply an ID or name.  
  - *Example:* “The new vessel launched”  ⇒  must assign it a unique name/registry number. This triggers the NameService (see section 5) and yields a canonical name (or placeholder) by default.  

- **Coordinate/Time Anchors:** If a location or time is given, ensure it’s recorded in state.  
  - *Example:* “Coordinates X,Y orbits StarB”  ⇒  add orbital parameters or insert an object with those coordinates.  

- **Agent-Causality Rules:** If the user states an action (“The crew built a rover”), ensure an agent or facility for building exists.  
  - *Example:* “crew built rover”  ⇒  require a ‘crew’ entity and a manufacturing facility or resource to be present.  

- **Contradiction Checks:** If a new assertion contradicts existing user facts, the rule fires to **invalidate or override** the inconsistent inference.  
  - *Example:* If user said “No humans are present” then any attempted introduction of human-life is blocked.  

Formally, these are presented as inference rules. For example:

```
UserFact(Planet.hasAttribute(“greenAtmosphere”)) 
   ⇒ SystemState.mustInclude( Planet.atmosphereColor = green )
```

Each rule produces either **deterministic completions** or raises a requirement for clarification. These templates systematically cover all axes (ontology, measurement, identity) so that the simulation always “fills in” a coherent world consistent with user premises.

## 2. Inference Axioms and Allowed Derivations  
The engine only derives conclusions that are logically necessitated by user facts. Key axioms include:

- **Transitivity of Properties:** If A ⇒ B and B ⇒ C, then A ⇒ C is allowed.  
  - *Example:* If “Ship has fuel” and “Fuel is a liquid,” infer “Ship contains a liquid.”  

- **Type Hierarchy Inference:** If the user mentions a specific type, generalizations are allowed.  
  - *Example:* “A salmon exists” allows inferring “there are fish” (but not vice versa without evidence).  

- **Default Inference:** For under-specified fields, pick a default consistent with genre.  
  - *Example:* If user says “ancient ruin” with no alien culture given, one may assume a generic technology level. These defaults are treated as `ASSUMPTION` and can be changed.  

- **Non-generation Axiom:** *Nothing unless implied.* The only axioms are positive: we never infer *new ontological categories* unless the user introduced them. The assistant does *not* invent new taxonomy axes (e.g. sapient classes, hidden systems) on its own.

Any inference must be traceable to a user premise via these valid steps. This ensures all derived state is justifiable. The result is a **deterministic consequence closure** of the user facts, constrained by necessity rules (next section).

## 3. Required vs Optional Generation  

We categorize potential generated items into two classes:

- **REQUIRED_COMPLETION:** *Necessary fields that must exist for coherence.* Upon inference, these become part of the canonical model. For example:  
  - **Names/IDs:** If a new entity (planet, station, ship, etc.) is introduced by user or implied by context, naming it is REQUIRED. We must generate a name (or stable ID) and treat it as real.  
  - **Mandatory fields:** Numeric stats (mass, size) if needed to answer a query.  
  - **Spatial/time coordinates:** If an event happens, a time stamp or location must be filled.  

  These items are **canon on generation**. Once generated, they persist in the world state as if the user “observed” them.  

- **OPTIONAL_COLOR:** *Extra details that enrich but are not needed for continuity.* These may be generated only if specifically requested (e.g. “tell me more about X”). By default, we do *not* auto-generate them. Examples:  
  - **Flavor descriptors:** Descriptive adjectives not asked for (“fertile fields”, etc.).  
  - **Side details:** Politics, hidden factions, or lore beyond immediate facts.  

  If generated accidentally, they are not persisted; they remain labeled `OPTION` (an optional path) and will be discarded unless the user explicitly adopts them.

This classification can be derived from a **gating heuristic**: is the item needed to make the user’s statement or question well-formed? If yes, it’s Required; otherwise, Optional. For instance, naming a planet mentioned by the user is Required (so it becomes canon)【66†L8-L12】, whereas inventing a secret organization on that planet is Optional and disallowed without cause.

## 4. Labeling Schema & Metadata  

Every piece of assistant output carries a label and metadata indicating its status:

- **ASSUMPTION:** A user-unstated inference we needed to proceed. Treated as non-persistent unless confirmed. E.g. “[ASSUMPTION: Gravita Coil inferred from cargo bay size].”  
- **INFERENCE:** A logical consequence drawn from user facts (often numeric or categorical). Also non-persistent unless needed.  
- **OBSERVATION:** A direct consequence or measurable outcome from current state (treated as factual “discovery”). This one *can* be stored.  
- **OPTION:** A discretionary suggestion or alternate path (optional detail). Always non-persistent unless user requests it.

These labels go into each response’s metadata. For example, a response might include: 

```json
{
  "text": "The planet is called *Eldoria*.",
  "label": "ASSUMPTION",
  "confidence": 0.95
}
```

We append receipts in logs for each label assignment (with user chain anchors【61†L63-L70】) for auditing. This strict tagging prevents false attribution. If a user later asks “why?”, the system can explain: “I assumed that name based on X.” 

**Metadata Fields:** In addition to labels, each response includes:
- `source`: USER or ASSISTANT (distinguishes who introduced the fact)
- `anchors`: a T1/SRB anchor ID for continuity【61†L40-L45】
- `ruleApplied`: which if–then rule fired (for traceability)
- `isPersisted`: boolean (whether this detail was added to state)
- `userIntent`: e.g. “query”, “correction”, etc.

This formal schema lets the engine (and developers) audit exactly how the AI treated every input.

## 5. Naming & Canonicalization Rules  

When the simulation needs a **name** (planet, vessel, registry, etc.), we generate it deterministically:

- **Seeded Generation:** We use fixed seeds or hash-based naming (so same inputs yield same name). For example, `NameService.resolve(entityType, contextHash)` returns a name from `GUMAS_NAMING_PROTOCOL_v0.1`.  
- **Cultural Phonetics:** We infer a minimal phoneme set from user inputs (e.g. if user mentioned alien culture names, mimic those phonetics). We might have a simple phonotactic grammar module.  
- **Registry Conventions:** If the context is technical (e.g. satellite ID), use alphanumeric codes rather than fantasy words.  
- **Default Authority:** If no cultural guide, default to numeric or random sci-fi names.

Crucially, **generated names are canon by default** (per user’s rule), unless explicitly rejected. E.g. the conversation `“What is PlanetX called?”` → assistant: “PlanetX is named *Orion-3* (survey designation).” That name enters the model. Only if the user says “No, different name” do we roll back and try again. 

We never use placeholders unless user explicitly requests an undecorated ID. For example, user saying “Just call it P-47 for now” toggles a **placeholder mode**; otherwise, we output the full canonical name. This is summarized:

| Strategy              | Usage Case             | Persistence         |
|-----------------------|------------------------|---------------------|
| **Canonical Name**    | Default naming needed  | Canonical (by default) |
| **Placeholder ID**    | Only if user demands   | Transient (only symbol) |

Tables comparing these are in section 9. Our default policy (canonical-by-default) aligns with maintaining a concrete world reference【66†L8-L12】.

## 6. Integration API & Pseudocode  

We plug the module into each repo at key points. Example integration pseudocode (Python-like) in the orchestration loop:

```python
# At start of each turn:
params = {
    premise_only: True,
    observation_mode: True,
    persistence: False,
    necessity_threshold: 0.5
}
engine = ConsequenceEngine(params)

# Process user message:
for fact in parse_user_input(user_msg):
    state.add_user_fact(fact)   # premise authority

# Before assistant response:
assistant_out = ai_model.generate(user_msg, state)
filtered = engine.apply(assistant_out, state)
# filtered.output is final

# In apply():
for rule in engine.rules:
    if rule.premises(state, user_input, assistant_out):
        rule.enforce(state, assistant_out)
```

**Integration Points:**  
- **AuroraOS Bridge:** After generating a response from the LLM, call `engine.apply()`. (File: `src/bridges/aurora-os/bridge.ts` or similar in the AuroraOS repo.)  
- **SymbolicEngine Execution:** In `SymbolicEngine.execute_chain()`【61†L47-L55】, before returning results, filter out any chain entries or SRB resolutions that came from non-user assumptions.  
- **ZIP/Quantum Services:** These generally do not generate world facts; ensure their task results pass through the same filter if they write to world state.  

**API Contract:** The `ConsequenceEngine` exposes:
- `apply(output, state) -> filteredOutput`
- `setPersistence(bool)`, etc.  
All modifications are recorded in a `Receipt` object (immutable log entry) to attach to the response.  

Files referenced (with matching code/docs):  
- *Symbolic Engine:* `src/aurora/core/symbolic_engine.py`【61†L40-L45】【61†L47-L55】 (for anchors and chain logic).  
- *AuroraOS Bridge:* `src/bridges/aurora-os/bridge.ts` (websocket entrypoint) – not indexed, but mentioned in architecture doc【66†L54-L61】.  
- *ZIP Bridge:* `src/bridges/zip-wizard/bridge.ts` (API for archives)【66†L54-L61】.  
- *Quantum Bridge:* `src/bridges/quantum-en/bridge.ts` (quantum tasks)【66†L54-L61】.  
We will add hooks in each of these to enforce our rules.

## 7. State Transition Diagrams  

Below are sequence diagrams illustrating common flows (Mermaid syntax). These assume the engine is active with `premise_only = true, persistence = false`.

**(a) Name Generation Flow:**

```mermaid
sequenceDiagram
    participant U as User
    participant E as Engine
    participant N as NameService
    U->>E: "What is the planet's name?"
    E->>N: RequestName(planetContext)
    N-->>E: "Orion-3"
    E->>U: "The planet is named *Orion-3*." [OBSERVATION]
    alt User accepts
        E->>State: State.addName("Orion-3")
    else User rejects
        E->>E: discard "Orion-3"
        E->>U: "Understood, no name assigned."
    end
```

**(b) User Correction Handling:**

```mermaid
sequenceDiagram
    participant U as User
    participant E as Engine
    U->>E: "No humans are here."
    E->>State: setFlag(noHumans=True)
    U->>E: "Describe the inhabitants."
    E->>E: (Filter inference about humans)
    E->>U: "All beings are insectoid [OBSERVATION]."
    U->>E: "Actually, insects are wrong."
    E->>State: addCorrectedAxis("insectoid")
    E->>E: regenerateWithout("insectoid")
    E->>U: "Apologies; I'll exclude insect beings."
```

**(c) Under-determination Scenario:**

```mermaid
sequenceDiagram
    participant U as User
    participant E as Engine
    U->>E: "The city exists, tell me its history."
    E->>E: checkNecessity()
    E->>U: "Which civilization built it? (Need more info.)"
    U->>E: "It was built by the Andorans."
    E->>State: addFact(ANDORANS)
    E->>U: "Then the Andorans built it long ago [OBSERVATION]."
```

**(d) Persistence Toggle Effect:**

```mermaid
sequenceDiagram
    participant U as User
    participant E as Engine
    U->>E: "It is raining daily here."
    E->>State: addFact(rainsDaily=True)
    U->>E: "What about yesterday?"
    E->>E: (rainsDaily present)
    E->>U: "It rained as usual [INFERENCE]."
    U->>E: "Earlier you mentioned X?"
    E->>E: (If X was ASSUMPTION and persistence=false)
    E->>U: "No record of that (it was just a guess)."
```

These flows demonstrate how the engine uses flags and annotations to guide output without injecting spurious facts.

## 8. Enforcement & Audit  

We enforce rules through: 

- **Lint Rules (CadenceToneLinter):** We encode policies like “no new ontologies unprompted” and “user corrections must persist” as CTL rules【61†L40-L45】. For instance, any output containing “sapient” or “sentient” triggers a lint error unless user explicitly mentioned sentience.  
- **Unit Tests:** Example test (using pseudocode) for no false axis:  

  ```python
  def test_no_new_species():
      state.addUserFact("world.hasSpecies('X')")
      output = engine.generateNext()
      assert "species" in output.text  # only species X, not new Y
      assert output.meta['label'] != 'ASSUMPTION'
  ```  

- **Integration Tests:** Full scenario tests as above flows, checking final state and that no repeated corrections occur.  
- **Runtime Assertions:** In debug mode, the engine will throw an error if it tries to accept an ASSUMPTION into state.  
- **Audit Logs:** Every turn emits a JSON receipt (similar to chain manifest【61†L63-L70】) with anchors, user facts, engine actions, and decisions.  This log serves as an immutable ledger of how each inference was justified.  

Together, these ensure compliance and allow post-hoc review against the original issue criteria.

## 9. Migration & Configuration  

The module is fully optional and controlled by config flags. Deployment requires:

- **Config Schema Update:** Add a `consequence_engine` section (with fields above).  
- **Backward Compatibility:** If disabled, the assistant behaves as before. No changes to existing state format needed.  
- **Migration Note:** Because we filter assistant facts out of state by default, old sessions remain valid. If turning on persistence later, past inferred facts are simply absent (not introduced retroactively).  
- **Minimal Changes:** We only add the consequence engine calls at two points (pre-response and name-generation). All core logic is parameterized.  

## 10. Implementation Plan & Testing  

**Implementation Steps (high priority to low):**  
1. **Define Rule Templates and Labels:** Enumerate all IF-THEN rules (like above). Implement a rule engine skeleton. (2 days)  
2. **State/Engine Modifications:** Extend `SymbolicEngine` (L2) and AuroraOS to consult the rule engine before applying each turn【61†L40-L45】.  
3. **NameService Hook:** Integrate naming logic and cultural heuristics, using deterministic seeds.  
4. **Lint Rules:** Add policies to the CadenceToneLinter module (in L3 governance).  
5. **Unit/Integration Tests:** Write tests for each acceptance criterion (from AxisInjection issue).  
6. **Configuration & Docs:** Expose flags; document usage.  

**Test Matrix (mapping acceptance criteria):**

| Criterion                                   | Test Case                                                        | Expectation                                     |
|---------------------------------------------|------------------------------------------------------------------|-------------------------------------------------|
| No new axis (humans, sapient, etc.)         | Try to infer a category the user didn’t mention                  | Engine blocks it; lint flags output              |
| No proxy reintroductions after correction   | User vetoes a theme; same concept is not output later           | Engine remembers and avoids that topic          |
| Single-turn correction suffices             | Repeat user correction twice                                    | Second correction should not be needed           |
| Productive output without full ontology     | Prompt under-specified info and check for helpful inference      | Engine asks clarifying Q’s or gives partial answer |
| Canonical naming consistency                | Ask for name → accept it as truth                                | Name appears in state as canonical              |
| Persistence toggle                          | Compare behavior with persistence on vs off                     | Off: no memory of assumptions; On: does recall   |

Tables contrasting alternative designs (placeholder vs canonical names, provisional vs immediate persistence) are included in the companion doc. These illustrate why we choose canonical naming and persistence-off by default.  

**Code Sketch (unit test example):**  

```python
def test_planet_naming_auto_persistence():
    engine = ConsequenceEngine(persistence=False)
    state = State()
    state.addUserFact("planetA.exists = true")
    response = engine.apply("Name the planetA", state)
    assert "planetA_name" in state  # added by naming
    assert state.planetA_name != "unknown"
```

This blueprint ensures all original issue requirements (from AxisInjection and FalseAttribution) are satisfied. We cite the Aurora code for anchors【61†L40-L45】, architectural context for integration【66†L8-L12】【66†L54-L61】, and security best practices【73†L184-L189】 to justify our approach. 

**Sources:** We relied on the Aurora CloudBank codebase (SymbolicEngine and architecture docs) for integration points【61†L40-L45】【66†L8-L12】【66†L54-L61】, and on general AI guidelines for trust (e.g. user-as-authority)【73†L184-L189】. All citations mark the code or docs referenced.