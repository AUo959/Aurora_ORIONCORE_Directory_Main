# ORIONCORE coordination pilot and entry monitoring

26 December 2026 · OCP-007 through OCP-009 · Development evidence only

## Live exercise

The pilot used the merged [transition model](../../tools/orion_claims.py) at 6a809cf and an isolated [GitHub pilot branch](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/tree/pilot/ocp-007-20261226). Both logical clients used the same GitHub integration. Direct Git transport failed certificate verification. The connector applied the model's transitions with expected-head, non-forced updates to a pilot file. This exercises a real remote ref and the decision logic. It does not certify the CLI transport, distinct accounts, server clock or production branch protections.

Two sibling writes started at the same revision. One update returned success and one a generic error. Readback found only claim b at 5fe5c06. The error did not specify its cause. On refresh the model rejected claimant a for overlap. After b handed off at 464ba2c, a acquired the same scope, renewed it and closed it. [Final receipt](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/blob/d1a9249a6ccb2f805fc686392f4bcda0953b467e/claims.json) contains two closed leases. Do not merge this exercise branch. The production ledger remains uninitialized.

## Independent orientation

A fresh-context agent started from CanonRec and a possible crew discrepancy. Without a control-plane hint it followed README and AGENTS to root, distinguished canon, coordination and runtime adoption, identified relevant research guidance, and declined to infer availability from an absent ledger. It found that CloudBank's older description of its canon role can confuse mirror ownership. Explicitly distinguish mirrors from promotion authority in future onboarding edits. GitHub search limits, local claims and the private workbench prevented a complete conflict determination. One read-only trial supports discoverability for this route. Repeat on other platforms before generalizing.

## Observation protocol

Run `python tools/ocp_monitor.py` from a trusted ORIONCORE checkout with the dependencies from the entry guide. Use a read-only GH_TOKEN if needed. It inspects registered branches on GitHub at pinned revisions, rechecks the heads and prints a timestamped JSON report. The scheduled workflow runs daily at 11:17 UTC, on relevant main changes and by manual dispatch. Review the job summary or the 30-day artifact. Treat a report past review_by (36 hours after creation) as stale and rerun. No independent watchdog detects a disabled schedule.

Investigate gaps against the exact observed revision. Unverified means access, transport or a moving head prevented a reliable result. Review a different pin against the intended checkout before explicit registry sync. Unrecorded includes remote-only entries. Neither is proof of broken routing. Alerts are advisory. Optional --enforce fails on entry gaps or uncertainty. No automatic pin changes, repository writes or merge gates.

## Baseline

The GitHub connector supplied pinned entry snapshots for the monitor's observation function. All 11 heads stayed stable across capture. The hosted workflow and its token visibility require separate verification.

| Repository | Observed main | Entry | Registry pin |
|---|---|---|---|
| AUo959/AuroraOS | [9fe4f23e2](https://github.com/AUo959/AuroraOS/commit/9fe4f23e28c50f50ff15895804210d235250812b) | aligned | unrecorded |
| AUo959/Aurora_ORIONCORE_Directory_Main | [6a809cfca](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/commit/6a809cfca0b0217f1b568ab0415df52121807c3e) | aligned | self |
| AUo959/CanonRec | [9ddb44aab](https://github.com/AUo959/CanonRec/commit/9ddb44aababb875d42a28b78b004e5cd66c378ff) | aligned | different |
| AUo959/DuelSim_v2.0 | [4efa9b6fd](https://github.com/AUo959/DuelSim_v2.0/commit/4efa9b6fd36869ebba238c0ea7ca5da6ace426db) | aligned | different |
| AUo959/aurora-cloudbank-symbolic | [592d842a3](https://github.com/AUo959/aurora-cloudbank-symbolic/commit/592d842a38cf173120871b85b3cd174422eb4166) | aligned | different |
| AUo959/aurora-cloudbank-symbolic1 | [b24399370](https://github.com/AUo959/aurora-cloudbank-symbolic1/commit/b24399370393842617586c0d1dc21d291c94ac37) | aligned | unrecorded |
| AUo959/aurora-exhibit-site | [c2bd52b61](https://github.com/AUo959/aurora-exhibit-site/commit/c2bd52b611fde295df19dd09a929158eca7ac5ad) | aligned | unrecorded |
| AUo959/cloudbank-quantum-en | [08d5925e8](https://github.com/AUo959/cloudbank-quantum-en/commit/08d5925e8d1919f0b446d8af24bc018eaf105ddf) | aligned | unrecorded |
| AUo959/qgia-knowledge-library | [54194bea9](https://github.com/AUo959/qgia-knowledge-library/commit/54194bea93f4ee51623a979576cbeaf17cd7dd01) | aligned | different |
| AUo959/qgia-knowledge-spine | [160010193](https://github.com/AUo959/qgia-knowledge-spine/commit/160010193d26a7ae99a1f9219af63e5b8fab5b0b) | aligned | different |
| AUo959/zip_wizard | [22bc457bb](https://github.com/AUo959/zip_wizard/commit/22bc457bbe9e2397d3218acad351bc579cb4a740) | aligned | unrecorded |
