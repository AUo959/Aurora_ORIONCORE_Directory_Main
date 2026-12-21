# Executive Summary

We propose building a **multi-layered global forecasting twin** by integrating the existing GUMAS simulation engine with the QGIA inference stack. The core idea is to maintain a continuously-updated **latent state** (`S_t`) of world actors (e.g. regimes, economies, alliances, unrest) anchored to **real-world observables** (`O_t`). In practice, this means: (1) ingesting diverse data streams (conflict events, economic indicators, news sentiment, etc.), (2) running a Bayesian state-estimation layer to update global state variables, (3) evolving those states forward via the simulation engine (Monte Carlo ensembles), and (4) extracting probabilistic forecasts for well-defined events (coups, conflicts, sanctions, etc.). Crucially, we insert an **audit and calibration loop** (“Loop Nexus”) that enforces deterministic replay, lineage hashing, sensitivity checks, and drift monitoring. This ensures all forecasts are reproducible and statistically validated (e.g. calibrated Brier scores).  

Our deliverables include: 

- A **Global State Vector Spec v1** (table) listing ~40 latent variables (e.g. “Regime Stability”, “Coercive Capacity”, “Economic Stress”), each defined with units/range, prior distribution, observable proxies (like Polity score, GDP growth, protest count from ACLED【45†L106-L114】), update frequency, biases, and related forecast questions. 

- A **L0–L5 System Architecture** diagram and mapping, showing how data ingestion, feature-store, nowcasting, simulation, forecasting, calibration, and governance layers connect. We ground this in the existing codebase: for example, the `aurora-cloudbank-symbolic` service acts as the hub (orchestrator, memory, drift-detection)【126†L55-L63】, with satellites like *AuroraOS* (runtime agent execution) and *cloudbank-quantum-en* (quantum encryption via `QuantumBridge`【99†L42-L50】). We will specify APIs between layers (e.g. state-update REST routes, simulation triggers, forecast-report outputs).

- A **Loop Nexus Test Suite**: a recursive validation harness enforcing (a) deterministic replay (same seed+inputs ⇒ same forecast), (b) *lineage hashing* (each run’s data + code version is SHA-hashed and appended), (c) sensitivity tests (small perturbations in inputs produce monotonic forecast changes), (d) tamper detection (flags if forecast payload deviates from logged lineage), and (e) drift detection (monitor input feature distributions and output errors). We detail each test’s pass/fail criteria and example pytest cases (e.g. verifying fixed-seed replay, verifying drift detector triggers above threshold【126†L122-L126】).

- A **Data & Ground Truth Catalog** (table) of priority sources by type. We cover ACLED (conflict events, weekly update【45†L106-L114】), UCDP (global violence, annual release【108†L59-L67】), COW Formal Alliances【65†L113-L121】, SIPRI military stats【118†L237-L242】, World Bank/IMF economics【110†L16-L24】, UNHCR refugees, GDELT media events【123†L185-L193】, IEA/EIA energy data【125†L344-L352】, sanctions lists (OFAC/UN), etc. For each we note coverage (global?), frequency, biases (e.g. under-reporting, censorship), and which latents they inform.  

- A **Calibration & Evaluation Plan** using rolling-origin backtests. We will score forecasts with proper scoring rules (Brier score for binary events【105†L162-L170】, log loss for multi-class) and reliability diagrams for calibration. Baselines include climatology or simple autoregressive models. We’ll run ablations (drop news vs econ vs alliance data) to measure impact, and subgroup analysis (regions, regime-types). Minimum skill thresholds will be set (e.g. Brier improvements over base rate). We align this with hybrid-forecasting best practices: for example, the SAGE system weighted human+model forecasts and explicitly calibrated probabilities【104†L39-L47】.

