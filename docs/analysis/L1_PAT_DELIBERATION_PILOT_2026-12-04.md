# L1 PAT deliberation pilot

This offline pilot tests one narrow claim: a change in who receives evidence
before watch relief can change the institution's disposition, without a narrator
writing both sides or choosing the result. It does not modify the live mesh,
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

The broker launches a fresh process per turn. Its stdin JSON is one person's
role, clock, own outbox, delivered inbox, visible evidence, and permitted
actions. It does not include other inboxes, the broker's delivery plans, or the
expected outcome. Aurora is represented by the clock, routing, and authorization
rules. She does not generate participants' actions.

The default subprocess uses deterministic fixture policies. To run separate
decision backends, pass a local executable with `--actor-command '["..."]'`, or
a complete JSON map from `oppy`, `liora`, `tanaka`, and `shepard` to
argument arrays. No shell is used. The executable must be trusted: subprocess
context separation is not an OS sandbox. A model-backed adapter should give
each role a separate session, supply only its stdin view, and not share model
memory between roles.

The adapter emits a JSON list on stdout. An empty list means no action. A
`send` action uses the permitted `kind`, `to`, `claim`, and `evidence` IDs;
`reply_to` is a delivered PAT ID or null. A `disposition` uses the permitted
`value` and cites the two supporting message IDs from that actor's inbox.
The broker rejects missing warrants and cannot execute repo operations.

## What this establishes

The fixture runs establish causal delivery, scoped information, and an enforced
handoff boundary for this case. The candidate actions and warrants are
case-specific; these scripted policies do not establish open-ended or
model-driven emergence. Before making that claim, repeat with separate
model sessions, prespecify a blinded scoring rubric, and test cases where an
alternative actor might supply equivalent evidence. The live watch roll-call
collector is unchanged and is not evidence for this pilot.
