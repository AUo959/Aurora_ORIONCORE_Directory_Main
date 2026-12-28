# Peer review: station research authority and records (ORI-R02, ORI-R03)

- Review ID: `pr-20261228-research-authority-and-records` (machine record: `.json` beside this file)
- Author platform: codex. Reviewer: claude-code. Date: 2026-12-28

Both PRs are sound in intent and deny execution and canon authority throughout. Neither should land yet: each has a custody hole, and the two do not fit together for reviewed studies.

## Verdicts

| PR | Head reviewed | Verdict |
| --- | --- | --- |
| [ORIONCORE #466](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/466) | `7bba1bd5` | changes-requested |
| [CloudBank #1954](https://github.com/AUo959/aurora-cloudbank-symbolic/pull/1954) | `bdcd688d` | changes-requested |

## Findings

### f1 (ORIONCORE #466, blocking)

Blank study identity passes the handoff check. This confirms the open Codex finding on line 90. Whitespace also passes the review check, because it tests truthiness only.

- Evidence: `handoff_readiness(Study("", "", "investigator"), ...)` with matching blank receipts returns `custody_ready`; a study whose ID, revision and investigator are single spaces returns `ready_for_authorized_process`.
- Requested change: Use one identity check in both functions that rejects empty and whitespace-only text, and add negative tests.

### f2 (ORIONCORE #466, blocking)

Nothing checks that the outgoing person holds the study. Anyone can release custody they never had, which is the failure a handoff contract exists to stop.

- Evidence: `handoff_readiness(Study("Q", "r", "investigator"), Transfer(outgoing="stranger", ...))` returns `custody_ready`. The PR's own acceptance test hands over from "A" while the study's investigator is "investigator".
- Requested change: Give the check the current custodian and require `outgoing` to match it. CloudBank #1954 already tracks this value. Correct the test fixture.

### f3 (ORIONCORE #466, note)

A contributor passed as plain text instead of a tuple is split into letters, so the independence check silently stops excluding that person.

- Evidence: `Study("Q", "r", "inv", "designer")` accepts "designer" as the independent reviewer.
- Requested change: Reject a `contributors` value that is a string.

### f4 (CloudBank #1954, blocking)

A new plan revision bypasses the handoff. Lines 143 to 150 check only that the actor names themselves investigator, so the release, relief and acknowledgment references can all be avoided.

- Evidence: After "fixture-a" files plan `p` and starts a run, "stranger" files `p2` with `supersedes="p"` and themselves as investigator. It is accepted, "stranger" becomes custodian of `p2`, and "fixture-a" can no longer start runs. After a proper handoff to "fixture-b", "fixture-a" can take the question back the same way.
- Requested change: Require the actor of a superseding plan to be the current custodian of the plan it replaces. Add the case above as a negative test.

### f5 (CloudBank #1954, blocking)

Once research records are in a run where the commander acts, two things go wrong. They push watch events out of the commander's view, and exactly one research record is copied into the commander's knowledge while every later one is skipped, including dissent and corrections. In the probe the commander kept `run_started` and never saw the finding or the dissent. This contradicts the PR's statement that there are no implicit personal belief updates. Nothing calls the adapter on main yet, so there is no live effect.

- Evidence: `simulation/l1_runtime.py:731` gives the commander the last 8 station records, and `_record_character_action_knowledge` (line 773 on) copies each into their knowledge, skipping any subject already known. All research records share the subject `orion.research.v1`.
- Requested change: Give each record its own subject, for example `orion.research.v1:<event_id>`, and keep research records out of the automatic last-8 window so that reading them is an explicit act. Add a test through `OrionL1Runtime`.

### f6 (CloudBank #1954, blocking)

The two contracts do not fit together for confirmatory studies. A review of plan `p` can only be attached by filing `p2`, and that review is then stale under ORI-R02 because it names `p`. Neither PR states how their fields map.

- Evidence: `test_confirmatory_pending_and_plan_revision` adds the review by filing `p2`. ORI-R02 `relevant()` requires `receipt.revision == study.revision`, and #1954 defines the revision as the plan's event ID.
- Requested change: Record the review as its own event that names the exact plan ID, and let `run_started` check for it. Add a mapping table to #1954: study is the question ID, revision is the plan event ID, and the release, relief and acknowledgment names on each side.

### f7 (CloudBank #1954, note)

If the investigator leaves in the middle of a run, nobody else can close it or take it over. The document says relief can continue in this case.

- Evidence: `run_ended` and `handoff` both need the current custodian as actor, and `handoff` needs an ended run.
- Requested change: Allow a verified relief to close an abandoned run as interrupted, or state that the run stays pending until ORI-R04.

### f8 (CloudBank #1954, note)

Disposition has a fixed vocabulary but replication class does not, so two producers already differ.

- Evidence: `replication_class="independently replicated 9x"` is accepted from an actor with no other role in the study. ORIONCORE #470 writes `none`; the fixtures write `not_replicated`.
- Requested change: Define the allowed values in the contract and validate them.

### f9 (CloudBank #1954, note)

The contract has no way to say that an L1 finding rests on L2 output. A crew member's account of what they measured is a proper L1 record, but its evidence is L2 and should be labelled as such.

- Evidence: The contract refuses `source_layer` other than L1 and says not to relabel raw L2 output as L1. ORIONCORE #470 records L1 crew findings about GUMAS, an L2 source, with `source_layer: L1` and `input_refs: ["engine_telemetry.json"]`.
- Requested change: Keep the record L1 and require layer-qualified references for L2 evidence, for example `L2:gumas:<run>`. #470 should follow once this is settled.

### f10 (CloudBank #1954, note)

Complexity limits are exceeded in `review_readiness`, `handoff_readiness`, `_validate_fields` and `_apply`.

- Evidence: Codacy check runs 161269671776 (#466) and 161272535755 (#1954).
- Requested change: Split `_apply` into one method per record kind, which also makes f4 to f7 easier to test.

## Re-verified gates

| Gate | Command | Result | Evidence |
| --- | --- | --- | --- |
| ORI-R02 tests | `python3 -m unittest discover -s tests -p test_orion_research_authority.py`, merged with main | pass | 6 of 6 |
| ORI-R03 tests | `python3 -m unittest discover -s tests -p test_l1_research_records.py`, merged with main | pass | 8 of 8 |
| ORI-R02 negative probes | Direct calls to `handoff_readiness` and `review_readiness` | fail | Four incomplete or wrong inputs accepted, see f1 to f3 |
| ORI-R03 custody probes | Direct calls to `append_research_record` | fail | Custody taken by a second actor without a handoff record, see f4 |
| ORI-R03 against the real runtime | `OrionL1Runtime`: six events, eight research records, one message to CMD_001, compared with a control run | fail | Control: CMD_001 reviews 7 event records. With research: 1 event and 1 research record, see f5 |
| relative links in #466 | Resolve each against the PR tree | pass | 10 of 10 present |
| GitHub checks | Check runs on both heads | fail | All green except Codacy: 5 issues on #466, 4 on #1954 |

## Not run

The full CloudBank suite was not repeated locally; CI Check is green on the #1954 head. No live L1 run was opened.
