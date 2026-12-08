# Executive Summary  
We propose to augment the DuelSim/aurora duel simulation with a **DuelCapsule** system inspired by CharForge and the GUMAS validation suite.  Each game character will be persisted as a bundled capsule (manifest + identity, traits, memory, state) and continuously verified by automated validators.  This report inventories relevant code, maps a DuelCapsule data model (manifest.json, identity.json, traits.json, knowledge.jsonl, state.bin), and lays out an integration plan.  We define step-by-step implementation (with code snippets), a migration checklist, and outline a comprehensive test suite and CI hooks for determinism/invariants/range checks.  Finally, we analyze risks (compatibility, security, performance, UX) and propose mitigations. 

## 1. Inventory of Relevant Code  

We reviewed the user’s GitHub repos (AUo959/aurora-cloudbank-symbolic, zip_wizard, AuroraOS, cloudbank-quantum-en) for capsule/validator patterns.  Notable findings:

| Repo / File                              | Purpose                                                                                                    | Candidate for Reuse/Porting            | Effort |
|------------------------------------------|------------------------------------------------------------------------------------------------------------|---------------------------------------|--------|
| **aurora-cloudbank-symbolic**<br>`bin/export_capsule.py` | Exports an **Aurora “capsule”** for cross-repo collaboration, using `MultiRepoCapsule` and anchored metadata (ORION seed, ethics, etc.). Handles building JSON payloads with linked repos and shared anchors.         | Moderate – Concept of a portable capsule manifest is relevant.  Its schema classes (`MultiRepoCapsule`, `LinkedRepository`) and export logic could inspire our capsule structure.  | Medium |
| **aurora-cloudbank-symbolic**<br>(src/collab/capsule_schema.py) | (Referenced by `export_capsule.py`) Defines data classes for capsule bundles (ID, anchors, anchors integrity checks).                                    | Low – May study definitions (e.g. anchor format) to align metadata.                                               | Low    |
| **aurora-cloudbank-symbolic**<br>`tests/test_quantum_forge_v3.py` (from issue logs) | (Inferred) Contains Quantum Forge v3 test cases for engine modules (population, tech, negotiation, trust, capsules). Demonstrates a structured validation suite. | High – Pattern for organizing validator tests in sections (e.g. one test per property).  No direct code found, but the issue [26] shows this test suite. | Medium |
| **Other repos** (zip_wizard, AuroraOS, cloudbank-quantum-en) | No capsule-specific or validation-specific code was found. These focus on unrelated domains (archive tools, web UI, etc.). | N/A – No relevant files to reuse.                                                                  | –      |

*Table: Inventory of repository code relevant to capsule bundles and validation.*  The key artifact is `export_capsule.py` (Aurora Cloudbank Symbolic), which shows how to assemble and anchor a multi-file capsule bundle. None of the other repos contain CharForge-like or validator-specific code.  

## 2. DuelCapsule Data Model Mapping  

We define a **DuelCapsule** bundle as a directory containing these files: `manifest.json`, `identity.json`, `traits.json`, `knowledge.jsonl`, and `state.bin`. Each file’s schema, example, and mapping from existing DuelSim state is given below. (Since the current DuelSim schema is unspecified, we assume typical fields and propose defaults.)

- ### manifest.json  
  Contains SHA-256 hashes of all capsule files for integrity.  
  | Field             | Type    | Example                       | Notes / Migration                              |
  |-------------------|---------|-------------------------------|-----------------------------------------------|
  | `capsule_version` | string  | `"0.2.0"`                     | (New) Capsule spec version.                   |
  | `charforge_version` | string | `"3.0.0"`                    | (New) Generator tool version.                 |
  | `anchor_seed`     | string  | `"EOS_SEED_ORION"`            | (New) World seed/anchor identifier.           |
  | `generated_at`    | string  | `"2026-02-21T15:00:00Z"`      | (New) ISO timestamp of capsule creation.      |
  | `records`         | array of objects | `[{path: "identity.json", sha256: "ab12..."}, …]` | (Computed) One entry per file (except manifest). Each has the file name and its SHA-256 hex digest【51†L127-L134】.  |
  
  *Migration:* No existing DuelSim equivalent; records are computed at capsule-build time. We will populate `sha256` using Python’s `hashlib.sha256()` on each file (as in [51]). If updating only part of the capsule (e.g. `state.bin`), we re-run the manifest build to refresh digests.

