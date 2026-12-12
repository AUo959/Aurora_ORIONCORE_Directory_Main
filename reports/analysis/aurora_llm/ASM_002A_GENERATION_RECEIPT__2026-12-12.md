# ASM-002A generation receipt (4 scenario families, G1, G1.5 and baseline report)

Station assignment: Emily Roberts (ORION.ENTITY.0013) via OPPY (ORION.ENTITY.0045)

- Queue items: `aurora-llm-asm-002a-scenario-families` (TR-08), `aurora-llm-asm-007-eval-harness` (TR-11), `aurora-llm-asm-g2-dataset-seal` (TR-07, TR-09)
- Recorded: 2026-12-12, Claude Code (project thread "Get the Aurora LLM ready to train")
- Machine-readable (this directory, `asm_002a/`): `generation_receipt.json`, `dataset_manifest.json`, `teacher_sufficiency_report.json`, `splits.json`, `baseline_report.json`
- Source revisions: root `1348305416dca4dd16493ab08609225b4ba158cf` (generator paths clean), CloudBank `33b781029be0aa300065d9befb6940d83b4606b5` (registry pin), QSFE 1.1.0
- Training: none. `first_slice.model_training_authorized` stays `false`.

## 1. Scenario families (TR-08)

`GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/asm_scenario_families.py` (compiler `asm-002a-family-compiler/0.1.0`)
compiles three cards of the root L2 seed catalog (`catalog/l2_scenario_seed_catalog.json`) into
transforms of the canonical GUMAS initial state. Each card's six numeric knobs get a position
from 0 (left end of the knob) to 1 (right end), read from the card's prose.

**Label: `generator_choice_not_canon`.** The knob positions and the coefficients that turn them
into state changes are generator choices made for dataset diversity. They state nothing about
canon, they are not ACE determinations, and the catalog itself is `not_promoted_to_CanonRec`.

| Family | Card | Scarcity | Institution | Power | Transparency | Mobility | Norms | Split |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `gumas_canonical_v1` | (canonical scenario, unchanged) | — | — | — | — | — | — | train |
| `l2.scn-0805.ship-must-survive` | SCN-0805 | 0.90 | 0.60 | 0.35 | 0.50 | 0.10 | 0.75 | train |
| `l2.scn-0903.war-nobody-names` | SCN-0903 | 0.60 | 0.40 | 0.85 | 0.20 | 0.75 | 0.65 | validation |
| `l2.scn-0307.synthetic-personhood` | SCN-0307 | 0.60 | 0.85 | 0.25 | 0.75 | 0.25 | 0.90 | test |

The seventh knob, "Dominant solver", has no numeric GUMAS counterpart and is recorded as
unsupported in every family record. Each family record (card id, knob text, positions,
coefficients, compiler version) enters the stream `config_hash`. ASM-001 streams carry no
family record, so their config and grid hashes are unchanged (checked by test).

## 2. Grid and results

Grid: 4 families × 2 world seeds (42, 1042) × 2 epistemic seeds (2201, 2202) × 3 masks, 20 turns,
mediation intervention at turn 5. That is 48 streams and 960 turn records with paired traces.

| Check | Result |
| --- | --- |
| Episodes and traces schema-valid (v2) | 960 / 960 each |
| Replay | 48 / 48 streams `byte_stable` |
| Semantic validator (`tools/asm_episode_validator.py`) | 0 rejections |
| G0 | passed |
| **G1 generator reproducibility** | **passed** |
| **G1.5 teacher sufficiency** | **passed** |
| Split leakage check (spec section 13) | **passed**: no world-transition signature shared across splits |
| **G2 dataset integrity** | **passed**: leakage check passed, hashes recorded, disclosure and license review confirmed by the owner (section 5). Manifest `status: frozen` |
| Counterfactual pairs | 8 / 8 (family × world seed) diverge first at turn 5, the intervention turn |

### G1.5 detail (thresholds predeclared before ASM-001 and unchanged)

| Measure | ASM-001 | ASM-002A | Threshold | Status |
| --- | --- | --- | --- | --- |
| Event information, conditional on previous turn (bits/atom) | 0.4711 | 0.4547 (joint 0.4938; 21 types, 3360 atoms) | ≥ 0.05 | passed |
| Trajectory spread (peak) | 0.0210 | 0.1169 at turn 10 (minimum 0.0887) | ≥ 0.02 | passed |
| Effective scenario families | 1 | 4 | ≥ 2 | passed |

The spread now clears its bar on every turn, by more than four times, rather than marginally from turn 13.

### Epistemic targets