- A **90-day Implementation Roadmap** with milestones and test gates. Early tasks include finalizing the State Vector Spec and building the feature store (Days 1–30), then implementing the nowcasting filter and hooking in the simulation API (Days 30–60), followed by question definitions, calibration harness, and Loop Nexus integration (Days 60–90). Each phase has unit/integration tests (e.g. “seeded runs reproduce exactly”, “drift detector flags known anomalies”). The timeline will be depicted in a mermaid Gantt chart.

**Repositories Consulted:** We reviewed key files in the provided codebase for architecture. In particular, the `aurora-cloudbank-symbolic/constellation.config.ts` defines the hub-and-satellite services and drift thresholds【126†L55-L63】【126†L73-L81】, and the `QuantumBridge` code (in `src/bridges/quantum-en/bridge.ts`) outlines how the quantum encryption service is called【99†L42-L50】. These informed our L0–L5 mapping. (See endnotes for a full list of files reviewed and citations from code.)

# Global State Vector Spec (v1)

We propose the following **latent state variables** (25–50) to represent global dynamics. Each entry lists: **Definition**, **Units/Range**, **Prior** (distribution), **Observables/Proxies**, **Update Frequency**, **Biases/Notes**, and **Influenced Forecast Questions**. For example:

| Variable                    | Definition                                                       | Units / Range              | Prior (Example)           | Observables / Proxies                                          | Update Frequency      | Biases/Notes                                              | Forecast Questions (impact)                                         |
|-----------------------------|------------------------------------------------------------------|----------------------------|---------------------------|----------------------------------------------------------------|-----------------------|-----------------------------------------------------------|---------------------------------------------------------------------|
| **Regime Stability**        | Cohesion of current government/elites (0=fragile, 1=solid)       | [0,1]                      | Beta(5,1) (skew→stable)    | Polity/V-Dem score, protest counts (ACLED【45†L106-L114】), coup history, leader tenure | Monthly/Quarterly      | Biased by state media; under-reports hidden dissent         | Coups, civil unrest, regime change                                   |
| **Economic Stress**         | Deviation of GDP growth/unemployment from trend (normalized)      | Standardized Units         | Normal(0,1)                | GDP growth (World Bank), unemployment (IMF), inflation, currency rate changes          | Quarterly             | GDP lags; unemployment underestimates informal sectors     | Social unrest, migration, government collapse                        |
| **Military Capability**     | Relative military power index of state (composite)                | 0–10 scale                 | Normal(5,2)                | SIPRI military expenditure【118†L237-L242】, active personnel, arms imports (SIPRI)    | Annual               | Secrecy in arms; may omit paramil. forces (China)         | Interstate conflict onset, deterrence behavior                      |
| **Alliance Strength**       | Credibility of security ties (0=weak,1=strong)                    | [0,1]                      | Beta(2,2)                  | COW formal defense pacts【65†L113-L121】, joint exercises, diplomatic visits            | Event-driven (when updated) | Treaty ratification lag; informal pacts omitted             | Interstate war risk, coalition formation                             |
| **Social Cohesion**         | Popular support cohesion (0=fragmented,1=unified)                | [0,1]                      | Beta(3,1)                  | Homogeneity metrics, ethnic fractionalization, sectarian protests (ACLED)             | Monthly/Quarterly      | Proxy from protests may undercount passive dissent         | Civil conflict, coup probability                                    |
| **Leader Resolve**          | Tendency of leader to use force (0=low,1=high)                    | [0,1]                      | Beta(2,5) (cautious prior) | Leader speeches (encoded sentiment), public opinion polls, election margins            | Event-driven          | Hard to measure; possibly inferred from public rhetoric    | Escalation of disputes, misperception/conflict surprises            |
| **Sanctions Pressure**      | Intensity of external sanctions on state                           | 0–10 count of sanction types| Poisson(λ)                 | Number of UN/US sanctions rounds (OFAC/UN lists), trade embargo news                   | Monthly              | Delays between sanction announcement and effect           | Economic stress, regime change, policy shifts                       |
| **Economic Dependency**     | Trade dependency ratio of critical goods                           | [0,1] (% of GDP)           | Normal(μ,σ) from trade data| Export/import share of oil/food (WDI), supply-chain index (WTO/IMF)                   | Quarterly             | Official trade stats lag; illicit trade uncounted         | Vulnerability to embargo, trade-war outcomes                        |
| **Energy Security**        | Risk from energy disruptions (0=secure,1=high risk)                | [0,1]                      | Beta(2,2)                  | Oil/gas import dependency (EIA), pipeline chokepoint alerts, OPEC production changes  | Monthly              | Reports may be politicized; weather effects to control for| Fuel shortages, trade shocks, geopolitical tensions                 |
| **Public Sentiment**        | Net public mood about government (−1 to 1)                         | [−1,1]                     | Normal(0,0.5)              | Social media sentiment trends (GDELT/Media), protest volume (ACLED)                   | Daily/Weekly          | Bots/influence ops skew signal, media censorship           | Revolution risk, conflict propaganda effectiveness                  |
| **Border Tension**          | Military tensions at border (0=none,1=high standoff)               | [0,1]                      | Bernoulli(p)               | Number of border incidents (news, ACLED), troop deployments near border (satellite)   | Daily (automated)     | Minor skirmishes under-reported; open-source limit        | Interstate escalation, war scenarios                                |
| **Government Legitimacy**   | Public/legal legitimacy (0=none,1=full)                            | [0,1]                      | Beta(4,1) (prior democracy)| Election fairness index (V-Dem), opposition arrests, NGO closures                    | Annual               | Autocracies report biasedly; metric based               | Coup likelihood, protest organization                              |
| **Negotiation Leverage**    | Diplomatic strength (0=weak,1=strong)                              | [0,1]                      | Uniform(0,1)               | Reserve currency share (IMF COFER), diplomatic clout (treaties count)                 | Quarterly/Annual      | Historical lag; intangible “soft power” hard to measure   | Sanction effectiveness, alliance formation                        |
| **Internet Freedom**        | Openness of information environment (0=closed,1=open)             | [0,1]                      | Beta(1,3)                  | Press freedom index, internet shutdown reports (NetBlocks)                           | Monthly              | Indices lag by year; sudden bans only in news            | Protest mobilization, rumor spread rates                           |
| **Nuclear Posture**        | Aggressiveness of nuclear policy (0=defensive,1=offensive)         | [0,1]                      | Bernoulli(0.1)             | Public statements, number of tests, alert status (IAEA reports, media)                | Event-driven          | Official secrecy; classification ambiguity               | Extreme escalation risk, diplomatic signaling                      |
| **Regional Tension**        | Volatility index of region (0=calm,1=volatile)                     | [0,1]                      | Beta(2,2)                  | Neighbor conflicts count (ACLED/UCDP), major protests, coup events                    | Weekly               | Depends on quality of regional data                      | Spillover war risk, refugee flow increases                         |
| **Environmental Stress**    | Disruption from climate/natural disasters (0=none,1=extreme)       | [0,1]                      | Beta(2,3)                  | Recent disasters, crop shortfalls (EMDAT), price spikes (World Bank, FAO)             | Event-driven          | Under-reporting in weak states; long-term trends needed  | Mass migration, internal conflict (resource wars)                  |
| **Internet Disinformation** | Degree of false/misleading content spread (0=low,1=high)          | [0,1]                      | Beta(1,3)                  | Volume of identified fake news (social platforms), government fact-checking stats      | Daily               | Detection incomplete; censorship bias                    | Perception of events, internal trust erosion                       |

