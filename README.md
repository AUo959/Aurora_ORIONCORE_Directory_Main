# Aurora Workspace Management Repo

<!-- ORIONCORE:BEGIN v1.0 -->
**[Start in ORIONCORE](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/blob/main/docs/research/ORION__PROTOCOL__UNIVERSAL_ENTRY__v1.0__2026-12-26.md)** for Aurora project orientation, work coordination and cross-repository handoffs. This repository retains its own source history and review process.
<!-- ORIONCORE:END -->

## Cross-repository orientation

Run `python3 tools/orion.py orient --offline` for local guidance. See [shared claims and orientation](docs/research/ORION__GUIDE__SHARED_CLAIMS_AND_ORIENTATION__v1.0__2026-12-26.md) for the optional networked pilot. Existing local claims, review and permission rules still apply.

## Orion research and crew cognition

For Orion’s research direction and the next development handoff, see [How Orion Station can learn](docs/research/ORION__WHITE_PAPER__INDIVIDUAL_COGNITION_AND_INSTITUTIONAL_DISCOVERY__v1.0__2026-12-25.md) and the [research operations and development protocol](docs/research/ORION__PROTOCOL__RESEARCH_OPERATIONS_AND_DEVELOPMENT__v1.0__2026-12-25.md). Use protocol §§7–8 to check existing work, map changes to work IDs and record evidence. These documents guide development. They confer no operational authority or canon status.

For the post-COG implementation handoff, see [ORI-R02: institutional research authority and working procedure](docs/research/ORION__PROTOCOL__RESEARCH_AUTHORITY_AND_WORKFLOW__v1.0__2026-12-27.md).

This root repository is the workspace control plane for
`Aurora_ORIONCORE_Directory_Main`.

It does **not** replace the active nested Git repositories:

- `GUMAS_SIM_2.5/Aurora_Sim_Architecture/aurora-cloudbank-symbolic-main`
- `GUMAS_SIM_2.5/DuelSim/DuelSim_v2.0`
- `GUMAS_SIM_2.5/CanonRec`
- `qgia-knowledge-library-main`
- `qgia-knowledge-spine-main`

Phase 1 is metadata-first. The root repo tracks only workspace docs, manifests,
policies, reports, and tooling. Large archives, binary dumps, caches, and
nested repo internals stay out of root Git history.

## Public Repository Status

This repository is public for inspection and review. It is an operator
workspace, not a published Python or npm package; use the Makefile workflows
below instead of `pip install` or `npm install` at the repository root.

The root control-plane repository is available under the
[MIT License](LICENSE). That license applies to files in this repository's Git
history. CloudBank and CanonRec remain separate repositories with their own
licenses and release decisions.

- Security reports: [SECURITY.md](SECURITY.md)
- Contribution boundaries and checks: [CONTRIBUTING.md](CONTRIBUTING.md)
- Participation expectations: [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)

## Start Here

- Reviewing this project? Read
  [docs/AURORA_REVIEWER_ORIENTATION_v1.md](docs/AURORA_REVIEWER_ORIENTATION_v1.md)
  first — it prevents the recurring category errors in cold reviews.