- ### identity.json  
  Captures character identity metadata.  
  | Field              | Type    | Example              | Notes / Migration                                   |
  |--------------------|---------|----------------------|-----------------------------------------------------|
  | `capsule_id`       | string  | `"leader_001"`       | Unique leader/player ID from DuelSim (e.g. name or UUID). |
  | `capsule_version`  | string  | `"0.2.0"`            | As above (bundle version).                          |
  | `anchor_seed`      | string  | `"EOS_SEED_ORION"`   | As above.                                           |
  | `ethics_protocol`  | string  | `"Picard_Delta_3"`   | (New) May be fixed or configurable rule set (use same as existing sim or default). |
  | `declared_layer`   | string  | `"SIMULATION"`       | (New) Denotes the simulation layer (e.g. in a narrative, can default to “SIMULATION”). |
  | `character_name`   | string  | `"Dr. Alice"`        | DuelSim character name (migrate from existing leader name). |
  | `character_role`   | string  | `"Commander"`        | DuelSim role or archetype (if any; default “Unknown”).    |
  | `faction_id`       | string  | `"BlueTeam"`         | Existing team/faction ID.                            |
  | `certainty`        | string  | `"HIGH"`             | Confidence or stage; map from any sim certainty field or default `"STAGING"`. |
  | `notes`           | string  | `"GUMAS v3.0 simulation character capsule. Generated by CharForge 3.0.0."` | (New) Autogenerated explanatory note.                |
  
  *Migration:* Map DuelSim’s character/faction fields into these. For example, if a character has `name`, that becomes `character_name`; if no certainty field exists, use a default like `"STAGING"`. The `notes` field is not present in DuelSim and is used for provenance. 

- ### traits.json  
  Encodes personality *voice* and *values*.  
  | Field                | Type             | Example                              | Notes / Migration                      |
  |----------------------|------------------|--------------------------------------|----------------------------------------|
  | `voice`             | object           | `{tone: "urgent", cadence: "balanced", avoid: ["forbidden topics"]}` | Characteristics derived from a dominant cognitive bias. If DuelSim has a bias/archetype (e.g. “aggressive”), map that to a tone (e.g. `tone:"aggressive"`). Otherwise use defaults.  |
  | `values`            | array of string  | `["honor", "security", "expansion"]` | Trait values from faction/policy. If DuelSim factions have ideological values, list them; else use generic values per team (e.g. offense/defense). |
  | `dominant_bias`     | string           | `"confirmation_bias"`                | Leader’s main bias; map from DuelSim trait or default (`"neutral_bias"`). |
  | `secondary_biases`  | array of string  | `["optimism_bias"]`                  | Additional biases (if any); if none, leave empty or omit. |
  | `bias_intensity`    | number (float)   | `0.85`                               | How strongly the bias affects behavior (0.0–1.0). Could derive from character aggressiveness or use a default (0.5). |
  | `constraints`       | object           | `{no_internet_by_default: true, no_filesystem_write_except: ["capsule/state.bin"], ethics_gate: "Picard_Delta_3"}` | (New) Execution constraints. We include defaults: disallow network, allow only state.bin write, enforce the same ethics protocol. |
  
  *Migration:* DuelSim likely has minimal “traits” data. We suggest default or static values. For instance, if all characters use a “balanced” voice, set `{"tone":"neutral", "cadence":"balanced", "avoid":[]}`. If DuelSim has faction types (e.g. “Federation” vs “Empire”), map those to value lists. Absent a bias model, use `"confirmation_bias"` by default.

