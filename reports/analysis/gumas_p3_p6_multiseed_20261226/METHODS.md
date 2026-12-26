# Method: do fidelity packets P3 to P6 change battle outcomes?

Written and committed before the campaign ran. The queue item is `gumas-class-kit-fidelity-packets`.
Results are exploratory, non-canon simulation instances. No runtime, calibration or canon file changes.

## Pins

| Input | Revision |
| --- | --- |
| CloudBank engine and scenarios | `2e7b18fb6ce4177bc937c5dadca23d470b4de4a4` |
| CanonRec | `dc629a566b2f42fa1c652140b9eef72a4fb0d58a` |
| Python | 3.12, `PYTHONHASHSEED=0` |

## Arms

All arms use the committed Judicator Prime scenarios on the P17 geometry. The loyalist side has the
named vessel in every arm, so a win rate away from 50% is not by itself a packet effect.

| Arm | Scenario suffix | Compared with |
| --- | --- | --- |
| `P2_size_tier` | `SIZE_TIER` | none (reference for P3) |
| `P3_point_defense` | `POINT_DEFENSE` | `P2_size_tier` |
| `P4_massed` | `MOUNTS_MASSED` | `P3_point_defense` |
| `P4_split` | `MOUNTS_SPLIT` | `P3_point_defense` |
| `P5_missions` | `BOARDING_MISSIONS` (8 km/s) | `P3_point_defense` |
| `P5_fast` | `BOARDING_MISSIONS_FAST_INSERTION` (assumed 25 km/s) | `P3_point_defense` |
| `P6_logistics` | `LOGISTICS` | `P3_point_defense` |

P4, P5 and P6 are each added to P3 alone. No arm combines them, so interactions are not measured.

## Seeds and pairing

48 seeds per arm, 336 battles. Seed *k* (1 to 48) is the first 8 bytes of
`sha256("GUMAS-P3-P6-MULTISEED-20261226|k")`. Only the run seed changes, before the normal scenario
resolution. All arms share one engine source hash, so the same seed gives the same draw for the same
step, shooter, target and mount. Battles diverge after the first difference, so pairing reduces noise
only partly.

## Outcomes and tests

Three primary outcomes for each of the six comparisons, 18 tests in all:

1. Loyalist victory (`victor_side_id`; a stalemate counts as no victory). Exact McNemar test.
2. Battle length in 10-second macrosteps. Paired sign-flip permutation test on the mean, 100,000 draws.
3. Loss balance: rebel ships out of action minus loyalist ships out of action. Same permutation test.

"Out of action" means destroyed or disabled at the end. Holm correction runs over all 18 tests at 0.05.
A result under the threshold is reported as an effect. Anything else is reported as **not shown**,
with its 95% paired bootstrap interval (10,000 resamples), and never as "no effect". With 48 pairs, a
win-rate shift below roughly 25 to 30 points can be missed.

Secondary outcomes are descriptive and untested: termination mode, losses by side and size tier, shots,
hits, peak shots on one target, mission commits, refusals and endings, transfers and repairs.
There is no early stopping and no added seeds. Any failed battle is reported.

## Speedups

The campaign ran with a helper that only shortens wall time. It compiles unmodified copies of the
Phase-5 geometry and kernel modules, reuses pre-fire motion for identical inputs, and swaps in faster
copy and JSON encoders. Before the campaign, four full battles were run with and without it:
`P4_massed`, `P5_fast` and `P6_logistics` on the frozen baseline seed, and `P4_split` on seed 1. Every
field matched, including the ledger chain, final-state hash and activity counts. That check exposed
the length of one campaign battle (`P4_split`, seed 1, 383 steps) before this plan was committed. No
other campaign result had been seen.

The helper (sha256 `ebcc7b6839d301ea5b7e05af0a180f7a8773cac6f87140a6548686ba303b9e17`) was in the first
commit of the PR and was then left out, because the static checks reject its compile and `marshal`
calls and reproduction does not need it. The runner and analyzer were also split into smaller functions
while the campaign ran, with the declared outcomes and tests unchanged.

## Reproduce

```bash
export GUMAS_CLOUDBANK_ROOT=/path/to/cloudbank GUMAS_CANONREC_ROOT=/path/to/canonrec PYTHONHASHSEED=0
python run_multiseed.py --out battles.jsonl   # about 3 CPU-minutes per battle
python analyze.py battles.jsonl --out summary.json
```
