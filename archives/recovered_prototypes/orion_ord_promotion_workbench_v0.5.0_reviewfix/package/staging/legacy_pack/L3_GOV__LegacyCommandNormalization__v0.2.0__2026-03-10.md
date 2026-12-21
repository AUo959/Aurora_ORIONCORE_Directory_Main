# L3_GOV__LegacyCommandNormalization__v0.2.0__2026-03-10.md

Status: promotion_candidate  
Anchor: EOS_SEED_ORION  
Ethics: Picard_Delta_3

## Purpose

Normalize recovered legacy commands so they can be referenced without violating current execution safeguards.

## Canon-safe mapping

| Legacy form | Legacy intent | Current staging interpretation | Execution status |
|---|---|---|---|
| `999` | Optimal next action pulse | Historical shorthand only | **Non-executable** unless wrapped in current command format |
| `PRE-999` | Reflex drift/anchor check before action | Preserve as diagnostic concept | **Executable only if implemented by current runtime** |
| `+999//.` | Safest optimal path / best-next-action execution | Current canonicalized form for staging references | Executable when supported by active runtime |
| `+005//.` | Implement suggestions in most logical order | Canonical current command | Executable when supported by active runtime |
| `REM//` | Reminder / memory-adjacent intent in recovered note | Keep as historical alias only | Non-executable until explicitly defined |
| `SUP` | Support / status / uplift intent | Historical alias only | Non-executable until explicitly defined |
| `T1` | Replay bundle or state export concept | Treat as archival/export namespace, not command | Non-executable by default |

## Rules

1. Only treat a command as executable when it uses the current command convention and ends with `//.`
2. Bare recovered commands are preserved for provenance, documentation, and migration only.
3. `PRE-999` is conceptually valuable because it separates **diagnostic validation** from **action execution**.
4. The migrated equivalent of old `999` should route through explicit validation checks before any action layer is invoked.

## Recommendation

Keep `999` in docs as historical vocabulary, but only implement `+999//.` in live systems.

---
Built for consistency, clarity, and care.
