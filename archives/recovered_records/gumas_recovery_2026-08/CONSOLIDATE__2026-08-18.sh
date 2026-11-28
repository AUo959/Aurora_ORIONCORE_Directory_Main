#!/usr/bin/env bash
# Consolidation commit sequence — GUMAS recovery session, 2026-08-18
# Run ONLY after the connectivity-pass agent is confirmed stopped.
set -euo pipefail
cd ~/dev/Aurora_ORIONCORE_Directory_Main

# 0. preflight -------------------------------------------------------------
if [ -e .git/index.lock ]; then
  echo "!! .git/index.lock present — another git process is or was running."
  echo "   Confirm the connectivity-pass agent is stopped, then: rm -f .git/index.lock"
  exit 1
fi
git status --short

# 1. branch off main, NOT off the connectivity-pass branch -----------------
git fetch origin
git checkout -b recovery/gumas-v2-tactical-consolidation origin/main

# 2. the frozen recovered package ------------------------------------------
git add archives/recovered_prototypes/gumas_v2_tactical
git commit -m "archive(gumas): freeze the recovered v2.0 tactical package

Thirteen modules, 10,081 LOC, written 2026-02-07. The only implementation of
CombatResolver / FleetState / FLEET_MOVEMENT / FLEET_BATTLE in the corpus.

It never worked: fifteen call sites in engine.py disagree with the signatures
they call across ten of fifteen phases, and Phase 2 raises TypeError under every
scenario the package defines. This is an abandoned in-progress rewrite archived
for provenance, not a restored capability.

Condemned 2026-02-15 by a deduplication pass that matched on basename: engine.py
(64,942 B) declared a duplicate of a 54,786 B file of the same name, scenarios.py
(59,277) of an 18,821, and modules/gumas/__init__.py (1,412) of a ZERO-byte
__init__.py. No causal link is claimed to the 2026-02-16 GUMAS_SIM_2.5 packaging
-- v2.0 was never a candidate for that release.

Recovered 2026-08-12 and verified against two independently-created archive ZIPs
with matching CRC-32s, plus thirteen timestamp-validated .pyc from 2026-02-07
whose embedded source sizes match these bytes exactly.

Bytes are frozen. Fifteen integration defects are documented, none repaired --
remediation lives downstream in aurora-cloudbank-symbolic/simulation/runtime/
gumas_v2_restored/, which materialises this package from a verified ZIP without
rewriting a single recovered file.

Lane follows the P7 precedent in archives/recovered_prototypes/
biological_pneumatic_engine/. Live copies under projects/ are gitignored and
always were; this is the first time any of this source is under version control."

# 3. the audit and decision records ----------------------------------------
git add docs/ORION__AUDIT__EXCLUDED_LANES_AND_ZERO_COVERAGE__v1.0__2026-08-19.md \
        docs/ORION__AUDIT__GUMAS_ENGINE_LINEAGE__v1.0__2026-08-18.md \
        docs/ORION__AUDIT__GUMAS_DEDUP_MANIFEST_REAUDIT__v1.0__2026-08-18.md \
        docs/ORION__AUDIT__GUMAS_REMOTE_SURFACE__v1.0__2026-08-18.md \
        docs/ORION__ADR_LITE__GUMAS_V3_ENGINE_BINDING__v1.0__2026-08-18.md \
        reports/analysis/gumas_dedup_reaudit__2026-08-18.csv \
        reports/analysis/gumas_engine_lineage__2026-08-18.json
git commit -m "docs(gumas): audit records for lineage, dedup re-audit, remote surface, v3 binding

ENGINE_LINEAGE: eleven engines pinned by SHA-256. GUMAS_SIM_2.5 is 26_Engine_1.3
with its imports flattened (0.997 line similarity, Jaccard 1.00, four edits).
26_engine_2.0 has no descendants. 26_Engine 1.x and L2_GUMAS_ENGINE v1.0.0 are
the same file (761ed8c2...); Version: 1.0.0 is declared by seven distinct engines
and identifies none of them.

DEDUP_MANIFEST_REAUDIT: the basename defect is systemic -- 169 of 308 records are
wrong, 68 archive members exist nowhere else, and REORGANIZATION_SUMMARY.txt
still recommends deleting all of it.