- Human overview: [docs/workspace-map.md](docs/workspace-map.md)
- Source of truth: [catalog/workspace_manifest.yaml](catalog/workspace_manifest.yaml)
- Persistent overrides: [catalog/classification_overrides.yaml](catalog/classification_overrides.yaml)
- Nested repos: [catalog/repo_registry.yaml](catalog/repo_registry.yaml)
- Planned moves only: [catalog/relocation_plan.json](catalog/relocation_plan.json)
- Dev toolkit workflow: [docs/AURORA_DEV_TOOLKIT_WORKFLOW_v1.md](docs/AURORA_DEV_TOOLKIT_WORKFLOW_v1.md)
- Current dev toolkit report: [reports/analysis/aurora_devkit_latest.json](reports/analysis/aurora_devkit_latest.json)
- Current advisory recommendations: [reports/analysis/aurora_recommendations_latest.json](reports/analysis/aurora_recommendations_latest.json)
- Mission Control workflow: [docs/AURORA_MISSION_CONTROL_WORKFLOW_v1.md](docs/AURORA_MISSION_CONTROL_WORKFLOW_v1.md)
- Session queue lifecycle: [docs/SESSION_QUEUE_LIFECYCLE_v1.md](docs/SESSION_QUEUE_LIFECYCLE_v1.md)
- Session queue policy: [catalog/session_queue_policy.json](catalog/session_queue_policy.json)
- Current Mission Control report: [reports/analysis/aurora_mission_control_latest.json](reports/analysis/aurora_mission_control_latest.json)
- Current stack validation report: [reports/analysis/aurora_stack_validation_latest.json](reports/analysis/aurora_stack_validation_latest.json)
- Current command-intent snapshot: [reports/analysis/aurora_command_intent_snapshot_latest.json](reports/analysis/aurora_command_intent_snapshot_latest.json)
- Current simulation readiness: [reports/analysis/aurora_simulation_readiness_latest.json](reports/analysis/aurora_simulation_readiness_latest.json)
- Current Docker demo readiness: [reports/analysis/aurora_demo_readiness_latest.json](reports/analysis/aurora_demo_readiness_latest.json)
- Current project focus announcements: [catalog/project_focus_announcements.json](catalog/project_focus_announcements.json)
- Current Kubernetes readiness: [reports/analysis/aurora_kubernetes_readiness_latest.json](reports/analysis/aurora_kubernetes_readiness_latest.json)
- Current operator-console snapshot: [reports/analysis/aurora_operator_snapshot_latest.json](reports/analysis/aurora_operator_snapshot_latest.json)
- Confidence audit workflow: [docs/AURORA_CONFIDENCE_AUDIT_WORKFLOW_v1.md](docs/AURORA_CONFIDENCE_AUDIT_WORKFLOW_v1.md)
- Current confidence audit report: [reports/analysis/aurora_confidence_audit_latest.json](reports/analysis/aurora_confidence_audit_latest.json)
- Interaction warrant policy: [docs/AURORA_INTERACTION_WARRANT_POLICY_v1.md](docs/AURORA_INTERACTION_WARRANT_POLICY_v1.md)
- Aurora command grammar plugin: [plugins/aurora-command-grammar/skills/aurora-command-grammar/SKILL.md](plugins/aurora-command-grammar/skills/aurora-command-grammar/SKILL.md)
- Control-plane provenance and recovery role: [docs/CONTROL_PLANE_PROVENANCE.md](docs/CONTROL_PLANE_PROVENANCE.md)
- Recovery index workflow: [docs/RECOVERY_INDEX_WORKFLOW_v1.md](docs/RECOVERY_INDEX_WORKFLOW_v1.md)
- Current recovery index report: [reports/analysis/workspace_recovery_index_latest.json](reports/analysis/workspace_recovery_index_latest.json)
- Cross-platform session claims workflow: [docs/SESSION_CLAIMS_WORKFLOW_v1.md](docs/SESSION_CLAIMS_WORKFLOW_v1.md)
- CloudBank issue broker workflow: [docs/CLOUDBANK_ISSUE_BROKER_WORKFLOW_v1.md](docs/CLOUDBANK_ISSUE_BROKER_WORKFLOW_v1.md)
- Aurora Canon Engine specification: [docs/AURORA_ACE__SPEC__CANON_ENGINE__v0.1__2026-08-10.md](docs/AURORA_ACE__SPEC__CANON_ENGINE__v0.1__2026-08-10.md)

## Logical Zones

- `repos/`: logical home for active codebases; nested repos stay in place in phase 1
- `projects/`: structured non-repo project bundles
- `archives/`: cold and hot archive families plus quarantine targets
- `reports/automation/`: canonical destination for future automation outputs
- `reports/analysis/`: one-off workspace scans and verification outputs
- `docs/`: human navigation and operating guidance
- `catalog/`: machine-readable manifests and move contracts
- `tools/`: the only supported workspace reorganization surface
- `intake/`: ambiguous loose items pending review
- `_staging/`: rehearsals and rollback-safe staging

## Aurora Canon Engine

For a persistent character experience inside Codex, see
[Aurora in Codex: isolated character continuity](docs/AURORA_ACE_SANDBOX.md).
It provides a separate three-tool MCP surface over ACE and an independent world
whose canon persists across tasks without modifying the source workspace.

