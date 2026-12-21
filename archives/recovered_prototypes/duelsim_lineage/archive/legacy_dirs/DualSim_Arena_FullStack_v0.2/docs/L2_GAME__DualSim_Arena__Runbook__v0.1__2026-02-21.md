# DualSim Arena Runbook (v0.1)

This runbook is written for a ChatGPT Project space where the Host and Players are model instances.

## Roles
- **HOST_GM:** runs the engine, keeps state, publishes Public State, enforces rules.
- **PLAYER_X:** submits action orders. May be one of several player models.
- **L3_AUDITOR (optional):** reviews logs for drift, unfairness, or hidden rule changes.

## Turn Phases (strict)
1. **HOST: Briefing**
2. **PLAYERS: Action Orders**
3. **HOST: Resolution**
4. **HOST: Render + Telemetry**
5. **HOST: Between-Match Choices**

## Action Order Format (players must comply)
Players submit a single block:

```
[ACTION_ORDER]
match_id: <id>
fencer: <name>
loadout:
  weapon: <WeaponType>
  style: <StyleType>
doctrine: <doctrine_card_id | "none">
intent: <one sentence>
between_match:
  train:
    skill: <0-3>
    fitness: <0-3>
    experience: <0-3>
  recovery: <0-3>
  scouting: <0-3>
notes: <optional>
```

If a field is missing, the Host applies defaults and logs the correction.

## Host Resolution Protocol
For each match:
1. Validate inputs against registries.
2. Run **forecast**: `DuelSimulator.run_monte_carlo(n=...)` and publish win probabilities.
3. Run **canon duel**: `DuelSimulator.run_duel()` (or `_run_single_duel`) and publish exchange log-derived narrative.
4. Update campaign state: injuries, stamina carryover (if used), reputation, unlocks.
5. Append to match log.

## Minimal Engine Coupling
The wrapper should not modify engine code. It should:
- call `make_fencer()` / `make_conditions()` helpers when possible
- treat the engine as an oracle that returns:
  - forecast distribution
  - a single duel’s exchange log + outcomes

## “Video Game Feel” Tricks that Work in Text
- **HUD blocks** (state + telemetry) every turn
- **Tooltips**: define jargon inline once (e.g., “riposte (instant counterattack)”)
- **Animatic pacing**: show 2–4 exchanges in narrative, then compress the rest as a montage, but never hide the numeric totals
- **Progress bars**: stamina as a 0–1 bar
- **Unlock pings**: “NEW STYLE UNLOCKED: FRENCH_CLASSICAL”

## Safety Defaults
- Termination rule must always be declared (or inherited from scenario).
- Fog-of-war is optional; if used, secrets must be logged to the Auditor channel in a privacy-safe way.

---

Built for consistency, clarity, and care.
