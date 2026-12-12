# Orion frontier watch

Orion is a place for real work across platforms. This watch joins the existing root queue with a small, portable journal so an Engineering, Records, or Command session can start with a different view of the **same** cases. It does not spin up a station behind the scenes or invent an event when somebody looks.

## Use it on live work

1. Start from a known root commit and keep `catalog/session_state.json` as the queue of record. Use the [existing session claims](SESSION_CLAIMS_WORKFLOW_v1.md) for any overlapping edits. A projection never claims work for you.
2. Point a watch at a journal containing source-linked observations. Records logs delivery when there is evidence the material reached a desk, not when it was merely filed. The receiving platform can start independently from the queue, the journal, and its scoped export. Neither platform has to supply a transcript.
3. Command may record stillness for the affected case without declaring an incident. A review time is a prompt to reconsider, not expiration into permission. Other cases can keep moving. A recorded resume only reopens review; the underlying queue's approval boundary and actual approval process still apply.

The [bootstrap journal](../reports/analysis/orion_frontier_watch_bootstrap_2026-12-08.jsonl) contains two observed public GitHub records from real open queue cases. It deliberately asserts **no delivery, no handoff acceptance, and no decisions**. Start with the Records view, have the other platform acknowledge its actual receipt by an agreed route, and record that delivery in a new copy of the journal. The root queue, existing claims, and Git remain authoritative. The projector never edits any of them.

```sh
python3 tools/orion_frontier_watch.py --role records \
  --journal reports/analysis/orion_frontier_watch_bootstrap_2026-12-08.jsonl \
  --case gh-cloudbank-1361 --case gh-cloudbank-1526
```

## Thrown-ball check

The following times, actors and delivery sequence are **synthetic**. The linked PRs are real references; the sequence does not attest that Claude, Codex, or an operator sent or received anything.

```sh
python3 tools/orion_frontier_watch.py --role command \
  --journal tests/fixtures/orion_frontier_watch.jsonl --through 2026-12-08T12:10:00Z \
  --case gh-cloudbank-1361 --case gh-cloudbank-1526
python3 tools/orion_frontier_watch.py --role command \
  --journal tests/fixtures/orion_frontier_watch.jsonl \
  --case gh-cloudbank-1361 --case gh-cloudbank-1526
```

At the first look, Command can see one case's delivered evidence. The other case is in voluntary stillness; its filed evidence isn't yet visible to Command. At the second look, the later receipt is visible but the hold hasn't silently expired. An actual revision announcement can make earlier evidence stale without rewriting it. The cutoff applies to the journal only: an accurate historical queue view needs the corresponding pinned queue snapshot.

## Journal format and limits

One JSON object per line. Every event carries a queue case ID, unique event ID, UTC timestamp (`at`), desk (`by`) and recording platform. Observation records include a GitHub source and full subject SHA. `revision` and `deliver` entries are recorded by Records; a delivery points to an earlier observation on the same case and names a destination desk. `hold` and `resume` are Command records with a reason; holds include a review time. See the fixture for concrete records.

The shared queue summary and stillness status are visible to every desk. Evidence views limit what the exported view includes; **the input journal is not an access-control system**. Share a scoped export, not the journal, when access differs. Keep restricted evidence, private dialogue, and clues that shouldn't travel out of the shared journal. An entry is an attributed assertion in the input, not cryptographic proof of authorship, receipt, revision freshness, review, or permission. The operator must verify those claims through existing tools. Nothing here publishes messages, schedules crew, advances a simulation, mutates L1/canon, or authorizes a repository action.

## What would make this economical

For the bootstrap cases, compare an ordinary handoff with a fresh platform using the watch. Count source lookups the recipient had to repeat, time until it can name the next warranted action, and any prior commitment it missed. Record provenance errors too; a faster answer that wrongly assumes delivery or authority is a failure. The design only earns its overhead if shared state makes the next view cheaper without making it less faithful. These are proposed measurements, not measured results.
