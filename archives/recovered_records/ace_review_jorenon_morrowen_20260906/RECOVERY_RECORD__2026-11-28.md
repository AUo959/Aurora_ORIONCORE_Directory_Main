# Recovery Record: ACE character-promotion review packet, Jorenon Morrowen

**Date:** 2026-11-28
**Owner decision (2026-11-28):** land the local-only material identified by the `~/dev` sweep ("everything worth landing").
**Executed by:** Claude Code, owner-directed (project thread "Find important files not on GitHub"). Lane: `archives/recovered_records/`, the same lane as [hr_staff_registry](../hr_staff_registry/RECOVERY_RECORD__2026-11-27.md).

## Why this is here

CanonRec cites this packet twice, both times by the local path `~/dev/aurora-ace-reviews/jorenon-morrowen-20260906`, which nobody else can resolve:

- `DRIFT_LOG.md`, "Drift Entry — 2026-09-08 (Jorenon Morrowen: a CANON_PROMOTE tag resting on an unset provenance flag)"
- `reports/RECONCILIATION_REPORT__2026-09-08.md`

Until now the packet existed only on the owner's Mac. With this record committed, those citations resolve to `packet_files/` here.

## Status

**Not canon and not publication authority.** This is an offline ACE review receipt (`authority: offline_review_only`, `publication_performed: false`). CanonRec's 2026-09-08 determination for `char_expedition_archivist_ee86138dfc73` is still the governing outcome, and that determination is **`STAGING`**, not `CANON_PROMOTE`.

## What it is

The packet was produced by `tools/ace/promotion.py` for character `char_expedition_archivist_ee86138dfc73` (Jorenon Morrowen, L2, Galactic Union).

- **Source world:** `aurora-world-a64638e56af946f4a9f14af1c8f4f80a`, creation commit `c5a69e9`
- **Target CanonRec baseline:** `971e78b`
- **Rehearsal commit:** `e0ec5c5`

| Path in `packet_files/` | Content |
|---|---|
| `REVIEW.md`, `promotion_review.json` | Review summary and record (`status: review_ready`, no blockers) |
| `validation_run.json`, `naming_validation.json`, `reconciliation_advice.json`, `evidence_receipt.json` | Entity validation, naming validation, advisor output, evidence receipt |
| `proposal.patch` | The exact native-materializer rehearsal diff against CanonRec |
| `packet/` | Query envelope, determination receipts, candidate record, CharForge capsule, name-registry evidence, schema and validation receipts |
| `ledger/`, `source_materialized_determination.json`, `name_registry.json` | Determination ledger entries and the name registry snapshot used |

## What was left out

- `rehearsal/`: a full working copy of CanonRec (about 3,900 files, including its `.git`) on branch `review/character-promotion`. Its only change from `971e78b` is the rehearsal commit, and that change is preserved as `proposal.patch`.
- `python-cache/`: bytecode.

## Integrity

- [MANIFEST_SHA256.txt](MANIFEST_SHA256.txt) lists the SHA-256 and byte count of all 36 files.
- A re-check on 2026-11-28 found that all 34 entries in the packet's own `promotion_review.json → artifact_sha256s` match the committed bytes.
- Absolute paths under `/Users/travisstreets/dev/...` are left exactly as written. This repository already contains the same prefix in 13 tracked files.
- A regex secrets and PII scan (API keys, tokens, private keys, AWS credentials, emails, phone numbers) found no hits other than those local paths.