*(Table 1: Global State Vector variables with definitions, priors, data proxies, etc.)* 

This table is illustrative; in practice we will refine variables via expert elicitation and data availability. Each latent is a **probabilistic state**. Priors may derive from historical base-rates (e.g., coups per year) or theoretical distributions. Observables come from trusted sources (e.g. ACLED【45†L106-L114】, World Bank/IMF data【110†L16-L24】, SIPRI【118†L237-L242】). Update cadences reflect data frequency (e.g. ACLED weekly, WDI quarterly). Biases note systematic issues (e.g. censorship, reporting gaps).  Each latent influences specific forecast questions (e.g., *Regime Stability*→“coup risk,” *Economic Stress*→“social unrest,” *Energy Security*→“export shocks”).

# System Architecture (L0–L5)

Our system is organized in six layers (L0–L5), each corresponding to code modules and data flows. The high-level architecture is illustrated below:

```mermaid
flowchart LR
  subgraph L0[Data Ingestion]
    O1[ACLED Events]
    O2[World Bank WDI]
    O3[GDELT News]
    O4[Other APIs]
  end
  subgraph L1[State Estimation]
    ES[Ensemble Filter / Nowcaster]
  end
  subgraph L2[Simulation Engine]
    SIM[GUMAS Simulation API]
  end
  subgraph L3[Forecast Extraction]
    FQ[Forecast Questions Module]
  end
  subgraph L4[Calibration & Backtest]
    CAL[Scoring & Calibration Engine]
  end
  subgraph L5[Governance & UI]
    UI[Analyst Dashboard & Logs]
    AUDIT[Audit Trails]
  end

  O1 --> ES
  O2 --> ES
  O3 --> ES
  O4 --> ES
  ES --> SIM
  SIM --> FQ
  FQ --> CAL
  CAL --> UI
  CAL --> AUDIT
```