ACE is the root-control-plane capability router for Aurora questions that need
live repository evidence plus deterministic canonical completion. The engine
is implemented through v0.13: retrieval-first character and canon-fact
resolution, constitutive character/facility/generic-entity completion,
manifest-derived capability discovery, shared invocation modes, authority-gated
materialization and ledgering, MCP and authenticated remote surfaces, delegated
publication, and governed single-tick Orion progression through its native
CloudBank owner.

```bash
python3 tools/aurora_ace.py capabilities
python3 tools/aurora_ace.py plan \
  --question "What is this character's name and background?" \
  --context /path/to/character-context.json
python3 tools/aurora_ace.py resolve \
  --question "What is this character's name and background?" \
  --context /path/to/character-context.json \
  --out /private/tmp/ace-character-packet
make ace-check
make ace-live-check
make ace-acceptance
make ace-acceptance-report
```

The original character packet still contains the query, selected capability
index, raw and projected name evidence, transaction receipts, verified capsule,
CanonRec candidate, validation receipts, artifact index, and determination
receipt. Advanced operator surfaces remain in their owning entry points under
`tools/aurora_ace_*.py`; they are not collapsed into a fictional monolithic API.

The repository-grounded v1 composition matrix is
`catalog/contracts/aurora_ace_v1_acceptance_matrix.json`. Its evaluator reports
missing dependencies or unrun isolated checks as `attention`, distinct from an
executed product failure. Transactional end-to-end rows use temporary clones and
do not mutate canonical nested repositories.

## Repo-Local Codex Plugins

The root repo carries versioned Codex plugin surfaces under `plugins/` and
marketplace metadata under `.agents/plugins/marketplace.json`.

- `aurora-workspace-guard`: guards root control-plane edits, repo boundaries,
  generated-surface handling, and validation flow.
- `aurora-command-grammar`: gives users and agents a shared way to parse,
  normalize, validate, and route Aurora command grammar without treating
  grammar-valid text as execution approval. Its root Command Intent Gateway is
  `tools/aurora_command_intent.py`.

For background communication, `aurora-command-grammar` defines a command intent
envelope in
`plugins/aurora-command-grammar/skills/aurora-command-grammar/references/command-intent-envelope.schema.json`.
Use it in PRs, issues, receipts, automation memory, or agent handoffs when
command meaning affects a decision.

Command Intent Gateway examples:

```bash
python3 tools/aurora_command_intent.py parse "THREADWAKE"
python3 tools/aurora_command_intent.py envelope --text "001//005//"
python3 tools/aurora_command_intent.py simulate-range "001//005//"
python3 tools/aurora_command_intent_snapshot.py --summary
python3 tools/aurora_command_intent_snapshot.py --persist-report
make command-intent-snapshot
make command-intent-snapshot-report
```

`simulate-range` is an in-process CloudBank `SymbolicEngine` simulation for
valid numeric `RangeChain` inputs only. It is not live runtime execution.
Any CloudBank/GUMAS mutation also requires verified GUMAS mutation
authorization before runtime execution can move from blocked to approval-ready.
The command-intent snapshot persists compact parse/simulation evidence for
operator consoles and keeps invalid or mesh-route probes as evidence only; it
does not execute live handlers, send mesh messages, or mutate nested repos.

Integration safety gate:

```bash
python3 tools/aurora_integration_gate.py --summary
make integration-gate
```

Safe examples:

- `python3 tools/aurora_command_intent.py parse "THREADWAKE"` parses and normalizes only.
- `python3 tools/aurora_command_intent.py envelope --text "THREADWAKE"` emits a context record only.
- `python3 tools/aurora_command_intent.py simulate-range "001//005//"` runs in-process simulation only.

Blocked without separate verification and approval:

- live command execution
- mesh message sending
- nested repo mutation
- CloudBank/GUMAS mutation without GUMAS mutation authorization evidence
- publication or issue/PR mutation

Advisory recommendation engine:

```bash
python3 tools/aurora_recommendation_engine.py --summary
python3 tools/aurora_recommendation_engine.py --persist-report
make recommendations
make recommendations-report
```