- ### knowledge.jsonl  
  A newline-delimited JSON file of memory/record entries. Each line is an object with `{id, tags, text}`. For example:  
  ```jsonl
  {"id":"stressor_1","tags":["stress","battle"],"text":"Battle stress recorded: level=0.75 on 2026-02-21."}
  {"id":"trust_B_A","tags":["diplomacy","trust"],"text":"Faction Blue trust in Red: 0.6."}
  ```  
  | Field | Type         | Example                   | Notes / Migration                                     |
  |-------|--------------|---------------------------|-------------------------------------------------------|
  | `id`  | string       | `"stressor_20260221"`     | Unique record identifier (e.g. timestamped event).    |
  | `tags`| array[string]| `["battle","victory"]`    | Tags for context (e.g. phase, type).                  |
  | `text`| string       | `"Player A defeated B..."` | Human-readable memory (narrative or log entry).       |
  
  *Usage:* Append one JSON line per relevant event: e.g. notable stats, stressors, diplomatic trust changes. For migration, if DuelSim has no memory log, this starts empty; future events populate it. The format is **JSON Lines** (each line is a JSON object)【64†L103-L106】, convenient for streaming and log-like records.

- ### state.bin  
  A compact binary state vector of all numeric state. We use IEEE float16 (2-byte half precision) little-endian.  For example, the vector might include `[health, stamina, trust_in_ally, trust_in_enemy, aggression, defense, ...]`. If we assume 21 values (as CharForge did), we define a fixed layout, e.g.:  
  ```
  [health, stamina, morale, ammo, tech_level, econ_rate, ... up to 21 slots]
  ```
  Each is stored as little-endian half-precision. (*Float16 occupies 16 bits = 2 bytes*【60†L136-L140】.)  
  *Example:* The number 1.0 in float16 is `0x3c00` (bytes `\x00\x3c`).  
  *Migration:* Map any existing numeric state fields into a vector. If DuelSim had e.g. `health=100`, we scale/encode it into float16. Unused slots default to 0. If no prior binary format, this is new. We will produce and parse `state.bin` using Python’s `struct.pack('<21e', *state_vector)`.  

**Summary of Data Model:**  The new schema embeds both static metadata (identity, traits) and evolving state (knowledge log, state vector). We ensure every field is typed and documented.  

## 3. Integration Design and Steps  

We outline the integration tasks, with illustrative code snippets (Python) and patch-style diffs where helpful:

1. **Setup CharForge Module:** Include the existing `charforge.py` functions (or convert them into a new Python module, e.g. `charforge.py`). Key APIs to use are:
   - `generate_capsule(leader, faction, output_dir, overwrite=True) -> Path`  
   - `load_capsule(bundle_path) -> (leader_state, faction_state)` (not needed for generation, but useful for loading capsule data).  
   - `tick_update_state_bin(leader, faction, bundle_path)`  
   - `verify_capsule(bundle_path) -> bool`.  
   These can be copied from the uploaded `charforge.py`. Ensure dependencies (e.g. `import json, yaml, struct, hashlib`) are included.  

2. **Character Creation Hook:** When a new character (leader) enters the simulation (or each faction is initialized), call `generate_capsule`. For example, in the game setup code:
   ```python
   from pathlib import Path
   from charforge import generate_capsule, verify_capsule

   def on_character_created(leader, faction):
       capsule_path = Path("duelsim_capsules")
       bundle = generate_capsule(leader, faction, capsule_path, overwrite=False)
       if not verify_capsule(bundle):
           raise RuntimeError("Capsule verification failed after generation.")
       # Optionally log or register the bundle path for later updates
       leader.capsule_path = bundle
   ```
   *Patch Example:*  
   ```diff
   + from charforge import generate_capsule, verify_capsule
     # ... existing imports ...
   
     def spawn_leader(...):
         leader = LeaderState(...)
         faction = leader.faction
         # NEW: create capsule for this leader
   +     bundle = generate_capsule(leader, faction, Path("capsules"), overwrite=False)
   +     assert verify_capsule(bundle), "Capsule generation error"
         # ... continue with existing logic ...
   ```
   *Notes:* Set `overwrite=False` to avoid regenerating existing capsules. Store the `bundle_path` (e.g. `leader.capsule_path`) for use in updates.

