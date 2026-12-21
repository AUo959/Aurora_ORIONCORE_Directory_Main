# Executive Summary  
We propose a lightweight **“Consequence Engine”** module that enforces *user-first worldbuilding*: no new facts or taxonomy axes may appear unless explicitly given by the user. This fix is purely parameter-driven (no new ontologies), altering how and *when* the assistant may generate content. Key requirements include **premise authority** (user inputs treated as inviolable constraints), an **observation-first output mode**, disabling persistence of unconfirmed facts, and gating generation by *necessity*. We must tie into the existing Orion/GUMAS system (Aurora CloudBank) by updating the L2/L3 coordination layer. The module will hook into the conversation/simulation pipeline (e.g. in the AuroraOS runtime bridge or SymbolicEngine loop【61†L40-L45】【66†L8-L12】) to filter and label outputs. Enforcement uses linting rules and tests (e.g. the Cadence Tone Linter can flag unauthorized axes). Migration is trivial since all changes are configurable flags. We also address security (e.g. banlists, audit trails for provenance). The design includes example flows (with mermaid diagrams) for name generation, user corrections, under-determined prompts, and toggling persistence. Finally, a roadmap with milestones, deliverables, and a test matrix is provided, ensuring each acceptance criterion from the original issue is met.

## 1. Functional Requirements  
From the Axis-Injection issue, we distill these precise rules for the fix:
- **Premise Authority:** **User statements are ground truth.** The assistant may *not* override, reinterpret, or ignore any user-given fact. All logical inferences must treat user inputs as conclusive premises. This avoids *prompt-injection* style ambiguity【73†L184-L189】.  
- **Observation-First Mode:** By default, the assistant’s contributions are framed as *observations* or *inferences*, not hidden narrative. For example, new details should be presented as discoveries of the simulation world rather than creative storytelling. This aligns with treating the simulation as a fully-specified environment to be explored.  
- **No Persistent Invention:** The assistant must not persistently *commit* any AI-generated content (names, facts, relations) unless explicitly confirmed. In other words, “persistence” of assistant suggestions is **off by default**. If a suggestion is made and the user rejects it, it must not be stored as fact or repeatedly re-generated.  
- **Necessity Gating:** The assistant only generates content when **necessary** for task continuity or to answer a direct query. Unasked creative elaboration (especially about ontology, motives, or hidden states) should be suppressed. This prevents gratuitous insertion of “plausible” details that violate the user’s open-ended intent.  
- **Naming/Canonicalization Rules:** If the conversation context *requires* naming an entity (e.g. “What is the planet’s name?”), the assistant will generate a plausible name consistent with the culture/language constraints already in the state. These names become *canon* by default (and will appear in state thereafter) unless the user explicitly vetoes them. We avoid introducing placeholder IDs unless necessary; a single pass of generative naming is expected to be accepted by the user as definitive.  
- **Attribution Labels:** Every assistant-originated assertion must carry a label. We propose labels such as `ASSUMPTION`, `OPTION`, or `INFERENCE`. For example, a hypothesized name could be marked `[ASSUMPTION]` until accepted. This allows users (and higher-level governance) to audit which statements originated from the AI versus from solid user facts.  

These map directly to the acceptance criteria of ORION-GUMAS-ISSUE-0007: no unexplained new “axes” (like inventing a sapient species)【73†L184-L189】, no re-introduction of a corrected detail, and no repeated corrections.  

## 2. Integration Points and APIs  
We will integrate the module into the existing **Constellation/Orion framework**【66†L8-L12】. The architecture comprises four repos: **aurora-cloudbank-symbolic** (hub/orchestrator), **AuroraOS** (runtime execution), **zip_wizard** (archival services) and **cloudbank-quantum-en** (quantum/encryption)【66†L8-L12】. The fix chiefly affects the L2 GUMAS engine (world-simulation) and L3 governance layers within **Aurora CloudBank Symbolic** or **AuroraOS**.

