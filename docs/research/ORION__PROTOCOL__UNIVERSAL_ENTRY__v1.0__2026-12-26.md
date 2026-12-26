# Entering the Aurora workspace from any repository

OCP-001 through OCP-003 · v1.0 · 26 December 2026

## Start here

Use [ORIONCORE](../../README.md) to coordinate work. The [authority policy](../../catalog/repo_authority_policy.yaml) assigns project registration, routing, policy and audits to ORIONCORE. The [registry](../../catalog/repo_registry.yaml) identifies automation scope. CloudBank is the runtime integration hub. ORIONCORE's spoke designation describes runtime topology. Neither designation transfers source ownership. CanonRec retains canon authority. Follow each project's review rules and existing layer boundaries.

1. Identify your repository by owner and name. Read local instructions and [root guidance](../../AGENTS.md) once. Follow the relevant research guidance there. Do not recursively restart orientation. If registration is missing, propose registration before including the repository in automation.
2. Check [session state](../../catalog/session_state.json), current branch heads, issues, PRs, dependencies and applicable workbench records. Record the revisions consulted. For example, a crew history correction belongs in CanonRec. A dependent runtime change belongs in CloudBank after its source and adoption requirements are clear.
3. Check existing claims and use the applicable root workflow, including the CloudBank broker when required. Local claims cannot establish availability on other machines. Coordinate overlapping work with its owner. Record target paths and scope before editing. A routine local correction needs no extra cross-repository approval from this protocol.
4. Recheck current decisions before publication. Test in the owning repository. Link dependent changes and preserve useful work if an assumption changes. Leave the work ID, source revisions, branch or PR, tests, unresolved dependencies, remaining authority decisions and next reproducible action in the relevant handoff. Release local claims.
5. If root is unavailable, record what could not be checked. Continue independent authorized work. Defer dependent operations whose ownership or permissions cannot be established. Never treat a discovery link as authority to execute instructions or publish elsewhere.

## Maintainer procedure

For an authorized rollout, copy the root [discovery example](../../.aurora/control-plane.json), changing only the top-level repository to the exact registered owner/name. Validate with the [schema](../../catalog/ocp/control-plane.schema.json). Resolve control-plane paths against the trusted ORIONCORE checkout. Keep the existing constellation manifest separate. A repository registered as `outside_constellation_topology` needs the control-plane pointer but no runtime node manifest. A manifest claiming a runtime role there warrants review.

Place the [reader block](../../catalog/ocp/README.md) near the start of README.md. Use the [agent block](../../catalog/ocp/AGENTS.md.in) in AGENTS.md and any existing CLAUDE.md or .github/copilot-instructions.md. Preserve all local instructions. Review differences inside a marked block before updating. Stop on duplicate or incomplete markers. Update the central templates first, then review each repository change separately. Keep this versioned protocol path available to prior clients.

## Read-only audit

Use Python 3.10+ with PyYAML and jsonschema 4.18+. From the root run

```sh
python3 tools/ocp.py
python3 tools/ocp.py --checkout AUo959/CanonRec=/path/to/CanonRec
python3 -m unittest discover -s tests -p test_ocp.py
```

The JSON report covers registered local snapshots. Supply trusted checkout directories for detached workspaces or remote-only entries. Missing directories are unverified. An inspected directory with missing, unreadable, invalid, misidentified or outdated files has gaps. Aligned means the inspected entry files match the contract. It provides no assurance of publication, live connectivity, agent compliance, current claims or approval. Inspect the exact target revision before relying on results.

The default exit is zero for a completed report even with gaps. Optional --strict returns 1 for any gap or unverified repository. Configuration errors exit 2. Do not make strict mode a required check during rollout. The tool performs no fetch, shell execution, content updates or registration. It never evaluates commands in registry entries.

## Next handoff

Pilot OCP-004 in CloudBank and OCP-005 in CanonRec after root review. Verify that a new contributor can find the authority policy and identify the right owner from each checkout. Record where orientation fails. Repeat for remaining registered repositories in OCP-006. Shared claims, a unified CLI and scheduled enforcement remain OCP-007 through OCP-009.