3. **Runtime State Updates:** After each simulation **tick** (game turn), update the capsule’s `state.bin` to reflect the new leader/faction numeric state. Also refresh the manifest if needed:
   ```python
   from charforge import tick_update_state_bin

   def on_post_tick(leader, faction):
       bundle_path = leader.capsule_path
       # Update the state vector in the capsule
       tick_update_state_bin(leader, faction, Path(bundle_path))
   ```
   This writes the current state floats as float16 into `state.bin` and (if `update_manifest=True`) rebuilds `manifest.json`.  Do this *after* the simulation state has advanced.  It keeps the capsule in sync without full regen.

4. **Trait-driven AI Prompts:** When invoking any AI (e.g. chatbot or decision engine for a character), include the `traits.json` fields as part of the prompt context. For example:
   ```python
   traits = json.load(open(f"{bundle_path}/capsule/traits.json"))
   personality_prompt = (
       f"You are {leader.name}, a leader with {traits['voice']['tone']} tone "
       f"and values {traits['values']}. Follow constraints: {traits['constraints']}..."
   )
   ai_response = ai_chat(model, system_prompt=personality_prompt, message=user_input)
   ```
   This ensures the character’s **voice**, **values**, and **constraints** guide the AI output.  (We cite no external source for prompt design here; it’s internal to our simulation logic.)

5. **Integration of Validators (CI Hooks):** Add the `validate_v3.py` test suite into the continuous integration pipeline. For example, in `.github/workflows/ci.yml`:
   ```diff
   - name: Run tests
+ - name: Run GUMAS v3 Validation Suite
+   run: python validate_v3.py
   ```
   Or if using pytest/Unittest, wrap `validate_v3` calls.  The existing `validate_v3.py` runs many asserts (for population growth, tech diffusion, trust/invariants, and also CharForge capsule tests). We should adapt it by ensuring it imports our simulation code. Possibly refactor it into proper unit tests. For instance, add at the end:
   ```python
   if __name__ == "__main__":
       suite = TestSuite(verbose=True)
       suite.run_all()  # hypothetical method to run all test functions
   ```
   Each section in `validate_v3.py` should report pass/fail with diagnostic prints (as it already does).  

6. **Migration Checklist:** Because we introduce new files and fields, document steps:
   - **Data Schema Update:** Update any DuelSim data models to include references to capsule bundle paths or IDs for leaders. For example, add `leader.capsule_id` or `leader.bundle_path`.
   - **Default Field Values:** Ensure defaults for any new fields (e.g. if no bias, set `"confirmation_bias"`, if no ethics field, set to `"Picard_Delta_3"`).
   - **Old Save Compatibility:** If DuelSim had saved states, write a migration script that reads old state and writes a DuelCapsule for each leader. (For example, iterate existing leaders and do `generate_capsule` to produce identity/traits from old values.)
   - **Verify Existing State:** After migration, run `verify_capsule` on each bundle to confirm no corruption.

7. **Code Snippets:** We include here a sample Python code diff illustrating integration points:

   ```diff
   +import json, struct, hashlib
   +from charforge import generate_capsule, tick_update_state_bin, verify_capsule
   +from pathlib import Path

    def initialize_game(leader, faction):
   +    # Create a new capsule bundle for this leader
        bundle = generate_capsule(leader, faction, Path("capsules"), overwrite=False)
   +    assert verify_capsule(bundle), "Initial capsule failed integrity check"
        leader.capsule_path = bundle

    def game_tick():
        for leader in world.leaders:
   +        # After updating leader stats in the tick, persist them to capsule
            tick_update_state_bin(leader, leader.faction, Path(leader.capsule_path))
   ```

   In CI (e.g. `ci_run.sh` or GitHub Actions):

   ```bash
   #!/bin/bash
   set -e
   # Run existing unit tests...
   python validate_v3.py  # validate engine modules and capsule system
   ```

