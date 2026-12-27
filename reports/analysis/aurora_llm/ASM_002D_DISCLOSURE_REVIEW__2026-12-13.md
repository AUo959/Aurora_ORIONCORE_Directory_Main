# ASM-002D disclosure and license review (G2 input)

Station assignment: Emily Roberts (ORION.ENTITY.0013) via OPPY (ORION.ENTITY.0045)

- Dataset: `asm.dataset.asm-002d` version 0.1.0 (grid `asm-002d`, run 4). Layer: L2 only (RULING-2026-12-13-AURORA-LLM-LAYERS).
- Prepared: 2026-12-13, Claude Code.
- **Status: CONFIRMED by the owner, 2026-12-13 (RULING-2026-12-13-ASM-002D-LICENSE, section 5).** The generator is re-run with `--licenses-ref` pointing at this file, which lets G2 pass.

## 1. What the dataset is made of

It contains everything in `ASM_002C_DISCLOSURE_REVIEW__2026-12-12.md` section 1, plus the items below:

| Source | Catalog block | Role | What reaches the records |
| --- | --- | --- | --- |
| SCN-0003 The Siege of Access | Core set "Universal Primitives" (SCN-0001–0099) | train | Family id `l2.scn-0003.siege-of-access` and a config hash |
| SCN-0011 The Rival Specialists | Core set | train | Family id `l2.scn-0011.rival-specialists` and a config hash |
| SCN-0012 The Gate That Is Not Physical | Core set | train | Family id `l2.scn-0012.gate-not-physical` and a config hash |
| SCN-0013 The Clandestine Murder | Core set | train | Family id `l2.scn-0013.clandestine-murder` and a config hash |
| SCN-0004 The Equalizer Emerges | Core set | validation | Family id `l2.scn-0004.equalizer-emerges` and a config hash |
| SCN-0010 The Oath vs Outcome | Core set | test (never scored before) | Family id `l2.scn-0010.oath-vs-outcome` and a config hash |
| Event-odds sidecar (`asm_event_odds.py`) | Generated from the GUMAS engine (MIT) | training aid | Per-episode event probabilities from replicate rollouts; outside the episode schema, kept beside the shard |

- The six new cards are first-party Core-set primitives with no third-party derivation.
- Their catalog notes name generic reskin examples (ninjas, knights, regulators and the like). None of that text enters any record.
- As before, the cards contribute only six numeric knob positions, which are generator choices.

## 2. The point that needs a decision

RULING-2026-12-12-ASM-002C-LICENSE covers `asm.dataset.asm-002c` 0.1.0 only. `asm-002d` reuses the same three third-party-derived cards as training families (the Expanse-, Pokémon- and Star Wars-derived abstractions SCN-0805, SCN-0903 and SCN-0307), so the conclusion has to be confirmed again for this new dataset version.

## 3. Restrictions that apply regardless

- The dataset is classified `internal_simulation`, with governance `restricted_simulation` and `public_release_eligible: false`.
- Shards and the event-odds sidecar live only on the owner's Mac (`~/dev/aurora-asm-data/`, TR-10). Git holds manifests, hashes and reports.
- Any checkpoint trained on this dataset inherits these restrictions.

## 4. Conclusion

Licenses are resolved for internal training use on the same grounds as ASM-002A to ASM-002C:
- the code is first-party and MIT-licensed;
- the catalog data is first-party;
- the third-party-derived cards contribute only generic numeric parameters.

Public release of the data, or of a model trained on it, stays out of scope.

## 5. Owner confirmation

RULING-2026-12-13-ASM-002D-LICENSE: Travis (AUo959) confirmed the section 4 conclusion for internal
training on 2026-12-13 at 15:44:58 UTC. Source: his answer "Confirm license and go for run 4" on the
decision card "Confirm the new data's license and go for training run 4?" in the project thread
"Get the Aurora LLM ready to train". Effect: licenses are resolved for internal training use of
`asm.dataset.asm-002d` 0.1.0 and its event-odds sidecar. Public release of the data or a derived model
is not covered. The same answer is the go for run 4 (RULING-2026-12-13-ASM-RUN4-GO).
