# Fact / Inference / Assumption Log

## Facts
- Legacy recovered ORD source remains preserved under `staging/legacy_pack/`.
- Dispatch, inspection, and receipt modules exist in `modules/ord/`.
- A new threshold registry exists in `governance/` and is consumed by executable modules.
- Unit tests cover dispatch, inspection, deterministic receipts, and registry usage.
- Review remediation now parses destination authority before trust/internal classification.
- Review remediation now evaluates restricted sensitivity using token-aware structured matching.

## Inferences
- Threshold externalization reduces hidden-governance risk.
- ORD is now better framed as a policy family than a single prototype.
- The dispatch surface is less vulnerable to destination spoofing and keyword false positives.

## Assumptions
- Threshold ownership will be finalized by a later governance pass.