- **L0 – Ingestion**: We implement adapters to fetch/ingest each data source. This corresponds to code under a data pipeline or “feature store” module. For example, we may add a module `aurora_cloudbank_symbolic/data_ingest.py` that interfaces with ACLED (via their API), World Bank WDI (via REST), GDELT (daily CSV), etc. Data are timestamped, preprocessed (e.g. conflict counts per country), and stored in a time-series feature store (e.g. a database or Pandas cache).  

- **L1 – State Estimation (Nowcasting)**: We use a probabilistic filter (e.g. particle filter or ensemble Kalman) to update latent states given new observations. In code, this could be a new module (`state_estimation.py`) using Bayesian updating or sampling, perhaps leveraging existing `drift_detector.py` for anomaly detection of latent drifts【89†L25-L29】. The filter’s API might be a function `update_state(current_state, observations) → new_state_dist`. Analyst inputs (priors or overrides) are accepted via an API endpoint (FastAPI route) and logged for audit.  

- **L2 – Simulation Engine**: The GUMAS simulation runs in this layer. We wrap it behind an API (e.g. `/simulate`) that takes current state distributions and scenario parameters, and returns multiple rollout traces. For integration, we reuse the hub service (`aurora-cloudbank-symbolic`) and/or *AuroraOS* executor for running simulations. The `constellation.config.ts` indicates that the hub provides “orchestration” and “drift-detection”【126†L55-L63】, so it can queue simulation tasks (TaskQueue). We ensure *seeded determinism* by passing a fixed RNG seed. The output is a collection of state trajectories and event logs.

- **L3 – Forecast Extraction**: This module defines the formal forecast questions (our catalog) and scans each simulation log for occurrences (e.g. “Did country X have a coup event within 180 days?”). We implement this in a code module (e.g. `forecast_questions.py`) that contains question templates and resolution logic. For example, a coup question is resolved by detecting an “executive removed” event (matching RAND’s criteria【50†L32-L40】). The output is a probability distribution (fraction of runs with event) which is returned and logged.  

- **L4 – Calibration & Backtesting**: We develop a backtest harness (`evaluation.py`) that takes historical data and simulates “pretend forecasts” to evaluate scores. This uses rolling-origin: e.g., use data up to year N to forecast N+1..N+h, then compare to actual. We compute **Brier scores** (BS) and log loss using proper formulas【105†L162-L170】, generate reliability diagrams, and perform ablations. Calibration (e.g. Platt scaling) can be applied if outputs are systematically biased (as done in hybrid systems【104†L39-L47】). Results (scores, calibration curves) go to dashboards.

