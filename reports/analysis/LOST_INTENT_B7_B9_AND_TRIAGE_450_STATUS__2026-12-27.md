# Lost-intent tier B (B7 to B9) and archive triage 450: status, 2026-12-27

Checked against CloudBank main and the ORIONCORE queue on 2026-12-27.

## Tier B, items B7 to B9

| Item | Finding on main | Verdict |
| --- | --- | --- |
| B7 Eight unwired modules | Resolved by CloudBank #1798 (merged 2026-12-13). `agents`, `continuity`, `patchweaver` and `relays` are README-only folders whose code lives in `src/aurora/`; the API imports continuity, PatchWeaver and relays. `compatibility` was a two-class placeholder and was removed. `instance_bridge` is a standalone localhost tool, `narrative_river` runs from its CLI, and `field_state_manager` is a tested library with no consumer yet. A fresh importer count on 2026-12-27 matches. | Rejected with evidence (not lost). The Glyph Mesh Controller in `src/aurora/agents/` still has no production importer; wiring it is a separate decision. |
| B8 `OrganizationalIntelligence` | `modules/hr_system/core/organizational_intelligence.py` now exists with the `OrganizationalIntelligence` class and `get_capacity_analysis`. It landed in CloudBank #1939 (2026-12-27), and `tests/test_hr_system_routes.py` covers the route. | Revived. The route's degraded fallback now only covers an import failure. |
| B9 Plug-in constellation reconciliation | CloudBank #1622 closed unmerged; #1776 superseded it (merged 4682bbd). The orphaned queue item `plugin-constellation-peer-review-20260930` was cancelled on 2026-12-20, and `gh-cloudbank-1622` was completed on 2026-12-13. | Rejected with evidence (superseded). |

With B1, B3 to B6 handled earlier, every tier B item now has a record. C3 (the 193 unexamined archive blobs) is the 450 item below.

## Archive content triage (450)

Two parts remain, and neither can be done from the repositories:

- **Behavioural read of the 6 PARTIAL Python modules** (`loom_model_selector.py`, `behavior_loader.py`, `relay_handshake.py`, `aurora_core (1).py`, `aurora_vector_diff_offline 2.py`, `character_behavior_modules.py`). Their files are under `archives/unzipped/`, which exists only on the local archive copy. No repository or commit holds them; only their hashes are in `reports/recovery/data/archive_content_not_live__2026-07-10.tsv`.
- **The claim ledger** (`reports/recovery/data/prose_claim_ledger__2026-08-09.json`): 1,044 claims under 108 entity keys, with no review status on any of them. The triage report's own method reconciles each against the authoritative canon record, conflict-scans the rest and promotes through the canon pipeline. That is a canon reconciliation run, not a code change.