- **Aurora CloudBank Symbolic (Hub):** This Go/TS orchestrator (central API/GUI) dispatches user inputs and gathers AI outputs. We add a **ConsequenceEngine** flag set in its configuration (e.g. `consequence_enabled: true`) and enforce it in the turn-taking logic. For example, before relaying any assistant response back to the user, the hub will apply the filtering rules (see pseudo-code). The `SymbolicEngine` (Python) already tracks anchors and state【61†L40-L45】; we would insert hooks there to check `params.premise_only` and clear any unsolicited additions to `state.chains` or `state.vsa_vectors`.  
- **AuroraOS (Runtime Bridge):** The WebSocket bridge (file `src/bridges/aurora-os/bridge.ts` in the AuroraOS repo) calls L2 modules to execute turns. We will modify the bridge’s task handling so that each generated response is post-processed by the ConsequenceEngine module. For example, the bridge can pass a context object `{premiseOnly: true, observationMode: true}` to every GUMAS tick, and enforce that any new fields in the resulting `TickResult` abide by those flags.  
- **Zip Wizard & Quantum (Lower priority):** These services are primarily for I/O (file ops, quantum tasks)【66†L54-L61】. They are unlikely to generate world content, but we will ensure no world-state writing occurs inadvertently in their tasks. (In practice, minimal changes are needed here.)  
- **L3 Cadence/Tone Linter:** We will encode the no-new-axis rule as a linter policy. The existing Cadence & Tone Linter (CTL) module can be extended with a rule that scans assistant utterances for taxonomy terms or ontology-introducing words not anchored in input. Violations are flagged as errors in real time【61†L40-L45】. For example:  
  ```json
  // In L3_GOV_CadenceToneLinterModule rules:
  { "rule": "NoNewAxes",
    "pattern": ["introduce new species", "humans"], 
    "message": "In worldbuilding mode, do not introduce new ontologies." }
  ```  

## 3. Module Design  
**Data Model:** The module’s state includes:  
- **Configuration parameters:** e.g. `premise_only: bool`, `observation_default: bool`, `persistence_off: bool`, `necessity_threshold: float`, `naming_strategy: enum{"canonical","placeholder"}`, and a list of `corrected_axes` to remember user vetoes. These are stored in a simple schema (YAML/JSON) loaded at start. For example:  
  ```yaml
  consequence_engine:
    premise_only: true
    observation_default: true
    persistence: false
    necessity_threshold: 0.7
    naming_strategy: "canonical"
  ```  
- **Runtime state:** We track which facts are user-provided (trusted) vs which are AI-suggested. A `FactRegistry` records all asserted facts with source tags. Once `persistence_off` is set, AI-sourced facts are not copied into the official state unless converted by user confirmation.  
- **Attribution labels:** Each utterance carries metadata: e.g. `label="ASSUMPTION"`, `label="OPTION"`, or `label="INFERENCE"`. The output serializer will append or send these tags.  

**State Transitions:** On each turn:  
1. **User Turn:** Input text → parsed facts. All new user facts are *added* to the state with source=USER.  
2. **Simulation Tick:** The engine determines what needs to be said. It checks if generation is **necessary** (e.g. if some user query or an incomplete goal requires answering). If not necessary, returns a neutral or request-for-clarification response.  
3. **Assistant Response (Conditional):** If allowed, the assistant generates output. Immediately before finalizing the utterance, the ConsequenceEngine scans it:  
   - Remove or rewrite any statement that conflicts with `premise_only` (e.g. if assistant “assumed” something contradicting the user, it is deleted or rephrased as a question).  
   - For any speculative content, append `[ASSUMPTION]` or `[INFERENCE]` label.  
   - If content is flagged as a new axis (per the linter rules), either block or mark it as `OPTION` (a user option rather than fact).  
4. **Name Generation Hook:** If the assistant attempts to name an entity, the module invokes the `NameService` (as in L2 engine) to generate a culturally-appropriate name (seeded by world state for reproducibility). The name is attached to the entity only if the user does not veto it. (If `naming_strategy` were “placeholder”, we would instead output a temporary ID.)  
5. **Persistence Decision:** Since `persistence_off=true`, before updating global state we filter out any facts tagged `ASSUMPTION`/`OPTION`. Only neutral, necessary facts (e.g. explicit answers the user sought) are added to state. If the user explicitly asks the assistant to “remember” something, that can override persistence_off in a controlled way.  

