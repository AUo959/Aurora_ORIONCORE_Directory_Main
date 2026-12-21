# Historical Fencing Duel Simulator — Research-Based Analysis

## Executive Summary

This report evaluates `duel_sim.py`, a Monte Carlo historical fencing simulator (v1.0.0), and its Scenario 3 output: 2,000 runs of a Renaissance-era longsword (German school) vs. rapier (Destreza) duel. The simulator demonstrates strong engineering fundamentals — stdlib-only design, seed-based reproducibility, full audit trails, and a cleanly extensible registry architecture. However, several modeling issues, a data-integrity bug, and gaps in historical grounding reduce the fidelity of its probabilistic outputs. The rapier/Destreza combatant wins ~59.6% of duels, which is directionally plausible but driven by compounding asymmetries in the parameter model rather than historically calibrated data.[^1][^2]

***

## Scenario 3 Results Overview

The simulation pits **Heinrich von Lichtenberg** (longsword, German school, skill=0.72, fitness=0.75, reach=0.60, experience=0.70) against **Marco della Porta** (rapier, Destreza, skill=0.72, fitness=0.68, reach=0.50, experience=0.65) across 2,000 seeded runs under Renaissance incapacitation rules.[^1]

| Metric | Heinrich (Longsword/German) | Marco (Rapier/Destreza) |
|---|---|---|
| Win probability | 38.55% (95% CI: 36.4–40.7%) | 59.60% (95% CI: 57.5–61.8%) |
| Mean wounds received | 1.226 | 0.891 |
| Lethal wound probability | 22.6% | 11.7% |
| Incapacitation probability | 59.6% | 38.6% |
| Mean final stamina | 0.428 | 0.548 |

Exhaustion occurred in only 1.85% of runs, with zero double-hits or mutual satisfaction outcomes. The exchange distribution is heavily right-skewed (mean=8.06, median=6.0, stdev=7.53, range 1–35), indicating many duels end quickly but a long tail exists for protracted fights.[^1]

***

## Code Architecture Strengths

### Design Quality

The simulator follows several best practices for Monte Carlo modeling:[^3]

- **Stdlib-only**: No external dependencies. The entire model runs on Python's `random`, `statistics`, `math`, `dataclasses`, and `json` modules, which makes it maximally portable and transparent.[^2]
- **Seed-based reproducibility**: Each Monte Carlo run uses `seed = base_seed + run_index`, guaranteeing exact replay. This is critical for auditability in probabilistic simulation.[^3]
- **Full audit trail**: Every exchange records attacker, defender, rolls, wounds, stamina, and a narrative description. The 13 MB output file preserves complete state for all 2,000 runs.[^1]
- **Registry-based extensibility**: Weapons, styles, and eras are stored in dictionaries (`WEAPON_REGISTRY`, `STYLE_REGISTRY`, `ERA_REGISTRY`). Adding a new weapon requires zero code changes — just a new dictionary entry.[^2]
- **Parametric transparency**: Every probability calculation is traceable to named inputs. No black boxes, no ML — this is a fully inspectable stochastic model.[^2]

### Monte Carlo Sample Size

At \(n = 2000\), the 95% confidence intervals on win probabilities are approximately ±2.1 percentage points, which is adequate for distinguishing the two fencers' outcomes. The standard error for a binomial proportion with \(p \approx 0.6\) and \(n = 2000\) is:[^4]

\[
SE = \sqrt{\frac{p(1-p)}{n}} \approx 0.011
\]

This yields tight enough intervals that the rapier's advantage is statistically significant, not a sampling artifact.

***

## Critical Bug: `hit_landed` Semantic Inconsistency

A data-integrity issue exists in the exchange logging. In exchanges where the initial attack **misses** but a **riposte lands**, the output records:

```
attack_hit: false
defense_parried: true
hit_landed: true     ← misleading
wound: {attributed to attacker}
```

