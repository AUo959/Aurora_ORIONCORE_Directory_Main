# ASM-002G disclosure and license review (G2 input)

- Dataset: `asm.dataset.asm-002g` version 0.1.0 (grid `asm-002g`, evaluation only: the run-6 G3 and G4 test
  family). Layer: L2 only (RULING-2026-12-13-AURORA-LLM-LAYERS).
- Prepared: 2026-12-26, Claude Code. Basis: `asm_run6/ASM_RUN6_DESIGN__2026-12-26.md` section 4.
- **Status: CONFIRMED by the owner, 2026-12-26 (RULING-2026-12-26-ASM-002G-LICENSE, section 4).**

## 1. What the dataset is made of

| Source | Catalog block | Role | What reaches the records |
| --- | --- | --- | --- |
| GUMAS advanced engine and the ASM-002 world adapter | First-party, MIT | world teacher | World-slice states, deltas and event labels |
| QSFE export (CloudBank pin 33b78102) | First-party | epistemic fields required by the v2 schema | Aggregate belief values; the L2 learner strips them |
| SCN-0301 Occupation and Insurgency | Star Wars-derived expansion block (SCN-0301-0399), setting-neutral abstraction | test (never used by any ASM grid) | Family id `l2.scn-0301.occupation-and-insurgency` and a config hash |

- SCN-0301 is a third-party-derived abstraction. No card prose, role, name or end state enters any record.
- The card contributes only six numeric knob positions, which are generator choices, not canon: Scarcity 0.6,
  Institution strength 0.9, Power distribution 0.4, Transparency 0.5, Mobility 0.3, Norm enforcement 0.75.

## 2. Restrictions that apply regardless

- Governance is `restricted_simulation` with `public_release_eligible: false`.
- Shards live only on the owner's Mac (`~/dev/aurora-asm-data/`, TR-10). Git holds manifests, hashes and reports.

## 3. Conclusion

Licenses are resolved for internal evaluation on the same grounds as ASM-002A to ASM-002F: the code is first-party and
MIT-licensed, and the card contributes only numeric parameters. Public release of the data, or of any result that
republishes it, stays out of scope.

## 4. Owner confirmation

Travis (AUo959) chose "Adopt test, license data, run it" on 2026-12-26 at 13:32:59 UTC, on the decision card "Run ASM
run 6 as one no-training test, under a corrected 20-turn test?" in the project thread "Design Aurora State Model run 6".
The option read: "Adopts G4 metric 0.4.0, licenses scenario SCN-0301 (Star Wars-derived card) for internal testing, and
allows one $0 evaluation on your Mac." It is recorded as three rulings:

- **RULING-2026-12-26-ASM-002G-LICENSE:** licenses are resolved for internal use of `asm.dataset.asm-002g` 0.1.0.
- **RULING-2026-12-26-ASM-G4-METRIC-0-4-0:** the metric and bars in section 3 of the run-6 design are adopted and frozen.
- **RULING-2026-12-26-ASM-RUN6-GO:** one inference-only evaluation of the re-anchored frozen run-5 model (damping 0.85)
  on asm-002g, on the owner's Mac, CPU only, $0. No training, no further runs, no other data, no release.
