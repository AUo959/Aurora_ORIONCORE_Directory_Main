# Lost-intent C12 verdicts (2025 backlog), 2026-12-23

Plan: `reports/analysis/lost_intent_full_inventory__2026-12-12.md`, Phase 6 (cluster C12).
Checked against CloudBank main at `81fae008`. Every item is a 2025 CloudBank PR that closed unmerged.

## Result

Two items were still live bugs and are fixed in CloudBank PR #1901. One dead test is removed in the
same PR. Every other item is delivered or superseded on main. ARC and PQN were restored earlier (#1789).

| Item | Intent | Verdict | Evidence on main |
| --- | --- | --- | --- |
| #159 | `parse_multivector` accepts negative and decimal scalars | LIVE, fixed in #1901 | `api/aurora_api.py` used `str.isnumeric()`; now `float()` with a finite check; `tests/test_multivector_expression.py` |
| #107 | `ethicsCheck` validates its input | LIVE, fixed in #1901 | `src/core/command_node/ethics.js` threw on a missing command or name; now fails closed; case in `tests/node/command_node.test.js` |
| #157, #158 | Remove the insecure legacy crypto module | Delivered (#432) | `crypto.js` gone; dead `tests/test_crypto.js` (required the deleted `crypto_refactored`, never run by CI) removed in #1901 |
| #510 | MRM persistence | Delivered | `modules/memory_retrieval/store.py` (`_persist_if_needed`, `get_memory`, `delete_memory`, anchor metadata) |
| #414 | CONSTELLINK relay beacon module, CLI and tests | Superseded (#419) | The canonical spec `symbolic_specs/Symbolic_Module_Specs_CONSTELLINK_ORACULITH.json` describes the mesh API that #419 implemented in `symbolic/constellink.py`, tested by `tests/test_oraculith.py`. The #414 relay API (`ConstellinkRelay`, bind) does not match the spec, and its tests fail to import against main. |
| #43 | Refined OPAL2 core | Superseded | `modules/opal2/` (chassis, engines, adapters, plugins) plus the #1304 conformance work (#1899). The PR's diff was mostly a committed `venv_opal2/`. |
| #338, #339 | Quantum Forge v2 and Vector Gen v2 | Superseded | `modules/quantum_forge` (`__version__` 3.0.0), `modules/vector_gen` (2.0.0) |
| #52, #54, #127, #129 | Native zero-dependency cores | Superseded | `src/core/native_vsa.py`, `native_quantum.py`, `native_symbolic_anchor.py`, `native_dlp_export.py` |
| #56 | Smart Sync loop-prevention scripts | Moot | No Smart Sync workflow, override file or caller remains on main; only the cleanup script from the PR survives and is present |
| #57 | Smart Sync loop and security fixes | Delivered | Verified fixed on main 2026-12-13 (see the C10/B-tier notes) |

## Note

`auth/ethics_layer.js` is a CommonJS file in a `"type": "module"` package, so it exports nothing; its only
caller is the deprecated `src/core/command_node_legacy.js`. It was left unchanged; the live ethics check
is the unified one in `src/core/command_node/ethics.js`.
