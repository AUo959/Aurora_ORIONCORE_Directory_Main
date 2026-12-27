---
name: gumas-simulation-engine
description: Run, benchmark, and export the integrated GUMAS simulation engine (advanced default with legacy fallback) in Aurora workspaces. Use when users ask to run multi-turn simulations, compare seeds, evaluate stability/risk trends, export JSON state artifacts, or debug simulation behavior in GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS.
author: Aurora ORIONCORE
---

# GUMAS Simulation Engine

## Quick Start

Run the bundled runner from the target workspace:

```bash
PYTHONPYCACHEPREFIX=/tmp \
python3 ~/.codex/skills/gumas-simulation-engine/scripts/run_gumas_advanced.py \
  --workspace "$PWD" --turns 20 --seed 42
```

## Workflow

1. Confirm `GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS` exists in the chosen workspace.
2. Run `scripts/run_gumas_advanced.py` with requested turns and seed.
3. Report the engine class used, last-turn summary, and output artifact path.
4. If asked for comparison, rerun with alternate seeds and compare risk/stability trend deltas.
5. If advanced import fails, use the legacy fallback notes in `references/runtime_notes.md`.

## Output Contract

Return:
- Engine mode and class (`GUMASAdvancedEngine` or fallback)
- Turns requested/completed
- Last-turn summary string (or base tick counts in legacy mode)
- Output JSON path and whether export succeeded
- `run_record.json` beside the output: what happened, what decided it and how to replay it

## Telling Aurora

Aurora learns of a run only from a record on main. For a run worth knowing about, commit any engine changes,
add `--publish`, and commit the new folder in `reports/analysis/`. For this runner and `tools/gumas_memory_run.py` it
also holds `run_expectation.json`, what other seeds gave, so Aurora can tell a surprising result from an ordinary one.
`tools/observatory_240_cycle.py` takes the same flag but leaves a record only. Do not publish bulk or training runs.

## Resources

- Runner script: `scripts/run_gumas_advanced.py`
- Runtime notes: `references/runtime_notes.md`

## Workflow Position

- Upstream: direct simulation execution and comparison.
- Downstream: `aurora-narrative-tone-governor` when prose artifacts need governance and `aurora-exec-brief-pipeline` when outputs must become leadership-ready.
- Preset reference: `~/.codex/skills/aurora-governance-orchestrator/references/workflow_presets.md`.
