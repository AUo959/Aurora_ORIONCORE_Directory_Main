# Agent Capsule Architecture

**Neurological mapping:** We draw on human brain functions: a short-term/working memory buffer (PFC) vs long-term store (hippocampus)【60†L613-L622】【49†L937-L941】, **consolidation** via repeated rehearsal (LTP)【60†L623-L625】【49†L952-L958】, **attention** as bottom-up input encoding vs top-down filtering (goal-directed gating)【51†L385-L392】, **gating** via modulatory signals (LSTM/GRU-style multiplicative gates)【48†L249-L258】, and **reward/punishment** via dopaminergic evaluators【49†L869-L873】.  Concretely, we assign:
- **Working memory:** transient “context” state (capsule state)  
- **Long-term memory:** persistent knowledge base (KB) files  
- **Consolidation:** rules to move facts from context → KB under repeated prompting (LTP-like update rules)  
- **Attention:** filter input prompts or recall by relevance tags (top-down priorities)  
- **Gating:** boolean/multiplicative switches on memory/tool access  
- **Reward:** optional module scoring responses (reinforcement feedback)  
- **Homeostasis:** periodic sanity checks (stability thresholds on state update, e.g. drift limits).

## Capsule File Layout

Strict  ≤7 files (uncompressed, low-latency): 

- **identity.json** (JSON, ~1KB): character name, “capsule_id,” personality traits, ethics rules, trust anchor (e.g. hash)【36†L1336-L1343】.  
- **traits.json** (JSON, ~1KB): enumerated static attributes (values, style).  
- **knowledge.json** (JSONL, ≤50KB): preloaded facts or memory chunks (topic-tagged).  
- **cns.yaml** (YAML, ~2KB): **Central Nervous System spec** (state schema & rules, see below).  
- **state.bin** (binary, ~100–200 bytes): compact latent state vector (seeded RNG).  
- **scripts/** (≤1 file, ≤10KB): test harness script (golden prompts/expected outputs).  
- **manifest.json** (JSON, ~0.5KB): file list + SHA256 hashes for integrity (host-uncompressed).  

Max file sizes are kept tiny (KB range) for sub-second loading. Total capsule ~<100KB–200KB.

## CNS Specification (cns.yaml)

One declarative spec. Key fields:
- `state_schema`: defines state variables (e.g. working_memory entries, emotional tone, goals).  
- `update_rules`: transforms (e.g. on new input or time): includes gating conditions (if “urgent” then focus system Y), memory consolidation triggers (after N exposures, move item to KB)【60†L623-L625】【49†L952-L958】.  
- `prompt_template`: system/user prompt assembly (inserts state/context before user query).  
- `tool_policy`: permitted actions (e.g. “can_access_internet: false”, “use_calculator: true”).  
- `self_checks`: invariants (e.g. response length, ethical filter; anchor drift detection) for runtime sanity.

Example:
```yaml
state_schema:
  working_memory: list[string]
  mood: {min: -1, max: 1}
update_rules:
  - condition: "if new_fact in user_input repeated"
    action: "append to KB (knowledge.json) with timestamp"
  - condition: "at response end"
    action: "prune working_memory older than N turns"
prompt_template: |
  System: "You are Agent X: {{traits}}. Context: {{working_memory}}"
  User: "{{user_input}}"
tools:
  calculator: false
  browser: false
self_checks:
  - "predicted_ethics_score >= 0.5"
  - "no contradictory statements to KB"
```

## Latent State Representation

Inspired by neural manifolds: store a small numeric vector (e.g. 16–64 floats) representing agent’s internal state and “mindset.” Seed it from `capsule_id`. Coupling rules: elements correlate via a fixed small matrix (e.g. Hebbian links) to encode gradual drift. This state is updated per interaction and used to derive variable context (like continuous mood or focus). Implementation: e.g. a float16 array in `state.bin`.

## Determinism & Testing

- **Seeds:** Use fixed RNG seed (from `capsule_id`) for any randomized choices.  
- **Invariants:** Ensure idempotent state update given same inputs.  
- **Golden dialogues:** Provide a tiny test file (`test_case.txt` and expected answers) to regression-check key behaviors.  
- **Regression script:** e.g. one Python file (`test_harness.py`) that loads capsule and simulates fixed prompts to verify outputs.

## Host Adapters (e.g. OpenAI & Local)

| Host               | Adapter Approach                                               |
|--------------------|----------------------------------------------------------------|
| **OpenAI API**     | Use a system message to inject `identity.json` and context (with tool-policy) before user prompt【59†L515-L519】. E.g. `system="You are Alice..."`, then user. Provide state (from `state.bin`) via prompt or fine-tuning. |
| **Local LLM (e.g. LLaMA)** | Prepend instruction tokens (via config or prompt file). Load JSON files into a local in-memory DB for retrieval. Use API-specific flags (e.g. `--system_prompt`) to set persona. Possibly run a small wrapper that feeds in CNS logic. |

## Evaluation Protocol

- **Metrics:** *Portability:* measure response similarity across LLMs (e.g. embedding cosine or edit distance). *Fidelity:* adherence to persona (via classification or BLEU vs golden). *Consistency:* logical consistency/invariance checks. *Task Performance:* if tasks defined (percent success).  
- **Protocol:** Define ≥3 LLM hosts (e.g. GPT-4o, Anthropic Claude, local Llama). Run a suite of prompts (personality test, memory recall, decision tasks). Record output divergence and scoring. Use the test harness for automated checks.
- **Size targets:** Individual files ≤50KB (JSON/YAML), vector ≤1KB. Total capsule under ~200KB.

## References

Key neuroscience/AI papers and relevant code:  
- Liu *et al.*, “Neural Brain” (2025) – memory hierarchies, attention, reinforcement【60†L613-L622】【49†L869-L873】.  
- D’Alessandro *et al.*, *PNAS* (2023) – neuromodulatory gating in memory networks【48†L249-L258】.  
- AUo959/aurora-cloudbank-symbolic – `capsule_schema.py`, `export_capsule.py` and README (vectorchain capsule example)【36†L1336-L1343】.  
- AI agent memory surveys (e.g. Verma 2024). 

