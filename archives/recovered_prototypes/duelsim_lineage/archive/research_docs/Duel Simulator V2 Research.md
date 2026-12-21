# Historical Fencing Duel Simulator — Research Report v2.0

## Overview

This report delivers structured research for **duel_sim.py v1.0.2**, addressing the three priorities surfaced by the N=5,000 calibration run: a `french_classical` style definition for the engine's `STYLE_REGISTRY`, corrections for three calibration anomalies, and a second tier of 8 historically-sourced fencer presets plus one new calibration scenario.

***

## Priority 1: French Classical Style Definition

### Central Mechanic: Riposte AND Measure Control

The French classical school, as codified by Nicolas Texier de La Boëssière (1723–1807) and transmitted through his son Antoine's 1818 treatise, is built on the **parry-riposte as the primary offensive action**. La Boëssière père "advocated that fencers should not advance or retreat at all during their bouts, arguing that they should finish exactly where they started". This doctrine makes both `riposte_rate` and `measure_control` central — they are co-dependent rather than alternatives. The tradition holds that parries must be executed "without force" — lightness and precision are paramount, and a skilled fencer deliberately forces the opponent to parry so that the riposte can exploit their tension.[^1][^2][^3]

The school formalized eight parries (prime, seconde, tierce, quarte, quinte, quarte sur les armes, demi-cercle, octave), systematizing blade interactions far beyond the Italian tradition's simpler structure. The fencing mask, invented by La Boëssière with Saint-Georges' assistance circa 1780, enabled the development of more complex close-measure technique by reducing catastrophic risk.[^4][^5][^1]

### Proposed `french_classical` StyleProfile

```python
StyleType.FRENCH_CLASSICAL: StyleProfile(
    name="French Classical",
    style_type=StyleType.FRENCH_CLASSICAL,
    initiative_modifier=0.00,    # Neutral — tempo-based, not initiative-dominant
    attack_rate=0.50,            # Moderate — attacks are structured, conditional on opening
    defense_penalty=-0.12,       # Bonus — parry is the school's foundation; formal blade structure
    riposte_rate=0.75,           # HIGH — parry-riposte IS the central offensive mechanic
    stamina_efficiency=1.15,     # Efficient — minimal footwork, elegant economy of motion
    measure_control=0.75,        # HIGH — La Boëssière doctrine: dictate distance, don't chase
    historical_note="French classical school (La Boëssière lineage). Parry-riposte dominant, "
                    "positional discipline, formal blade structure. Eight-parry system. "
                    "Evolved from Italian rapier via smallsword refinement. 1680–1800.",
),
```

### Parameter Reasoning

| Parameter | Value | Reasoning |
|-----------|-------|-----------|
| `initiative_modifier` | 0.00 | The school teaches tempo awareness, not raw initiative seizure. Attacks are launched when the opponent commits, not proactively[^3] |
| `attack_rate` | 0.50 | Attacks are conditional — the fencer waits for the correct moment, parries first, then ripostes. Direct attacks exist but are secondary to the parry-riposte cycle[^5] |
| `defense_penalty` | −0.12 | **Defensive bonus.** The eight-parry system and emphasis on "lightness" in parrying are the school's core contribution. Stronger than `defensive` style's −0.10 because the formal parry structure is more systematic[^3] |
| `riposte_rate` | 0.75 | **The highest riposte rate in the registry.** The parry-riposte is explicitly the primary offensive action, not a counter-attack option. Higher than `defensive` (0.70) because the French school trains the riposte as a first-class action, not merely a defensive reflex[^2] |
| `stamina_efficiency` | 1.15 | La Boëssière's positional discipline — fencers finish where they started — minimizes unnecessary footwork. Not as extreme as `defensive` (1.20) because the riposte is actively executed, not passively waited for[^1] |
| `measure_control` | 0.75 | **Second-highest after Destreza (0.80).** The school's doctrine of positional discipline means the fencer dictates distance. Below Destreza because the French school controls measure through blade dominance rather than geometric footwork[^1] |

### Per-Fencer Overrides

A single `french_classical` style captures the tradition's core mechanics, but three existing presets should receive **per-fencer initiative_modifier and attack_rate overrides** to represent documented variants:

