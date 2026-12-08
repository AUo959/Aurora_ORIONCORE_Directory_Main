DualSim Arena FullStack v0.2 (2026-02-21)

What this is:
- core/duel_sim.py: the Monte Carlo duel engine.
- core/historical_presets.py: historically sourced fencer presets + scenarios.
- docs/: the chat-native game wrapper (Arena) design + runbook + prompt pack.

Most common "can't find the historical fencers" issue:
- They live in core/historical_presets.py and are exported as FENCERS and SCENARIOS.
- If you copy files into a flat folder instead of keeping /core, you can move historical_presets.py and duel_sim.py to the same directory and import directly.

Canonical imports (if keeping /core as a package-like folder):
- from core.historical_presets import FENCERS, SCENARIOS
- from core.duel_sim import DuelSimulator

Flat imports (if you move both .py files to same folder):
- from historical_presets import FENCERS, SCENARIOS
- from duel_sim import DuelSimulator