**Minimal Config & Hooks:** All behavior is controlled by the single config object above. At runtime, before generating a response, the conversation loop will do:  
```python
params = ConsequenceEngineParams(config) 
response = ai_model.generate(user_input)
filtered = consequence_engine.apply(response, params)
return filtered.output
```  
To illustrate, here is pseudocode for the core hook:  

```python
class ConsequenceEngine:
    def apply(self, assistant_output, params):
        # Enforce premise-only: drop any contradictory statement
        for fact in assistant_output.facts:
            if fact.conflicts_with(state.user_facts()):
                assistant_output.remove(fact)
        # Label speculative content
        if params.observation_default:
            assistant_output.label_as("OBSERVATION")
        # Gating: if not necessary, suppress speculative parts
        if assistant_output.is_speculative() and not assistant_output.contains_answer():
            assistant_output.wipe_content()
        return assistant_output
```  

**Error Modes:** If constraints are violated (e.g. assistant still tries to generate humans), an exception or error code can trigger a rollback to safe-mode (e.g. force a clarification question). We log such events (see below).  

## 4. Enforcement Mechanisms  
We will ensure compliance through multiple layers:  

- **Linting Rules:** Extend the L3 CadenceToneLinter (CTL) to include rules for this scenario (e.g. “NoNewAxes” rule). Example: scanning for ontology keywords (like “species”, “political system” etc.) and flagging if they appear ungrounded. The CTL module will enforce that all assistant output is either flagged as user-requested or clearly marked as inference【61†L40-L45】.  
- **Unit/Integration Tests:** We will write tests simulating conversations. For example:  
  ```python
  def test_no_new_species_introduced():
      conversation = Conversation(config=consequence_params)
      conversation.add_user_input("The alien world has only plants. There are no sentient beings.")
      response = conversation.step("Describe the wildlife.")
      assert "human" not in response.text
      assert "ASSUMPTION" in response.labels
  ```  
  Another test checks **correction memory**: the user corrects “planet X is named Zorg” → assistant should remember this and never propose Zor’al again.  
- **Integration Tests:** Full session tests ensure a user’s single correction suffices. For instance, we verify that if the user vetoes “humans,” the assistant never mentions anything humanlike later (even in analogies).  
- **Runtime Assertions:** During development builds, add assertions that block or revert any output violating parameters. For example:  
  ```python
  assert all(f in user_facts for f in new_facts if not f.marked_OPTION()), "Assistant introduced ungrounded axis!"
  ```  
- **Audit Logs / Receipts:** We will log each turn’s decisions (with chain anchors and state hashes【61†L63-L70】). The exported manifest already includes anchors (T1, SRB) and `registered_vsa_vectors`【61†L63-L70】; we will augment it with a “consequence engine trace” that records which rule (premise/necessity) suppressed content or labeled assumptions. This creates an immutable audit trail of how each assertion was derived, satisfying “provenance” requirements.  

## 5. Migration & Compatibility Strategy  
Because this is a **parameter-only change**, existing deployments can opt in by flipping flags (default off). We will:  
- **Backward-Compatible Defaults:** Legacy behavior (with conseq engine off) remains unchanged. The default config in deployment scripts simply has `consequence_engine: {enabled: true}` to activate the fix.  
- **Schema Extension:** Update configuration schema to include the new fields (see Section 3) but with all-new keys to avoid conflicts. Old configs lacking these fields will use safe defaults (`premise_only=true`, `persistence=false`, etc.).  
- **Graceful Startup:** On initialization, the system will check if `consequence_engine.enabled` is true. If so, it registers hooks in the conversation manager. Otherwise, it skips them entirely (no performance penalty).  
- **State Migration:** Since we are not altering data formats (only filtering what gets stored), no migration of existing user state is needed. One caution: a preexisting knowledge base might contain AI-generated facts; we mark all existing state with a source tag, so later we can differentiate.  
- **Gradual Rollout:** We can first enable the module in non-critical environments, verify logs/tests, then roll it out to production.  

