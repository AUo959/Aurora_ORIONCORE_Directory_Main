# Offline PAT filing notice prototype

A filing notice confirms that the recipient's independent finding exists in simulated
transport. It does not expose the finding, its evidence IDs, its conclusion, or the
delivery schedule. It can inform a handoff but never qualifies as a decision citation.

## Run it

From the repository root, using the standard library:

```sh
python tools/l1_pat_filing_watch.py                         # delivered
python tools/l1_pat_filing_watch.py --finding-delay 8       # pending at cutoff
python tools/l1_pat_filing_watch.py --fail-delivery         # failed delivery
python tools/l1_pat_filing_watch.py --ttl 1                 # expires at delivery tick
python -m unittest discover -s tests -p 'test_l1_pat_*.py'
```

## Contract

The broker files a notice only after accepting a real finding through the baseline
sender, route, evidence and reply checks. An actor cannot send a notice directly.
Each disposable watch addresses a single case. The authorized finding recipient
alone sees the case-scoped notice, in a separate coordination field. Decision
citations still resolve against the recipient's delivered message inbox.

| State | What command can do |
|---|---|
| No finding filed | Keep the case open; there is no receipt to cite. |
| Pending at cutoff | Ask Tanaka to deliver the filed finding. |
| Delivery failed | Ask Tanaka to reconcile the failed delivery. |
| Expired at or before delivery | Ask Tanaka to reconcile the expired finding. |
| Delivered before cutoff | Consider its content with the delivered proposal. |

A deferral may record a receipt only at the final command tick. Receipt state, owner
and scope are checked before recording the handoff. The deadline is exclusive:
delivery at the expiry tick is too late. Failed and expired records are terminal
in this prototype; it neither retries nor orders the underlying review again.
A handoff does not close the case. The audit still ends an open watch with the
ordinary `watch_relief` event. A finding due exactly at relief is not available
to the outgoing watch.

The CLI returns a diagnostic operator audit, including undisclosed transport data;
it must not be used as an actor input. Only the scoped actor view is for actors.
There is no network transport, persistent queue, automatic resend, real action,
canon change, or live L1 integration. A receipt is scoped to one isolated case/watch,
not a global identifier or external authentication token. The fixture and broker
checks do not establish semantic accuracy or general model behavior.

The command-seat experiment motivating this design used two matched cases.
Without a filing notice, both command sessions asked for a check already performed;
with the notice, both asked for delivery instead. All four withheld disposition
until receipt of the actual evidence. The code here is a deterministic prototype,
not a rerun of those model sessions.
