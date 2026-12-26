# ACE Addendum: Simulation Runs as Field Sources (v0.15, 2026-12-21)

Field completion (v0.14) fills an open field on a committed CanonRec record
only from cited sources. Some open fields have no source at all, for example
G.U.S. Kharon's `class_id` or Mek'thor's nature. Canon settles those through the
simulation. This slice lets a committed simulation run be the cited source.

## What changed

| Surface | Behaviour |
|---|---|
| Contract | `catalog/schemas/aurora_ace_simulation_field_determination.schema.json`. A run artifact carries the State Classification Model block (L2, `operational_simulation_evidence`, `first_class_operational_data`, no real-world claims), section 8 provenance (event, run, scenario, seed, baseline commit, CanonRec commit, tool and version, time, operator), the operator assignment that authorised it, and one determination per field. |
| Verifier | `tools/ace/simulation_evidence.py`. It checks the run before any value is used (see Rules). |
| Request | `field_context` turns the run's determinations for one record into an ordinary field-completion context. The source ref is `ORIONCORE:<artifact>@<commit>#sha256=<digest>`, and the basis names the run's provenance and the stated reason for each value. |
| Operator CLI | `python3 tools/aurora_ace_field.py from-simulation --question ... --artifact reports/simulation/<run>/<file>.json --target-ref canon/L2/entities/<record>.json --out-query <file>`, then `resolve`, `preview` and `commit` as before. |

## Rules

- The artifact must live under `reports/simulation/` and be committed, with no
  uncommitted edits. A run that exists only on disk is not a record.
- It must validate against the contract. A nondeterministic run, one that
  claims to substitute for real-world review, or one marked anything other than
  first-class operational data is refused.
- Its baseline commit must exist in this repository and its CanonRec commit in
  CanonRec.
- The target record must be unchanged in CanonRec since that CanonRec commit,
  so the run decided against the record as it stands. Otherwise the result is
  `baseline_drift` and the run must be repeated.
- Everything after that is v0.14 unchanged: identity fields stay protected, a
  canonical value is never overwritten without `ruling_ref` (`TRUE_CONFLICT`),
  `*_id` values must name existing entities, the reconciler validates the
  candidate, the preview/commit token gate applies, and the revision log keeps
  the prior value, the source and the basis.

## What this slice does not do

It does not start a simulation. A run needs an operator-granted assignment,
which only the local operator CLI can grant (see
`docs/AURORA_ACE_CONTEXTUAL_SIMULATION.md`). The run's producer writes the
determination artifact; this slice verifies it and routes it into canon.

## Verification

`tests/test_aurora_ace_simulation_evidence.py` covers a run that becomes a
commit-ready revision citing its commit and provenance, uncommitted and edited
artifacts, paths outside `reports/simulation/`, contract violations, unknown
commits, a record changed after the run, a run with no determination for the
target, and a run that would overwrite a canonical value.
