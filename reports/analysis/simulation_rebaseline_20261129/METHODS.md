# Re-baseline methods

CloudBank: `cc65c919a181077c5e71d8f645d0b4b29dbc808f`.
CanonRec: `dc629a566b2f42fa1c652140b9eef72a4fb0d58a`.
Python: existing 3.12.13 environment; no package installation.

The eight cases and intervention definitions are the same as the
[original campaign](../simulation_campaign_20261129/METHODS.md). We independently
run control, exact replay, class substitution, polity substitution, numeric seeds
42 and 1337, and the existing draft Velar scenario with record/derived doctrine.
Seven unique configurations plus a replay are not an outcome probability sample.

The original `39244388` corpus remains unchanged. The new engine includes
Phase-6 v1.3.0 thermal limits and Phase-7 v1.2.0 shield regeneration. It also has
the documentation-only commander-model proposal; that proposal is not executable
policy v2. All engine, calibration and canon sources remain unchanged by Codex.

`run_campaign.py` invokes the original engine transition API with its existing
state, input and checkpoint validation and the existing authority preflight.
Current-chat user authorization covers this bounded exploratory re-baseline.
No accepted control evidence is replaced. The 2,200-step observer refusal bound
does not select an outcome; Phase 8 remains the termination authority.

The observer adds per-attempt fired/hit/effect/rejection fields, per-vessel
shield/armor/hull/disposition observations, and shield-regeneration receipts to
the original ledger, boarding and resolution trace. These additions do not feed
back into the engine. Each case has an exclusive output directory. Two processes
handle disjoint case sets; no output directories overlap.

`analyze_campaign.py` recomputes ledger-entry seals, continuity, final-state seals,
trace/summary parity, decoded replay identity and the committed accepted baseline
comparison. `analyze_details.py` separately derives fired salvos, effective hits,
thermal/resource rejections, regeneration, targeting concentration, first-hit
latencies and friendly firing during insertion. No Phase-10 export or complete
Phase-11 certification is claimed by these observers.

First delivered hit means a fired attempt with `hit=true` and positive delivered
effect. Out of action means the first destroyed or disabled disposition. The
reported median is conditional on going out of action; hit survivors are retained
as right-censored subjects. Roles/classes are recorded per hull. The capital and
flagship interpretation must use those rows, not relabel the all-hull median.

Friendly firing during insertion means a fired salvo against an in-flight
boarding objective by a shooter on the boarding team's side on a strictly later
step than launch. It is an observed uncoordinated weapon release, not proof of
injury to boarders, which the engine does not model.

The numerical seed interventions change only `baseline.determinism.seed_u64`,
then rebuild T0, initial state and run context with existing constructors. They
are exploratory, outside the formal controls' allowed input-delta matrix.

Across engine revisions, shot draws change because `_child_draw` includes the
Phase-6 source hash. Before/after results therefore include both new mechanisms
and changed deterministic draws; matched numeric seeds alone do not isolate a
causal treatment effect. Numeric coefficients are scenario-local assumptions.

## Reproduce

Use fresh, clean checkouts at the revisions above and an empty output directory:

```bash
export GUMAS_CLOUDBANK_ROOT=/path/to/cc65c919-cloudbank
export GUMAS_CANONREC_ROOT=/path/to/dc629a56-canonrec
export GUMAS_CAMPAIGN_OUT=/path/to/fresh-results
export PYTHONHASHSEED=0
export PYTHONDONTWRITEBYTECODE=1
python /path/to/this/report/run_campaign.py
python /path/to/this/report/analyze_campaign.py
python /path/to/this/report/analyze_details.py
python /path/to/this/report/verify_audit.py
```

The runner refuses existing case directories and returns nonzero on a case
failure. Inspect the expected eight-case inventory and failures as well as the
analyzer assertions. Checkpoints are gzip-compressed without changing decoded
JSON bytes to satisfy the root file-size gate. The file manifest records shipped
artifact hashes; decoded trace identities exclude gzip header metadata.