| Fencer | Override | Reasoning |
|--------|----------|-----------|
| **Saint-Georges** | `initiative_modifier` +0.12, `attack_rate` +0.15 | Angelo's account describes "violent noises during attacks" and aggressive pressure. Athletic, fast, initiative-dominant variant of the school[^6] |
| **Angelo** | No overrides needed | Methodical, textbook French classical — his *L'école des Armes* (1763) IS the codified school[^7][^8] |
| **d'Éon** | `attack_rate` −0.10, `defense_penalty` −0.05 (additional bonus) | Precision-conservative variant. Scored 7 unanswered touches against Saint-Georges at Carlton House — pure parry-riposte execution with minimal attack commitment[^6] |

> **Implementation note:** These overrides can be applied via a `style_overrides` dict on `FencerProfile`, or by creating `french_classical_aggressive`, `french_classical_conservative` sub-styles. The latter is cleaner for the registry but adds two entries; the former is more extensible.

***

## Priority 2: Calibration Corrections

### 2a. Jarnac Overperformance (36.7% → Target 25–35%)

**Finding: Jarnac's skill should be lowered.** The historical record is clear — Jarnac's preparation under Captain Caize (per Brantôme) delivered a **single specific technique**, not general competence. The coup de Jarnac was a "previously unknown backhand stroke" targeting the hamstring, a prepared tactical surprise deployed against an opponent who "moved his right leg a little too far forward". The duel record shows Jarnac repeatedly asking Henri II "if he hadn't satisfied his honour enough" — suggesting he did not expect to win a prolonged engagement.[^9]

The 30 days of training with an Italian master in 1547 represents what modern HEMA practitioners would call a "crash course in one prepared action" rather than skill elevation. La Châtaigneraie expected an easy victory and had prepared a victory feast for the same day.[^9]

**Recommended parameter adjustments:**

| Parameter | Current | Proposed | Reasoning |
|-----------|---------|----------|-----------|
| `skill` | 0.55 | 0.40 | [L] One prepared technique, not general competence. "Inexperienced" per sources[^9] |
| `experience` | 0.30 | 0.12 | [L] First known combat. Noble household training but zero documented prior fights[^10] |
| `style` | `adaptive` | `adaptive` | Retain — the prepared surprise maps best to adaptive's balanced approach |

**Modeling note:** The coup de Jarnac is better modeled as a *scenario modifier* (one-time surprise bonus in first 2–3 exchanges) rather than skill elevation. If the engine supports per-scenario exchange modifiers, a `surprise_bonus=0.15` for exchanges 1–3 would be more historically accurate than baking it into skill.

**Termination correction:** The duel was explicitly fought "à toute outrance" (to the death), consistent with the current `incapacitation` setting. No change needed.[^11]

### 2b. Carlton House Satisfaction Rate (24.5% draws)

**Finding: This was a scored exhibition, not a satisfaction duel.** The Carlton House match of 9 April 1787 was explicitly arranged as a fencing demonstration before the Prince of Wales. Henry Angelo organized it as a fencing exhibition, not a formal affair of honour. Multiple accounts confirm touches were counted — Angelo's *Reminiscences* record that d'Éon "hit him seven times without being touched". A contemporary newspaper described it as "the assault between Mons. De St. George and Mlle. D'Éon" using the fencing term *assaut* (bout), not *duel*.[^12][^13][^6][^14][^15]

**Recommendation:** Change termination from `satisfaction` to `first_blood`. This mechanically models "scored touches leading to a declared result" far better than satisfaction, which is designed for honour-resolution contexts. In the exhibition format, any clean hit would be acknowledged and counted, functionally identical to first-blood resolution.

Additionally, d'Éon's documented 7–0 victory suggests the skill differential needs re-examination. If Saint-Georges is at 0.88 skill and d'Éon at 0.75 (current presets), the simulation should not produce a Saint-Georges-dominant outcome. The historical record puts d'Éon as the superior fencer in this specific matchup despite being 17 years older and hampered by petticoats.[^16][^6]

**Recommended d'Éon skill adjustment:** 0.75 → 0.82. D'Éon was trained by Bertrand Teillagorry (same master as Angelo), fought in the Seven Years' War as a captain of dragoons, and continued competitive fencing until age 68 when seriously wounded in Southampton. The Carlton House result was not an upset — d'Éon was a lifelong professional-level fencer.[^17][^8]