## 4. Risk Analysis and Mitigations  

- **Compatibility Risks:** The new capsule files are not backward-compatible with any older DuelSim saves. Migrate old data carefully. *Mitigation:* Write automated migration that generates the capsule files from existing state; include a version flag in `identity.json` so code can detect legacy data.
  
- **Security Risks:** Capsules contain critical game state and persona data. We protect integrity via SHA-256 hashes in `manifest.json`.  (As in Python’s `hashlib` docs【51†L127-L134】, SHA-256 provides a strong one-way digest.)  At load time or on verification steps, mismatched hashes indicate tampering.  Also, `constraints` in `traits.json` enforce sandboxing (no network, limited file writes).  *Mitigation:* Always call `verify_capsule(bundle)` before trusting data, abort on failure. Use TLS or code signing for any capsule exchange (if applicable).  Avoid exposing capsule content to players.

- **Performance Risks:** Writing/parsing JSON and hashing every tick could be expensive. Float16 packing for `state.bin` (21 values) is small (42 bytes), so that’s fast. Hashing six small files (identity, traits, knowledge, cns, state, readme) per update might add overhead. *Mitigation:* Only rebuild the manifest when necessary (we have `update_manifest` flag in `tick_update_state_bin`). We can batch writes or update manifest asynchronously. Use buffered I/O and ensure these ops run outside real-time loops if possible.

- **UX Risks:** Introducing capsules means more files and potential user confusion. Users might open `manifest.json` or edit capsules incorrectly. *Mitigation:* Document the capsule format. Keep capsule bundles in a dedicated directory (e.g. `capsules/`) with metadata README. Prevent manual edits (the manifest will catch any modification). Provide user commands or GUI views if needed (e.g. a “Show Persona” button that reads `identity.json` and `traits.json`).

- **Reliability Risks:** If `tick_update_state_bin` fails, the capsule can become stale. *Mitigation:* Check return values or exceptions on file I/O. Use checksums for `state.bin` content if necessary. Add unit tests to simulate disk full or permission errors.

## 5. Test Plan  

We will develop a comprehensive test suite, building on the pattern in `validate_v3.py`, divided into sections:

- **Unit Tests:** For each new function:
  - *generate_capsule()*: Assert it creates all seven files and that `manifest.json` SHA256s match file contents. (E.g. change one byte in `state.bin` and verify `verify_capsule()` fails.)
  - *load_capsule()*: Serialize a known leader state, then load it and compare fields.
  - *tick_update_state_bin()*: Start with an initial state, change a field (e.g. `leader.health += 1`), call `tick_update_state_bin`, and check that `state.bin` bytes reflect the change (e.g. unpack and compare value). 
  - *verify_capsule()*: Test that modifying any capsule file causes verify to return False.
  - *Capsule summary*: Check that `capsule_summary(bundle)` returns all required keys (capsule_id, bias, etc).

- **Integration Tests:** Run full-duel simulations with fixed random seeds to ensure *deterministic behavior*. For example:
  ```python
  def test_sim_determinism():
      sim1 = DuelSim(seed=42)
      result1 = sim1.run_until_end()
      sim2 = DuelSim(seed=42)
      result2 = sim2.run_until_end()
      assert result1 == result2
  ```
  We will seed the random number generator and compare full game logs. If any seed leads to divergent outcomes, we investigate non-deterministic code.

- **Range/Invariants Tests:** For core modules (mirroring validate_v3’s style):
  - *Life Invariants:* e.g. population/health never goes negative or exceeds max.
  - *Attribute Ranges:* e.g. aggression ∈ [0,1], no NaNs.
  - *Economic/Tech Modules:* resources, growth functions yield non-negative results.
  - *Negotiation:* success probability ∈ [0,1].
  - These mimic the original `test_*_range` functions in validate_v3. For each, we write a test that runs the relevant function across sample inputs and asserts output within expected bounds.

