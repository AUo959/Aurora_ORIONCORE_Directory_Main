# ASM-001 generation receipt (12-episode grid, G1 and G1.5)

Station assignment: Emily Roberts (ORION.ENTITY.0013) via OPPY (ORION.ENTITY.0045)

- Queue items: `aurora-llm-asm-001-generator` (TR-05, TR-06, TR-07), `aurora-llm-asm-canonrec-validator-requirements` (TR-04, root side)
- Recorded: 2026-12-12, Claude Code
- Machine-readable: `asm_001/generation_receipt.json`, `asm_001/dataset_manifest.json`, `asm_001/teacher_sufficiency_report.json` (this directory)
- Source revisions: root `567b13d6825fe94c052eb727119b8c3608437105` (generator paths clean), CloudBank `33b781029be0aa300065d9befb6940d83b4606b5` (registry pin), QSFE 1.1.0
- Training: none. Spec section 16 forbids it here, and `first_slice.model_training_authorized` stays `false`.

## 1. What ran

`GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/asm_001_generator.py` builds the spec section 16 grid on the
ASM-002 adapter and the QSFE bridge:

| Axis | Values |
| --- | --- |
| Scenario | `gumas_canonical_v1`, 20 turns |
| Intervention family | mediation offer at turn 5 (`asm-001.mediation.t05`) |
| Evidence masks | `mask-full`, `mask-factions`, `mask-conflicts-treaties` |
| World seeds | 42, 1042 |
| Epistemic seeds | 2201, 2202 |

That gives 12 governed episodes (streams) and 240 turn records, each with a paired epistemic
trace. Every stream is generated three times on fresh GUMAS and QSFE engines. Two of the runs
classify replay, and the third writes the records.

## 2. Results

| Check | Result |
| --- | --- |
| Episodes schema-valid (v2) | 240 / 240 |
| Traces schema-valid (v2) | 240 / 240 |
| Seed consistency `matched` | 240 / 240 |
| Replay | 12 / 12 streams `byte_stable` |
| Semantic validator (`tools/asm_episode_validator.py`, f4) | 0 rejections on 240 episode/trace pairs and on the teacher report |
| G0 | passed |
| **G1 generator reproducibility** | **passed** |
| **G1.5 teacher sufficiency** | **failed** (scenario diversity only, as the implementation plan expects) |
| G2 | `not_run` (one family; contract `first_slice`, f1) |

### G1.5 detail (thresholds predeclared in the generator before this run)

| Measure | Value | Threshold | Status |
| --- | --- | --- | --- |
| Event information, conditional on previous turn | 0.4711 bits/atom (joint 0.5211; 21 event types, 840 atoms) | ≥ 0.05 | passed |
| Trajectory spread (peak, mean macro-field range across unique world streams) | 0.0210 at turn 17 | ≥ 0.02 | passed, **marginal** |
| Effective scenario families | 1 | ≥ 2 | **failed** |

Masks and epistemic seeds do not change the world, so the world measures use the two unique
world trajectories. The spread clears its bar by 0.001 and only from turn 13 on. With two world
seeds that is thin evidence, and ASM-002A should widen it.

### Epistemic targets

- `all.belief_mean_delta` ranges from -0.0696 to 0.0091 across the grid.
- Tier-1 forecast probability ranges from 0.66 to 0.7101, with 55 distinct values over 240 records.
  The saturation in bridge finding F1 is partial, not total. Run 1 still uses the minimum targets only.

## 3. Where the data is

The shards are internal (`restricted_simulation`) and stay out of Git (TR-10: owner chose the Mac):

| Shard | sha256 | Records |
| --- | --- | --- |
| `~/dev/aurora-asm-data/asm-001/0.1.0/episodes.jsonl` | `9fdc1a65fecba1eb30d8e430d7ea02767313b00fcc8d1355f1115449c9958e30` | 240 |
| `~/dev/aurora-asm-data/asm-001/0.1.0/traces.jsonl` | `a393058359c2f688e53722396608c26be9d811f060150112dc00d66d25941e93` | 240 |

## 4. What this moves

| Gate | Before | Now |
| --- | --- | --- |
| TR-04 semantic validator | missing | met (root; CanonRec adoption stays under ASM-005) |
| TR-05 ASM-001 generation | partial | met |
| TR-06 G1 | partial | met |
| TR-07 G1.5 report | missing | partial: report exists, gate failed on diversity |

Next on the critical path: TR-08, the ASM-002A scenario-family compiler. TR-11, the eval
harness, can run in parallel.

## 5. Reproduce

```
PYTHONPATH=GUMAS_SIM_2.5/FORGE__GUMAS_v3.0__2026-02-19:GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS \
  python3 GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/asm_001_generator.py \
  --cloudbank <CloudBank checkout at 33b78102> --created-at 2026-12-12T00:00:00Z --out <dir outside Git>
python3 tools/asm_episode_validator.py --episodes <dir>/episodes.jsonl --traces <dir>/traces.jsonl \
  --teacher-report <dir>/teacher_sufficiency_report.json
```

Every record carries the root revision it was generated at (ASM-INV-005), so the shard file
hashes change whenever the root commit changes. The per-stream `stream_digest` values in
`asm_001/generation_receipt.json` leave revisions and timestamps out. They reproduce when the
generator paths and the CloudBank pin are unchanged.
