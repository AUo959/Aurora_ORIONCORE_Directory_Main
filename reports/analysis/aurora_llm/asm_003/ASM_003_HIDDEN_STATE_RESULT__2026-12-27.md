# ASM-003: sealed data, and what hiding part of the state costs

| Field | Value |
| --- | --- |
| Date | 2026-12-27 |
| Queue item | `aurora-llm-asm-003-generate-and-measure` |
| Design | [ASM_003_VARIED_WORLDS_DESIGN__2026-12-27.md](ASM_003_VARIED_WORLDS_DESIGN__2026-12-27.md) |
| Ruling | RULING-2026-12-27-ASM-003-LICENSE (generate, seal and measure for internal use) |
| Layer | L2 (GUMAS) only. Start worlds and interventions are generator choices, not canon |
| Training | None. No validation or test stream was read for a measurement |

## 1. Result

Hiding part of the state costs the untrained tables a lot, but little of that loss looks recoverable from what stays visible. The case for training another state model on asm-003 is weak.

1. With every faction hidden, the one-step state error rises from 0.0037 to 0.0716, about 19 times. With every second faction hidden it rises to 0.0351, about 10 times. With conflicts hidden it rises to 0.0047 at turn 1 and from 0.0039 to 0.0126 at turn 11.
2. What is lost is mostly random. Someone who knew all six drawn knobs exactly would still have a faction error of 0.0702 at the start, against 0.0750 without them: 6% better. The rest is per-faction jitter that no visible field carries at the start.
3. Even that small part is a property of our generator (a knob moves every faction by the same amount), not of GUMAS. A plain average over the visible factions already finds most of it.
4. Event odds lose little when every second faction or all conflicts are hidden, except conflicts at turn 1. They lose more when all factions are hidden.

## 2. Sealed dataset

| Item | Value |
| --- | --- |
| Dataset | `asm.dataset.asm-003` 0.1.0: 900 streams, 18,000 episodes |
| Generated at | ORIONCORE `6b62a4a8`, CloudBank `f5ea15bc` |
| Gates | G0, G1, G1.5 and G2 passed |
| Leakage | Passed: 900 different start worlds, none shared between splits, no shared trajectory |
| Interventions | 450 streams have one. In all 450 the world departs from the same world without it |
| `episodes.jsonl` | `e37d30f8626b0ac9bf97e61c22ea47b0dc356516e71d95330269d5a8eb2f948f` |
| `traces.jsonl` | `4c2870a19e3dfb89a8598bec7f4584bf039c50014f6ea6eb04f54c7b7e8e85c0` |
| `splits.json` | `f5a5782512ad7fe9661b1da1cc76fe9315dda8dc677098e1a28e3178be1d6bc2` |
| `event_odds.jsonl` | `6ebb8f496193de8c886ff274e33ec02eacf2e0a56e1ffecbe0d4003e0d8ae0d4` |
| `rollout_branches.jsonl` (validation and test) | `a4d2d21370820d0d228612049121aab7e8ae80e2c3e939ffc1c607fbd6c1001f` |
| `counterfactual_states.jsonl` (validation and test) | `a8a61e76c584ca9b778d47268297165bb30fbf15133c4337188a501f7863a7f0` |
| Storage | Owner's Mac, xz-compressed and outside Git (TR-10). The shard hashes were checked there after decompression |

The wide test (100 streams, jitter 0.25) shares the `test` split. Its family ids start with `l2.drawn.j25`.

## 3. How it was measured

`tools/asm_hidden_state_check.py` reads the 600 training streams only. It cuts them into two halves, takes every statistic from one half, scores it on the other, and averages both ways. The full numbers are in [hidden_state.json](hidden_state.json).

### Table error over the whole state

Mean absolute error. A hidden field is guessed at its median for that turn.

| From turn, steps ahead | Nothing hidden | Conflicts hidden | Every second faction hidden | All factions hidden |
| --- | --- | --- | --- | --- |
| 1, 1 step | 0.0037 | 0.0047 | 0.0351 | 0.0716 |
| 1, 20 steps | 0.0762 | 0.0809 | 0.0928 | 0.1128 |
| 6, 1 step | 0.0034 | 0.0068 | 0.0341 | 0.0702 |
| 6, 10 steps | 0.0374 | 0.0437 | 0.0594 | 0.0857 |
| 11, 1 step | 0.0039 | 0.0126 | 0.0344 | 0.0702 |
| 11, 10 steps | 0.0447 | 0.0691 | 0.0670 | 0.0931 |

### Share of a hidden field's spread that one visible clue explains

The spread is between worlds. The clue is a visible field, an average of visible fields, a conflict phase or an event count, picked on the other half. The last column is the most the knobs could explain at the start.

| Hidden field | Every second faction hidden, turn 1 / 6 / 11 | All factions hidden, turn 1 / 6 / 11 | Knobs known exactly, start |
| --- | --- | --- | --- |
| Economic strength | 0.42 / 0.37 / 0.29 | none / 0.11 / 0.16 | 0.49 |
| Population stability | 0.40 / 0.36 / 0.25 | none / 0.19 / 0.19 | 0.47 |
| Reputation | 0.24 / 0.24 / 0.23 | none / 0.04 / 0.04 | 0.31 |
| Military strength | 0.13 / 0.13 / 0.12 | none / none / none | 0.28 |
| Trust (most faction fields) | 0.00 / 0.05 / 0.10 | none / none / none | 0.05 |

When conflicts are hidden, no clue explains more than 0.4% of any conflict field at any of the three turns.

### Share of the true spread of next-turn event odds that one visible clue explains

| Turn | Nothing hidden | Conflicts hidden | Every second faction hidden | All factions hidden |
| --- | --- | --- | --- | --- |
| 1 | 0.56 | 0.49 | 0.53 | 0.13 |
| 6 | 0.31 | 0.31 | 0.30 | 0.23 |
| 11 | 0.29 | 0.28 | 0.27 | 0.23 |

The design study found that even a perfect forecast from the full state improves the event score by only about 3 to 5% over per-turn averages. Hidden state can only lower that ceiling.

## 4. Limits

- One clue is a floor. A trained model could combine clues and read more from later turns. The knob limit bounds this only at the start.
- The size of the jitter (0.15) is our choice. Less jitter would make hidden fields easier to guess, but by copying our knobs, not by learning GUMAS.
- The error mixes units: a conflict's `turns_active` counts turns, while the other fields run from 0 to 1.
- Treaties and conflicts that appear during a run have no fixed place in the state and are left out.

## 5. Recommendation

Do not train on asm-003 now. Forecast with the GUMAS engine: when the full state is known, 32 copies run 10 turns ahead in about a second. When part is hidden, draw plausible values for it, keep the worlds that match what was seen, and run those ahead. That needs no training and its uncertainty is explicit.

Keep asm-003 sealed as the test bed for that forecaster. This is a recommendation; the choice is the owner's, and any training run still needs its own go.
