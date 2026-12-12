# ASM-002B disclosure and license review (G2 input)

Station assignment: Emily Roberts (ORION.ENTITY.0013) via OPPY (ORION.ENTITY.0045)

- Dataset: `asm.dataset.asm-002b` version 0.1.0 (grid `asm-002b`, run 2)
- Prepared: 2026-12-12, Claude Code
- **Status: AWAITING OWNER CONFIRMATION.** G2 stays `not_run` until the owner confirms section 4; the
  generator is then re-run with `--licenses-ref` pointing at this file.

## 1. What the dataset is made of

Everything in `ASM_002A_DISCLOSURE_REVIEW__2026-12-12.md` section 1 (GUMAS engine and adapter, MIT;
QSFE at CloudBank `33b78102`, MIT; catalog cards SCN-0805, SCN-0903, SCN-0307 as family ids only), plus:

| Source | Catalog block | What reaches the records |
| --- | --- | --- |
| SCN-0005 The Summit That Must Hold | Core set "Universal Primitives" (SCN-0001–0099) | Family id `l2.scn-0005.summit-that-must-hold` and a config hash |
| SCN-0009 The Disaster With a Human Cause | Core set "Universal Primitives" (SCN-0001–0099) | Family id `l2.scn-0009.disaster-with-a-human-cause` and a config hash |

The two new cards are first-party Core-set primitives with no third-party derivation. As before, only six
numeric knob positions (generator choices) are taken from each card; no card prose enters any record.

## 2. The point that needs a decision

RULING-2026-12-12-ASM-002A-LICENSE covers `asm.dataset.asm-002a` 0.1.0 only. `asm-002b` reuses the same
three third-party-derived cards (Expanse-, Pokemon- and Star Wars-derived abstractions) as training
families, so the same conclusion has to be confirmed for this new dataset version.

## 3. Restrictions that apply regardless

- Classification `internal_simulation`; governance `restricted_simulation`, `public_release_eligible: false`.
- Shards live only on the owner's Mac (`~/dev/aurora-asm-data/`, TR-10). Git holds manifests, hashes, reports.
- Any checkpoint trained on this dataset inherits these restrictions.

## 4. Conclusion

Licenses are resolved for internal training use on the same grounds as ASM-002A: first-party MIT code and
first-party catalog data, with the third-party-derived cards contributing only generic numeric
parameters. Public release of the data or of a model trained on it stays out of scope.

## 5. Owner confirmation

Pending.
