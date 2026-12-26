# Canon Operations vertical slice receipt (ORIONCORE #50)

- Recorded: 2026-12-23, Claude Code
- Branch: `feat/canon-ops-vertical-slice` off main `f6d53fa`
- Fixture: synthetic and labelled "SYNTHETIC FIXTURE: not a live intelligence task, forecast or canon record"
- Contract: CanonRec `778ba3b3aced338f30bc4b35accecf14ecf419a3` (`contracts/canon-ops/v1`)

## Results

| Check | Digest mode (CI) | Published validator |
| --- | --- | --- |
| Forecast staged on L1 | ACCEPTED, STAGING | ACCEPTED, STAGING |
| Two L2 seeds staged | ACCEPTED, STAGING | ACCEPTED, STAGING |
| GUMAS runs, branch a and b | COMPLETED then REPLAY_MATCH | COMPLETED then REPLAY_MATCH |
| Run registrations | ACCEPTED, 2 Chronicle atoms (tier STAGING) | same |
| Outcome and calibration | ACCEPTED, Brier 0.4225 | same |
| Promotion review | NEEDS_REVIEW, no target change | same |
| CloudBank and AuroraOS read models agree | yes | yes |
| Final forecast certainty | STAGING | STAGING |
| Slice tests | 21 passed, 1 skipped (contract test) | 22 passed |

Two separate runs of the slice on the same engine commit produced identical semantic receipts for both branches. The receipts depend on the engine commit, so they change with every commit to this repository.

## Commands

```bash
python -m tools.canon_ops_vertical_slice --out /tmp/slice
CANON_OPS_CONTRACT_CANONREC=/path/to/CanonRec python -m pytest tests/test_canon_ops_vertical_slice.py
```

## Found while building it

- The bridge accepted a request with no `authorization_approval` gate as a `KeyError`, and a cross-layer target without a finding, when the published validator was not in use. `canon_ops_intake.submit` now refuses both with a specific finding.
- The v1 contract requires a naming receipt on every new L2 claim. The digest-only check had not caught its absence, so the slice adds one and the contract test covers it.

## Not done here

- No promotion review was performed, and nothing is claimed ready for promotion.
- CloudBank Quantum (#33) and AuroraOS (#10) still read static fixtures. Feeding them this slice's read models is the next step for each client.
