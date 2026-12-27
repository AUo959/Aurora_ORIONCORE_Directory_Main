# CloudBank #1459 (SHERLOCK and WATSON productization): status against main, 2026-12-27

- Checked against CloudBank main `dffcbbd`.
- Baseline merged in CloudBank #1460: `modules/opal2/tools/sherlock_watson.py` (casefile, brief and verify tools; digest-bound handoff), `tests/test_opal2_sherlock_watson.py` (5 tests), `examples/opal2_sherlock_watson.py`, and three architecture documents.

| # | Remaining item in the issue | On main | Evidence |
| --- | --- | --- | --- |
| 1 | Register the tools in the default OPAL2 API registry | No | `modules/opal2/api/opal2_api.py` registers only `GlyphRenderTool` and `RegexWorkshopTool` |
| 2 | Short API and CLI commands | No | No CLI or route names SHERLOCK or WATSON |
| 3 | Neutral `InvestigationProvider` interface | No | Named only in the product spec |
| 4 | Neutral `SynthesisProvider` interface | No | Named only in the product spec |
| 5 | One provider pair with no Aurora dependency | No | Depends on 3 and 4 |
| 6 | End-to-end fixtures: contradiction, challenge, re-investigation | Partly | The tests carry a contradictions field. No challenge or revision cases. |
| 7 | Citation structures for UI and agents | No | No citation type in the tool module |
| 8 | Deterministic `.opaltool` export | No | `tool_package.py` packages only the regex workshop |
| 9 | Minimal UI with locked evidence beside interpretation | No | No frontend reference |
| 10 | Clean-room run in a neutral OPAL2 environment | No | Depends on 1 and 8 |
| 11 | Security and privacy rules for remote synthesis | No | No such section in the spec or the OPAL2 docs |
| 12 | Capability-discovery metadata | Partly | Each manifest lists `capabilities`, but the tools are not in the default registry that `/tools` serves |

## Order

1. Define the provider interfaces (3 and 4), with the privacy rules (11) beside them, since every remote provider needs them.
2. Then build one provider pair (5) and the fixtures and citations (6 and 7).
3. Register the tools and add a CLI (1, 2 and 12); this is small and can land at any point.
4. Last come packaging, the UI and the clean-room run (8, 9 and 10).
