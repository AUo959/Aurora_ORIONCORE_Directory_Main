# ACE addendum v0.15: sourced character names and per-character name seeds (issue #143)

## What changed

| Surface | Behaviour |
|---|---|
| Character query context | Optional `sourced_name: {name, source_refs[], basis}` for a name recovered from a source document. `compile_character_query` validates it and it is part of the query hash. |
| Name admission | A sourced name is passed to NameService as a forced candidate (`constraints.candidate`), the same rule generic entities use. Collision and crowding analysis still run; no name is generated. A collision fails closed with `transaction_conflict` and points at reconciliation with the existing referent. |
| Provenance | The candidate record carries `name_provenance` (mode `recovered_source`, source refs, basis) and the source refs are added to `doc_sources`. |
| Name seed | The NameService `seed_hint` now mixes the query seed with the allocated entity id. Before, every character compiled with the default seed got the same generated name (two Velar remnant characters both resolved to the same name). |

## Tests

`tests/test_aurora_ace_sourced_name.py` (8 tests, fake NameService).
