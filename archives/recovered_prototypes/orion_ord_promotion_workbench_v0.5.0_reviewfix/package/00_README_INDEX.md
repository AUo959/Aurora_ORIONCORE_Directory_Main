# ORION_ORD__PromotionWorkbench__v0.5.0__2026-03-10

This bundle advances ORD from a draft policy-library candidate into a governance-backed policy family candidate.

Primary additions:
- governance threshold registry
- threshold-aware dispatch and inspection modules
- registry-focused tests
- updated ORD spec, refactor plan, and test vectors

Review-fix additions in this workspace copy:
- hostname-based destination authority checks for internal and trusted routing
- token-aware sensitivity classification across nested parameter structures
- regression tests for URL spoofing and keyword-boundary handling

Recommended review order:
1. `specs/ORD/L1L2_SYSTEM__ORD_DroneDispatch__SPEC__v0.5.0__2026-03-10.md`
2. `governance/ORD_THRESHOLD_REGISTRY__v0.5.0__2026-03-10.md`
3. `modules/ord/ord_threshold_registry.py`
4. `modules/ord/ord_policy_engine.py`
5. `modules/ord/ord_inspection_policy.py`
6. `tests/`

Current posture: promotable as a governance-backed ORD policy-library candidate, not as an L1 deployment artifact.