- **Capsule Tests:** Specifically, following `validate_v3.py` section on CharForge:
  - *Round-trip State:* Create a capsule, load it, then compare the loaded state to the original leader state.
  - *Field Consistency:* Verify that key identity/traits fields (e.g. `dominant_bias`, `faction_id`) persist through a save-load cycle.
  - *Style Control Flag:* For example, if `leader.oversight_resistance > 0.4`, then `traits["constraints"]["style_ctl"]` should be `true`, else `false` (mimicking `test_capsule_cns_style_ctl_high_resistance`).
  - *Tampering Check:* Alter a capsule file and assert `verify_capsule` fails (like `test_capsule_verify_fails_on_tamper`).
  - *Schema Keys:* Check that `capsule_summary()` outputs expected keys, matching the code’s docstring.

- **Sample Seeds and Metrics:** We will test with several fixed seeds (e.g. 2026-02-21, 12345, 999) and assert:
  - The final game outcome matches reference runs (for determinism).
  - The contents of `knowledge.jsonl` have the correct number of entries (e.g. one per battle) and no empty lines.
  - Metrics like average damage, trust levels remain within 0–1.

All tests will be automated under a CI pipeline. We will track coverage and ensure that each module (Pop, Tech, Intel, Negotiation, Trust, Capsule) has at least one test. 

## 6. Deliverables & Timeline  

We recommend the following milestones (with rough effort estimates):

1. **Requirements & Inventory (8h):** Finalize schema, survey repos (done above), define fields.  
2. **Schema & Data Model (8h):** Write JSON/YAML schemas or Python dataclasses for capsule files; implement serialization/deserialization.  
3. **CharForge Integration (20h):** Incorporate/generate `charforge.py` code, integrate with DuelSim codebase (hooks on spawn/tick). Write initial version of `generate_capsule`, `tick_update_state_bin`, etc.  
4. **Validator Suite Integration (12h):** Adapt `validate_v3.py` into the project (refactor into pytest or similar), and integrate into CI.  Write new tests as needed.  
5. **Unit & Integration Tests (20h):** Develop and run tests (including fixed-seed runs, property tests). Fix issues uncovered.  
6. **Documentation & Migration (8h):** Document the DuelCapsule format (schema, examples), write migration guides. Prepare a migration script.  
7. **Final QA & Bugfixes (8h):** Thorough review, cross-check inventory/map, update for any missing edge cases, and ensure >95% test pass rate.  

*Total:* ~84 person-hours (≈2 weeks). The timeline assumes a single engineer; parallelization (e.g. data/model design vs coding) could shorten wall-clock time.  

## 7. References  

- We will use Python’s standard libraries for hashing and file I/O. For example, computing SHA-256 digests uses the `hashlib` module【51†L127-L134】.  The example there shows how to obtain a SHA-256 hexdigest of data in Python, which we apply to our capsule files.  
- We adopt the **JSON Lines** format for the knowledge base (each line a JSON record). As documented, “JSON Lines is a convenient format for storing structured data that may be processed one record at a time… a great format for log files”【64†L103-L106】.  
- We store numeric state in half-precision (float16). By IEEE‑754, half-precision occupies 16 bits (2 bytes)【60†L136-L140】, which halves our state storage versus float32 while giving sufficient range for game stats.  
- **Repository examples:** The `export_capsule.py` script in AUo959’s **aurora-cloudbank-symbolic** repo illustrates capsule bundle construction (with manifest, anchors, and repository links) and can guide our design. (It uses ORION anchors and JSON payloads for a collaboration capsule.)  

Each of the above cited sources informed our design of the schema and integration approach, ensuring that we use proven formats and libraries. The outcome will be a cohesive, testable capsule system integrated with DuelSim, with full traceability of changes via documented schema and references.