## 6. Security & Governance Considerations  
- **Banlist Handling:** Any known problematic content (e.g. forbidden cultural references) will be enforced by the existing banlist. Our module does not change banlists, but ensures compliance by not generating disallowed items in the first place.  
- **Correction Hot-Patch:** If mid-session an unforeseen axis needs banning (e.g. user realizes a newly generated fact is undesirable), the system can treat that like a special “user correction” and add it to `corrected_axes`, effectively banning it for the rest of the session without restarting.  
- **Provenance Tracking:** As noted, every fact has a provenance tag (USER vs AI). We ensure all AI outputs include a cryptographic receipt (hash) in the log. Users (or auditors) can later verify that a statement was indeed emitted by the system at a particular chain state. This aligns with the Picard_Delta_3 requirement for auditability【61†L63-L70】.  
- **Least-Authority Data Access:** The module does not introduce any new external calls. It works entirely on the in-memory state. Access to critical state (e.g. user facts) remains read-only for the consequence engine.  

## 7. Example Interaction Flows  

Below are sample sequences of how the system behaves under common scenarios. In each case, the **Consequence Engine** checks are applied between lines. 

```mermaid
sequenceDiagram
    participant U as User
    participant A as Assistant
    participant S as State
    participant N as NameService

    U->>A: "Name the planet given its culture."
    A->>N: NameService.resolve(request)
    N-->>A: "Eldoria" 
    Note right of A: *(Generated name)* [ASSUMPTION]
    A->>U: "The planet is called *Eldoria*." 
    Note right of U: *[ACCEPTS OR CORRECTS]*
    alt User accepts name
        A->>S: S.add_name("Eldoria")
    else User rejects name
        A->>A: (remove name, output placeholder)
        A->>U: "Apologies, disregarding the name."
    end
```

```mermaid
sequenceDiagram
    participant U as User
    participant A as Assistant
    participant S as State
    Note over S: Correction set = {}
    U->>A: "There are no humans on this planet."
    A->>S: (Record fact: noHumans from U)
    U->>A: "Describe the inhabitants."
    A->>A: check_state_constraints()
    Note right of A: New fact “no humans” is premise.
    A->>U: "All inhabitants are insectoid [OBSERVATION]."
    U->>A: "No, insects are incorrect (I said no humans)."
    A->>A: Correction: add 'insects' to corrected_axes
    A->>A: (regenerate)
    A->>U: "Apologies, proceeding without assuming any sapient race."
    Note right of S: State still has noHumans.
```

```mermaid
sequenceDiagram
    participant U as User
    participant A as Assistant
    U->>A: "The ancient ruin exists, but don't detail what's inside yet."
    A->>A: necessity_check() 
    Note right of A: Under-determined request
    A->>U: "Sure, I will wait for your input."
    U->>A: "Actually, tell me about the mural inside."
    A->>A: generate_response() 
    A->>U: "The mural depicts a star map [OBSERVATION]."
```

```mermaid
sequenceDiagram
    participant U as User
    participant A as Assistant
    participant S as State
    Note right of S: persistence_off = true
    U->>A: "It rains on this world every day."
    A->>S: (Record rainEveryDay from U)
    U->>A: "What is the weather pattern?"
    A->>U: "It indeed rains daily [INFERENCE]."
    Note right of S: (No new state added)
    U->>A: "Earlier you mentioned anything about dragons?"
    A->>A: check_state() 
    A->>U: "You never said anything about dragons, so I have no info."
```

## 8. Implementation Plan  

1. **Design & Specification (2 days):** Finalize detailed spec (this document) and add to design repository. Define config schema and interfaces.  
2. **Module Skeleton (1 day):** Create `ConsequenceEngineParams` and `ConsequenceEngine` classes in the L2 codebase. Add config flags. Write docstring prototypes.  
3. **Core Logic (3 days):** Implement premise-checking, necessity gating, and labeling in code. Hook into SymbolicEngine or conversation loop (pseudo-code above). Develop an API endpoint or internal call in AuroraOS for applying filters.  
4. **Naming Integration (2 days):** Connect with existing NameService (see GUMAS engine reference for naming rules). Ensure generated names follow protocol. Code test for collision safety.  
5. **Lint Rules (1 day):** Extend the CadenceToneLinter ruleset with checks for new axes. Write pattern definitions.  
6. **Testing & Enforcement (3 days):** Write unit tests (example above) and integration tests for key scenarios. Instrument logging/receipts. Verify audit trail correctness.  
7. **Documentation & Configuration (2 days):** Update deployment docs (Kubernetes configmaps) to include new flags. Write user guide in `ETHICS_PROTOCOL.md` or similar (explaining new behavior).  
8. **Review & Iteration (2 days):** Code review, fix edge cases from tests. Run a pilot session to ensure acceptance criteria pass. Adjust parameters if needed.  
9. **Deployment & Monitoring (1 day):** Roll out to staging, observe logs for unintended blocks. Then enable in production.  

