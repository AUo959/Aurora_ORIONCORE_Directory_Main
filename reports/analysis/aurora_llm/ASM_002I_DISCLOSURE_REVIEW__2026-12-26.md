# ASM-002I disclosure and license review (G2 input)

- Dataset: `asm.dataset.asm-002i` version 0.1.0 (grid `asm-002i`, evaluation only: the run-7 confirmation family).
  Layer: L2 only (RULING-2026-12-13-AURORA-LLM-LAYERS).
- Prepared: 2026-12-26, Claude Code. Basis: `asm_run7/ASM_RUN7_CONFIRMATION_DESIGN__2026-12-26.md`.
- **Status: PROPOSED. Not licensed. No data exists.**

## 1. What the dataset would be made of

| Source | Catalog block | Role | What reaches the records |
| --- | --- | --- | --- |
| GUMAS advanced engine and the ASM-002 world adapter | First-party, MIT | world teacher | World-slice states, deltas and event labels |
| QSFE export (CloudBank pin 33b78102) | First-party | epistemic fields required by the v2 schema | Aggregate belief values; the L2 learner strips them |
| SCN-0107 Foreknowledge Trap | Dune-derived expansion block (SCN-0101-0199), setting-neutral abstraction | test (never used by any ASM grid) | Family id `l2.scn-0107.foreknowledge-trap` and a config hash |

- SCN-0107 is a third-party-derived abstraction. No card prose, role, name or end state enters any record.
- The card contributes only six numeric knob positions, which are generator choices, not canon: Scarcity 0.6,
  Institution strength 0.5, Power distribution 0.15, Transparency 0.5, Mobility 0.8, Norm enforcement 0.75.

## 2. Restrictions that apply regardless

- Governance is `restricted_simulation` with `public_release_eligible: false`.
- Shards live only on the owner's Mac (`~/dev/aurora-asm-data/`, TR-10). Git holds manifests, hashes and reports.

## 3. Conclusion

The grounds are the same as for ASM-002A to ASM-002H: the code is first-party and MIT-licensed, and the card contributes
only numeric parameters. If the owner confirms, licenses are resolved for internal evaluation only. Public release of the
data, or of any result that republishes it, stays out of scope.

## 4. Owner confirmation

Pending.