- **L5 – Governance & Analyst Interface**: This layer handles user interaction, overrides, logging, and safeguards. We’ll leverage existing audit modules (`insight_ledger` from code) to record all forecasts and assumptions. A web UI (FastAPI + React) lets analysts view forecasts, override inputs, and see rationale. All user actions are attached to a “context tag” and stored. We reuse or extend the `monitoring/` modules for drift alerts【126†L122-L126】 (e.g. if inputs change >15%, trigger recheck). Model cards are auto-generated for each deployment.

In summary, each layer maps to specific code components (some existing, some new). For example, the **QuantumBridge** code illustrates how the hub service connects to the quantum encryption satellite【99†L42-L50】; similarly we will implement state-estimation and forecast endpoints in the hub. The **constellation.config.ts** demonstrates the orchestrator/satellite topology【126†L55-L63】. Our architecture diagram (above) shows the data and control flow from raw signals (L0) through state and simulation to actionable forecasts and audits (L5).

# Loop Nexus Test Suite

To enforce **continuous validation**, we design a “Loop Nexus” that automatically tests each forecasting cycle. The suite includes:

- **Deterministic Replay Test:** Verify that with identical inputs and RNG seed, the entire pipeline produces the same outputs and hash. *Pass criterion:* Running the full pipeline twice without intervening changes yields identical forecast vectors (within floating-point tolerance) and the same recorded lineage hash. Example test: set seed, run pipeline on synthetic inputs, compare outputs to saved baseline.

- **Lineage Hash Integrity:** After each run, we append a SHA-256 hash of (all inputs + code version + config) into the output log. The test asserts this chain is unbroken. *Pass:* The log’s stored hash matches a recomputed hash of (prev_hash + new data). Any tampering with inputs or code breaks the chain. (This uses the symbolic hash mechanism referenced in code【88†L839-L846】.)

- **Sensitivity Perturbation:** For each forecast question, apply small perturbations to an input indicator and ensure forecast moves in the correct direction (monotonic response). E.g., slightly increase observed protest count; a forecast for “civil unrest” should not decrease. *Pass:* Each controlled perturbation yields an expected directional change or no change only if at extreme values. This guards against non-monotonic bugs.

- **Tamper-Detection on Payload:** Ensure the final forecast output file is cryptographically tied to the lineage. For instance, include an HMAC or signature of the forecast object using the lineage hash as key. *Pass:* Any post-hoc editing of forecast probabilities triggers a mismatch on signature verification.

- **Drift Detection Monitoring:** Continuously track input feature distributions (e.g. using population stability index) and model performance metrics. We port the existing `drift_detector.py` logic【89†L25-L29】 to monitor e.g. if prediction errors or input stats change beyond a threshold (configurable, e.g. 15% divergence【126†L122-L126】). *Pass:* Any drift above threshold raises an alert (test simulates a drift by injecting outlier input and expecting the monitor to flag it).

These tests are automated as pytest suites (e.g. `test_loop_nexus.py`) and integration tests. For example, one unit test asserts `LoopNexus.run_cycle()` returns a report with zero failed gates when given static data. Another integration test seeds the pipeline, modifies one input flag, and asserts drift is flagged. In practice, forecasts will only be published if all loop tests pass (or alerts are resolved). This “always-on” loop makes the system an epistemic engine, not a black box.

# Data & Ground Truth Catalog

We prioritize open, authoritative data sources. The table below summarizes key datasets:

