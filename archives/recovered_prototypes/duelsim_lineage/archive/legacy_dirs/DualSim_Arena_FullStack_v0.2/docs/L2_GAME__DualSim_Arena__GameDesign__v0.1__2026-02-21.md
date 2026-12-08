# L2 Game Design: DualSim Arena (v0.1)

**Purpose:** Turn the DualSim duel engine into a “video game” that can be played *inside* a ChatGPT Project space, where the **players are model instances** and the “screen” is structured narrative + quantitative telemetry.

This is an L2 (Galactic Union + Research Simulation Layer) artifact. It is explicitly framed as a training/analysis sim. It must not be treated as L1 physical history.

## Boot Receipts (Invariants)
- **Anchor Seed:** EOS_SEED_ORION  
- **Ethics Protocol:** Picard_Delta_3  
- **Layer:** L2 (simulation) with L3 (governance/audit) overlays

## The Core Idea
DualSim Arena is a text-first competitive tactics game wrapped around a Monte Carlo (MC) duel simulator.

Each “match” is resolved by the engine (numeric truth), and then rendered into a coherent scene (narrative truth) using the engine’s per-exchange descriptions and logged rolls. Players make strategic choices that change the inputs (weapon, style, training, environment, risk posture), not the outputs.

### What makes it a “video game” in a chat window?
- **Rules:** hard constraints + explicit turn phases  
- **UI (User Interface):** standardized state blocks, minimap-like summaries, tooltips (inline), post-fight stat sheets  
- **Progression:** campaigns, rosters, injuries, reputation, unlocks  
- **Feedback loop:** telemetry + “coach notes” that explain why outcomes happened

## Play Modes
### Mode A — Single Chat, Multi-Role
One chat thread runs the game. The Host (Game Master) controls engine execution, keeps state, and prompts each Player role in turn.

Pros: simplest, immediate.  
Cons: secrets are difficult; tends to become “one brain wearing hats.”

### Mode B — Distributed Players (recommended)
- One Host chat runs the engine and publishes **Public State**.
- Each Player is a separate model instance (separate chat or custom GPT) receiving:
  - Public State (same for everyone)
  - Private Packet (only that player sees)
- Players send back **Action Orders** that the Host resolves.

Pros: genuine multi-agent play, better emergent strategy.  
Cons: requires discipline in packet passing.

## Game Loop (One Match)
1. **Briefing Phase** (public): arena, era, termination rule, scouting notes.
2. **Loadout Phase** (player choice): weapon, style, stance doctrine.
3. **Resolution Phase** (engine): run MC for forecast, then sample a single “canon duel” with exchange log.
4. **Render Phase** (narrative): scene text stitched from exchange descriptions + brief tactical commentary.
5. **After-Action Phase** (telemetry): wounds, stamina, exchanges, winner, termination cause.
6. **Between-Match Phase** (campaign): training, recovery, politics/reputation, recruitment.

## Core Mechanics Mapped to Engine Inputs
DualSim engine (v1.0.3) exposes (at minimum):
- **FencerProfile:** name, weapon, style, skill, fitness, reach, experience
- **DuelConditions:** era, termination rule, max exchanges, lighting, terrain, seconds present

In Arena, players influence these via:
- **Roster building:** choose baseline stats and archetypes.
- **Training:** allocate “ticks” to skill vs. fitness vs. experience (reach rarely changes).
- **Doctrine:** a named risk posture that maps to parameter nudges (see Doctrine Cards below).
- **Venue manipulation:** legal changes to lighting/terrain, choosing era/termination in tournaments.

## Doctrine Cards (Analytics Sidecar)
The Perplexity charts are useful as *heuristic doctrine cards*, but they are not engine-derived unless explicitly calibrated.

We treat them as:
- **UI aids** (how we explain playstyles)
- **Balancing hypotheses** (what to test next)
- **Non-canon** until validated by engine runs

Example: “HIST_FENCE_CORE_v0.1” doctrine vector can become a selectable doctrine card that applies small, explicit modifiers to training priorities and environment preferences.

## Campaign Wrapper
### Setting
**Orion Station—Deck 1—The Observatory** runs “DualSim Arena” as a training and analysis module: historical fencing doctrine, tactical decision under fatigue, and ethics-adjacent governance of competitive systems.

### Structure
A campaign is a season of bouts across eras:
- **Classical Honor Circuit** (small swords, seconds, strict codes)
- **Battlefield Skirmish Trials** (saber/broadsword, rough terrain, bad light)
- **Duello Underground** (unofficial bouts, uncertain termination conditions)

### Progression
- Fighters gain **experience** and occasionally **skill** (slow), but injuries and fatigue constrain optimization.
- Reputation unlocks tournaments, sponsors, and rare styles.

## Output Format (Player-Facing “HUD”)
Every Host update must include:
- **Public State Block** (machine-readable-ish)
- **Narrative Scene** (human-readable)
- **Telemetry Footer** (numbers that match the engine)

Example (sketch):

```
[STATE]
match_id: ACR-07
era: MODERN_DUEL
termination: FIRST_BLOOD
lighting: 0.85
terrain: 0.95
forecast_winprob: {A:0.61, B:0.39}
forecast_endings: {A_win:0.58, B_win:0.36, draw:0.06}

[NARRATIVE]
... (exchange descriptions stitched) ...

[TELEMETRY]
winner: A
exchanges: 14
wounds: A[minor forearm], B[moderate shoulder]
final_stamina: A=0.44, B=0.12
termination_reason: "first blood"
seed: 19388411
```

## Determinism and Auditability
- Every duel must record a **seed**.
- The Host must log: inputs, forecast summary, final result.
- Narrative is *constrained* to what the engine log supports; embellishment is allowed only for sensory detail that does not contradict telemetry.

## Ethics / Governance Hooks (L3)
- **Anti-obfuscation:** numeric truth must remain visible.
- **Consent + privacy:** if any real person data is introduced, it must be scrubbed or fictionalized.
- **Layer separation:** game events are L2-only; they are not L1 history.

## Integration Notes
This game is an integration wrapper around:
- `core/duel_sim.py` (engine)
- `core/historical_presets.py` (scenario library)
- `analytics/` (doctrine cards and charts)

The wrapper should be its own module folder so the engine remains reusable.

---

Built for consistency, clarity, and care.
