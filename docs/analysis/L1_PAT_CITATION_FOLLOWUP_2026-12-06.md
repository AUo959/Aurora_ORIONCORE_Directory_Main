# Offline PAT citation comparison

This follow-up is separate from PR #163. It does not modify that runner or change live Orion, canon, queue state, or GitHub from inside the watch.

```sh
python3 -m unittest discover -s tests -p 'test_l1_pat*py' -v
python3 tools/l1_pat_citation_watch.py --mode baseline --case complete
python3 tools/l1_pat_citation_watch.py --mode guided --case complete --inject-invalid
python3 tools/l1_pat_citation_watch.py --mode guided --case late
python3 tools/l1_pat_citation_watch.py --mode guided --case conflict
```

The command seat gets ordinary delivered messages in both arms and one correction opportunity. The guided arm additionally receives eligible delivered PAT IDs by message kind (empty if missing), both before the decision and after a rejection. Rejecting a citation preserves the first attempt; an exhausted correction turn ends in an owned handoff rather than an aborted trace. Non-command actors use the existing broker's same routing, evidence ownership, and reply checks.

The complete case has a real gap, the late case lacks a delivered finding, and the conflict case carries two equally authoritative requirements in one finding. For the conflict fixture, a gap means at least one current record is not covered; the evidence explicitly does not rank the records. Use one ticket per model context. Judge semantic support outside the broker: an authorized model can still cite the correct PAT IDs and make an unsupported decision. Score first-attempt validity, repair, verdict support, named ownership, and precision of the missing evidence independently. The CLI outcomes are fixture checks, not model results.
