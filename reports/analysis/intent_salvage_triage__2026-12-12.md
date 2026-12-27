# Gamma intent sweep: first live run triage (2026-12-12)

Tool: `tools/aurora_intent_salvage_sweep.py` (S1: G1 stale closure, G2 orphan PR, G3 fold chain).
Report: `reports/analysis/intent_salvage_report_latest.{json,md}`.
Operating label: Olivia Nguyen (QA & Continuity Auditor), non-canon.

## Scope and filtering

| Stage | Count |
|---|---:|
| Closed issues and PRs harvested (CloudBank, ORIONCORE, CanonRec, AuroraOS, quantum-en) | 2,023 |
| Delivered (merged, closed by commit, or merged cross-ref) | 1,449 |
| Dependency-bot bumps | 493 |
| Automation output (weekly reports, queue-bot PRs) | 76 |
| Verified delivered or already restored (`catalog/gamma_sweep_exclusions.json`) | 31 |
| **Remaining candidates** | **46** (all CloudBank) |

The filter sets overlap, so the counts do not sum.

## Findings

| Item | Finding | Action |
|---|---|---|
| CloudBank #623 VSA `bind()`/`superpose()` | Bug still live on main: both methods raised TypeError. The stale bot closed the issue in 2026-05. | Reopened. Fixed in CloudBank #1796. |
| CloudBank #718 P0 tracker | #597, #598 and #599 were all closed as completed on 2026-05-13 | Excluded (delivered) |
| CloudBank #1134, #1136 | Folded into #1234, which was reopened on 2026-12-12 | Excluded (tracked in #1234) |
| CloudBank #97, #153-#163 ARC/PQN | Restored by CloudBank #1789 | Excluded (restored) |
| CloudBank #451 | A pasted Sonar comment, not a work item | Excluded |
| ORIONCORE #16 | Receipts landed under a combined file name | Excluded (delivered) |
| AuroraOS, CanonRec, quantum-en | Only Dependabot chains and verified-delivered items | Nothing to recover |

## Remaining 46 candidates

- All 46 also appear in the full inventory (`lost_intent_full_inventory__2026-12-12.json`, ORIONCORE #196). The sweep found nothing new, which is an independent check on that inventory.
- 44 are G2 orphan PRs. Most come from the 2025-07 to 2025-11 Copilot era (#49-#175, #251-#265, #338/#339) and are grouped in the inventory's clusters. Their revival is queue item `lost-intent-tier-b-revival`.
- The three security-titled PRs (#49, #57, #128) rank highest. They should be checked first against the current security posture.
- #465 (.venv setup) is G1 dormant and may have been delivered by merged #475. Verify it, then exclude or revive.

## How to re-run

```
python3 tools/aurora_intent_salvage_sweep.py fetch --repo AUo959/<repo>=<clone at main> --out snap.json
python3 tools/aurora_intent_salvage_sweep.py analyze snap.json --generated-at <ISO time>
```

A full five-repo harvest makes about 6,000 GET requests and takes about 35 minutes. Every finding is a proposal (`investigate`), and the tool never mutates GitHub.
