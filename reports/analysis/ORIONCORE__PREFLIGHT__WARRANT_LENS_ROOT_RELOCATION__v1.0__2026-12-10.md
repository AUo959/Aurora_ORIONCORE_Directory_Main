# Warrant Lens root relocation — preflight receipt

Date: 2026-12-10 (Pilot local date). Queue item: `warrant-lens-root-relocation`, ready/either. Scope: root control plane only. Base: `c126cd5d30518cc340b3adab1c7e7cbc5b4eba2d`. Disposition: preparation complete; implementation and queue transition pending canonical-workspace claim and verification. No canon, runtime, or nested repository changes.

## Finding

The root manifest classifies `warrant-lens` as `intake_collection`, with `planned_path: intake/warrant-lens`, `git_boundary: none`, and `status: planned_move`. The committed relocation plan includes one unapproved, unapplied operation for it in `wave4_root_intake_cleanup_initial` (seven operations total). The alias CSV contains `warrant-lens,intake/warrant-lens,pending`. The package is tracked, has a setuptools editable installation workflow and CLI entry point in `warrant-lens/pyproject.toml` (v1.1.0), and the README links directly to the root specification. The queue records an editable install on the canonical Mac; this environment cannot independently inspect it.

**Recommendation:** retain the package root-anchored. Do not relocate or reinstall it merely to satisfy a historic intake plan. This is workspace classification, not a truth or canon determination.

## Exact proposed input change

Append a row to `catalog/classification_overrides.yaml`'s `overrides` list using the existing managed control-surface pattern:

```json
{
  "current_path": "warrant-lens",
  "id": "warrant-lens",
  "kind": "control_surface",
  "logical_zone": "tools",
  "planned_path": "warrant-lens",
  "git_boundary": "root",
  "storage_tier": "workspace-control",
  "retention_policy": "versioned",
  "owner": "workspace-admin",
  "batch_id": "",
  "status": "managed",
  "notes": "Tracked Warrant Lens package; retain root path for editable installation and root specification references."
}
```

## Non-obvious planner behavior

At base, `tools/_workspace_common.py::apply_classification_override` merges explicit fields by current path. `tools/workspace_plan_moves.py::build_generated_batches` skips all records not marked `planned_move`. A focused scratch Python test executed these exact functions extracted from the pinned sources with a temporary directory and stubbed hashing/path-kind helpers: before override, one generated move and alias; after override, no generated moves or aliases. **PASS.** The same test executed `merge_alias_rows`: the existing pending alias survives a merge even when the new generated alias list is empty. **PASS (reproduced residual).** The planner also carries old batches forward if no new operations are generated for a batch; if other entries remain in the same batch, `merge_batch` uses only generated operations. Therefore do not assume a normal scan alone clears all artifacts.

## Canonical-workspace follow-through

1. Inspect current claims/worktrees; run `make queue-health`. Claim only the override and necessary generated surfaces. Check the active PRs again. Confirm current editable installation and package import path without installing or moving anything.
2. Apply the above override and run the supported scanner/planner flow in a clean claimed worktree. Inspect all output, especially whether the old operation and rollback entry remain (do not discard unrelated operations, approvals or historical aliases). Note that planner writes rollback manifests beneath its root even when plan and aliases output paths are redirected; use an isolated root for scratch validation.
3. Remove only the stale pending alias and any stale unapplied Warrant Lens plan/rollback operation through a targeted, reviewed migration if regeneration retains them; preserve applied history and unrelated rows. Re-run the planner and assert the stale pending alias does not reappear.
4. Verify manifest has managed/root/tools classification and identical current/planned path; no active relocation or rollback operation for this package; root spec link and CLI/import still work. Run workspace verification and package tests, review generated diffs and preserve registry pins. No move execution necessary.
5. Record evidence and complete the queue item through the canonical lifecycle writer only after acceptance passes. Do not close it based solely on this preflight.

## Coordination and warrant

Read `AGENTS.md`, lifecycle and coherence guidance, committed session state, focus announcement, open root PRs and their changed-file lists. Session state dated 2026-12-09 records 65 queued items (58 ready, 7 waiting), active slot null. PRs #176 and #149 modify session state; #189 is active Aurora L1 work. No existing files, queue state, manifests, registry pins, or claims changed by this preflight. Local canonical checkout/ignored claim store and local worktrees are not accessible in this environment; hence the proposed patch is documented rather than applied, and no claim clearance is asserted. Remote review is not a substitute for local claim verification. Confidence: high in committed classification/planner behavior (direct source plus scratch reproduction); conditional on local evidence for installation state and full regeneration. No independent full workspace gate was run.