The recommendation engine ranks existing root-control-plane evidence only. It
does not promote recovery candidates, execute Aurora command grammar, send mesh
messages, mutate nested repos, or apply developer-tooling installs.

Mission Control operator inbox:

```bash
python3 tools/aurora_mission_control.py --summary
python3 tools/aurora_mission_control.py --persist-report
make mission-control
make mission-control-report
```

Mission Control aggregates queue health, the verifier, integration gate,
recovery index, devkit, recommendations, and root Git status into a read-only
operator inbox plus build-readiness lanes. Actionable reversible work and
concrete owner decisions remain separate. It does not promote recovery
candidates, execute Aurora command grammar, send mesh messages, mutate nested
repos, install packages, or publish GitHub changes.

Operator console snapshot:

```bash
python3 tools/aurora_stack_validation.py --summary
python3 tools/aurora_stack_validation.py --persist-report
python3 tools/aurora_command_intent_snapshot.py --summary
python3 tools/aurora_command_intent_snapshot.py --persist-report
python3 tools/aurora_simulation_readiness.py --summary
python3 tools/aurora_simulation_readiness.py --persist-report
python3 tools/aurora_simulation_readiness.py --persist-report --run-smoke
python3 tools/aurora_demo_readiness.py --summary
python3 tools/aurora_demo_readiness.py --persist-report
python3 tools/aurora_kubernetes_readiness.py --summary
python3 tools/aurora_kubernetes_readiness.py --persist-report
python3 tools/aurora_operator_snapshot.py --summary
python3 tools/aurora_operator_snapshot.py --persist-report
make stack-validation
make stack-validation-report
make command-intent-snapshot
make command-intent-snapshot-report
make simulation-readiness
make simulation-readiness-report
make simulation-smoke-report
make demo-readiness
make demo-readiness-report
make kubernetes-readiness
make kubernetes-readiness-report
make operator-snapshot
make operator-snapshot-report
```

The stack validation report records read-only Docker Desktop and localhost
endpoint evidence for the CloudBank compose stack. The operator snapshot
compacts that receipt plus existing root reports and registered-repo marker
files into a JSON payload for local browser consoles. The command-intent
snapshot adds compact parser and in-process range-simulation evidence to that
console without changing the execution boundary. The simulation readiness report
makes the system's actual purpose explicit: it inventories GUMAS, DuelSim,
scenario-seed, QGIA forecast-loop, and command-range simulation surfaces, and
can optionally run a bounded local GUMAS smoke simulation into a temp output
file. The demo readiness report turns the stack and command-intent receipts into
explicit ready/attention/blocked gates for local presentations. The Kubernetes
readiness report inventories CloudBank's existing `k8s/` manifests, deployment
scripts, CI workflow, and local `kubectl` client without probing a cluster or
applying manifests. These tools do not build images, start services, mutate
nested repos, execute live Aurora commands, deploy Kubernetes workloads, or
promote canon.

The CloudBank Docker GUI now treats `/` and `/simulation-console` as the
canonical Aurora Simulation Console routes. The existing component Synergy
Dashboard is exposed at `/synergy-dashboard`. The former Quantum VSA playground
is retired from the primary operator flow; `/legacy/vsa` returns an explicit
retired-route response while archived project material remains preserved under
CloudBank `static/archive/`.

Cross-platform session claims:

```bash
python3 tools/project_focus_announcement.py --summary
python3 tools/session_claim.py check --repo root --paths . --json
python3 tools/session_claim.py create --platform codex --task-id example --repo root --paths tools/session_claim.py --mutation-posture editing
python3 tools/session_claim.py release --claim-id <claim-id>
python3 tools/session_queue_health.py --summary
python3 tools/session_state_io.py start-item <id>
python3 tools/session_state_io.py complete-active --detail "Implemented and validated."
make project-focus
make queue-health
make session-claims
make session-claim-check
```

Project-focus announcements are tracked advisory guidance surfaced at session
start and through Mission Control. They do not replace task ownership,
session-state handoffs, or path claims.

The session queue uses one nullable active slot plus explicit `ready`, `waiting`,
and `parked` states. Owner approval is reserved for concrete consequential
decisions; investigation, diagnosis, tests, reversible local edits, and decision
packet preparation remain actionable. Every queued item carries a review date,
next action, definition of done, and lifecycle timestamps so work cannot vanish
into an unreviewed backlog.

