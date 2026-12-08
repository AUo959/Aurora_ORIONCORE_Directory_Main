# PK-04 | GUMAS Ensemble Forecasting Platform — Specification
**Purpose:** Geopolitical probabilistic forecasting built on the GUMAS simulation engine.

---

## System Architecture (8 Components)

**1. Data Ingestion Layer**
Structured data (GDP, trade, military expenditure), event data (ACLED, ICEWS, GDELT), unstructured NLP (news, social media, speeches). Timestamped raw data lake.

**2. Feature Store**
Centralized single source of truth for time-aligned ML features. Serves both state-estimation engine and simulation. Queryable by time + entity. Metadata-tagged with update lags and known biases.

**3. State Estimation / Nowcasting**
Particle filter or ensemble Kalman filter fuses noisy signals into latent geopolitical state estimates (political stability, public unrest, economic stress per actor). Bayesian updates with analyst override injection. Propaganda detection via divergence from expected trends; free-media sources weighted higher.

**4. Simulation & Ensemble Generation**
N Monte Carlo rollouts from GUMAS engine (seeded). Each run: nowcast state → scenario parameters → event sequence over forecast horizon. Ensemble distribution = possible future space. Reproducible via stored state + seeded determinism.

**5. Forecast Question Module**
Templates with precise resolution criteria. Parses simulation event logs to detect outcome occurrences. Outputs: probability per question (% of runs where event occurred), confidence intervals from ensemble spread.

**6. Calibration & Backtesting Harness**
Rolling-origin backtesting. Scoring: Brier score, log loss, reliability diagrams. Post-hoc calibration via Platt scaling or isotonic regression. Ablation tests per data source category. Drift detection via KL-divergence → triggers retraining.

**7. Explanation & Audit Logging**
Every forecast: input data snapshot, state variable estimates, simulation parameters, run outcomes. Explanation summaries of driving factors. Config-hash versioning enables exact replay of any historical forecast.

**8. Analyst-in-the-Loop Tools**
Override data inputs; assumptions registry for manual inputs; AoC (Alternative Hypotheses) comparisons; red-team simulations. Dashboard shows forecast distributions, risk indicators, performance history.

---

## Forecast Question Domains (30+)

| Domain | Example Question | Resolution Source | Scoring |
|--------|-----------------|------------------|---------|
| Leadership Change | "Will leader X be replaced in 90 days?" | Official gov't announcements | Brier |
| Coups | "Successful coup in Country Y within 180 days?" | RAND coup criteria: non-electoral removal of head of gov't | Brier |
| Interstate Conflict | "Militarized confrontation between A and B in 90 days?" | MID dataset or ACLED armed clash | Brier |
| Alliance Formation | "Will A and B sign formal defense pact within 180 days?" | COW alliance format, official treaty registries | Brier |
| Territorial Dispute | "Cross-border military skirmish A-B in 90 days?" | ACLED cross-border event | Brier |
| Cyber Attack | "State-level cyberattack X→Y in 180 days?" | Confirmed open-source cybersecurity reports | Brier |
| Nuclear Signaling | "Country X nuclear test or posture shift in 180 days?" | IAEA/UN reports | Brier |
| Trade Disruption | "Country X trade volume drop >20% YoY in 90 days?" | IMF/WB statistical release | Brier |
| Energy Shock | "≥20% oil export drop through chokepoint Y in 90 days?" | Verified shipping/economic data | Brier |
| Sanctions | "New sanctions regime imposed on Country Z in 90 days?" | OFAC/UNSC lists | Brier |

---

## IR Theory → Model Variable Map

