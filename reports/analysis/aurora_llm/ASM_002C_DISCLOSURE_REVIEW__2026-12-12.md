# ASM-002C disclosure and license review (G2 input)

Station assignment: Emily Roberts (ORION.ENTITY.0013) via OPPY (ORION.ENTITY.0045)

- Dataset: `asm.dataset.asm-002c` version 0.1.0 (grid `asm-002c`, run 3)
- Prepared: 2026-12-12, Claude Code
- **Status: CONFIRMED by the owner, 2026-12-12 (RULING-2026-12-12-ASM-002C-LICENSE, section 5).**
  The generator is re-run with `--licenses-ref` pointing at this file, which lets G2 pass.

## 1. What the dataset is made of

Everything in `ASM_002B_DISCLOSURE_REVIEW__2026-12-12.md` section 1 (GUMAS engine and adapter, MIT; QSFE at
CloudBank `33b78102`, MIT; cards SCN-0805, SCN-0903, SCN-0307, SCN-0005 and SCN-0009, as family ids only), plus:

| Source | Catalog block | What reaches the records |
| --- | --- | --- |
| SCN-0006 The Infiltration Test | Core set "Universal Primitives" (SCN-0001–0099) | Family id `l2.scn-0006.infiltration-test` and a config hash |

SCN-0006 is a first-party Core-set primitive with no third-party derivation. As before, only six numeric
knob positions (generator choices) are taken from the card; no card prose enters any record.

## 2. The point that needs a decision

RULING-2026-12-12-ASM-002B-LICENSE covers `asm.dataset.asm-002b` 0.1.0 only. `asm-002c` reuses the same three
third-party-derived cards (Expanse-, Pokemon- and Star Wars-derived abstractions) as training families, so
the same conclusion has to be confirmed for this new dataset version.

## 3. Restrictions that apply regardless

- Classification `internal_simulation`; governance `restricted_simulation`, `public_release_eligible: false`.
- Shards live only on the owner's Mac (`~/dev/aurora-asm-data/`, TR-10). Git holds manifests, hashes, reports.
- Any checkpoint trained on this dataset inherits these restrictions.

## 4. Conclusion

Licenses are resolved for internal training use on the same grounds as ASM-002A and ASM-002B: first-party MIT
code and first-party catalog data, with the third-party-derived cards contributing only generic numeric
parameters. Public release of the data or of a model trained on it stays out of scope.

## 5. Owner confirmation

RULING-2026-12-12-ASM-002C-LICENSE: Travis (AUo959) confirmed the section 4 conclusion for internal
training on 2026-12-12 at 21:16:38 UTC. Source: his answer "Confirm license and go for run 3" on the
decision card "Confirm the new data's license and go for Aurora LLM training run 3?" in the project
thread "Get the Aurora LLM ready to train". Effect: licenses are resolved for internal training use of
`asm.dataset.asm-002c` 0.1.0. Public release of the data or a derived model is not covered. The same
answer is the go for run 3 (RULING-2026-12-12-ASM-RUN3-GO).