| **Type**                    | **Examples / Source**         | **Measures**                        | **Update**    | **Biases/Notes**                       | **Informs Latents**                      |
|-----------------------------|-------------------------------|-------------------------------------|---------------|-----------------------------------------|------------------------------------------|
| **Conflict/Events**         | ACLED (political violence)【45†L106-L114】, UCDP GED【108†L59-L67】, GTD | Event counts (battles, protests, casualties) | Weekly (ACLED), Yearly (UCDP), Daily (GDELT【123†L185-L193】) | Under-reporting in autocracies; media bias | *Social Cohesion*, *Regime Stability*, *Regional Tension* |
| **Alliances/Treaties**      | COW Formal Alliances【65†L113-L121】, DCAD (defense agreements) | Binary ties (alliance, pact)       | As they occur (annual release) | Excludes informal commitments; focus on formal defense pacts | *Alliance Strength*, *Deterrence*       |
| **Economic Indicators**     | World Bank WDI【110†L16-L24】, IMF WEO, UNCTAD trade data | GDP, trade volume, inflation, unemployment | Quarterly/Annual (some monthly) | Lag in reporting; revisions; hidden informal econ | *Economic Stress*, *Economic Dependency* |
| **Sanctions Data**          | UN/US Sanctions Lists (OFAC)  | Sanction episodes (country, type)  | Real-time updates | Public sanctions only; black markets unaffected | *Sanctions Pressure*, *Economic Stress* |
| **Leadership/Regime**       | Polity, V-Dem (democracy scores) | Regime type, leader transitions    | Annual      | Subjective codings; retropsective updates | *Government Legitimacy*, *Audience Costs* |
| **Military Capability**     | SIPRI Military Expenditure【118†L237-L242】, IISS Military Balance | Defense budgets, force size       | Annual      | Secrecy in some countries; excludes militia costs (China) | *Coercive Capacity*, *Arms Race*      |
| **Migration/Refugees**      | UNHCR Refugee Stats            | Refugee/IDP counts                | Annual      | Under-counts chaotic flows             | *Social Cohesion*, *Humanitarian Strain* |
| **Energy (Oil/Gas)**        | IEA Monthly Oil Data【125†L344-L352】, EIA, OPEC reports | Production, consumption, prices    | Monthly     | Forecast data often proprietary; political reporting lags | *Energy Security*, *Economic Stress* |
| **Information/Narratives**  | GDELT Event Graph【123†L185-L193】, Media sentiment APIs | Mention frequencies, sentiment   | Daily (GDELT updates at 6AM) | Language bias (more English), censorship | *Public Sentiment*, *Propaganda Intensity* |
| **Others**                  | UNHCR, World Bank food prices, etc. | Migration, commodity prices | Varies       | Often coarse periodic data           | *Economic Stress*, *Population Pressure* |

*(Table 2: Data sources, biases, and latent impacts)*

All these sources feed the feature store (L0) and ground-truth our forecasts. For example, ACLED provides near-real-time conflict events【45†L106-L114】, while UCDP’s annual conflict dataset【108†L59-L67】 offers historical validation. SIPRI’s open database is the gold standard for military spending【118†L237-L242】. We note update cadences: e.g. IEA’s Monthly Oil Data (MODS) is updated monthly with 6–18 month forecasts【125†L344-L352】. We catalog access methods (APIs, CSV downloads) and known biases (e.g. media coverage bias, authoritarian under-reporting). Each data type is mapped to latent variables: e.g. SIPRI → *Military Capability*, WDI → *Economic Stress*, GDELT → *Narrative Signals*, etc. In the final system, each data ingestion module will tag data quality and missingness (e.g. ACLED gap in closed societies).

# Calibration & Evaluation Plan

We adopt a rigorous backtesting framework from forecasting science. Key elements:

- **Rolling-Origin Backtests:** Slide a training window over history. At each step, use data up to time *t* to estimate state and forecast events over *t+Δ*. Then compare forecasts to actual events in that holdout period. This simulates real forecasting conditions (no lookahead).

