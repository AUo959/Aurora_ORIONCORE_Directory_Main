# Peer review: Aurora containment, Pilot role and judgment designs

- Review ID: `pr-20261228-aurora-role-designs` (machine record: `.json` beside this file)
- Author platform: codex. Reviewer: claude-code. Date: 2026-12-28

#412 and #413 can land as designs. #406 needs two text changes first. None of the three grants a capability, changes canon or allows training.

## Verdicts

| PR | Head reviewed | Verdict |
| --- | --- | --- |
| [ORIONCORE #406](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/406) | `35e268d3` | changes-requested |
| [ORIONCORE #412](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/412) | `1725fa73` | approve-with-notes |
| [ORIONCORE #413](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/413) | `87b5190d` | approve-with-notes |

## Findings

### f1 (ORIONCORE #406, blocking)

The design cites the charter as its foundation but does not address this conflict. Section 9.2 protects memories from being rewritten to fit a narrative, while 9.3 describes how to rewrite them once approved.

- Evidence: #406 section 9.3 steps 4 and 5 reconcile inhabitants' "knowledge histories" and resume them without memory of a change. Moral Architecture Charter Principle 4 covers "simulated beings", asks for contested memories to be arbitrated before overwriting, and calls falsification of core memory a serious ethics violation. The research protocol on main says: "Never rewrite everyone's memory to match the corrected record."
- Requested change: State when a knowledge history may be changed at all. Suggested rule: branching or leaving the event unchanged is the default; a change to what an inhabitant knows needs the charter's arbitration and kept provenance in L3; the research protocol's correction rule governs ordinary corrections.

### f2 (ORIONCORE #406, blocking)

The later Pilot direction overrides earlier sections, but the earlier text still reads as the requirement, acceptance tests included. Someone building from section 5 or 11 would build the wrong gate.

- Evidence: Sections 11.1, 11.3 and 11.4 describe an all-five clearance and veto. Section 14.2 narrows it to relays whose work the operation needs. Section 5 says no automatic adjudication; section 14.1 lets Aurora coordinate a pre-approved disposition without a new Pilot message.
- Requested change: Fold section 14 into sections 5 and 11, or mark each replaced sentence where it stands.

### f3 (ORIONCORE #412, note)

Terminals were built after this draft (CloudBank #1937). Section 6 still describes only offline experiments. Queue item `mesh-pat-followups-2026-12` waits on this reconciliation.

- Evidence: CloudBank `docs/modules/pat.md` on main defines queued, delivered, acknowledged, deferred, responded, expired and failed. #412 section 4 lists the same states without `deferred`.
- Requested change: On landing, point section 4 at `pat.md` as the implemented state list and note the terminals in section 6.

### f4 (ORIONCORE #413, note)

Section 2 says G4 is unmet, which was right at the revision it cites. The later result matters for section 5: a score can be passed with no learning at all.

- Evidence: The charter on main records G4 passed by run 7 on SCN-0108 and SCN-0107, and that untrained lookup tables also pass several bars.
- Requested change: Update the status, and require the judgment suite to report trivial baselines such as always escalate, always hold and a lookup by case family.

### f5 (ORIONCORE #413, note)

#413 describes an interface but does not build one, so landing the document must not release that item.

- Evidence: `gh-cloudbank-1529` in `catalog/session_state.json` starts "after the ORIONCORE #413 judgment interface lands".
- Requested change: Reword the queue item to wait for the implemented interface.

## Re-verified gates

| Gate | Command | Result | Evidence |
| --- | --- | --- | --- |
| additive-only diff | `git diff --stat origin/main...<head>` | pass | One new document per PR, no code, canon or queue change |
| relative links | Resolve each against main | pass | All present |
| canon references | Read CanonRec PILOT_ROLE_DEFINITION, AURORA, RELAY_AGENTS and POWERED_WATCH_AND_GROUND_SEGMENT | pass | Unchanged since the revisions cited; no contradiction with the three designs |
| adopted charters | Read the Moral Architecture Charter and the LLM Program Charter on main | fail | One conflict for #406, see f1; one outdated status for #413, see f4 |
| GitHub checks | Check runs on the three heads | pass | All green, Codacy included |

## Not run

Documentation only, so there was nothing to execute. The CloudBank and CanonRec claims about runtime coverage in #406 section 4 are marked by their author as still to be audited, and were not audited here.
