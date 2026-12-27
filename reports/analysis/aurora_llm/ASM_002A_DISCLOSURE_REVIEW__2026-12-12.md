# ASM-002A disclosure and license review (G2 input)

Station assignment: Emily Roberts (ORION.ENTITY.0013) via OPPY (ORION.ENTITY.0045)

- Dataset: `asm.dataset.asm-002a` version 0.1.0 (`asm_002a/dataset_manifest.json`)
- Prepared: 2026-12-12, Claude Code
- **Status: CONFIRMED by the owner, 2026-12-12 (RULING-2026-12-12-ASM-002A-LICENSE, section 5).**
  The generator is re-run with `--licenses-ref` pointing at this file, which lets G2 pass.

## 1. What the dataset is made of

| Source | Repository | License | What reaches the records |
| --- | --- | --- | --- |
| GUMAS advanced engine and world adapter | Aurora_ORIONCORE_Directory_Main (`GUMAS_SIM_2.5/`) | MIT (repo `LICENSE`) | Simulated world states, deltas and events |
| QSFE forecasting engine and ASM trace export | aurora-cloudbank-symbolic at `33b78102` | MIT | Aggregate belief deltas and tier probabilities |
| L2 scenario seed catalog cards SCN-0805, SCN-0903, SCN-0307 | Aurora_ORIONCORE_Directory_Main (`catalog/l2_scenario_seed_catalog.json`) | MIT (repo) | Only the family ids (for example `l2.scn-0805.ship-must-survive`) and a config hash. No card prose is written into any episode or trace |

All content is synthetic simulation output (`authority: simulation`). No real person, no personal
data, no secrets and no telemetry are in the records (ASM-INV-002, ASM-INV-009). Checked by the
semantic validator and by the schema (`classification: internal_simulation`).

## 2. The one point that needs a decision

The three catalog cards sit in expansion blocks that the catalog itself describes as
"setting-neutral abstractions" derived from third-party fiction:

| Card | Catalog block |
| --- | --- |
| SCN-0805 The Ship That Must Survive | The Expanse-derived expansion (SCN-0801–0899) |
| SCN-0903 The War Nobody Names | Pokemon-derived expansion (SCN-0901–0999) |
| SCN-0307 Synthetic Personhood Dispute | Star Wars-derived expansion (SCN-0301–0399) |

What the dataset takes from each card is six numbers (knob positions) chosen by the generator from
the card's generic prose, for example "Scarcity: 0.9". No names, characters, settings, plot text or
other expression from the source works appear in the records. The catalog has been in this public
repository since 2026-11-27 (commit `187d2ca`).

## 3. Restrictions that apply regardless

- Classification `internal_simulation`; manifest governance `restricted_simulation`,
  `public_release_eligible: false`.
- Shards live only on the owner's Mac (`~/dev/aurora-asm-data/`, TR-10). Git holds manifests,
  hashes and reports only.
- Any checkpoint trained on this dataset inherits these restrictions (spec section 15).

## 4. Conclusion

Licenses are resolved for internal training use: every source is first-party MIT code or
first-party catalog data, and the third-party-derived cards contribute only generic numeric
parameters, not protected expression. Public release of the data or of a model trained on it
stays out of scope and would need a separate review.

Alternative if the owner prefers zero third-party lineage: swap the three cards for Core-set cards
(SCN-0001–0099, "Universal Primitives") and regenerate. That costs about 3 minutes of compute and
a new receipt.

## 5. Owner confirmation

RULING-2026-12-12-ASM-002A-LICENSE: Travis (AUo959) confirmed the section 4 conclusion for
internal training on 2026-12-12 at 16:49 UTC. Source: his answer "Confirm for internal training"
on the decision card "Confirm the license review for the Aurora LLM training data?" in the project
thread "Get the Aurora LLM ready to train". Effect: licenses are resolved for internal training
use of `asm.dataset.asm-002a` 0.1.0. Public release of the data or a derived model is not covered.
