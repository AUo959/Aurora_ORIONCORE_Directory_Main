# CloudBank #1529 (role-based workplace problem solving): does the L1 judgment work cover it? 2026-12-27

No. The judgment work and #1529 sit at different levels, and #1529 should be built on top of the judgment work, not replaced by it.

| #1529 needs | Judgment work today | Covered |
| --- | --- | --- |
| Take one operator problem and split it into work domains | Nothing; every judgment case starts with one role and one request | No |
| Pick roles by capability | Role registries and the #1501 staffing runtime pick who fills a seat, not who works a problem | Partly (seat filling only) |
| A scoped contribution per role | Role-grounded judgment of one role (ORIONCORE #413 design; CloudBank #1926 profiles and 16 cases) | Partly (one role at a time) |
| Structured disagreement and evidence requests | CloudBank #1933 (COG-009: dissent, deferral, replication, referral) | Partly |
| Team synthesis | Nothing | No |
| Decisions that need human authority | ORIONCORE #406 containment and #412 Pilot identity; the Triplex order | Covered as a boundary, not as a gate in a team run |
| Recommendation separate from execution | Every judgment case is advisory with no execution | Covered as a principle |
| A durable evidence receipt for the team run | Per-case scoring receipts only | No |

State of the judgment work: ORIONCORE #413 and CloudBank #1926 and #1933 are open. COG-001 (ORIONCORE #420) merged on 2026-12-26.

## Decision

- Keep `gh-cloudbank-1529` open. Its scope is the orchestration contract: problem intake, decomposition, the team plan, cross-role questions, synthesis, decision gates and a receipt. It sits over the role registries, the staffing runtime, the work queue and the judgment interface.
- Start it after #413's judgment interface lands, so each role's contribution calls that interface and the team layer does not define a second notion of judgment.
- Phase 3 of the recovered 2025 crew upgrade (`crew-agent-upgrade-2025-reconcile`) lists four coordination patterns: delegation, peer review, knowledge sharing, and consensus with dissent recorded. Its architecture document adds a three-level authority table with escalation triggers. Both are candidate test cases for this orchestration layer, not for individual judgment.
