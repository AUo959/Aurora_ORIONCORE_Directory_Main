# ASM-002F disclosure and license review (G2 input)

Station assignment: Emily Roberts (ORION.ENTITY.0013) via OPPY (ORION.ENTITY.0045)

- Dataset: `asm.dataset.asm-002f` version 0.1.0 (grid `asm-002f`, evaluation only: the run-5 G3 and G4 test
  family). Layer: L2 only (RULING-2026-12-13-AURORA-LLM-LAYERS).
- Prepared: 2026-12-23, Claude Code. Basis: `asm_run5/ASM_RUN5_DESIGN__2026-12-21.md` sections 2 and 4.
- **Status: CONFIRMED by the owner, 2026-12-23 (RULING-2026-12-23-ASM-002F-LICENSE, section 5).** The generator is
  re-run at the seal commit with `--licenses-ref` pointing at this file, which lets G2 pass.

## 1. What the dataset is made of

| Source | Catalog block | Role | What reaches the records |
| --- | --- | --- | --- |
| GUMAS advanced engine and the ASM-002 world adapter | First-party, MIT | world teacher | World-slice states, deltas and event labels |
| QSFE export (CloudBank pin 33b78102) | First-party | epistemic fields required by the v2 schema | Aggregate belief values; the L2 learner strips them |
| SCN-0708 The One vs the Many Selves | Action-cinema expansion block (SCN-0701–0799), setting-neutral abstraction | test (never used by any ASM grid) | Family id `l2.scn-0708.one-vs-many-selves` and a config hash |

- SCN-0708 is a third-party-derived abstraction: the block is modelled on an actor's film catalogue. As with
  SCN-0805, SCN-0903 and SCN-0307 in asm-002a to asm-002d, no card prose, role, name or end state enters any record.
- The card contributes only six numeric knob positions, which are generator choices, not canon
  (`asm_scenario_families.py`): Scarcity 0.6, Institution strength 0.75, Power distribution 0.5, Transparency 0.15,
  Mobility 0.8, Norm enforcement 0.75.
- It was chosen by the predeclared rule (the highest-scoring unused shortlist card that does not compile to the
  identity), not by preference.

## 2. What needs a decision

No earlier ruling names `asm.dataset.asm-002f`. Licensing is confirmed per dataset version.

## 3. Restrictions that apply regardless

- The dataset is classified `internal_simulation`, with governance `restricted_simulation` and
  `public_release_eligible: false`.
- Shards live only on the owner's Mac (`~/dev/aurora-asm-data/`, TR-10). Git holds manifests, hashes and reports.

## 4. Conclusion

Licenses are resolved for internal evaluation use on the same grounds as ASM-002A to ASM-002E: the code is
first-party and MIT-licensed, and the card contributes only numeric parameters, with no expressive text in any
record. Public release of the data, or of any result that republishes it, stays out of scope.

## 5. Owner confirmation

RULING-2026-12-23-ASM-002F-LICENSE: Travis (AUo959) confirmed the section 4 conclusion for internal evaluation on
2026-12-23 at 01:02:21 UTC. Source: his answer "Confirm license and go" on the decision card "Approve the asm-002f
license and a go for ASM run 5 on the Mac?" in the project thread "Aurora LLM steward weekly check-in".
Effect: licenses are resolved for internal use of `asm.dataset.asm-002f` 0.1.0. Public release is not covered.

The same answer is RULING-2026-12-23-ASM-RUN5-GO: one training run of the run-5 model (`catalog/asm_run5_config.json`)
on asm-002d, then one scoring of it on asm-002f, on the owner's Mac, CPU only, estimated cost $0. It does not
authorize further runs, other datasets, other hosts, spend, deployment or any release.