| Concept | Model Component | Data Proxies |
|---------|----------------|-------------|
| Security Dilemma | Mutual threat perceptions, defense build-up | Military expenditure (CINC, SIPRI), border tension events |
| Alliance Credibility | Alliance-tie strength, risk-sharing offsets | COW formal alliances, joint exercises |
| Audience Costs | Leader resolve, reputation variable | Regime type (Polity), election timing, public opinion |
| Diversionary War | Regime fragility, protest propensity | V-Dem indicators, ACLED protest counts, inflation |
| Sanctions → Economic Strain | Sanction intensity, economic stress index | OFAC/UN lists, GDP growth, commodity prices |
| Economic Stress → Regime Durability | Regime stability latent, coup probability | Unemployment, inflation, currency crises |
| Coercive Capacity | Effective military strength | Defense spending, active personnel (IISS, COW) |
| Information Operations | Misinformation flag, censorship index | GDELT sentiment, press freedom indices |
| Escalation (cyber↔kinetic) | Conflict mode state | Recorded cyber incidents, diplomatic spats, military alerts |
| Coup Likelihood | Coup latent, leader tenure | Coup history, military influence scores |
| Trade Disruption | Trade flow vulnerability index | WTO/IMF trade volumes, chokepoint data |
| Energy Security | Dependence index, shock potential | BP stats, pipeline/network data |
| Regional Fault Lines | Region-specific triggers | Ethnic fractionalization, historical conflict data, alliance ties |

---

## Data Sources & Biases

| Source | Type | Frequency | Key Biases | Latents Informed |
|--------|------|-----------|-----------|-----------------|
| ACLED | Conflict/protest events | Weekly | Under-reports in closed societies | Civil violence intensity, actor networks |
| UCDP | War onset/battle deaths | Annual | Better on large wars; threshold bias | War onset indicators |
| GDELT/ICEWS | Coded diplomatic events | Daily | English-heavy; propaganda noise | Broad geopolitical activity |
| World Bank/IMF | GDP, trade, inflation | Quarterly | Lagging; revisions; informal economy unmeasured | Economic stress indices |
| COW Alliances | Formal treaty networks | Periodic | Excludes informal pacts | Alliance networks, trust levels |
| Polity/V-Dem | Regime type scores | Annual | Categorical oversimplification | Regime stability, elite cohesion |
| OFAC/UNSC Sanctions | Active sanctions lists | Real-time | Legal only; informal pressure excluded | International pressure, economic restriction |
| SIPRI/IISS | Military capabilities | Annual | Partial observability; hidden deals | Force balance, escalation potential |
| IEA/EIA/BP | Energy production | Monthly/Annual | Member-country reporting errors | Energy security shocks |

---

## Evaluation Framework

- **Method:** Rolling-origin backtesting (train on t, test on t+h, iterate)
- **Metrics:** Brier score (binary), log loss (multi-class), reliability diagrams, ROC/AUC
- **Baselines:** Climatological frequency, lagged logistic regression, persistence model
- **Subgroup analysis:** Region, regime type, data-rich vs. data-poor
- **Ablation:** Disable data source categories, measure skill drop
- **Thresholds:** Mean Brier < 0.20 on conflict questions; calibration error < 0.05 for deployment
- **Drift:** KL-divergence monitoring on feature distributions → triggers quarterly retraining

---

## 90-Day Roadmap

**Month 1** — Data pipelines (ACLED, COW, World Bank); feature store schema; state estimation prototype (Bayesian filter on instability latent); prototype coup question on 2021–2024 data.

**Month 2** — Batch simulation interface (seeded runs, result logging); 10–20 question catalog; calibration framework design; backtesting harness; analyst UI mockups.

**Month 3** — Full Kalman/particle filter; Bayesian parameter learning; 30-question catalog complete; evaluation dashboard (Brier, reliability plots, ablation); assumptions registry; model cards + audit logging; governance policies.

---

## Design Invariants

- Reproducibility: seeded determinism + stored state → exact forecast replay
- Auditability: every forecast traceable to exact model version + data snapshot
- Human-in-the-loop: analyst overrides logged in assumptions registry; AoC structured analysis
- Uncertainty communication: all forecasts include confidence intervals; overconfidence penalized by calibration scoring
- Off-limits: no individual-level predictions; no sub-72h election outcome forecasts
