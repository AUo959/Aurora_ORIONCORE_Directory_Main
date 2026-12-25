# Where was Orion built, and how is it supplied?

P0–P1 review, 12 December 2026. All results are conditional. No location, transfer route or industrial history is adopted.

## What the first experiment eliminates

An 8,200 t loading entry cannot pass entirely through a single 12 t Pioneer in one 180-day interval at one full cycle per movement. Even uninterrupted service at 12 hours takes 342 days. The entry does not specify a destination, unloading deadline or direct-transfer capacity. The 180 days belong to a separate Earth schedule. Testing them together is a hypothesis.

| Cargo case | Fraction routed via Pioneer | Trips | Days at 12–24 h | Fraction within 180 days |
|---|---:|---:|---:|---:|
| Typical 45 t shipment | 100% | 4 | 2–4 | 100% |
| 127 t delivery | 100% | 11 | 5.5–11 | 100% |
| 8,200 t aboard | 100% | 684 | 342–684 | 0% |
| Same | 50% | 342 | 171–342 | 4.76% |
| Same | 25% | 171 | 85.5–171 | 100% |

These frequencies measure only the shuttle leg. A smaller fraction leaves cargo to account for elsewhere. Over 180 days Pioneer can move at most 4,320 t under the fastest assumption. At an 18-hour cycle it can move 2,880 t. Find a destination manifest, a direct offload record or warehouse dwell time before choosing among explanations. A capacity typo also remains possible.

CloudBank samples a **campaign average** uniformly from 12 to 24 hours, paired by seed across three masses and three fractions. Each case uses 10,000 draws, seed 42. This deliberately allows sustained fast or slow service. It excludes queues, competing duties, partial loads except the last, mass incompatibility and alternate transfers. The exact uniform fraction for the half-load case is 5.26%. At a fixed 18 hours it falls to zero. These are scenario sensitivities, never probabilities of actual history.

## Evidence and inference

Every record has a target, source lines, authority, uncertainty, evidence family and explicit dependencies. Source keys resolve to AUo959 repositories at the listed revisions. File digests verify the actual inputs, including the engine. Review extracted meanings manually. Families are conservative provenance groupings. A different family does not prove independence.

The owner ruling fixes a Lagrange location. CloudBank's refreshed state retires Earth–Moon L4 as an exact claim. The five candidates remain open. There are no independent site measurements in this register. The five-second watch assumption and its runtime copy count zero times. Earth visibility lacks a measured angular extent. The 72-hour OMC-7 parts commitment identifies neither the L5 primary pair nor a measured transit. A future site observation triggers review, never an automatic ranking.

For P2 seek a dated angular observation or calibrated propagation measurement with known endpoints. Fit candidate orbits separately. Then rerun with the five-second proxy only as a sensitivity check. Before Bayesian comparison, document priors, selection effects, measurement errors and conditional independence. The optional posterior helper accepts explicit likelihood tables only for independent measurement rows. Its test data are synthetic. No site likelihoods or priors were supplied. No GUMAS events, wall clock, live station data or generated testimony enter the run.

## Replay

From this ORIONCORE branch with sibling checkouts at CanonRec 8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36 and CloudBank 2b0a7a2dfac44d4bcb33328d814efdaea6488e08, use Python 3.11+.

    python3 tools/ORION__ANALYSIS__HISTORICAL_RECONSTRUCTION__v1.0__2026-12-12.py ../canon ../aurora-cloudbank-symbolic
    CANONREC=../canon CLOUDBANK=../aurora-cloudbank-symbolic python3 tests/ORION__TEST__HISTORICAL_RECONSTRUCTION__v1.0__2026-12-12.py

Use --seed and --draws for replication. The CLI emits JSON on stdout. Review changed evidence and issue a revised register before accepting changed digests. The test filename follows archival naming and requires the explicit invocation above.
