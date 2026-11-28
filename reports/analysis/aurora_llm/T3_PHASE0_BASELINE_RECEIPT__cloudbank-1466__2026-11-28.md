# T3 Phase 0 baseline receipt: CloudBank #1466 (2026-11-28)

Status: RECEIPT (evidence record, non-canonical)
Program: Aurora LLM program, track T3 (native learner experiment program)
Task: `gh-cloudbank-1466` (archive: `catalog/backlog_archive/cloudbank-1466.md`)
Steward of record: Emily Roberts (`ORION.ENTITY.0013`) via OPPY (`ORION.ENTITY.0045`)
Machine-readable copy: `T3_PHASE0_BASELINE_RECEIPT__cloudbank-1466__2026-11-28.json`
Raw preflight output: `cloudbank_l1_preflight__a436a5dd__2026-11-28.json`

## Result

**Phase 0 gate: PASSED.** CloudBank `main` at
`a436a5dde8d914cccfd29da27a2a7e6b7ce3b29d` is the candidate experiment baseline.
The read-only L1 preflight reports `ready: true`, `blockers: []`, `tick: 0`,
`run_created: false`. The full test suite on that commit passed with no failures.
No `INIT` was issued and no run was created.

Two non-required checks fail on `main` and are recorded as warnings with owners
below. Neither is part of the L1 runtime contract or branch protection.

## Acceptance criteria (from the archived issue)

