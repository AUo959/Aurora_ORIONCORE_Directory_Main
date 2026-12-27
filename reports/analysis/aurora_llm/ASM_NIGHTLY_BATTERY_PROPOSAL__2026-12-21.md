# ASM nightly battery proposal (2026-12-21)

Queue item: `aurora-llm-asm-nightly-battery` (plan step D, `asm_run4/ASM_RUN4_FOLLOWUP_PLAN__2026-12-14.md`). Layer: L2 only. Authority: simulation. Authorizes nothing: installing the job on the Mac is the owner's decision, and no training is authorized.

## What it does

Each night, `GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/asm_nightly_battery.py` runs the GUMAS engine on fresh world seeds and writes into the TR-10 data home, outside Git:

```
~/dev/aurora-asm-data/battery/<YYYY-MM-DD>/
  world_turns.jsonl      one engine-only record per turn: state before, intervention, state delta, event labels
  event_odds.jsonl       replicate-rollout event probabilities per turn (asm_event_odds.py, 32 replicates)
  battery_manifest.json  hashes, counts, seeds, families, grid hash, source revision, host
```

- **Engine only.** No QSFE and no beliefs: from run 4 on the learner reads neither (RULING-2026-12-13-AURORA-LLM-LAYERS).
- **Fresh seeds every night.** Night N (days since 2026-12-22) uses world seeds 100000 + 10N to 100000 + 10N + 9. No two nights share a seed, and every sealed grid uses seeds below 100000.
- **Training families only.** The 11 asm-002d training families. The asm-002d validation and test families and the asm-002e families are refused in code, so the battery never spends a family that a gate needs fresh.
- **Never overwrites.** A night that already exists is refused, and a data home inside the repository is refused.
- **Nothing reaches Git by itself.** The job commits nothing. A later session can commit manifests if wanted.

## Cloud dry run (Linux x86_64, 2026-12-21)

| Run | Records | Time | Result |
| --- | --- | --- | --- |
| All 11 families, 1 seed, 32 replicates | 220 world turns, 220 odds records | 86 s | manifest written |
| 2 families, 1 seed, 8 replicates, twice into separate homes | 40 + 40 | 4 s each | identical hashes (`00a621da…`, `45805f3b…`) |
| Same night again | — | — | refused: night already exists |
| Data home inside the repository | — | — | refused (TR-10) |

At the default 10 seeds a night, that is 2,200 turns and about 15 minutes on one cloud core.

## Schedule proposal (not installed)

`tools/launchd/com.aurora.asm-nightly-battery.plist.template`: a user LaunchAgent at 02:30 local, low IO priority, nice 10, logs under the data home. To install it, the owner would:

1. Copy the template to `~/Library/LaunchAgents/com.aurora.asm-nightly-battery.plist` and replace `__REPO__`, `__PYTHON__` and `__DATA_HOME__`.
2. Run `launchctl bootstrap gui/$(id -u) ~/Library/LaunchAgents/com.aurora.asm-nightly-battery.plist`.
3. To stop it: `launchctl bootout gui/$(id -u)/com.aurora.asm-nightly-battery`.

The checkout it points at should stay clean and pinned; each manifest records `generator_paths_clean` and the source revision, so a night run from a dirty tree is visible.

## Open choices for later

- Seeds per night (10) and replicates (32) are defaults, chosen to finish well before morning; both are flags.
- Using battery output in a training run needs its own predeclaration and go, like every run.
