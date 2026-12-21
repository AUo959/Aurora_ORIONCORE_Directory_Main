# L1 PAT deliberation pilot

This offline pilot tests one narrow claim: a change in who receives evidence
before watch relief can change the institution's disposition in a scripted
regression. A paired counterfactual also verifies that the same broker accepts
opposite evidence-supported fixture decisions. It does not modify the live mesh,
station clock, canon, deployment, or GitHub from inside the simulation.

## Reproduce

```sh
python3 tools/l1_pat_deliberation.py
python3 tools/l1_pat_deliberation.py --challenge-delay 3
python3 -m unittest discover -s tests -p test_l1_pat_deliberation.py -v
```

Both runs start from the same historical CI-pin scenario. In the first, the
challenge reaches Tanaka, who forwards an independently warranted finding to
Shepard by watch relief. Command records a recommendation, not a repository
action. In the second, the broker holds only that challenge past relief; the
output retains the pending message and records an open handoff. The audit
contains each send, delivery, reply reference, and disposition citation.

## Actor contract

The broker spawns a fresh Python worker per turn. Its input is one person's
role, clock, own outbox, delivered inbox, visible evidence, and permitted
actions. It does not include other inboxes, the broker's delivery plans, or the
scoring answer. Both finding claims and both affirmative dispositions are exposed
regardless of the evidence. A role can wait by returning no action. Aurora is represented by the clock, routing, and authorization
rules. She does not generate participants' actions.

The CLI's `--adapter fixture` selects a deterministic adapter. New adapters
require source review and an explicit registry entry; the CLI and evidence
files cannot supply executable paths or code. An adapter is a trusted Python
callable that takes a scoped view and returns a JSON-serializable list. Each
worker has a deadline and returns a size-bounded JSON message to the broker.
Process separation here scopes context; it is not an OS sandbox for hostile
adapters. A model-backed adapter should use separate role sessions, supply only
the role view, and not share model memory between roles.

An empty action list means no action. A
`send` action uses the permitted `kind`, `to`, one `claim` from the advertised
`claims`, and the required `evidence` IDs. `reply_to` may be null except for a
`finding`, which must name a `challenge` already delivered to that actor.
A `disposition` uses one of the advertised `values` and cites the proposal and
finding from that actor's inbox. The broker checks provenance and authority,
not semantic correctness, and cannot execute repo operations.

## Paired coverage control

`--evidence-file` accepts a JSON map of evidence IDs to `{"owner": "...",
"fact": ...}` records with the same IDs as the default case. The fixture compares
`current_wiring.fact.required_inputs` to `selector_replay.fact.observed_inputs`.
The test suite holds the patch and audit fixed (push and schedule supported by
the patch; push observed without it), then changes the required scope from push
only to push plus schedule. It checks opposite recommendations and verifies that
delaying the requirement message leaves each case open at relief.

For model evaluation, use fresh, unrelated cases and isolated sessions with no
access to the fixture policy or scorer. Set scoring expectations outside the
broker before execution. Pair timely and delayed delivery, and keep all other
inputs fixed. Record outcomes, delivered citations, and incomplete turns. A
full-evidence baseline checks whether the case is solvable; an unstructured
comparison with the same evidence and message budget tests whether the rules add
value. Do not count the paired fixture output as a model result.

## What this establishes

The fixture runs establish causal delivery, scoped information, and an enforced
handoff boundary for this case. The candidate actions and warrants are
case-specific; these scripted policies do not establish open-ended or
model-driven emergence. Before making that claim, repeat with separate
model sessions, prespecify a blinded scoring rubric, and test cases where an
alternative actor might supply equivalent evidence. The live watch roll-call
collector is unchanged and is not evidence for this pilot.