| Criterion | Result | Evidence |
| --- | --- | --- |
| #1461 merged through a protected-branch action | Met | Merged 2026-08-08T14:44:48Z, merge commit `7e0ad613f98ea8545eed03cb8ef569ecc82cd5f8` |
| Exact merged `main` SHA recorded as candidate baseline | Met | `a436a5dde8d914cccfd29da27a2a7e6b7ce3b29d` (committed 2026-11-28T16:04:13Z, PR #1738). Re-verified at execution time as the issue requires, so the baseline is current `main`, not the August merge commit. |
| Post-merge workflows and branch protection confirmed | Met, with 2 warnings | Branch protection requires only `CI Check`. Push runs on the baseline, below. |
| Full repository validation passes on the baseline | Met | `Aurora CI (Minimal)` run 46163167335, job `CI Check`: `pytest tests/`, 4474 collected, **4374 passed, 0 failed**, 93 skipped, 9 xfailed, 2 xpassed, 242 subtests passed, 428 s (Python 3.12.16, pytest 9.2.0) |
| Read-only L1 preflight passes, no run, tick 0 | Met | `python3 .aurora/init_l1.py preflight` exit 0. Output sha256 `e4bf8fc3ef325a1935dbf0c101890698bb3056e1be8a0339f6e7107f37b109a1`, identical on two runs. Working tree clean after both runs. |
| Reproducible receipt with versions, SHAs, warnings, quarantines | Met | This file and its JSON copy |
| Remaining blockers linked to an owner decision or follow-up | Met | W1 → `gh-cloudbank-1578`; W2 → informational; resume blockers → `CanonRec_layer_reconciliation` items in the embodiment registry |
| Downstream phases reference this baseline and stay blocked until the gate closes | Met | `gh-cloudbank-1467` queue item now cites this receipt. #1468 still waits on #1467. |

## Post-merge runs on the baseline (push to `main`)

| Workflow | Run ID | Conclusion |
| --- | --- | --- |
| Aurora CI (Minimal) (`CI Check`, required) | 46163167335 | success |
| CodeQL | 46163167445 | success |
| Catastrophe Prevention | 46163167394 | success |
| Constellation CI | 46163167373 | success |
| Synergy Dashboard Module | 46163167342 | success |
| Simulation State Freshness Check | 46163167403 | **failure** (W1) |
| SonarCloud Code Analysis (check run) | — | **failure: Quality Gate failed** (W2) |

PR-head gates for #1738 (head `2fb55734a8042344f4b1228afde777c3b35838be`), kept
separate from `main` as the issue requires: CI Check, CodeQL, Analyze,
GitGuardian, guardrails, `evaluate-and-integrate` (selective integration),
`validate-changes`, the GUMAS deterministic battle lanes, and `controls` all
succeeded. SonarCloud failed its quality gate. Codacy reported `action_required`.

## Preflight reading

- `runtime_contract_version`: `1.3.0`
- `ready`: true · `blockers`: [] · `tick`: 0 · `run_created`: false
- `resume_ready`: false. This is expected. Resume needs every required
  embodiment component provider-bound, and 16 components are not
  (0 bound, 3 partial, 3 blocked, 10 unbound). Resume is not part of Phase 0.
- Preflight warnings (verbatim):
  1. exact current human crew complement is unresolved and quarantined
  2. exact Lagrange point and exact one-way communications light-time remain unresolved; runtime uses a provenance-labeled approximate nonzero latency model
  3. fleet identities are a CloudBank runtime projection; CanonRec fleet authority is not verified and historical 2025 missions remain provenance only

## Warnings and their owners

| ID | Warning | Owner / route |
| --- | --- | --- |
| W1 | `Simulation State Freshness Check` fails on every `main` push (9 of 9 recent runs): `.aurora/SIMULATION_STATE.json` is 137 days old against a 14-day policy. | Already tracked as `gh-cloudbank-1578` ("the SIMULATION_STATE freshness gate outlived its premise and is now unsatisfiable") and `repair-legacy-simulation-authority-surfaces`. Phase 0 must not refresh simulation state, so it is left alone here. |
| W2 | SonarCloud quality gate fails on `main`. | Not a required check. Informational for Phase 0. |
| W3 | CloudBank's runtime baseline pins CanonRec at `1fc35f08a2937b10a2a3c15abe4b7ed39245b64e`, which is 54 commits behind CanonRec `main` (`a0eebd6`). | Projection pin age, not a preflight blocker. Re-pin through CloudBank's canon-sync process if Phase 1 reads canon fields added since. |

## Quarantines and unresolved canon

- #1456 (orbital locus and physical-state source conflict): **closed
  2026-09-06**. The baseline records it as `resolved_authority_boundary`; the
  exact Lagrange point is still unresolved and labeled approximate (preflight
  warning 2).
- Crew complement: quarantined (preflight warning 1).
- Fleet authority: CloudBank projection, CanonRec authority unverified (warning 3).
- Embodiment registry `ORION-L1-EMBODIMENT-REGISTRY-0.1`: `verified`,
  `activation_authority: false`, sha256
  `e0342abf519e979c440409cbd893a432038feb80ac716818801be078c49262e9` (matches the
  pin in `config/l1_runtime_baseline.json`).

## Pinned inputs (sha256 at the baseline)

| CloudBank file | sha256 |
| --- | --- |
| `.aurora/init_l1.py` | `f1d9599c88282b3ff1a66f252b17974ca8a846d185273d17ad942dca59773ed5` |
| `config/l1_runtime_baseline.json` | `645cad2c6d68fca45bc78960ddb5168e2a62ab10f8a7df9993ef219681f721b4` |
| `config/l1_embodiment_registry.json` | `e0342abf519e979c440409cbd893a432038feb80ac716818801be078c49262e9` |

Preflight host: Python 3.13.18 (cloud session). CI host: Python 3.12.16.

## Intended experiment parameters (recorded, not started)

- Seed: `1337` (the documented `init --seed` value in `.aurora/init_l1.py`). Not issued.
- Phase 1 metrics (from #1467): flow, pressure, entropy, coherence, and recovery
  diagnostics, plus measured RiverCycle overhead. Passive only; never a reward.
- Determinism check for Phase 1: identical seeds must give identical
  authoritative GUMAS/L1 outputs with RiverCycle disabled and enabled.

## Proposed baseline marker (not created)

Tag `experiment-baseline/phase0-2026-11-28` on
`a436a5dde8d914cccfd29da27a2a7e6b7ce3b29d`. Creating it is a separate
publication action and was not done here.

## Boundaries kept

No `INIT`, no live run, no L1 advance, no RiverCycle or learner code, no
simulation-behavior change, no CanonRec write, no training.