For example, in Seed 1642, Exchange 5: Heinrich's attack misses (`attack_roll=0.8365`, `attack_hit=false`), Marco parries and ripostes successfully, wounding Heinrich in the torso. Yet `hit_landed=true` appears alongside `attack_hit=false`.[^1]

The `hit_landed` field is actually tracking whether *any* hit occurred in the exchange (including ripostes), not whether the *attack* landed. This dual-purpose field creates ambiguity for downstream consumers of the JSON data. **Recommendation**: Split into `attack_landed` and `riposte_landed`, or rename `hit_landed` to `exchange_produced_wound`.

***

## Modeling Issues

### Stamina Asymmetry Is the Dominant Factor

The single largest driver of the rapier's advantage is not reach, skill, or even hit probability — it is the **compounding stamina asymmetry**:

| Parameter | Longsword/German | Rapier/Destreza |
|---|---|---|
| Weapon stamina cost | 0.055 | 0.035 |
| Style stamina efficiency | 0.90 | 1.10 |
| **Effective cost per exchange** | **0.0611** | **0.0318** |
| Initial stamina (fitness) | 0.75 | 0.68 |
| **Exchanges before exhaustion** | **~12.3** | **~21.4** |

The longsword user burns stamina at **1.92× the rate** of the rapier user per exchange. Combined with the German school's higher attack rate (0.70 vs. 0.55), Heinrich launches more committed attacks, each of which drains substantial stamina. Meanwhile, Marco's Destreza style (stamina_efficiency=1.10) conserves energy. Over multiple exchanges, this creates a fatigue spiral: Heinrich's `effective_attack_skill` degrades via the formula `skill - (1-stamina)*0.25 - wound_penalties`, while Marco retains near-full effectiveness.[^2]

This is directionally correct — longswords are heavier weapons requiring more physical exertion — but the 1.92× multiplier may be too aggressive. Historical HEMA practitioners note that while longswords are more demanding, the two-handed grip distributes force and a trained practitioner manages fatigue through technique. A factor closer to 1.4–1.5× would better reflect the documented ergonomic differences.[^5][^6][^7]

### Measure Control Overweights Destreza

The Destreza style has a `measure_control` of 0.80 versus the German school's 0.45. This parameter reduces the opponent's hit probability by `measure_control * 0.15`, creating a ~5.3% swing in base hit probability in Marco's favor. While Destreza historically emphasized geometric footwork and distance management (Carranza, Pacheco de Narváez), the German tradition of Vorschlag (pre-emptive strike doctrine) inherently involved aggressive measure-breaking that the model does not reward. The `measure_control` parameter is one-directional — it only penalizes the attacker without granting the German school compensating advantages for its own closing and binding work.[^8][^7][^2]

### Riposte Economy Favors the Defender Excessively

The current exchange model creates a feedback loop:

1. Heinrich attacks frequently (attack_rate=0.70) and misses due to Destreza measure control
2. Each miss gives Marco a 60% riposte chance (riposte_rate=0.60)
3. Riposte hits carry full wound potential from the rapier's zone distribution (50% torso concentration)[^2]
4. Heinrich pays full stamina cost for his committed attack *plus* the wound penalty

This means Heinrich's aggressive attacking style systematically feeds Marco counter-attack opportunities. Historically, this tension did exist — the Vorschlag doctrine was specifically designed to prevent the opponent from establishing the counter-tempo. The model should incorporate a mechanism where high-initiative fencers who seize the Vorschlag force the defender into a reactive position that reduces riposte quality, rather than treating every miss as a clean counter-attack opportunity.[^7]

### Missing Weapon Interaction Mechanics

The model treats weapon profiles as independent statistical modifiers, but real longsword-vs-rapier encounters involved qualitative mechanical interactions that the simulation omits:[^6][^7]

