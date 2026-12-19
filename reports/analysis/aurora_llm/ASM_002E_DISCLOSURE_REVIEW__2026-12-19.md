# ASM-002E disclosure and license review (G2 input)

Station assignment: Emily Roberts (ORION.ENTITY.0013) via OPPY (ORION.ENTITY.0045)

- Dataset: `asm.dataset.asm-002e` version 0.1.0 (grid `asm-002e`, evaluation only: G4 and the run-4
  generalization check). Layer: L2 only (RULING-2026-12-13-AURORA-LLM-LAYERS).
- Prepared: 2026-12-19, Claude Code.
- **Status: DRAFT, waiting on the owner's confirmation (section 5).** G2 stays `pending` until the generator is
  re-run with `--licenses-ref` pointing at this file.

## 1. What the dataset is made of

| Source | Catalog block | Role | What reaches the records |
| --- | --- | --- | --- |
| GUMAS advanced engine and the ASM-002 world adapter | First-party, MIT | world teacher | World-slice states, deltas and event labels |
| QSFE export (CloudBank pin 33b78102) | First-party | epistemic fields required by the v2 schema | Aggregate belief values; the L2 learner strips them |
| SCN-0002 The Contested Claim | Core set "Universal Primitives" (SCN-0001–0099) | test (never scored before) | Family id `l2.scn-0002.contested-claim` and a config hash |
| SCN-0007 The Heist of Meaning | Core set | test (never scored before) | Family id `l2.scn-0007.heist-of-meaning` and a config hash |
| SCN-0008 The Untrusted Messenger | Core set | test (never scored before) | Family id `l2.scn-0008.untrusted-messenger` and a config hash |

- The three cards are first-party Core-set primitives with no third-party derivation.
- They contribute only six numeric knob positions each, which are generator choices, not canon
  (`asm_scenario_families.py`). No card prose enters any record.
- Unlike asm-002a to asm-002d, **no third-party-derived card (SCN-0805, SCN-0903, SCN-0307) is in this dataset**.
- SCN-0001 is not included: every knob on that card is a full-range span, so it compiles to the identity
  transform and its worlds would equal the `gumas_canonical_v1` training family. It would not be an unseen family.

## 2. What needs a decision

No earlier ruling names `asm.dataset.asm-002e`. The dataset is used only to **evaluate** the frozen run-4
checkpoint (no weights change), but licensing is confirmed per dataset version, as for the earlier ones.

## 3. Restrictions that apply regardless

- The dataset is classified `internal_simulation`, with governance `restricted_simulation` and
  `public_release_eligible: false`.
- Shards live only on the owner's Mac (`~/dev/aurora-asm-data/`, TR-10). Git holds manifests, hashes and reports.
- The asm-002d reference statistics file used by the G4 baselines is derived from training data and is kept beside
  the shards, outside Git; only its sha256 is committed.

## 4. Conclusion

Licenses are resolved for internal evaluation use: the code is first-party and MIT-licensed, and the three cards
are first-party Core-set primitives that contribute only numeric parameters. Public release of the data, or of
any result that republishes it, stays out of scope.

## 5. Owner confirmation

Pending. On confirmation, record RULING-2026-12-19-ASM-002E-LICENSE here with the source evidence, re-run the
generator at the seal commit with `--licenses-ref` set to this file, and commit the sealed manifest.