- **Scoring Rules:** Use **Brier Score** for binary/categorical questions (mean squared error of probabilities)【105†L162-L170】, and **Logarithmic Score** for multi-outcome forecasts. Lower Brier/log-loss indicates better accuracy. We also decompose Brier into reliability (calibration) and resolution. Calibration plots (reliability diagrams) are produced for each question: the fraction of times an event happened vs forecasted probability bucket.

- **Baselines:** Compare our system against simple benchmarks: e.g. climate (historical frequency), persistence (e.g. last-period = next-period), and simple logistic regression on lagged variables. The model must substantially beat these baselines.

- **Subgroup Analysis:** Evaluate performance across slices (regions, democracy levels, data-rich vs poor). For instance, check if forecasts in authoritarian countries (with noisy data) have higher error. This uncovers blind spots.

- **Ablations:** Systematically disable input categories to quantify value. E.g. "No-news" ablation: ignore GDELT text, see how Brier changes for conflict forecasts. If dropping economic signals degrades economic shock forecasts by X points, it validates data importance. These experiments isolate contributions of each module.

- **Calibration:** Apply methods like isotonic regression or Platt scaling if the raw ensemble outputs are miscalibrated. (The SAGE hybrid study found calibrating combined forecasts improved reliability【104†L39-L47】.) We will include an automated recalibration step in L4.

- **Drift & Retraining:** Continuously monitor performance metrics. If average forecast error deteriorates (e.g. Brier score drifts upward beyond a threshold), that signals model/data drift. We log these events, and use them to trigger retraining or model updates.

We will establish **performance thresholds** for operational readiness. For example, require mean Brier improvement >10% over baseline, and calibration error <0.05 for key question classes. Metrics and results are logged in a dashboard for stakeholder review.

# 90-Day Implementation Roadmap

```mermaid
gantt
    title 90-Day Roadmap
    dateFormat  YYYY-MM-DD
    section Phase 1: Foundation
    Finalize state-vector spec         :done,   des1, 2026-02-01, 10d
    Build feature-store pipelines      :done,   des2, after des1, 10d
    Implement data adapters (ACLED, WDI, GDELT) :done,   des3, after des2, 14d
    section Phase 2: State & Simulation
    Develop nowcasting module (L1)     :done,   des4, after des3, 14d
    Integrate simulation API (L2)      :done,   des5, after des4, 14d
    Define forecast questions (L3)     :done,   des6, after des5, 10d
    section Phase 3: Calibration & Integration
    Backtest harness & scoring (L4)    :active, des7, after des6, 14d
    Loop Nexus implementation (L5)     :         des8, after des7, 10d
    User interface & audit logging     :         des9, after des8, 10d
    section Milestones & Tests
    Unit tests for L0-L3               :         test1, 2026-03-15, 2d
    Integration tests + review         :         test2, after des9, 5d
    Deploy prototype for review        :         test3, after test2, 5d
```

**Milestones:** By Day 30, we have ingest pipelines and a draft spec. Day 60: state estimation and simulation chain working with synthetic data. Day 90: end-to-end forecasting with calibration and loop tests passing. Each sub-task includes unit tests (e.g. “ACLED loader returns correct structure”) and integration tests (e.g. “given known inputs, forecasts match reference”). Test gates include the Loop Nexus checks and calibration benchmarks. 

**Note:** We assume *no fixed constraints* (e.g. ensemble size can be chosen, initial prior distributions to be elicited). All assumptions (e.g. data availability, computational resources) will be documented. The system is built incrementally to be extensible (e.g. new variables or regions can be added after MVP).

**Sources:** We based our approach on established data and frameworks: conflict data from ACLED【45†L106-L114】 and UCDP【108†L59-L67】, alliance data from COW【65†L113-L121】, and annual military spending from SIPRI【118†L237-L242】. Scoring and hybrid forecast literature informs our evaluation【104†L39-L47】【105†L162-L170】. The constellations config and bridge code guided our architecture mapping【126†L55-L63】【99†L42-L50】. 