- **Binding and winding** (Liechtenauer tradition): The longsword's two-handed grip enables the wielder to control the opponent's blade after contact. This is a core German school technique that has no representation in the model.
- **Blade displacement**: A longsword's mass and leverage can physically displace a rapier in a bind, creating openings. The model treats parries as binary (parried/not parried) without modeling blade control.
- **Close-quarters transition**: The German school excelled in the transition from sword range to grappling/half-swording. Once inside the rapier's effective measure, the longsword's versatility historically gave it a substantial advantage.[^6]
- **Off-hand usage**: The rapier's `off_hand_bonus=0.15` is applied when the era allows it (Renaissance: `off_hand_allowed=True`), but the model does not specify what off-hand tool Marco is using (dagger, buckler, cloak), each of which would have different mechanical effects.

George Silver, writing in the late 16th century, explicitly argued that two-handed weapons had the advantage over single rapier or rapier and dagger. Gerard Thibault d'Anvers also discussed longsword-vs-rapier, noting the longsword's advantage in strength. The current model does not reflect these historical assessments, which suggests either the longsword's parameters are undertuned or the rapier/Destreza combination is overtuned.[^7]

***

## Statistical Observations

### Exchange Distribution

The right-skewed exchange distribution (mean=8.06, median=6.0, CV=0.93) is realistic for edged-weapon duels. Historical accounts of rapier duels suggest many ended within the first few exchanges when one fencer committed to a decisive attack, while some became protracted affairs lasting dozens of passes. The simulation's range of 1–35 exchanges under a 35-exchange cap produces a distribution consistent with this historical pattern.[^5]

### Zero Double-Hits

The probability of simultaneous incapacitation (`p_double_hit=0.0`) across 2,000 runs is suspect. The `_check_termination` method checks `a_incap and b_incap` for double hits, but this can only occur if both fencers receive incapacitating/lethal wounds in the *same exchange*. Given that the model processes attacks sequentially (attacker → defender → possible riposte), a double-hit would require the attacker to land an incapacitating wound *and* the defender's riposte to also incapacitate — then both would need to cross the threshold simultaneously. In HEMA tournaments, simultaneous hits ("afterblows" or "doubles") are a well-documented phenomenon, occurring in approximately 15–30% of exchanges depending on weapon and ruleset. For an incapacitation-level duel the 0% rate may be explainable, but the model should at least track near-simultaneous wounding scenarios.[^9][^2]

### Lethality Rates

Heinrich receives lethal wounds in 22.6% of runs versus Marco's 11.7%. This asymmetry tracks with the rapier's zone distribution concentrating 50% of hits on the torso (where lethal probability is 25%), combined with the higher riposte frequency of Destreza. The longsword's zone distribution spreads hits more evenly (30% torso, 25% sword arm, 15% each for head/off-arm/leg). This differentiation is historically grounded — rapier thrusts to the torso were the primary lethality mechanism, while longsword cuts produced a wider variety of wound locations.[^5][^1][^2]

***

## Recommendations

### High Priority

1. **Fix `hit_landed` semantics**: Separate attack outcomes from riposte outcomes in the exchange data structure. This is a data-integrity issue that will mislead any downstream analysis consuming the JSON output.

2. **Reduce stamina cost asymmetry**: Scale the longsword stamina cost down to ~0.045 (from 0.055), or increase German style stamina efficiency to ~0.95. The current 1.92× cost ratio is likely too punitive.

3. **Add Vorschlag/initiative-pressure mechanic**: When the attacker seizes initiative with high commitment, reduce the defender's riposte effectiveness. This models the historical reality that a well-executed Vorschlag forces the defender into a compromised position.

### Medium Priority

4. **Implement binding mechanics**: Add a post-contact resolution phase for two-handed weapons where the attacker can contest the defender's blade rather than having parries be binary.

5. **Add sensitivity analysis**: Run systematic parameter sweeps on key variables (stamina_cost, measure_control, riposte_rate) to identify which parameters most strongly influence outcomes. This is standard practice for validating Monte Carlo models.[^10][^3]

6. **Specify off-hand equipment**: Instead of a flat `off_hand_bonus`, create an off-hand registry (dagger, buckler, cloak, empty) with distinct mechanical effects.

### Lower Priority

