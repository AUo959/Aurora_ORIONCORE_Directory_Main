# ASM-002E disclosure and license review (G2 input)

Station assignment: Emily Roberts (ORION.ENTITY.0013) via OPPY (ORION.ENTITY.0045)

- Dataset: `asm.dataset.asm-002e` version 0.1.0 (grid `asm-002e`, evaluation only: G4 and the run-4
  generalization check). Layer: L2 only (RULING-2026-12-13-AURORA-LLM-LAYERS).
- Prepared: 2026-12-19, Claude Code.
- **Status: CONFIRMED by the owner, 2026-12-19 (RULING-2026-12-19-ASM-002E-LICENSE, section 5).** The generator
  was re-run at the seal commit with `--licenses-ref` pointing at this file, which lets G2 pass.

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

RULING-2026-12-19-ASM-002E-LICENSE: Travis (AUo959) confirmed the section 4 conclusion for internal evaluation on
2026-12-19 at 23:00:36 UTC. Source: his answer "Confirm license and go" on the decision card "Confirm the asm-002e
license and go for the frozen run-4 evaluation?" in the project thread "Build the G4 rollout harness for ASM".
Effect: licenses are resolved for internal use of `asm.dataset.asm-002e` 0.1.0. Public release of the data or of a
result that republishes it is not covered.

The same answer is the go for one inference-only evaluation of the frozen run-4 checkpoint (sha 775c644d…, event head
49240c3c…) on asm-002e (RULING-2026-12-19-ASM-RUN4-EVAL-GO, plan step C). It authorizes no training and no weight
change; `first_slice.model_training_authorized` stays `false`.
