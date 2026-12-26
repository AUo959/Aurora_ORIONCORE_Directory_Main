# Orion 5C • When could the complete station operate?

Carry three working epochs into Phase 6. Use 2056 for a high-throughput build, 2060 for an intermediate build and 2073 for a slower one. Keep a 2103 stress case. These rounded scenario medians describe first commissioning at full mass. A mature residential watch may be years later. No date is selected for L1.

## Historical alternatives

[Phase 5B](https://github.com/AUo959/Aurora_ORIONCORE_Directory_Main/pull/209) records the 2038 Project Reflex lineage and 2023 fleet service. [Phase 3](ORION__REPORT__INDUSTRIAL_HISTORY__v1.0__2026-12-12.md) also finds a 2024 habitat expansion. A literal single history with Reflex preceding all Orion activity fails those dates. A later computing lineage could attach to an older institution. Alternatively, the earlier dates could belong to another continuity. Keep both readings open. Neither reconstruction assigns a date offset or credits existing mass. The early-build case allows pre-Reflex work without attempting to reproduce a 2024 expansion.

The study starts at 2026 as a modeling choice. Calendar years refer to the reconstructed physical history. Repository timestamps, station watches and simulated GUMAS steps never advance one another here.

## Conditional commissioning dates

Each cell gives the median calendar year with the middle 80% in parentheses. The final columns count completions before 2056 out of 10,000 matched trials per case.

| Gross delivery t/year | Construction independent of Reflex | Construction waits for Reflex | Independent | Waits |
|---:|---:|---:|---:|---:|
| 1,500 | 2102.5 (2097.3–2107.6) | 2102.7 (2098.4–2107.6) | 0 | 0 |
| 3,000 | 2073.0 (2068.3–2077.8) | 2073.0 (2069.5–2077.8) | 0 | 0 |
| 6,000 | 2059.5 (2054.3–2066.1) | 2059.6 (2055.2–2066.2) | 2,147 | 1,754 |
| 12,000 | 2055.8 (2051.0–2065.8) | 2055.9 (2051.2–2066.0) | 5,185 | 5,083 |

At 12,000 t/year the mathematical lower bounds are 2043 and 2046. With every favorable endpoint, the yard opens in 2033, construction takes seven years, computing finishes in 2042 and commissioning takes one year. Waiting until 2038 moves construction completion to 2045. These endpoints are deliberately optimistic. At 3,000 t/year even the early start needs 28 years of delivery and one of commissioning, reaching 2062.

The modest median effect of Reflex follows partly from the assumptions. Mean yard readiness is 2041, already after 2038. At 6,000 t/year delivery finishes last in 6,693 early-build trials. At 12,000, assembly finishes last in 7,431. The most informative next measurement is how many tonnes can be installed, connected and inspected per year. At Phase 3's illustrative 45 t per lot, 6,000 t/year alone takes 134 lots annually. Routine provisioning cannot simply be extrapolated to that scale.

## What the experiment assumes

All ranges in the [scenario file](../catalog/ORION__SCENARIOS__TEMPORAL_RECONSTRUCTION__v1.0__2026-12-12.json) are independent uniform stress inputs selected for exploration. No empirical likelihood weights or observed industrial growth rates are available. CloudBank replays seed 42 across all eight cells. The 80,000 evaluations share 10,000 parameter sets. No cross-case probability is implied.

- Authorization takes 2–8 years and yard preparation another 5–15. Only the second history delays physical assembly and deliveries until at least 2038. Both allow earlier yard preparation.
- Phase 3's ledger charges the entire 84,000 t to one supply stream at 90–100% retention. Using the Earth column for accounting leaves the actual source unresolved. Delivery and installation overlap perfectly at constant rates. Assembly absorbs 3,000–12,000 retained tonnes annually. Completion waits for the slower process.
- Power and heat rejection take 10–25 years from baseline, crew transport and return readiness 9–24, computing 4–15 from Reflex. Final integration takes 1–4 years after the last prerequisite. The model assumes each capability eventually succeeds.
- These readiness dates stand in for engineering programs. No trajectory, funding stream, radiation protection, closed life support, thermal budget, crew certification, passenger manifest or evacuation path has been demonstrated. No full station actor session was run.

Phase 6 should test the same histories with finite production ramps, site-specific useful payload, competing cargo and passenger traffic, and a failed return connection. Require actual outbound and homebound capacity before admitting residents. Reject infeasible histories even if their dates fit. The Pilot retains chronology and canon decisions.

## Replay

From the ORIONCORE root set CLOUDBANK to a checkout of AUo959/aurora-cloudbank-symbolic at 2b0a7a2dfac44d4bcb33328d814efdaea6488e08. The analysis checks the engine digest before loading. Run both commands with Python 3.

    python tools/ORION__ANALYSIS__TEMPORAL_RECONSTRUCTION__v1.0__2026-12-12.py
    python tests/ORION__TEST__TEMPORAL_RECONSTRUCTION__v1.0__2026-12-12.py

Output order is rate, wait flag, P10, P50, P90, count by end of 2055 and last prerequisite counts. Quantiles use zero-based sorted index floor(q times sample size). Tests check bounds, constraints, replay and paired ordering.
