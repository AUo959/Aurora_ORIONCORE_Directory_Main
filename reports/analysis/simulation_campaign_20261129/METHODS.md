# Exploratory GUMAS campaign — 2026-11-29

Status: non-canon development observations. No production engine edits, live
L1 activation, training, canon promotion, or accepted evidence replacement.

## Frozen sources

- CloudBank `392443885778d815a13699728fa6c68ecb11f6a0` (boarding merge #1749).
- CanonRec `dc629a566b2f42fa1c652140b9eef72a4fb0d58a`, the runtime's required
  source-set revision, rather than current CanonRec main.
- Root report base `8b8c2e39b7d56f4da909df962a509cf0e872c196`.
- Python 3.12 from the existing workspace environment; no packages installed.
- Existing control authority checked for 2026-11-29; current chat additionally
  authorizes the bounded exploratory batch. See `results/authorization.json`.

All runs invoke the unchanged Phase-9 `execute_macrostep`, including its input,
state and checkpoint validators. Phase 8 alone selects terminal outcomes. The
observer has a 2,200-step refusal bound and writes only this campaign's files.
It streams observations instead of retaining complete Phase-10 packet chains.
Network and wall time do not enter the engine transitions. Wall time is recorded
separately as execution metadata and is not a controlled performance benchmark.

## Cases

1. `control`: accepted equal-fleet inputs, independently rerun.
2. `control_replay`: another independent execution of identical inputs.
3. `class_substitution`: the existing Control-B input derivation replaces one
   Peregrine with one Bastion on **each** side, preserving 19 vessels per side.
4. `polity_substitution`: existing Control-C derivation changes both sides'
   authority from Galactic Union to Union Naval Forces, keeping hardware fixed.
5. `seed_42`: control inputs with only numeric `seed_u64` set to 42; T0, movement
   state and context rebuilt through the existing constructors.
6. `seed_1337`: same intervention with numeric seed 1337.
7. `velar_record`: existing exploratory Union-vs-Velar scenario, draft fleet and
   authored doctrine record.
8. `velar_derived`: same scenario with the supported `rebel=derived` doctrine
   override; fleet is unchanged.

The seed interventions are outside the formal Phase-11 allowed-delta matrix.
They are separately authorized exploratory cases, not Controls A/B/C. All eight
outputs are labeled exploratory, even where inputs come from accepted controls.
Velar hulls and some doctrine values remain DRAFT. No simulation outcome is
promoted to a historical canon event.

The campaign has seven unique configurations plus an exact replay. It does not
estimate outcome probabilities, establish balance, or calibrate physical truth.
Class and polity contrasts each have one execution. Do not interpret differing
outcomes as statistically established effects.

## Measurements and retained data

Each case retains resolved `inputs.json`, compressed step trace, final state,
gzip-compressed final checkpoint, first-fire examples and a summary. Checkpoint
compression preserves the original JSON bytes and keeps files below the root
repository's per-file size gate. Traces include original
ledger entries, state hashes, contact and shot counts, boarding receipts,
disposition changes and Phase-8 resolution states. They are sufficient to audit
the reported metrics and rerun the engine from retained inputs; they are not a
complete Phase-10 reporter input/export bundle.

- First contact/fire: earliest receipt containing a contact/weapon attempt.
- Active-combat interval: terminal elapsed time minus first weapon-attempt time;
  this includes quiet intervals and does not assert continuous firing.
- Boarding transit: recorded distance and the current 8 km/s model; reported
  arrival time comes from actual receipts, including macrostep rounding.
- Final losses: disposition counts, separate from damage-state labels.
- Trace metrics are independently recomputed by `analyze_campaign.py`.
- Every ledger-entry seal, chain linkage, final-state seal and file inventory
  is checked. Replay compares decoded trace bytes, not gzip container metadata.
- Baseline comparison checks the committed accepted Run-0 final-state hash,
  ledger-chain hash and terminal outcome. Formal Phase-10 export identity and
  complete Phase-11 control acceptance are not re-certified by this observer.

An initial scheduling overlap affected an unfinished class case. Both affected
workers were stopped; partial artifacts were quarantined locally and excluded.
The accepted class result is a clean restart from T0. See `scheduling_note.json`.

## Reproduction

Create clean detached checkouts at the source revisions above. From a shell
with the required Python version, set paths to those checkouts and a fresh output
directory, then invoke the retained harness:

```bash
export GUMAS_CLOUDBANK_ROOT=/path/to/pinned-cloudbank
export GUMAS_CANONREC_ROOT=/path/to/pinned-canonrec
export GUMAS_CAMPAIGN_OUT=/path/to/fresh-campaign-output
export PYTHONHASHSEED=0
export PYTHONDONTWRITEBYTECODE=1
python /path/to/this/report/run_campaign.py
python /path/to/this/report/analyze_campaign.py
```

Run each case once per output directory; never run two workers against the same
case directory. `run_campaign.py` takes optional case names for disjoint batches.
The analyzer exits nonzero on a validation or repeatability mismatch. Inspect
`failures` and the case inventory as well: a partial batch is not eight successes.
