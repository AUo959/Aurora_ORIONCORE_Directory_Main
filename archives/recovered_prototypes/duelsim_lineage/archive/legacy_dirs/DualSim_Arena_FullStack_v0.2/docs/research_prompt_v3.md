# Historical Fencing Duel Simulator — Research Prompt v3.0

## Context

You are providing structured research for **duel_sim.py v1.0.3** — a Monte Carlo bilateral duel simulator using parametric probability chains (no ML). You have previously delivered two research passes (v1.0 and v2.0), resulting in 26 fencer presets, 10 duel scenarios, and a fully implemented `french_classical` style. This prompt addresses four priorities: two persistent calibration gaps, an engine mechanic question with specific structural evidence, and a third fencer tier targeting new eras and traditions.

---

## State of the Simulation After v2.0 Integration

All v2.0 corrections were applied. Calibration run at N=5,000 produced the following results:

| Scenario | Fencer A Win % | Fencer B Win % | Target | Status |
|----------|---------------|---------------|--------|--------|
| Jarnac vs La Châtaigneraie | 26.4% (Jarnac) | 71.4% | Jarnac 25–35% | ✅ |
| Carlton House 1787 | 49.0% (Saint-Georges) | 49.1% (d'Éon) | d'Éon 55–65% | ⚠️ |
| Jean-Louis vs Nadi | 63.8% (Jean-Louis) | 32.7% | "Extremely close" | Defensible |
| Buckingham vs Shrewsbury | 58.1% (Buckingham) | 36.2% | Buckingham 65–75% | ⚠️ |

Two scenarios are outside their calibration targets. Both involve a moderate experience differential. Jarnac (which passed) involved a large skill differential.

---

## Priority 1 — Engine Mechanics: The Experience Weighting Problem

This is the most technically important request in this prompt. The research response here will directly inform an engine patch.

### What the engine currently does

Experience feeds into the simulation in exactly **two places**:

**1. Initiative determination (every exchange):**
```python
init_a = (profile_a.experience * 0.4
          + style_a.initiative_modifier
          + rng.gauss(0, 0.05))
```
Experience contributes `0.4×` to the initiative score alongside the style modifier. This determines who attacks first in each exchange.

**2. `effective_attack_skill` — it does NOT appear:**
```python
@property
def effective_attack_skill(self) -> float:
    fatigue_pen = (1.0 - self.stamina) * 0.25
    raw = self.profile.skill - fatigue_pen - self._wound_attack_penalty
    return max(0.0, raw)
```
The attack probability is then:
```python
base_hit_p = (
    attacker_state.effective_attack_skill * 0.6
    + reach_advantage * 0.20
    + atk_weapon.thrust_bias * 0.10
    + cq_bonus
    + rng.gauss(0, 0.03)
) * env_modifier * measure_factor
```
Experience is absent. The defense probability also does not use experience.

### The diagnostic

In the Carlton House scenario, d'Éon has higher experience (0.72) than Saint-Georges (0.85) — but Saint-Georges has higher skill (0.90 vs 0.82) and fitness (0.82 vs 0.55). Skill is the dominant attack factor at `0.6×` weight. The result is near-parity (49/49) when the research implies d'Éon should win ~55–65%.

In Buckingham vs Shrewsbury, Buckingham has higher skill (0.70 vs 0.52), higher experience (0.60 vs 0.40), higher fitness (0.68 vs 0.55), and the aggressive style. He achieves 58% — below the 65–75% target.

The hypothesis: **experience is underweighted**. It currently affects only initiative and not the attack/defense probability chain itself. A fencer with 30+ undefeated duels (Jean-Louis, experience=0.95) does more than seize initiative slightly faster — they read opponents, exploit openings, avoid telegraphing, and make better tactical decisions under pressure.

### What we need from research

For each of the following potential fixes, provide **historical evidence** for or against the specific mechanical interpretation. We are not asking for an opinion on which parameter to adjust — we are asking for evidence about what experience *actually provides* in a sword duel that is not already captured by skill, fitness, or style.

**Fix Option A — Experience feeds into effective_attack_skill:**
```python
raw = self.profile.skill * 0.80 + self.profile.experience * 0.20
    - fatigue_pen - self._wound_attack_penalty
```
The claim: experienced fencers land more hits because they read openings better, not because they're faster or stronger. Historical evidence for/against: does duel literature or HEMA scholarship distinguish between *accuracy of attack* and *skill level*? Is there evidence that veteran fencers hit more reliably than their raw technical skill would predict?

**Fix Option B — Experience feeds into defense (parry probability):**
```python
def effective_defense_skill(self) -> float:
    exp_bonus = self.profile.experience * 0.10
    raw = self.profile.skill + exp_bonus - fatigue_pen - self._wound_defense_penalty
    return max(0.0, raw)
```
The claim: experienced fencers are harder to hit because they've seen more attack patterns and react faster. Historical evidence: is there documented evidence that experienced fencers are specifically better at reading and parrying attacks, distinct from general skill level?

**Fix Option C — Experience modifies stamina drain rate:**
The claim: veterans conserve energy better, fight efficiently, and don't waste effort on unnecessary actions. A 0.95-experience fencer like Jean-Louis draws on decades of knowing exactly how much force to use. Historical evidence: does dueling literature describe veteran fencers as more economical in movement? Is there evidence that inexperience causes energy waste?

**Fix Option D — Experience as a crisis modifier:**
The claim: under pressure (wounded, low stamina), experienced fencers maintain composure better than novices. Mechanically: when `stamina < 0.4` or wound penalty is active, experienced fencers take a smaller penalty than the raw formula suggests. Historical evidence: accounts of experienced duelists performing well when wounded vs novices collapsing under pressure.

You may recommend combining options, but each recommended option must have explicit historical evidence behind it, not just a mechanical argument. If the research record does not support a specific fix, say so clearly.

**Key question for calibration validation:** What win-rate differential would you expect between a fencer with 0.85 experience and one with 0.72 experience, holding skill and fitness equal, over a first-blood duel with ~4–6 exchanges? This gives us a calibration anchor for whatever weight we assign.

---

## Priority 2 — Carlton House: Two Remaining Anomalies

Even after the style reclassification and d'Éon's skill correction, the Carlton House scenario produces near-parity (49/49) when the target is d'Éon winning 55–65%. Two specific questions:

**2a. Saint-Georges's fitness advantage (0.82 vs 0.55)**

The current scenario is a first-blood bout with mean ~4 exchanges. Fitness primarily affects stamina-driven penalties, which matter most in long engagements. In a 4-exchange exhibition, does Saint-Georges's fitness advantage actually manifest at all? Historical question: at the 1787 Carlton House exhibition, were multiple bouts fought sequentially (where cumulative fatigue matters) or was it a single bout? Angelo's *Reminiscences* record d'Éon hitting Saint-Georges 7 times — does this imply 7 separate touches counted as individual exchanges within a single assaut, or 7 separate scoring bouts with rest between them?

The mechanical implication: if it was a single assaut with touches counted, the mean exchange count should be ~7 (one per documented touch), not ~4. Adjusting `max_exchanges` override for this specific scenario to 10–12 might produce more accurate results.

**2b. The 7-0 shutout interpretation**

The historical record — d'Éon scoring 7 unanswered touches — is extreme. Should the scenario calibration target of 55–65% even be the right number? In a Monte Carlo simulation, a 7-0 shutout with equal parameters would be extremely rare regardless of differential. Is the 7-0 result better interpreted as: (a) a representative sample of d'Éon's general superiority in this matchup, (b) an exceptional performance on a specific day that should not be treated as typical, or (c) evidence that the skill differential between these two fencers in 1787 was larger than the current preset values reflect?

If interpretation (c) is supported, what would the historically-grounded parameter adjustments look like?

---

## Priority 3 — Third Fencer Tier

The following eight figures are requested for the next preset batch. Same format as previous passes: structured parameter tables with `[H]/[M]/[L]` confidence tiers and explicit per-parameter reasoning. Style gaps must be named rather than silently proxied.

### 3a. Armored Combat Expansion (Medieval Era)

The existing medieval presets (Fiore, Liechtenauer, Talhoffer) all use unarmored longsword parameters. Both Fiore's *Flos Duellatorum* and Talhoffer's manuscripts include extensive armored combat (harnischfechten) sections. For this tier, we want **one armored combatant preset** — not a new fencer, but an alternate configuration for an existing one. Specifically:

**Fiore dei Liberi — armored configuration**

The unarmored Fiore preset has skill=0.90. For an armored variant (`fiore_armored`), the research question is: in Fiore's system, does armor change the *effective* skill expression, or just the target selection (armpit thrusts, visor attacks, half-swording)? Provide parameter adjustments specifically for the armored Fiore configuration:
- Does reach change (half-swording shortens effective weapon range)?
- Does style change (armored combat is more grappling-integrated)?
- Does the weapon type need to change (longsword half-swording vs longsword normal grip)?
- What era and termination rule are appropriate for judicial armored combat?

Note: the engine currently has no armor parameter. Flag this gap but provide parameters that work within the existing schema — we are not adding an armor system in this pass, just modeling the different tactical approach.

### 3b. 17th-Century French Rapier Bridge Figures

The gap between Sainct-Didier (1573) and the La Boëssière school (~1680) represents a century of French fencing development that is currently unrepresented. Two figures:

**Pierre Beaumont, Sieur de La Touche** — French fencing master, published *Les vrays principes de l'espée seule* (1670). If this figure is not well-documented enough for a useful preset, say so and suggest an alternative 17th-century French rapier master who is.

**Nicolas Besnard** — Maître en fait d'armes, *La Pratique du Mestier des Armes* (1653). Same caveat applies — if documentation is too thin for honest parameter estimation, flag it rather than extrapolating.

If neither figure has sufficient documentation, provide the best-documented 17th-century French rapier master (excluding Sainct-Didier, who is already in the library) with enough biographical record to support at least [M]-confidence parameters.

### 3c. The Scottish/British Tradition

**Donald McBane** (~1664–c.1732) — Scottish soldier, swordsman, and author of *The Expert Sword-Man's Companion* (1728). Documented 100+ duels and fights over a 50-year military career. Fought across multiple weapons systems including broadsword, smallsword, and backsword. Served in Marlborough's campaigns. His manual is one of the few that describes actual combat experience rather than idealized technique. If the documentation supports it, this is a potentially high-confidence preset with a well-attested record.

Primary research questions: what weapon and style best represent his documented fighting method? His manual covers multiple weapons — which was his primary? Does his accumulated combat experience (100+ fights) push his experience parameter near the top of the scale? Is there documented height or physical description?

### 3d. The Spanish Dueling Tradition — Post-Carranza

The library currently has Carranza (founder) and Pacheco de Narváez (greatest student) but nothing after 1640. One figure from the late Destreza tradition:

**Francisco Antonio de Ettenhard** — Spanish military officer, author of *Compendio de los fundamentos de la verdadera destreza* (1675). Late Destreza tradition. If this figure is not well-documented, suggest the best-attested Spanish fencing master from the 1640–1720 period who has not yet appeared in the library.

### 3e. Female Duelists Expansion

**Julie d'Aubigny (La Maupin)** is already in the library with [L] confidence across all parameters and an explicit documentation warning. This preset should be retained as-is. No additional female duelists are requested in this pass unless a figure with better documentation than La Maupin is identified during research on the other figures. If one is encountered, note it with a confidence assessment.

---

## Priority 4 — Musashi's `kenjutsu` Style Stub

The `kenjutsu` style gap is flagged in `STYLE_GAPS` with proposed parameters. This pass requests a **validation pass** on those proposed parameters specifically:

```python
# Current proposed values in STYLE_GAPS:
"suggested_parameters": {
    "initiative_modifier": 0.20,
    "attack_rate": 0.80,
    "defense_penalty": 0.10,      # penalty — offense-first
    "riposte_rate": 0.30,
    "stamina_efficiency": 0.90,   # explosive, anaerobic
    "measure_control": 0.55,
    "close_quarters_bonus": 0.12,
}
```

For each parameter, evaluate whether it accurately represents the **tactical philosophy documented in Go Rin no Sho and the Niten Ichi-ryū tradition** versus the parameters of the existing `german` style (which is the current proxy):

- `initiative_modifier=0.20` — is this consistent with Musashi's *sen-no-sen* philosophy? Compare to German school's Vorschlag (`0.15`). Is kenjutsu more initiative-dominant than the Liechtenauer tradition or comparably so?
- `attack_rate=0.80` — is this consistent with Musashi's actual tactical recommendations? The Book of Five Rings is available as a primary source.
- `defense_penalty=0.10` (penalty, not bonus) — does kenjutsu treat defensive action as secondary? Musashi's doctrine of "crossing at a single stroke" suggests offense-primacy, but does this mean parrying is deprioritized or just that counter-attack is the preferred defense?
- `riposte_rate=0.30` — the lowest in any style registry. Is this accurate for Niten Ichi-ryū, which uses a two-sword combination that could mechanically represent a simultaneous attack-and-defense? Should this be higher?
- `stamina_efficiency=0.90` (inefficient) — Musashi emphasized explosive commitment. Is this accurate, or does Musashi's actual doctrine suggest more measured energy expenditure?

Provide recommendations for which values to retain, adjust, or reverse, grounded in Go Rin no Sho and secondary scholarship on Niten Ichi-ryū. Note that this style will not be implemented this pass — this is a validation pass to finalize the parameters before implementation.

---

## Output Format

**For fencer presets**, return structured blocks with this exact format (per previous passes):

```python
"key_name": make_fencer(
    # [FULL NAME] ([DATES])
    # [2–4 lines of biography, source-grounded]
    # [STYLE/WEAPON NOTES — gaps flagged explicitly]
    name="Display Name",
    weapon="...",        # [H/M/L] reasoning
    style="...",         # [H/M/L] reasoning
    skill=0.00,          # [H/M/L] reasoning
    fitness=0.00,        # [H/M/L] reasoning
    reach=0.00,          # [H/M/L] reasoning
    experience=0.00,     # [H/M/L] reasoning
),
```

**For engine mechanic questions (Priority 1)**, return:
- Per-option historical evidence summary
- A recommendation with confidence tier
- A proposed weight value (e.g., `experience * 0.15` in attack calculation) with the historical evidence that supports that specific magnitude

**For the Carlton House questions (Priority 2)**, return:
- A specific answer to the bout structure question (single assaut vs multiple bouts)
- A recommendation on whether the 55–65% target should be adjusted
- If parameter adjustments are recommended, provide specific values

**For the kenjutsu validation (Priority 4)**, return a table:

| Parameter | Current Proposed | Recommended | Change | Reasoning |
|-----------|-----------------|-------------|--------|-----------|

---

## What Makes Research Actionable Here

Same standards as v1.0 and v2.0:

- `[H]` parameters require direct documentary evidence. `[M]` requires strong inference from contemporaneous sources. `[L]` is period averages with explicit caveats.
- If a figure's documentation does not support honest `[M]`-confidence parameters, return what is known at `[L]` with explicit uncertainty ranges — do not extrapolate to fill the table.
- The experience weighting question (Priority 1) is the most important item in this pass. A non-answer is worse than an honest "the historical record does not clearly distinguish experience from skill in duel outcomes" — that finding is itself useful.
- For the Fiore armored configuration: the goal is parameters that work in the existing engine schema, not a wish list for new engine features. If an honest armored configuration requires engine features that don't exist (armor penetration, half-swording weapon mode), say so clearly and provide the best available approximation within current constraints.
