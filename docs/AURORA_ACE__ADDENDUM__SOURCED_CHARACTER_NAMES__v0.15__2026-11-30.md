# ACE addendum v0.15: sourced character names and per-character name seeds (issue #143)

## What changed

| Surface | Behaviour |
|---|---|
| Character query context | Optional `sourced_name: {name, source_refs[], basis}` for a name recovered from a source document. `compile_character_query` validates it and it is part of the query hash. |
| Name admission | A sourced name is passed to NameService as a forced candidate (`constraints.candidate`), the same rule generic entities use. Collision and crowding analysis still run; no name is generated. A collision fails closed with `transaction_conflict` and points at reconciliation with the existing referent. |
| Provenance | The candidate record carries `name_provenance` (mode `recovered_source`, source refs, basis) and the source refs are added to `doc_sources`. |
| Name seed | The NameService `seed_hint` now mixes the query seed with the allocated entity id. Before, every character compiled with the default seed got the same generated name (two Velar remnant characters both resolved to the same name). |

## Follow-up (2026-11-30 Velar re-run)

| Surface | Behaviour |
|---|---|
| Naming receipt | `selection_mode` is `recovered_source` for a sourced name (it said `generated`). |
| Aliases | Optional `sourced_name.aliases[]` (staged aliases) are merged into the candidate's `aliases`. |
| Character id | With a sourced name, the id is `sourced_name.entity_id` when given (`char_[a-z0-9_]{2,60}`), else `char_<slug of name>`. Generated characters keep the role-plus-digest id. |
| Generic entities | New records go to the kind's CanonRec folder (`ship_class` -> `canon/L2/entities/ship_classes/`, and so on); kinds without a folder stay at the entities root. |

## Tests

`tests/test_aurora_ace_sourced_name.py` (fake NameService).
