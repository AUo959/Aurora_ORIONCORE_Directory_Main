# Shared claims and orientation

OCP-007 and OCP-008 · 26 December 2026 · Pilot implementation

Use a trusted ORIONCORE checkout with Git, Python 3.10+, PyYAML and jsonschema 4.18+. Update it before starting. From a participating repository or a subdirectory, point ORION at its absolute tool path.

```sh
ORION=/path/to/Aurora_ORIONCORE_Directory_Main/tools/orion.py
python3 "$ORION" orient --offline
python3 "$ORION" orient
```

The first command reads local entry files and the control-plane queue. The second also reads the dedicated ORIONCORE branch `orion-work-claims-v1`. Use `--checkout /path/to/repo` before the subcommand for a different checkout. The report includes authority, routing, entry drift, matching queue items, review URLs and the current repository's claims and handoffs. The queue reflects the local checkout. Check live issues, PRs and decisions separately. Never treat a reported task, note or checkout as permission.

An offline or unreachable ledger yields null claims. A reachable remote without the branch is uninitialized. Neither confirms availability. Check for prior branch loss before initial publication. An unavailable ledger returns 1, invalid requests and failed mutations return 2. Never infer success after a timeout. Read back the ledger and compare the claim ID, scope and owner.

## Pilot workflow

This supplements local session claims and the existing CloudBank broker. Continue to follow those rules. Shared participation is voluntary and this pilot cannot detect clients that only use local locks. Keep clocks synchronized. Consult the owner of overlapping work before proceeding.

The following examples publish public Git history. Use only approved public task labels, paths and notes. Replace the examples with your actual work. Git must have a configured author and credentials granting access to the ORIONCORE HTTPS remote. No token belongs in a command or note.

```sh
python3 "$ORION" claim --actor team-a --task OCP-example --paths docs/example --minutes 60 --publish
python3 "$ORION" renew --actor team-a --id CLAIM_ID --minutes 90 --publish
python3 "$ORION" handoff --actor team-a --id CLAIM_ID --note "PR reference, checks, open dependencies, next action" --publish
```

An authorized first claim creates the dedicated branch. No setup push, main-branch edit or deployment is part of installing this tool. Before team adoption, agree on who can publish, protect the ledger against deletion and force pushes, and evaluate any workflows triggered by branch creation. Never merge this orphan branch into main. Entries and Git author metadata persist in public history. The actor is a cooperative label. Repository write permission is the trust boundary. An authorized writer could impersonate a label or bypass the client. Do not use this mechanism for access control or sensitive information.

The literal path `.` covers a whole repository. Other paths are case-sensitive, repository-relative and include descendants. No glob expansion is performed by the client. Use canonical tracked paths. A single claim covers one repository. For a cross-repository task acquire claims in sorted repository order and leave a handoff releasing partial acquisitions if one fails. There is no multi-repository transaction.

Each request reads the ledger, checks active leases and publishes a single successor commit by normal Git push. Git rejects concurrent sibling commits. Refresh and re-evaluate after a rejection, even for unrelated work. The tool never force pushes, checks out the ledger, edits the working tree or stages project files. Fetch and commit operations can add local Git objects. Expiration is based on client time. A handoff closes a live lease and leaves a note. A successor acquires a new ID. Preserve stale and expired work for reconciliation. Recheck ownership and starting revision immediately before consequential action.

## Verification and rollback

Run `python3 -m unittest discover -s tests -p test_orion.py` and the existing `test_ocp.py` suite. Tests use a temporary bare remote and two local Git clients. They do not establish production credentials, branch rules or provider support. If the pilot is suspended, stop new claims, review outstanding leases and resume the established local workflow. Retain the shared history. Future hardening should cover authenticated attribution, authoritative time, retention and integration with live review checks.