Session claims are local, short-lived path leases under
`catalog/session_claims/`. Live claim JSON files are ignored by Git so the
coordination mechanism does not become another shared-file conflict point.

CloudBank issue broker:

```bash
python3 tools/cloudbank_issue_broker.py status
python3 tools/cloudbank_issue_broker.py plan --issue 842 --issue 843
python3 tools/cloudbank_issue_broker.py check --issue 842 --paths src/middleware/fastapi_security.py tests/test_security_middleware.py
python3 tools/cloudbank_issue_broker.py claim --platform codex --issue 842 --label auth --paths src/middleware/fastapi_security.py tests/test_security_middleware.py
python3 tools/cloudbank_issue_broker.py release --issue 842
make cloudbank-broker
```

The broker is a root-control-plane coordination layer for the nested
`aurora-cloudbank-symbolic-main` repo. It creates local session claims before
Codex or Claude Code edits CloudBank issue paths. It does not create CloudBank
worktrees, mutate GitHub, or close issues; use the emitted worktree command
only after a claim succeeds.

Confidence audit gateway:

```bash
python3 tools/aurora_confidence_audit.py score --claim-type analysis --text "Example claim"
python3 tools/aurora_confidence_audit.py audit --input claims.jsonl --jsonl --threshold 0.70
make confidence-audit
make confidence-audit-report
```

The confidence audit gateway attaches score, threshold, evidence, and alert
metadata to concrete conclusions, analyses, predictions, and recommendations. It
is audit-layer tooling only: it does not prove truth, execute runtime actions,
or mutate nested repos. Low-confidence records set `requires_user_alert`.

## Supported Commands

```bash
python3 tools/workspace_scan.py
python3 tools/workspace_plan_moves.py
python3 tools/workspace_apply_moves.py --batch-id wave3_small_intake_files_initial
python3 tools/workspace_verify.py
python3 tools/workspace_verify.py --persist-report
python3 tools/workspace_verify.py --report-out /tmp/workspace_verify.json
python3 tools/workspace_verify.py --check-determinism --exercise-relocation
python3 tools/aurora_command_intent.py parse "THREADWAKE"
python3 tools/aurora_command_intent.py envelope --text "001//005//"
python3 tools/aurora_command_intent.py simulate-range "001//005//"
python3 tools/aurora_integration_gate.py --summary
python3 tools/aurora_recommendation_engine.py --summary
python3 tools/aurora_recommendation_engine.py --persist-report
python3 tools/aurora_mission_control.py --summary
python3 tools/aurora_mission_control.py --persist-report
python3 tools/aurora_stack_validation.py --summary
python3 tools/aurora_stack_validation.py --persist-report
python3 tools/aurora_command_intent_snapshot.py --summary
python3 tools/aurora_command_intent_snapshot.py --persist-report
python3 tools/aurora_simulation_readiness.py --summary
python3 tools/aurora_simulation_readiness.py --persist-report
python3 tools/aurora_simulation_readiness.py --persist-report --run-smoke
python3 tools/aurora_demo_readiness.py --summary
python3 tools/aurora_demo_readiness.py --persist-report
python3 tools/aurora_kubernetes_readiness.py --summary
python3 tools/aurora_kubernetes_readiness.py --persist-report
python3 tools/aurora_operator_snapshot.py --summary
python3 tools/aurora_operator_snapshot.py --persist-report
python3 tools/aurora_confidence_audit.py score --claim-type analysis --text "Example claim"
python3 tools/aurora_confidence_audit.py audit --input claims.jsonl --jsonl --threshold 0.70
python3 tools/project_focus_announcement.py --summary
python3 tools/session_claim.py check --repo root --paths . --json
python3 tools/session_claim.py list
python3 tools/cloudbank_issue_broker.py status
python3 tools/cloudbank_issue_broker.py plan --issue 842
python3 tools/cloudbank_issue_broker.py claim --platform codex --issue 842 --paths src/middleware/fastapi_security.py
python3 tools/aurora_devkit.py
python3 tools/aurora_devkit.py --persist-report
python3 tools/aurora_devkit.py --install-plan --persist-install-plan
python3 tools/workspace_recovery_index.py
python3 tools/workspace_recovery_index.py --persist-report
make devkit-check
make devkit-report
make devkit-install-plan
make recovery-index
make recovery-report
make recommendations
make recommendations-report
make mission-control
make mission-control-report
make simulation-readiness
make simulation-readiness-report
make simulation-smoke-report
make confidence-audit
make confidence-audit-report
make project-focus
make session-claims
make session-claim-check
make cloudbank-broker
make integration-gate
```

