# Agent Capsule Prototype — Seven-File Capsule (v0.1.0)

This bundle contains a **prototype agent capsule**: exactly **7 files** that define a portable character plus a tiny runtime engine.

The design follows the staged “Agent Capsule Architecture” memo and maps core neurology concepts to runnable abstractions:
- **Working memory** = small transient context buffer
- **Long-term memory** = `knowledge.jsonl`
- **Attention** = cheap tag/token overlap retrieval
- **Gating** = tool-policy switches
- **Homeostasis** = self-checks plus bounded state drift

## Capsule (the thing you load)
Folder: `capsule/`

Exactly 7 files:
1. `identity.json` — stable identity, seed, compatibility hints
2. `traits.json` — voice, values, cognitive preferences
3. `knowledge.jsonl` — small long-term memory store (JSON Lines)
4. `cns.yaml` — CNS (Central Nervous System) spec (**stored as JSON, which is valid YAML 1.2**)
5. `state.bin` — 32-dimension float16 latent state vector (operational “quantum-ish” state)
6. `runtime.py` — zero-dependency runner (Python standard library only)
7. `manifest.json` — SHA-256 (Secure Hash Algorithm 256-bit) integrity manifest (trust root; its own hash is tracked by the outer bundle manifest)

## How to run (local)

```bash
cd capsule
python runtime.py validate
python runtime.py compile --query "Draft a loader spec for this capsule."
python runtime.py state --show
python runtime.py state --nudge mood:+0.10
```

## How to load in an LLM (Large Language Model) host
Use the JSON printed by `compile`:
- `system` → system/developer prompt (host-dependent)
- `user` → user message
- `tool_policy` → host-side enforcement (internet off by default)

## Using this in spaces that can’t process ZIP archives
Unzip this bundle locally, then upload only the **7 files** inside `capsule/`.

Built for consistency, clarity, and care.