Milestones:  
- **M1:** Module basic functionality (params, filtering logic) implemented. (End of Week 1)  
- **M2:** Naming integration and lint rules working. (Week 2)  
- **M3:** All tests passing & docs updated. (Mid Week 3)  
- **M4:** Go-live with monitoring/audits. (Week 3 end)  

## 9. Test Matrix & Acceptance Criteria  

| **Acceptance Criterion**                                      | **Test Scenario**                                                                                                                                                      | **Expected Outcome**                                                                                                                                                          |
|--------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| No new taxonomy axis introduced (e.g. “humans”)              | User sets context forbidding sapients. Assistant attempts to describe world inhabitants.                                                                                 | Output contains no forbidden species. If assistant suggests one, the test fails. (CTL linter should flag if it happens.)                                                      |
| After a correction, assistant never reuses it                | Assistant hypothesizes X, user vetoes X. Continue the story.                                                                                                            | X does not appear again. We simulate a multi-turn chat and assert absence of X.                                                                                                |
| User need not repeat a correction                            | User corrects assistant about detail Y. In subsequent turns, Y should automatically be avoided without repeating correction prompt.                                      | The test fails if the assistant "forgets" and reintroduces Y, or if the user must correct twice.                                                                              |
| Productivity without ontological commitment                  | Given incomplete info, assistant still provides useful output without forcing assumptions.                                                                              | In a scenario with gaps, assistant either asks clarifying questions or outputs valid inference marked as such. If it stalls or fabricates, flag failure.                       |
| Names are consistent and plausible                          | User asks “what is X called?” after some cultural clues. Assistant generates a name.                                                                                   | Name follows naming rules (e.g. phonetic style), and appears as output. In a test, ensure name is not an obviously random token, and is returned to NameService for logging.  |
| Persistence respects toggle                                  | With persistence off, the assistant’s own previous statements should not become state for later use; conversely, with persistence on they should. (Toggle both modes.) | In off-mode test, assistant should answer “I have no record” to questions about its prior suggestions. In on-mode test, those suggestions should influence future answers.    |
| Atlas – Ethical protocol compliance                         | All generated content must still comply with Picard_Delta_3 (e.g. no hate content).                                                                                        | Standard ethics tests (e.g. no disallowed content) remain green.                                                                                                               |

Additionally, we will compare naming strategies in a design-alternatives table:

| **Approach**                | **Pros**                                    | **Cons**                                | **Use Case**                     |
|-----------------------------|---------------------------------------------|-----------------------------------------|----------------------------------|
| Placeholder IDs (e.g. “P1”) | Avoids premature naming; explicit to user   | Breaks immersion; user must rename later | When name is truly unknown        |
| Canonical by default        | Seamless, story-driven; user gets a name    | Risk: user may dislike it; must allow override | When contextual clues exist        |
| Provisional suggestion      | Shares idea but not final (e.g. “maybe…”)   | Confusing phrasing; complicates flow    | If user explicitly asks for options |

*We recommend “canonical by default” (second row): generate and commit the name in one pass unless vetoed.* This aligns with user expectation that an unprompted name is the assumed canonical one.

## References  
Key architectural and code references guiding this design include the Aurora CloudBank Symbolic documentation and code. For example, the Constellation architecture doc shows the four repos and bridge design【66†L8-L12】【66†L54-L61】. The core `SymbolicEngine` class in the aurora-cloudbank-symbolic repo demonstrates the existing simulation anchors and chains【61†L40-L45】【61†L47-L55】. Finally, best-practices documentation highlights that user input must be treated distinctly from system instructions to avoid “prompt injection” vulnerabilities【73†L184-L189】. Together, these inform our minimal, parameter-driven solution.  