7. **Expand wound model**: Consider cumulative wound effects beyond the current additive penalty system — for example, a leg wound should reduce measure control and initiative, not just general skill.

8. **Add historical calibration data**: Where available, calibrate against documented duel outcomes, HEMA tournament statistics, or biomechanical studies to validate that the parameter ranges produce realistic distributions.[^11]

9. **Implement correlated random draws**: The current model uses independent uniform draws for attack, defense, and wound rolls. In reality, a fencer who barely lands a hit might inflict a weaker wound — consider correlating the attack margin with wound severity.

***

## Conclusion

The Historical Fencing Duel Simulator is a well-engineered Monte Carlo framework with excellent transparency, reproducibility, and extensibility. Its Scenario 3 output (longsword/German vs. rapier/Destreza) produces a directionally plausible rapier advantage, but the magnitude (~60/40 split) is likely inflated by compounding stamina asymmetries and the lack of weapon-specific mechanics for the longsword tradition. The `hit_landed` semantic bug should be fixed before using the JSON output for any downstream analysis. With the recommended parameter adjustments and mechanical additions, this simulator has strong potential as a research tool for historical combat modeling and HEMA-informed probabilistic analysis.

---

## References

1. [duel_scenario3_results.json](https://redacted.invalid/presigned-s3-url-removed) - {
  "fencer_a": "Heinrich von Lichtenberg",
  "fencer_b": "Marco della Porta",
  "n_runs": 2000,
  "...

2. [duel_sim.py](https://redacted.invalid/presigned-s3-url-removed) - #!/usr/bin/env python3

"""

Historical Fencing Duel Simulator

===================================
...

3. [Simulation-Based Research Methods: A Student-Friendly Guide](https://citycollegelibrary.org/simulation-based-research-methods-social-science/) - Simulation-based research is an approach where researchers build a simplified model of a real-world ...

4. [[PDF] OPTIMAL NUMBER OF TRIALS FOR MONTE CARLO SIMULATION](https://www.valuationresearch.com/wp-content/uploads/kb/SpecialReport_MonteCarloSimulationTrials.pdf) - In this article, we will present a simple method to estimate the number of simulations needed for a ...

5. [Rapier vs. Longsword: A Comprehensive Analysis of Two Iconic ...](https://battlingblades.com/blogs/news/rapier-vs-longsword-a-comprehensive-analysis-of-two-iconic-medieval-swords) - Nevertheless, the rapier's light weight and incredible balance have advantages over the Longsword as...

6. [Rapier vs Longsword: Which is the Superior Dueling Weapon?](https://swordis.com/blog/rapier-vs-longsword/) - The longsword is the superior choice here. It's effective for attacking from a distance or up close,...

7. [Historical sources on rapier vs longsword? : r/wma - Reddit](https://www.reddit.com/r/wma/comments/kadoyx/historical_sources_on_rapier_vs_longsword/) - "Longsword" is more or less a term invented in the 20th century. "Rapier" is a historical term, but ...

8. [List of Rapier Treatises for HEMA (Historical European Martial Arts)](https://www.historicaleuropeanmartialarts.com/path-of-the-rapier/) - The Path of the Rapier section of our website has lists of historical treatises and manuscripts that...

9. [Historical Fencing and HEMA - Playing with History](https://playinghistory.wordpress.com/2016/09/05/historical-fencing-and-hema/) - HEMA is to a large extent the recreation and relearning of historical techniques for fighting and as...

10. [[PDF] Using Fully Automated Combat Simulation to Support Security by ...](https://resources.inmm.org/sites/default/files/2023-07/finalpaper_528_0512010753.pdf) - Using a Monte Carlo simulation approach analysts can explore a wide range of outcomes to evaluate th...

11. [Kinematic and Physiological Analysis of Medieval Combat Sport Using Motion Analysis, Blood Lactate Measurement, and Heart Rate Monitoring: A Case Study](https://www.mdpi.com/1424-8220/24/11/3443/pdf?version=1716797967) - ...of sport has not been thoroughly analyzed, and its impact on human physical response is largely u...

