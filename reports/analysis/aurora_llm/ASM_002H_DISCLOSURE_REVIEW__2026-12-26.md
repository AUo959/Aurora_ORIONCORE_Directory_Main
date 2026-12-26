# ASM-002H disclosure and license review (G2 input)

- Dataset: `asm.dataset.asm-002h` version 0.1.0 (grid `asm-002h`, evaluation only: the run-7 G3 and G4 test
  family). Layer: L2 only (RULING-2026-12-13-AURORA-LLM-LAYERS).
- Prepared: 2026-12-26, Claude Code. Basis: `asm_run7/ASM_RUN7_DESIGN__2026-12-26.md` section 4.
- **Status: CONFIRMED by the owner, 2026-12-26 (RULING-2026-12-26-ASM-002H-LICENSE, section 4).**

## 1. What the dataset is made of

| Source | Catalog block | Role | What reaches the records |
| --- | --- | --- | --- |
| GUMAS advanced engine and the ASM-002 world adapter | First-party, MIT | world teacher | World-slice states, deltas and event labels |
| QSFE export (CloudBank pin 33b78102) | First-party | epistemic fields required by the v2 schema | Aggregate belief values; the L2 learner strips them |
| SCN-0108 Human Specialist Guilds | Dune-derived expansion block (SCN-0101-0199), setting-neutral abstraction | test (never used by any ASM grid) | Family id `l2.scn-0108.human-specialist-guilds` and a config hash |

- SCN-0108 is a third-party-derived abstraction. No card prose, role, name or end state enters any record.
- The card contributes only six numeric knob positions, which are generator choices, not canon: Scarcity 0.6,
  Institution strength 0.9, Power distribution 0.15, Transparency 0.5, Mobility 0.8, Norm enforcement 0.85.

## 2. Restrictions that apply regardless

- Governance is `restricted_simulation` with `public_release_eligible: false`.
- Shards live only on the owner's Mac (`~/dev/aurora-asm-data/`, TR-10). Git holds manifests, hashes and reports.

## 3. Conclusion

Licenses are resolved for internal evaluation on the same grounds as ASM-002A to ASM-002G: the code is first-party and
MIT-licensed, and the card contributes only numeric parameters. Public release of the data, or of any result that
republishes it, stays out of scope.

## 4. Owner confirmation

Travis (AUo959) chose "Approve run 7" on 2026-12-26 at 19:44:52 UTC, on the decision card "Approve ASM run 7: one
training run, for event odds only?" in the project thread "Design Aurora State Model run 7". The option read: "Adopts the
stricter test, licenses scenario SCN-0108 for internal testing, and allows one $0 training run on your Mac plus one
evaluation." It is recorded as three rulings:

- **RULING-2026-12-26-ASM-002H-LICENSE:** licenses are resolved for internal use of `asm.dataset.asm-002h` 0.1.0.
- **RULING-2026-12-26-ASM-G4-METRIC-0-5-0:** the metric and bars in section 3 of the run-7 design are adopted and frozen.
- **RULING-2026-12-26-ASM-RUN7-GO:** one training run of the event odds on asm-002d and one evaluation on asm-002h, on the
  owner's Mac, CPU only, $0. If the stop rule fails, asm-002h is not scored. No further runs, no other data, no release.
