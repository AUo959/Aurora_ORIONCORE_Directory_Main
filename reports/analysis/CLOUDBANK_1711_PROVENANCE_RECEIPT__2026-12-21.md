# CloudBank #1711: root and CanonRec provenance checks for the GUMAS Unified P0–P6 stack (2026-12-21)

Queue item: `gh-cloudbank-1711-provenance`. Scope: `catalog/backlog_archive/cloudbank-1711.md` ("root/CanonRec provenance and integration checks"). Read-only: nothing was merged, promoted, activated or written to CanonRec, CloudBank or L1.

## Result

All six checks pass. The P0–P6 stack on CloudBank main is the same code the root registry pins, its five scenario outputs are byte-identical to the P6 reference, it reads no canon and does no I/O, its fixtures share no identifier or name with CanonRec, and the ACE evidence contract it consumes still matches root's sandbox on the real registry pins. What #1711 still tracks beyond this is the Codacy complexity debt, which is not a provenance question.

## Checks

| # | Check | Evidence | Result |
| --- | --- | --- | --- |
| 1 | The root registry's CloudBank pin carries the whole stack | `catalog/repo_registry.yaml` pins CloudBank `33b78102` (2026-12-09). It contains #1735 (`e0c41a86`), #1736 (`ea35f622`), #1739 and #1741 (`be83f040`), and `git diff 33b78102 main -- simulation/runtime/gumas_unified tests/test_gumas_unified*.py` is empty at main `786364d2`. | pass |
| 2 | The root registry's CanonRec pin is real and current | `f12f14fd` (2026-12-19, CanonRec #37 merge) is on CanonRec main, two commits behind. | pass |
| 3 | The stack still behaves as landed | On CloudBank main `786364d2`: 209 of 209 `tests/test_gumas_unified*.py` pass (the 179 at landing plus later additions). All five scenario modules run, and each output is byte-identical to the P6 reference head `2bfb38f3` (scenario `621f86f1…`, political `53b00c23…`, governance `3ed92c90…`, distributed `d67cf074…`, federated `c060255f…`). | pass |
| 4 | Isolation: no canon, L1, QGIA or I/O path | Every import in `simulation/runtime/gumas_unified/*.py` is the standard library or the package itself. No `open`, `subprocess`, `socket`, `requests`, `urlopen`, `os.environ` or `Path` use. CanonRec, L1 and QGIA appear only in docstrings and in the evidence contract's labels. | pass |
| 5 | No fixture borrows a canon identity | The 42 non-hash identifiers and every name in the five scenario outputs were compared with the 347 identifiers and 311 names in the 469 CanonRec JSON records at `f12f14fd`. No match. Fixture ACE pins are visibly synthetic (`"a"*40` to `"d"*40`). | pass |
| 6 | The ACE evidence contract matches root's sandbox on real pins | Source pins were built with root's own `tools/aurora_ace_sandbox._sources` from the registry (root `e3ee05a0`, CanonRec `f12f14fd`, CloudBank `33b78102`), shaped as `World.verify()` and `World._result()` return them (`tools/ace/sandbox.py`), and passed to CloudBank's `observe_ace_identity`. It accepted them with `authority: unverified_external_observation_only`, `source_canon_promoted: false`, `identity_bound_to_l2_actor: false`; it refused a world claiming workspace authority and a world missing the root pin. | pass |

## Notes

- The zero-capacity design question in the #1711 comments was settled by CloudBank #1739 (explicit corridor closure; zero-capacity disruption refused).
- Hash checks in the stack prove internal consistency only, as its own docstring says; source authenticity comes from the registry pins above.
- Still open on #1711, outside this item: the Codacy complexity findings the owner chose to merge with (`Universe.validate` and others), partly addressed by #1741.