- `all.belief_mean_delta` ranges from -0.0696 to 0.0232.
- Tier-1 forecast probability ranges from 0.66 to 0.7101 with 187 distinct values (55 in ASM-001).
  The tier-saturation item stays open and off the critical path; run 1 uses the minimum targets.

## 3. Baseline report (TR-11)

`tools/asm_eval_harness.py` (harness 0.1.1, metrics `asm-eval-metrics/0.1.1`) verifies the episode
shard and the split file against the manifest hashes, fits the trivial baselines on the train split only, and scores
the held-out splits. G3 thresholds are predeclared in the harness, before any model exists:

- state MAE at least 5% (relative) below the best baseline,
- event micro-F1 at least 0.02 (absolute) above the best baseline,
- invalid transition rate at most 1% (a prediction that cannot be applied, removes an existing
  numeric leaf or makes one non-numeric is invalid),

all measured on the held-out **test** family. Probability targets are scored and reported.

Test split (family `l2.scn-0307.synthetic-personhood`, 240 records):

| Baseline | State MAE | Categorical acc. | Event micro-F1 | Belief MAE | Probability MAE | Invalid |
| --- | --- | --- | --- | --- | --- | --- |
| no_change | 0.01799 | 0.9093 | 0.000 | 0.01351 | 0.3333 | 0 |
| empirical_frequency | 0.01339 | 0.9093 | **0.7988** | 0.00900 | 0.0075 | 0 |
| persistence (previous turn's targets) | **0.00781** | 0.9093 | 0.7228 | 0.00127 | 0.0174 | 0 |

So run 1 must reach a test state MAE of at most 0.00742 and an event micro-F1 of at least 0.8188
to pass G3. The persistence baseline is the strongest on state, which makes the bar honest: a model
has to learn the dynamics, not just repeat the last step. Validation-split numbers are in
`baseline_report.json`. G3 is `not_run` until a candidate's predictions are scored.

## 4. Where the data is

The shards are internal and stay out of Git (TR-10: owner chose the Mac). Hashes were verified on the Mac after copy.

| Shard | sha256 | Records |
| --- | --- | --- |
| `~/dev/aurora-asm-data/asm-002a/0.1.0/episodes.jsonl` | `30481a5b6cd92a2cc65735ab3c0b4717cea27a0c184d73063fc6cdc0565f5d6a` | 960 |
| `~/dev/aurora-asm-data/asm-002a/0.1.0/traces.jsonl` | `83682192a5ffd985c9aab381c3d3c8086106dcaf0003376d947eb90375383dcb` | 960 |
| `~/dev/aurora-asm-data/asm-002a/0.1.0/splits.json` (also committed here) | `027831e3f5320873984e5f445a2e95a2139299a43ed846cb4a7dccad099df8e2` | 4 families |

## 5. Disclosure and license review (input to G2)

Spec section 14 requires a recorded disclosure and license review before G2 can pass. The facts are
in `ASM_002A_DISCLOSURE_REVIEW__2026-12-12.md`. All three cards are setting-neutral abstractions
of third-party fiction, so the conclusion went to the owner. Travis confirmed it for internal
training on 2026-12-12 (RULING-2026-12-12-ASM-002A-LICENSE). The generator was then re-run with
`--licenses-ref` pointing at the review, which sealed the manifest (`status: frozen`). Record
content changed only in the root revision field: stream digests, grid hash and every metric above
are the same as on the unsealed run.

## 6. What this moves

| Gate | Before | Now |
| --- | --- | --- |
| TR-07 G1.5 passed on the training dataset | partial | met |
| TR-08 two or more effective families | missing | met (4) |
| TR-09 sealed dataset (G2) | missing | met: G2 passed, manifest frozen |
| TR-11 eval harness with predeclared G3 | missing | met |

Next: TR-12, the run-1 package (serializer, training config, provenance template, host and cost), then TR-13, the go request.

## 7. Reproduce

```
PYTHONPATH=GUMAS_SIM_2.5/FORGE__GUMAS_v3.0__2026-02-19:GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS \
  python3 GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/asm_001_generator.py --grid asm-002a \
  --cloudbank <CloudBank checkout at 33b78102> --created-at 2026-12-12T00:00:00Z \
  --licenses-ref reports/analysis/aurora_llm/ASM_002A_DISCLOSURE_REVIEW__2026-12-12.md --out <dir outside Git>
python3 tools/asm_eval_harness.py --manifest <dir>/dataset_manifest.json --episodes <dir>/episodes.jsonl \
  --splits <dir>/splits.json --out <dir>/baseline_report.json
```