REMOTE_SURFACE: 17,524 blobs across both GitHub repositories including
unreachable objects and 1,065 PR heads -- zero tactical definitions.

ADR_LITE V3_ENGINE_BINDING: GUMASEngineV3 delegates rather than inherits and
binds whatever 'from engine import GUMASEngine' resolves to. Every claim carries
a MEASURED / DERIVED / INFERRED label; three earlier assertions are corrected in
place rather than removed.

EXCLUDED_LANES_AND_ZERO_COVERAGE: running the ZIPWIZ governance scanner against
an empty directory returns verdict PASS, promotion_readiness READY, exit 0.
Eleven of the twelve governance scan roots are gitignored and exist in no clone,
so a fresh checkout reproduces that state. Coverage is not compliance."

# 4. the binding-provenance guard (separate commit -- drop independently) ---
git add skills/aurora-quantum-forge-ops/scripts/build_qforge_ops_report.py
git commit -m "feat(qforge): record which base engine produced each ops report

GUMASEngineV3 resolves its base by dynamic import and falls back to a fabricated
three-faction state on ImportError with only a log line. Nothing outside the
patch reads the flag and no report recorded the base, so runs against v2.0, a
v1.3 descendant, or no engine at all were indistinguishable after the fact.

Adds describe_binding() -- module, file, SHA-256, fleet presence, tactical attrs
-- into every report, plus two risk codes. Purely additive; no simulation
behaviour changes.

Verified against both live paths: current binding -> v3_base_engine_non_tactical
(GUMASAdvancedEngine 3917d253..., state_has_fleets false); import failure ->
v3_base_engine_absent (SimpleNamespace state).

Rationale and options: docs/ORION__ADR_LITE__GUMAS_V3_ENGINE_BINDING__v1.0__2026-08-18.md
Revert this commit alone to drop the guard."

# 4b. governance coverage reporting (separate commit -- drop independently) --
git add skills/zipwiz-governor/scripts/zipwiz_rules.py \
        skills/zipwiz-governor/scripts/zipwiz_report.py \
        skills/zipwiz-governor/scripts/test_zipwiz_governance.py \
        skills/threadcore-governor/scripts/threadcore_rules.py \
        skills/aurora-narrative-tone-governor/scripts/narrative_tone_scan.py
git commit -m "fix(governance): do not report PASS on zero coverage

Running the ZIPWIZ scanner against an empty directory returned verdict PASS,
promotion_readiness READY, exit 0 -- three canonical roots configured, none
resolved, nothing inspected. Eleven of the twelve governance scan roots live
under gitignored lanes (projects/, archives/), so a fresh clone reproduces that
state exactly. Coverage is not compliance.

scan_meta.coverage now carries roots_configured / roots_resolved / roots_missing,
and roots_resolved == 0 yields NO_COVERAGE / UNKNOWN instead of PASS / READY. The
ZIPWIZ markdown opens with an explicit NO COVERAGE callout, or a partial-coverage
line when some roots resolve.

Affected: zipwiz-governor, threadcore-governor, aurora-narrative-tone-governor.
NOT affected: aurora-governance-orchestrator, which already raises
B_SCAN_ROOTS_UNRESOLVED with execution_health scope and forces confidence low --
it is the model the three leaf scanners diverged from.

Verified: empty dir -> NO_COVERAGE on all three; populated repo unchanged (ZIPWIZ
REVIEW/CONDITIONAL 187 artifacts 139 findings; narrative-tone BLOCK/NOT_READY 37
files 196 findings); 23 + 13 + 8 tests green, including 3 new regression tests.

Additive only -- no finding path, rule, or severity changed.
Rationale: docs/ORION__AUDIT__EXCLUDED_LANES_AND_ZERO_COVERAGE__v1.0__2026-08-19.md
Revert this commit alone to drop the coverage gate."

# 5. review ----------------------------------------------------------------
git log --oneline origin/main..HEAD
git diff --stat origin/main..HEAD | tail -3
echo
echo "Next: git push -u origin recovery/gumas-v2-tactical-consolidation"
echo "Then open a PR against main. The connectivity-pass branch is untouched."