`python3 tools/workspace_verify.py` is side-effect free by default and prints a
JSON report to stdout. Use `--persist-report` to refresh the tracked
`reports/analysis/workspace_verify_latest.json` artifact, or `--report-out` to
write the report to an explicit path. The pre-commit hook continues to call
`python3 tools/workspace_verify.py --git-pre-commit` and only blocks commits on
blocking findings.

Specialized deploy / THREADCORE receipt utilities:

```bash
python3 tools/threadcore_deploy_accesskey.py validate /path/to/THREADCORE_DEPLOY_ACCESSKEY.json
python3 tools/threadcore_deploy_accesskey.py generate --symbolic-key THREADCORE_DEPLOY::EXAMPLE --associated-bundle THREADCORE_DEPLOY_SEAL_v1.zip --vector EXAMPLE::VECTOR --registered-node VISIBLE_NODE[01] --linked-echochain EXAMPLE::ECHOCHAIN
python3 tools/threadcore_visible_node.py validate /path/to/THREADCORE_VISIBLE_NODE_01.json
python3 tools/threadcore_visible_node.py generate --node-id VISIBLE_NODE[01] --vector EXAMPLE::VECTOR --linked-manifest EXAMPLE_manifest.json --patch-id EXAMPLE_patch.json --bundle EXAMPLE.zip --alias "Example Node"
python3 tools/threadcore_echochain_link.py validate /path/to/QEM_ECHOCHAIN_LINK_DRIFTNEXUS.json
python3 tools/threadcore_echochain_link.py generate --node EXAMPLE::VECTOR --linked-to EXAMPLE::ECHOCHAIN --glyph 🜃 --integration "Example linkage"
python3 tools/aurora_qem_patch_release.py validate /path/to/AURORA_QEM_SN1_PATCH_FULLTHREAD_v1.1.json
python3 tools/aurora_qem_patch_release.py generate --patch-code AURORA-QEM-SN1-PATCH-V1-FULLTHREAD --version v1.1 --vector-origin EXAMPLE::BASELINE --include "Example component" --glyph 🜃 --sealed-in EXAMPLE.zip --vector-released-as EXAMPLE::RELEASE
python3 tools/aurora_vector_index.py validate /path/to/vector_index.json
python3 tools/aurora_vector_index.py generate --vectors-json /path/to/vector_index.json
python3 tools/threadcore_deploy_seal.py /path/to/THREADCORE_DEPLOY_SEAL_v1.zip
```

## Operating Rules

- Do not restore `.git_decommissioned_*`; it remains a rollback artifact only.
- Keep non-control or explicitly out-of-scope content routed through `catalog/classification_overrides.yaml`. Root scans now default-deny unknown top-level material unless it shows Aurora / approved-project scope signals, and they auto-exclude likely private personal material using bounded path and text/document probes, including generic PDF and Office-style payloads when detectable; use `scan_policy: include` or `scan_policy: omit` only to override that decision for a specific top-level path. Do not hand-edit the generated manifest.
- Do not move nested repos until their surrounding automation and scripts resolve
  through `catalog/repo_registry.yaml`.
- Do not delete duplicates directly. Plan quarantine moves first, verify hashes,
  then review before any hard delete.
- Do not treat recovery index candidates as canonical. The recovery index is a
  review surface for early local work; extraction still requires owner-surface
  review, validation, and a receipt or PR.
- Keep tracked files below the workspace control-plane size ceiling enforced by
  `tools/workspace_verify.py`.
- `intake/`, `projects/`, `archives/`, `repos/`, and `_staging/` are organization
  zones, not tracked content stores in phase 1.