### 2c. Jean-Louis vs Nadi Exhaustion Rate (8.8% hitting max_exchanges)

**Finding: The 20-exchange cap for `modern_duel` is too low.** 19th-century sword dueling conventions explicitly provided for rest periods. The French dueling code, Rule 24, states: "The seconds must determine whether the combatants in sword duels shall be allowed to take breath". Philip Crawley's analysis of 19th-century French dueling practice notes that while the ideal was "all over within five minutes of arrival," actual sword duels could extend significantly — one documented late saber duel lasted 2.5 hours with intermittent rest.[^18][^19][^20]

The "dirty tricks" documented in French dueling culture confirm that extended duration was normal enough to exploit: dragging one's point across dirt to force a weapon change (and a break), deliberately breaking one's blade against the opponent's guard to buy recovery time, and feigning minor wounds to earn rest periods were all documented practices.[^20]

**Recommendation:** Raise `modern_duel` `max_exchanges` from **20 to 30**. Additionally, consider a **rest-period mechanic** for future implementation: at exchanges 15 and 25, allow partial stamina recovery (e.g., +0.10 to both fencers' stamina) to model the documented convention of seconds calling brief rest periods. This is historically more accurate than simply raising the cap, as it reflects the actual structure of extended bouts.

The exhaustion rate should drop to ~2–3% at 30 exchanges, which is historically defensible — some duels genuinely did end by mutual exhaustion when both parties were cautious.[^19]

***

## Priority 3: Second Fencer Tier

### 3a. Nicolas Texier de La Boëssière (1723–1807)

```python
"la_boessiere": make_fencer(
    # NICOLAS TEXIER DE LA BOËSSIÈRE (1723–1807)
    # Born Marans, France. Received as fencing master 1759.
    # Founded Paris academy 1759, rue de la Draperie, later rue Saint-Honoré.
    # Invented wire-mesh fencing mask ~1780 (with Saint-Georges' assistance).
    # Trained Saint-Georges (from age 13, six years), his son Antoine,
    # Gomard père, Cavin de Saint-Laurent, La Madeleine, Pomar.
    # "Chosen representative of the French masters' academy" to respond to
    # Guillaume Danet's nomenclature reforms.
    # STYLE NOTE: Founder of the codified French classical tradition.
    # His doctrine: positional discipline, no advance/retreat, parry-riposte primary.
    # → french_classical [H] — he literally defined it.
    name="Nicolas de La Boëssière",
    weapon="smallsword",       # [H] French master, smallsword era, Paris academy
    style="french_classical",  # [H] He IS the tradition — or "defensive" as proxy until v1.1
    skill=0.82,                # [H] Trained the greatest fencer of the era; academy champion
    fitness=0.55,              # [M] Active into his 80s but primary peak ~40s-50s
    reach=0.50,                # [L] No height record; French male avg ~1720: ~167cm
    experience=0.85,           # [H] Professional master 1759–1807, 48 years continuous teaching
),
```

**Confidence:** High overall. La Boëssière's biography is well-documented through his son's treatise, French Wikipedia, and multiple HEMA scholarship sources.[^2][^21][^1]

### 3b. Henri de Sainct-Didier (c.1530–1584)

```python
"sainct_didier": make_fencer(
    # HENRI DE SAINCT-DIDIER (c.1530–1584)
    # Provençal gentleman, military service in NW Italy.
    # Published "Les secrets du premier livre sur l'espée seule" (1573),
    # the oldest surviving French fencing treatise, dedicated to Charles IX.
    # Influenced by Italian masters during military service; asserted French identity.
    # "Lived his whole life learning to fight with the single sword" and
    # "reached a point of perfection."
    # STYLE NOTE: Pre-school French fencing — before formal French classical.
    # Bridges Italian influence and emerging French identity.
    # STYLE GAP: Best proxy is "adaptive" — his treatise shows balanced approach
    # that doesn't fit aggressive, defensive, or destreza categories.
    # A "proto_french" style stub would be more accurate.
    name="Henri de Sainct-Didier",
    weapon="sidesword",        # [M] 1573 treatise on "single sword" — transitional sidesword/rapier
    style="adaptive",          # [M] Pre-school balanced approach; GAP: needs proto_french
    skill=0.72,                # [M] "Reached a point of perfection" per treatise; published master
    fitness=0.55,              # [L] Military background; estimated ~43 at treatise publication
    reach=0.52,                # [L] No height record; Provençal male avg ~1570: ~165cm
    experience=0.70,           # [M] Military service in Italy, lifelong study; no documented duels
),
```

**Confidence:** Medium. The treatise exists and is well-studied in HEMA scholarship, but biographical details beyond the treatise are sparse. The date range c.1530–1584 comes from HEMA community consensus.[^22][^23][^24][^25]

### 3c. Julie d'Aubigny — La Maupin (c.1670–1707)

```python
"la_maupin": make_fencer(
    # JULIE D'AUBIGNY / LA MAUPIN (c.1670–1707)
    # French opera singer and documented duelist.
    # Trained from childhood by father (secretary to Comte d'Armagnac, Grand Squire).
    # Father engaged fencing masters including de Liancourt.
    # Later trained with Sérannes (fencing master) in Paris.
    #
    # DOCUMENTED INCIDENTS (primary source quality varies significantly):
    # - Defeated Louis-Joseph d'Albert de Luynes at Villeperdue (sword through
    #   shoulder). TWO conflicting versions exist of this encounter.
    # - Fought three noblemen at a royal ball, defeated all.
    #   Source: secondary retellings, no primary document located.
    # - Beat singer Duménil with a cane (he refused to duel).
    # - Multiple fencing exhibitions in Marseilles.
    #
    # DOCUMENTATION WARNING: AskHistorians assessment: "The bulk of what can be
    # found about Julie d'Aubigny aka La Maupin is basically fiction."
    # Only confirmed primary source: police report from 1700 (Letainturier-Fradin, 1904).
    # Most duel accounts come from 18th-19th century secondary retellings
    # (Rogers, Clayton, Fétis) with significant embellishment likely.
    #
    # STYLE GAP: Trained in French tradition but pre-classical school.
    # "Aggressive" is the best current proxy given documented behavior pattern.
    name="Julie d'Aubigny (La Maupin)",
    weapon="rapier",           # [M] Father trained her with rapier; c.1685 Paris context
    style="aggressive",        # [M] Documented pattern: initiative-seizing, multiple opponents
    skill=0.68,                # [L] Multiple victories reported but sources unreliable;
                               #     trained from childhood by professional masters
    fitness=0.72,              # [L] Athletic, physically active lifestyle; young during peak (~20s)
    reach=0.48,                # [L] No height record; French female avg ~1690: ~155cm
    experience=0.55,           # [L] Multiple reported duels + exhibitions, but count uncertain;
                               #     professional fencing exhibitions in Marseilles documented
),
```

**Confidence:** Low across parameters. The most honest assessment is that La Maupin's fencing reputation is built on secondary and tertiary retellings, with only one confirmed police report as primary evidence. The d'Albert encounter has two contradictory versions. The skill estimate of 0.68 reflects "trained from childhood by professional masters, multiple reported victories" discounted by documentation uncertainty. A range of 0.55–0.78 would encompass the plausible historical interpretations.[^26][^27]

### 3d. Miyamoto Musashi (c.1584–1645)

```python
"musashi": make_fencer(
    # MIYAMOTO MUSASHI (c.1584–1645)
    # Japanese swordsman, rōnin, philosopher, artist.
    # Author of "The Book of Five Rings" (Go Rin no Sho).
    # Founder of Niten Ichi-ryū (two-sword school).
    #
    # DOCUMENTED DUELS: 60+ duels, undefeated.
    # - Age 13: killed Arima Kihei (first duel).
    # - Age ~29: killed Sasaki Kojirō at Ganryū Island (1612) with wooden sword.
    # - Multiple duels against the Yoshioka school in Kyoto.
    #
    # HEIGHT: ~184cm (6 feet), vs Japanese male average of ~153cm.
    # "A giant for his time" — enormous physical advantage.
    # Never took hot baths; washed in icy mountain streams.
    #
    # WEAPON GAP: Katana → longsword is the closest proxy.
    # The katana is a curved, single-edged, two-handed weapon optimized for
    # draw cuts and decisive single blows. The longsword is the closest
    # mechanical match (two-handed, cut-and-thrust capable, similar weight class).
    # However, katana fighting emphasizes explosive single-exchange resolution
    # far more than European longsword traditions. Flag for future weapon type.
    #
    # STYLE GAP: "german" is the closest proxy (initiative-dominant, Vorschlag
    # doctrine parallels Musashi's sen-no-sen philosophy). However, Musashi's
    # tactical adaptability (using wooden swords, arriving late to duels,
    # psychological warfare) doesn't map to any current style.
    # RECOMMENDED: niten_ichi_ryu or japanese_kenjutsu style stub for v1.1.
    # Key mechanical characteristics:
    #   initiative_modifier: 0.20 (sen-no-sen — seize the initiative)
    #   attack_rate: 0.80 (decisive, committed attacks)
    #   defense_penalty: 0.10 (offense-first, parrying is secondary)
    #   riposte_rate: 0.30 (counter-attacks are not the primary doctrine)
    #   stamina_efficiency: 0.90 (explosive, anaerobic commitment)
    #   measure_control: 0.55 (moderate — Musashi adapted to circumstances)
    name="Miyamoto Musashi",
    weapon="longsword",        # [L] Katana proxy — closest available; GAP flagged
    style="german",            # [L] Initiative-dominant proxy; GAP: needs kenjutsu style
    skill=0.95,                # [H] 60+ duels, zero defeats. Peak of documented martial ability
    fitness=0.85,              # [M] Physically enormous for era; rigorous conditioning
    reach=0.82,                # [H] 184cm vs 153cm average — 31cm height advantage
    experience=0.95,           # [H] 60+ duels from age 13; military service; lifetime of combat
),
```

**Confidence:** Skill and experience are High — the 60+ undefeated record is consistently attested across Japanese historical sources. Fitness and reach are Medium-to-High — height of ~184cm is documented in multiple sources. Weapon and style mappings are Low by definition (cross-tradition gap).[^28][^29]

### 3e. Calibration Anchor: Buckingham vs Shrewsbury (1668)

This duel provides the **decisive-favorite-wins anchor** requested. The Duke of Buckingham (age 39) defeated the Earl of Shrewsbury (age 45) at Barn Elms on 16 January 1668. Shrewsbury was run through the body "from the right breast through the shoulder" and died approximately two months later. Samuel Pepys recorded the event in his diary the following day with considerable detail. State papers document the subsequent royal pardons, providing a clear paper trail.[^30][^31]

Buckingham was the clear favorite: younger, known as a swordsman, the aggressor (he was having an affair with Shrewsbury's wife). Shrewsbury challenged reluctantly and was outmatched.

```python
"buckingham_1668": make_fencer(
    # GEORGE VILLIERS, 2ND DUKE OF BUCKINGHAM (1628–1687)
    # English nobleman, politician, known swordsman.
    # Age 39 at time of duel. Known for dueling and violence.
    # The aggressor — conducting affair with Lady Shrewsbury.
    name="Duke of Buckingham",
    weapon="rapier",           # [M] 1668 transitional period — rapier/smallsword
    style="aggressive",        # [M] Known hothead; Pepys: "they went at each other like wild beasts"
    skill=0.70,                # [M] Known swordsman but not a trained master; nobleman's training
    fitness=0.68,              # [M] Age 39; active military/political life
    reach=0.55,                # [L] No height record; English male avg ~1660: ~170cm
    experience=0.60,           # [M] Military service in Civil War; at least one prior duel
),

"shrewsbury_1668": make_fencer(
    # FRANCIS TALBOT, 11TH EARL OF SHREWSBURY (1623–1668)
    # English nobleman, Royalist officer in Civil War.
    # Age 45 at time of duel. Died ~2 months from wounds received.
    # The challenged party — reluctant combatant.
    name="Earl of Shrewsbury",
    weapon="rapier",           # [M] Same transitional context as Buckingham
    style="defensive",         # [M] Reluctant combatant; challenged party typically defensive
    skill=0.52,                # [L] Nobleman's training; no particular fencing reputation
    fitness=0.55,              # [L] Age 45; no documented physical conditioning
    reach=0.52,                # [L] No height record; English male avg ~1660: ~170cm
    experience=0.40,           # [L] Civil War military service but no documented prior duels
),
```

### Calibration Scenario

```python
"buckingham_shrewsbury_1668": {
    "fencer_a": "buckingham_1668",
    "fencer_b": "shrewsbury_1668",
    "conditions": make_conditions(
        era="baroque",
        termination="incapacitation",  # Fought to decisive result; Shrewsbury mortally wounded
        lighting=0.75,                 # January morning, dawn/early light at Barn Elms
        terrain=0.85,                  # "A close near Barne-Elmes" — enclosed field
        seconds_present=True,          # Both had two seconds; seconds also fought
    ),
    "calibration_note": "Buckingham expected win rate: 65–75%. "
        "Clear favorite: younger, known swordsman, aggressor. "
        "Shrewsbury mortally wounded, died ~2 months later. "
        "Pepys diary and state papers document the outcome. "
        "Seconds also fought (Jenkins killed, Talbot wounded).",
}
```

***

## Style Gap Registry for v1.1

### Priority Ranking

| Style Stub | Affected Presets | Priority | Notes |
|------------|-----------------|----------|-------|
| `french_classical` | Saint-Georges, Angelo, d'Éon, La Boëssière | **P0 — Implement now** | Three enlightenment figures + the school's founder; directly impacts calibration[^2] |
| `kenjutsu` / `niten_ichi_ryu` | Musashi | P1 | East Asian tradition fundamentally different from European framework |
| `proto_french` | Sainct-Didier | P2 | Bridges Italian influence and French identity; pre-classical |
| `bolognese` | (future: Marozzo, Manciolino) | P3 | Distinct from other Italian schools[^32][^33] |
| `english_silver` | (future: George Silver) | P3 | English short-sword tradition; anti-rapier philosophy |

### Summary of Existing Preset Reclassifications

Once `french_classical` is implemented, the following v1.0 presets should be updated:

| Preset | Current Style | New Style | Override Notes |
|--------|--------------|-----------|----------------|
| Saint-Georges | `aggressive` | `french_classical` | +0.12 initiative_modifier, +0.15 attack_rate |
| Angelo | `adaptive` | `french_classical` | No overrides — he IS the textbook |
| d'Éon | `defensive` | `french_classical` | −0.10 attack_rate, −0.05 defense_penalty (additional bonus) |
| La Boëssière | (new) | `french_classical` | No overrides — he defined the doctrine |

***

## Appendix: Updated Carlton House Scenario

```python
"carlton_house_1787": {
    "fencer_a": "saint_georges",  # Updated: style → french_classical + overrides
    "fencer_b": "d_eon",          # Updated: skill 0.75 → 0.82, style → french_classical + overrides
    "conditions": make_conditions(
        era="enlightenment",
        termination="first_blood",  # CHANGED from satisfaction — exhibition with scored touches
        lighting=1.0,               # Indoor, well-lit Carlton House
        terrain=1.0,                # Flat, prepared floor
        seconds_present=True,       # Henry Angelo present; Prince of Wales observing
    ),
    "calibration_note": "d'Éon expected win rate: 55–65% of decided outcomes. "
        "Historical result: d'Éon scored 7 touches, Saint-Georges 0 (Angelo's account). "
        "The 7-0 shutout may not be typical (exhibition dynamics), but d'Éon should be "
        "favored in the majority of runs. Previous 40.3% Saint-Georges win rate was "
        "driven by satisfaction termination creating excessive draws + style mismatch.",
}
```

***

## Appendix: Research Confidence Summary

| Item | Confidence | Key Limitation |
|------|-----------|----------------|
| `french_classical` style parameters | **High** | La Boëssière's 1818 treatise (via Antoine) and Angelo's *L'école des Armes* provide direct mechanical evidence[^3][^5] |
| Jarnac skill reduction | **Medium** | Brantôme is the primary source; some details may be embellished, but the "one prepared technique" interpretation is consensus[^9] |
| Carlton House termination change | **High** | Multiple independent sources confirm exhibition format with counted touches[^6][^12][^15] |
| Modern duel exchange cap | **Medium** | French dueling code provides structural evidence; specific exchange counts are estimated from general duration records[^18][^20] |
| La Boëssière preset | **High** | Well-documented through French Wikipedia, treatise lineage, multiple HEMA sources[^21][^2] |
| Sainct-Didier preset | **Medium** | Treatise is primary evidence; biographical details are thin[^22][^24] |
| La Maupin preset | **Low** | Documented duels rely on unreliable secondary sources; most accounts are likely embellished[^26][^27] |
| Musashi preset | **High** for skill/experience, **Low** for weapon/style mapping | Cross-tradition gap is the fundamental limitation, not documentation quality[^29][^28] |
| Buckingham vs Shrewsbury | **High** | Pepys diary, state papers, and multiple contemporary accounts provide strong documentation[^31][^30] |

---

## References

1. [[PDF] Role of Men of Colour in the Early Period of Freemasonry](https://www.1723constitutions.com/wp-content/uploads/2020/11/Oscar-Alleyne-Alexandria-Paper.pdf) - ... fencing mask is said to have been invented in 1780 by the French master, Texier de la Boessiere,...

2. [Top Nine Traditional Fencing Masters](https://traditionalfencing.wordpress.com/2020/02/18/top-nine-traditional-fencing-masters/) - Nicolas Texier La Boessiѐre. La Bo-who? Unless you're a devotee of the French school, you may never ...

3. [Some French Commentary on the Parries](https://columbia-classical-fencing.com/2015/01/04/some-french-commentary-on-the-parries/) - The parry of demi-circle is one of the most advantageous, because, by parrying the demi-circle, you ...

4. [The Fencing Mask: Trading Fencing Purity for Safety](https://columbia-classical-fencing.com/2012/04/30/the-fencing-mask-trading-fencing-purity-for-safety/) - The fencing mask that modern fencers would recognize as such was not invented until the latter half ...

5. [[PDF] for super service - Fencing Archive](https://www.fencingarchive.com/wp-content/uploads/magazines/af/AF%20Vol%2038%20Num%202%20-%201986-11.pdf) - Within a century the older organization of parries was replaced in France by a new system. La Boessi...

6. [A notable fencing contest](http://rodama1789.blogspot.com/2013/08/a-notable-fencing-contest.html) - Stipple engraving by Victor Marie Picot (1744-1805) after a painting by Charles Jean Robineau. The e...

7. [Domenico Angelo - Wikipedia](https://en.wikipedia.org/wiki/Domenico_Angelo) - Domenico Angelo was an Italian sword and fencing master who became the celebrated swordsman of mid-e...

8. [Domenico Angelo | 18th-century, Swordplay, Fencing - Britannica](https://www.britannica.com/biography/Domenico-Angelo) - Domenico Angelo (born 1716, Livorno, Italy—died 1802, Eton, Eng.) was an Italian fencing master. Ang...

9. [Draft:Coup de Jarnac - Wikipedia](https://en.wikipedia.org/wiki/Draft:Coup_de_Jarnac)

10. [Le coup de Jarnac - Cognac Tourism](https://www.destination-cognac.com/en/visits-and-heritage/jarnac-and-the-charente-quaysides/le-coup-de-jarnac/) - It's the start of a duel on 10th July 1547 between Guy Chabot and François de Vivonne, the represent...

11. [LE COUP DE JARNAC](https://blogs.mediapart.fr/edition/visages-de-marseille/article/120116/le-coup-de-jarnac) - D'un François à l'autre...

12. [The Assault, or Fencing Match - Graphic Arts - Princeton University](http://www.princeton.edu/~graphicarts/2009/12/the_assault_or_fencing_match.html) - A 1787 fencing match between a man and a woman in the elegant rooms of Carlton House, London, before...

13. [The Fencing-Match between the Chevalier de Saint-George ... - Reddit](https://www.reddit.com/r/GenreArt/comments/zgweaq/alexandreauguste_robineau_the_fencingmatch/) - It records a celebrated fencing match between the Chevalier de Saint-Georges and Chevalier d'Eon whi...

14. [[PDF] The Case of Le Chevalier de Saint-Georges - Publishing at the Library](https://journals.library.ualberta.ca/af/index.php/af/article/download/29567/21541/78258) - The event was organized for the Prince of Wales by Henry Angelo, the Duc d'Orleans, and members of h...

15. [print | British Museum](https://www.britishmuseum.org/collection/object/P_1851-0308-219) - Description: The fencing match between Mademoiselle La Chevaliere d'Eon and the Chevalier de Saint-G...

16. [1787-9 – Alexandre-August Robineau, The Fencing-Match between ...](https://fashionhistory.fitnyc.edu/1787-9-robineau-fencing-match/) - Chevalier de Saint-George. Joseph Bologne de Saint-Georges (1745-1799) (Fig. 2) was born in Guadalou...

17. [Chevalière d'Éon - Wikipedia](https://en.wikipedia.org/wiki/Chevali%C3%A8re_d'%C3%89on) - D'Éon had androgynous physical characteristics and natural abilities as a mimic and a spy. D'Éon app...

18. [French Dueling Codes for Swords, Pistols, and Sabers](https://www.geriwalton.com/french-dueling-codes-for-swords-pistols-and-sabers/) - Rule 21. The seconds should not remain more than ten minutes on the ground without a combat. Rule 22...

19. [Duration of historical duals](https://www.reddit.com/r/Hema/comments/1dg0y1g/duration_of_historical_duals/) - Duration of historical duals

20. [[PDF] Practical Aspects of 19th century French Duelling Culture](https://sirwilliamhope.org/Library/DDLR/crawley/he_threw_down_the_glove__practical_aspects_and_cultural_considerations_of_c19th_french_duelling_culture.pdf)

21. [Nicolas Texier de La Boëssière — Wikipédia](https://fr.wikipedia.org/wiki/Nicolas_Texier_de_La_Bo%C3%ABssi%C3%A8re)

22. [Les secrets du premier livre sur l'espée seule (Henry de Sainct Didier)](https://wiktenauer.com/wiki/Les_secrets_du_premier_livre_sur_l'esp%C3%A9e_seule_(Henry_de_Sainct_Didier)) - Secrets of the Premier Book on the Single Sword is a French fencing manual written by Henry de Sainc...

23. [The Master of Arms, or the Exercise of the Sword, Alone in Its ...](https://www.loc.gov/item/2021666757/) - These included the 1573 Traicté contenant les secrets du premier livre sur l'espée seule (Treatise c...

24. [Henry de Sainct Didier (c.1530-1584) author of "Les ... - Facebook](https://www.facebook.com/groups/hemacouncil/posts/1831177397202558/) - Henry de Sainct Didier (c.1530-1584) author of "Les secrets du premier livre sur l'espée seule (1573...

25. [French school of fencing - Wikipedia](https://en.wikipedia.org/wiki/Sainct_Didier)

26. [Did Julie D'Aubigny really kill a bunch of dudes and seduce a nun?](https://www.reddit.com/r/AskHistorians/comments/12zr6p1/did_julie_daubigny_really_kill_a_bunch_of_dudes/) - The bulk of what can be found about Julie d'Aubigny aka Mademoiselle Maupin aka La Maupin is basical...

27. [La Maupin - Eldacur](https://www.eldacur.com/~brons/Maupin/LaMaupin.html) - Her skill with the sword, either in exhibition or duels fought in earnest, seems to have been except...

28. [22 of History's Most Famous Duels](https://247wallst.com/special-report/2023/05/01/22-of-historys-most-famous-duels/) - A duel is a formalized fight between two individuals, theoretically with equally matched weapons — a...

29. [Miyamoto Musashi: The Greatest Samurai Japan Ever Knew](https://www.katanas-samurai.com/Musashi-Miyamoto-the-greatest-samurai-Japan-has-ever-known-bcoaaaaaa.asp) - Miyamoto Musashi was a giant for his time. He measured nearly 1m84 (about 6 feet), while his fellow ...

30. [Buckingham Shrewsbury Duel - Twenty Trees.](https://www.allabouthistory.co.uk/History/General/Event/Buckingham-Shrewsbury-Duel.html) - On 16th January 1668 George Villiers 2nd Duke of Buckingham (age 39) fought a duel at Barn Elms with...

31. [Friday 17 January 1667/68 - The Diary of Samuel Pepys](https://www.pepysdiary.com/diary/1668/01/17/) - Sir Francis Talbot (11th Earl of Shrewsbury), husband of Anna Maria Talbot. On 16 January 1668, he d...

32. [House of Lords 1660-1715… and duelling - The History of Parliament](https://historyofparliament.com/2016/06/09/house-of-lords-1660-1715duelling/) - Click here for the rest of our series inspired by our upcoming House of Lords 1660-1715 volumes.

33. [Achille Marozzo - Wikipedia](https://en.wikipedia.org/wiki/Achille_Marozzo) - Achille Marozzo (1484–1553) was an Italian fencing master, one of the most important teachers in the...

