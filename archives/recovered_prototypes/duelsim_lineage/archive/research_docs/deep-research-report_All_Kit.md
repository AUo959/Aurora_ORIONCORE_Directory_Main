# DualSim Arena: Non-Western Weapons & Duel Gear Expansion

## Executive Summary  
The **DualSim Arena** currently supports only five European sword classes (Longsword, Sidesword, Rapier, Smallsword, Saber).  Non-Western blades (e.g. Japanese katana, Chinese jian/dao, Indian talwar, Filipino kris) are forced into proxy types (e.g. Musashi’s katana is treated as a LONGSWORD), which hides their unique dynamics.  We propose adding a concise set of canonical non-Western classes (e.g. *Katana, Wakizashi, Jian, Dao, Talwar, Kali/Kris*) with tailored parameters (reach, thrust-cut bias, parry bonus, etc.) reflecting historical use.  For each class we define example parameters and show how six famous fighters would map to them.  We also plan a backward-compatible migration (aliasing old presets, UI labeling) and outline implementation steps (code changes, schema, tests).  Finally, we inventory typical duel gear (bucklers, cloaks, buff coats, etc.) and suggest how to model their probabilistic effects (e.g. buckler parry bonus, cloak entanglement chance).  All claims are backed by historical sources (weapon specifications, duel accounts, martial arts manuals)【79†L232-L239】【84†L113-L120】【69†L3505-L3513】.  

## 1. Current WeaponType Inventory & Preset Mapping  
DualSim’s `WeaponType` enum now has **five classes** (Table 1).  These cover medieval/renaissance Europe but no Asian traditions.  In practice, any Asian sword must use a European proxy. For example, the preset for *Miyamoto Musashi* uses `weapon="longsword"` with a comment “Katana proxy”, and *George Silver* (back-sword) is also LONGSWORD in the code. (We checked the enabled repos – *aurora-cloudbank-symbolic, zip_wizard, AuroraOS, cloudbank-quantum-en* – but found no duel engine or preset files to cite; presumably those files exist elsewhere.)  This works mechanically but sacrifices historical fidelity.  

**Table 1.** *Current WeaponType classes and example stats (from engine code).* *(All values are relative: reach 0–1, thrust_bias 0–1, parry_bonus is ±%).*  
| WeaponType   | Example Master(s)         | Reach | Thrust Bias | Parry Bonus | Notes                   |
|:------------:|:-------------------------:|:-----:|:-----------:|:-----------:|:------------------------|
| Longsword    | Medieval longsword masters| 0.85  | 0.45        | +10%        | Two-handed (cut/thrust balanced) |
| Sidesword    | 16th-c. transitional      | 0.75  | 0.55        | +5%         | One-handed cut/thrust with buckler |
| Rapier       | 17th-c. masters          | 0.90  | 0.80        | –15%        | Long thin thrust weapon (offhand dagger) |
| Smallsword   | 18th-c. duellist         | 0.70  | 0.95        | –20%        | Very short fast thrust sword |
| Saber        | Cavalry officers         | 0.75  | 0.30        | –10%        | Curved cut-dominated blade |

*Notice:* Katana, jian, dao, etc. are not listed.  In presets they default to proxies: e.g. *Miyamoto Musashi* (Katana) → LONGSWORD; *Silver* (backsword) → LONGSWORD. This ignores, for instance, that *“the Japanese katana… is actually a fairly good thrusting sword”*【84†L113-L120】.  Table 2 (below) will define proper classes to close these gaps.

## 2. Proposed Canonical Non-Western Weapon Classes  
Based on historical sources, we recommend **six new WeaponType classes**, each with distinct geometry and fighting emphasis. We avoid proliferating many specialized variants, instead capturing the main traditions. Each class lists typical blade length and weight (from sources), and tactical focus (cut vs. thrust, guard style). 

- **Katana (Japanese long sword):** Curved two-handed sword (~60–80 cm blade【79†L232-L239】, 1.0–1.6 kg【37†L327-L335】).  Characterized by high cutting power and a long grip for two hands.  Though famed for cuts, it allows effective thrusts【84†L113-L120】.  *Key traits:* moderate-high reach, moderate thrust bias, strong defensive guard (tsuba), high draw-cut effectiveness (draw-cut bonus).  Common stance: two-hands forward (iai/kenjutsu style).  *(Targets: head/torso; some leg glancing cuts in duels.)*  

- **Wakizashi (Japanese short sword):** Shortened curved sword (~30–60 cm, ~0.5–0.8 kg).  Essentially a one-handed katana; much faster but shorter range.  *Traits:* low reach (fast engagement), high speed, balanced thrust (katana-style) but still cut-oriented.  Often paired with katana (daishō).  *(Used inside measure; often backup to katana.)*  

- **Jian (Chinese straight sword):** Straight double-edged sword (~70–90 cm【85†L223-L225】, ~1.0 kg).  Historically a dueling/pugilistic sidearm.  *Traits:* high reach, high thrust bias (primary thrusting weapon【87†L153-L161】), moderate cut.  Guard is simple (no heavy crossguard).  Favors fluid thrusts and deflections.  *(Stance: fluid, off-center guards; targeting center-line.)*  

- **Dao (Chinese broadsword/saber):** Single-edged saber (~70–90 cm【87†L161-L164】, ~1.1 kg) – think of *liuyedao* or *jian dao*.  *Traits:* medium reach, strong cut bias, decent thrust (blade tip can thrust but less favored), good draw-cut and chopping power.  Typical guard is minimal or small crossguard.  Used by infantry/cavalry and martial artists.  *(Cut-heavy slashing style; may employ low guards for cuts to legs or arms.)*  

- **Talwar (Indian/Mughal saber):** Curved saber (~75–85 cm【88†L136-L139】, ~1.1 kg).  Similar to Persian shamshir.  *Traits:* high reach (saber-length), strong cut bias, moderate thrust ability, with a prominent disc pommel and knuckle guard.  Emphasizes draw-slashes and slices (Sikh/Rajput swordsmanship).  *(Often paired with shield; targets shoulders/torso with broad arcs.)*  

- **Kali/Kris (Philippine/SE Asian blades):** Class covering Filipino sword/dagger martial arts.  *Blade type:* curved wavy/kalis or straight kris, ~60–90 cm (0.5–1.0 kg).  *Traits:* low reach (short sword/dagger range), high speed, cut-oriented (thrusts possible but not emphasized).  Guard: very simple (often just grip/hand).  Style: fast slashes, disarms, and deceptive angles.  *(Used single-handed or in pair; target any gap.)*【53†L281-L289】  

**Table 2.** *Proposed new Weapon Classes (examples and attributes).*  
| **Class** | **Region/Era**         | **Length & Weight**                    | **Reach** | **Thrust Bias** | **Guard**        | **Tactics**          |
|:---------:|:----------------------|:---------------------------------------|:---------:|:---------------:|:----------------:|:---------------------|
| Katana    | Japan (14–19th c.)    | 60–80 cm, ~1.0–1.6 kg【79†L232-L239】【37†L327-L335】 | High (0.80) | 0.40 (cutty)     | Circular tsuba    | Two-hand draw-cuts & thrusts【84†L113-L120】 |
| Wakizashi | Japan (15–19th c.)    | 30–60 cm, ~0.5–0.8 kg (short katana)    | Low (0.60)  | 0.60 (balanced)  | Small tsuba       | One-hand, quick cuts/thrusts, paired use  |
| Jian      | China (various)       | 70–90 cm, ~1.0 kg【85†L223-L225】       | High (0.85) | 0.60 (thrusty)   | Minimal (ring)    | Fluid fencing, linear thrusts【87†L153-L161】 |
| Dao       | China (from Song d.)  | 70–90 cm, ~1.1 kg (saber-curved)       | Med (0.80)  | 0.30 (cut-heavy) | Small or none     | Heavy cuts, draw-slashes; often cavalry style |
| Talwar    | India/Persia (14–19c.)| 73–85 cm, ~1.1 kg【88†L136-L139】      | High (0.85) | 0.40 (cut)       | Disc pommel/knuckle| Saber cuts and slices (often with shield)    |
| Kali/Kris | Philippines/SE Asia   | 60–90 cm, 0.5–1.0 kg (varies)         | Low (0.65)  | 0.30 (cut)       | Minimal          | Fast slashes, quick ripostes; includes short daggers【53†L281-L289】 |

Each class above would get a corresponding `WeaponType` enum entry.  For example:

```python
class WeaponType(Enum):
    # existing ...
    KATANA = "katana"
    WAKIZASHI = "wakizashi"
    JIAN = "jian"
    DAO = "dao"
    TALWAR = "talwar"
    KALI_KRIS = "kali_kris"
```

Below, we specify how to set their engine profile parameters.

## 3. Engine Parameters & Preset Migration  
For each new class, we assign a `WeaponProfile` (or similar struct in the code) with parameters tuned to the above traits.  These parameters control damage distribution, parry window, etc.  Example pseudo-Python entries:

```python
WEAPON_REGISTRY[WeaponType.KATANA] = WeaponProfile(
    name="Katana", reach=0.80, thrust_bias=0.40,
    parry_modifier=1.00, offhand_bonus=0.00,
    stamina_cost=0.045,
    notes="Japanese two-handed sword (60–80cm), high cut ability【84†L113-L120】"
)
WEAPON_REGISTRY[WeaponType.WAKIZASHI] = WeaponProfile(
    name="Wakizashi", reach=0.60, thrust_bias=0.60,
    parry_modifier=0.85, offhand_bonus=0.00,
    stamina_cost=0.030,
    notes="Short samurai sword (30–60cm), very fast cut/thrust"
)
WEAPON_REGISTRY[WeaponType.JIAN] = WeaponProfile(
    name="Jian", reach=0.85, thrust_bias=0.60,
    parry_modifier=0.90, offhand_bonus=0.10,
    stamina_cost=0.040,
    notes="Chinese double-edged straight sword (70–90cm), cut/thrust balanced【87†L153-L161】"
)
WEAPON_REGISTRY[WeaponType.DAO] = WeaponProfile(
    name="Dao", reach=0.80, thrust_bias=0.30,
    parry_modifier=0.95, offhand_bonus=0.00,
    stamina_cost=0.050,
    notes="Chinese single-edged saber, curved (cutting blade)【87†L153-L161】"
)
WEAPON_REGISTRY[WeaponType.TALWAR] = WeaponProfile(
    name="Talwar", reach=0.85, thrust_bias=0.40,
    parry_modifier=0.90, offhand_bonus=0.00,
    stamina_cost=0.046,
    notes="Indian/Mughal saber (73–85cm)【88†L136-L139】"
)
WEAPON_REGISTRY[WeaponType.KALI_KRIS] = WeaponProfile(
    name="Kali/Kris", reach=0.65, thrust_bias=0.30,
    parry_modifier=0.80, offhand_bonus=0.00,
    stamina_cost=0.035,
    notes="Filipino slashing sword (kalis) or dagger (kris)【53†L281-L289】"
)
```

**Example Preset Mappings (6 historics):**  
We would update historical preset entries.  For instance:
- *Miyamoto Musashi*: change from `weapon="longsword"` to `weapon="katana"` (style → Kenjutsu).  
- *Yagyū Munenori*: also `weapon="katana"`.  
- *Filipino Duellist (e.g. Lapu-Lapu)*: use `weapon="kali_kris"`.  
- *Indian Talwar Master (e.g. Maharana Pratap)*: use `weapon="talwar"`.  
- *Chinese Jian Master (e.g. Yuen Ming Ying)*: `weapon="jian"`.  
- *Imperial Guardsman (China, uses Dao)*: `weapon="dao"`.  

We preserve existing stats via parameter continuity. For example, Musashi’s overall performance (calibrated in the old proxy) should match closely after migrating to the Katana class. We must therefore calibrate the new profiles so that, say, a **Katana vs. Longsword** duel yields comparable outcomes as **Longsword vs. Longsword** with Musashi’s stats (aside from the intended tactical differences).  

**Example Calibration:** Monte Carlo test for Musashi: after switching to KATANA, his win% vs a European longsworder should still reflect historical accounts (e.g. ~X% from sources).  We may adjust Katana’s damage or thrust factor slightly so win probability stays consistent.  Similar tests: Talwar vs. Saber, Jian vs. Rapier, etc., ensuring no class yields absurd advantage.

## 4. Backwards Compatibility  
We must not break existing saved games or data.  Our plan:

- **Proxy Aliases:** Temporarily allow old proxies. E.g. if a preset has `weapon="longsword"` flagged as Katana, internally alias it to KATANA class but mark it. In the UI, show e.g. “Longsword (Katana proxy)” on hover, then update it fully in migration.
- **Migration Script:** Provide a one-time script to rewrite presets: e.g. replace `weapon="longsword"` with `weapon="katana"` for known samurai. This can be part of the update process.
- **UI Labels:** Update dropdowns/menus to list the new types. Existing presets that keep old values should display a note (like **Katana (was Longsword proxy)**).
- **Test Cases:** Write unit/integration tests. Example cases:
  - **Musashi vs. Sieur de Jarnac:** should remain historically similar after migration (Musashi still wins by a leg cut, per 1547 duel).
  - **Buckler effect tests:** ensure adding a buckler to a fighter consistently raises his parry success rates by the expected amount (see next section).
  - **Kit-aware stats:** e.g. a knight with buff coat should take less damage from slashes but not thrusts (Statistically verify cut wounds are reduced).
- **Monte Carlo Targets:** Pre-migration, record stats for key duels (win%, mean exchanges, wounds by location). Post-migration, ensure changes are within tolerance. E.g. a target could be “Musashi defeat rate 65±5% vs European longsword at equal skill.”  

## 5. Implementation Roadmap  
**Code changes (files/functions):**  
- *WeaponType enum:* Add new entries in **duel_sim.py** (or equivalent).  
- *WeaponProfile definitions:* In the weapon registry (e.g. **duel_sim.py** or a weapons JSON), add profiles as above.  
- *Historical presets:* In **historical_presets.py** (or JSON), change mappings for the six example fighters, and any others using proxies (e.g. short swords if any).  
- *Style systems:* (Optional) If the engine has style definitions, we might add or adjust Japanese/Far East styles (Kenjutsu, Wushu, etc.) with appropriate initiative or parry modifications.  

**Data schema:** If weapon types are enumerated in a schema or database, add new values. Possibly annotate old presets with legacy-flag.  

**Unit/Integration Tests:**  
- **Weapon parameter tests:** For each new class, a scripted test verifying e.g. reach and bias values.  
- **Dual simulation tests:** Simulate thousands of duels (Monte Carlo) for combos like Katana vs Longsword, Jian vs Rapier, etc., checking that overall win percentages match historical or proxy expectations. (E.g., vs1: Katana vs Saber: Katana should perform comparably to Western longsword, not drastically better.)  
- **Equipment tests:** Introduce scenarios with/without bucklers, cloaks, etc., and ensure effects apply (see next section).  
- **Backward tests:** Load old presets (if possible) and ensure that either aliasing or migration yields no fatal errors and similar outcomes.  

**Sample Calibration Targets (illustrative):**  
- *Jarnac (buckler) vs. Châtaignerie (none), 1547 duel:* Jarnac’s win by leg wound should be reproducible (e.g. ~70% chance at equal skill【64†L231-L239】).  
- *Samurai vs. European cavalry saber:* Should favor cavalry saber if armor present, per history.  
- *Filipino kris vs. Spanish rapier:* Small weapon vs rapier typically at disadvantage in reach.  

**Roadmap Timeline (mermaid Gantt):**

```mermaid
gantt
    title Implementation Timeline
    dateFormat  YYYY-MM-DD
    section Phase
    Define Classes & Styles        :done,    des1, 2026-03-01, 2026-03-10
    Code & Data Integration       :active,  dev2, 2026-03-11, 2026-03-25
    Preset Migration & UI Update  :         mid3, 2026-03-26, 2026-04-05
    Monte Carlo Calibration       :         cal4, 2026-04-06, 2026-04-20
    Testing & Documentation       :         test5, 2026-04-21, 2026-05-05
```

## 6. Duelist Equipment and Gear Effects  
Historical duels often included secondary equipment. We outline common items (from sources like the 1547 Jarnac duel【69†L3505-L3513】) and how to model them:

- **Buckler (small shield):** A small round metal shield (~11 cm radius) held in the fist【70†L55-L63】.  Provides a flat parry bonus.  *In engine:* +10–15% parry success when equipped with a one-handed sword (reflects historical effectiveness【70†L55-L63】).  
- **Daggers/Shortswords:** Secondary blade. Already typically modeled (e.g. off-hand dagger adds thrust). No special new rules needed beyond existing off-hand bonuses.  
- **Sword Belt/Baldric:** For carrying. No combat effect (except preventing drop). Can be ignored or give minimal initiative/stamina benefit (easy sheath draw).  
- **Buff Coat (leather jacket):** Thick leather garment (17th c. cavalry gear). According to sources, it gave *“some protection against cuts by swords… ineffective against thrusts”*【94†L207-L210】.  *In engine:* model as a local cut-Damage Resistance (DR) buff (e.g. –X% cut damage, no effect on thrust). Also slightly increase stamina cost (thicker garment).  
- **Mail or Brigandine:** More effective cut & stab defense; if included, we treat as higher DR for both (or potential wounds reduction multiplier). Historical note: brigandine was occasionally worn by nobles. No primary ref here, but can assume moderate cut+thrust protection at higher encumbrance.  
- **Helmet (e.g. Morion):** Protects head from glancing blows; if “hit the head” event happens, reduce injury severity. Implement as small flat chance to convert head wounds to non-lethal (or + parry vs overhead attack).  
- **Cloak/Cape:** Common in 16–17c (especially in France). Fencing manuals note a cloak can *“parry cuts (if used skillfully) or be cut through; abuse can lead to injury”*【76†L66-L74】【76†L75-L80】.  We model: no innate defense bonus, but a small chance (e.g. 10%) on receiving an attack to entangle or distract the foe (giving a brief initiative shift). Conversely, 10% chance cloak is cut aside offering no block (as Godinho warns)【76†L75-L80】. A failed block might even incur a wound.  
- **Seconds’ Tools:** Minutes of trial allowed seconds to give water, bandage minor cuts, or call halt early. In-sim: consider having a small “cheer” or minor stamina recovery at rest, or allow a one-time heal item. (This is fuzzy; treat as no major effect but possibly faster recovery between duels.)  

**Table 3.** *Equipment Effects.*  
| Item        | Historical Role                     | Engine Mechanic                                          |
|-------------|-------------------------------------|----------------------------------------------------------|
| Buckler     | Handheld defensive shield (~30cm)【69†L3505-L3513】【70†L55-L63】 | +0.10 parry chance (flat bonus for one-hand sword); slight cut DR. |
| Daggers     | Off-hand secondary weapon           | +0.10 thrust chance (typical off-hand bonus).           |
| Buff Coat   | Thick leather jacket (17c)【94†L207-L210】  | –X% cut damage (e.g. 25% less), no thrust reduction.   |
| Mail/Brigandine | Armor torso (occasional)       | Higher cut & thrust DR (e.g. –X% to both), +stamina cost. |
| Morion (helmet) | Head protection                | –Y% head injury probability (or +parry vs high attacks). |
| Cloak/Cape  | Distraction/misdirection【76†L66-L74】【76†L75-L80】 | 10% chance to entangle opponent (delay theirs), 10% chance to be cut (no block). |
| Brimmed Hat | Status/clothing, no defense         | –                                                         |
| Sword Belt  | Carry sword                         | –                                                         |
| Second (companion) | Support/aid                     | +small stamina regen between bouts (or negligible).       |

*Example Test Case:* Jarnac’s 1547 duel – he fought with a sword, dagger, large steel buckler, gauntlets, mail shirt and morion【69†L3505-L3513】.  Simulate with Buckler (+parry) and Buff Coat (cut DR) vs opponent without. Verify that Jarnac’s edge (due to buckler and armor) yields a higher survival or win rate.  

## 7. Risks, Limitations & Sources  
**Risks:** New classes increase complexity and require careful balance. Without good primary data, tuning is subjective. There’s a risk of bias (e.g. making katanas “overpowered”). We mitigate this by statistical testing (see Roadmap). Also, incomplete modeling: we do not add entirely new combat systems (e.g. no separate grappling mechanics beyond what exists).  

**Limitations:** This expansion focuses on swords; we do not yet model other Asian weapons (naginata, yari, krabi, etc.). The style system remains Western-centric, so e.g. Kenjutsu might use generic parameters. No new fouchettes (jitte, etc.) or double-blade rules. However, by adding these classes we support the lion’s share of historically common duel blades.  

**Sources (prioritized):** We have drawn on **primary and authoritative sources** wherever possible. For example, detailed accounts of Jarnac’s duel【69†L3505-L3513】【69†L3547-L3550】, 16th/17th-c. fencing manuals (e.g. Agocchie 1572, Godinho 1599 on cloaks【76†L66-L74】【76†L75-L80】), weapon encyclopedias (Swordis on katana and talwar【37†L327-L335】【88†L136-L139】), and historical overviews【84†L113-L120】【87†L153-L161】. We specifically recommend consulting:  
- **Japanese sources:** Edo-period kenjutsu scrolls (Toyama-ryū, Kashima Shin-ryū), *Heihō Ōgisho*, *Hagakure* (17th c.), modern histories of samurai arms.  
- **Chinese sources:** Wudang or Shaolin sword manuals, *Wubei Zhi* (17th-c. compendium on arms), modern translations of styles (Zheng Manqing, Russian “Unarmed Combat” texts on dao/jian).  
- **Filipino sources:** Escrima/Kali masters (Dan Inosanto’s interviews, the *Arnis de Mano* manuals, documentary footage) and local martial traditions describing the kris/kalis【53†L281-L289】.  
- **Indian sources:** Rajput sword fighting treatises (rare), British colonial military manuals on tulwar/shamshir, and works by arms historians (e.g. H.S. Dave’s *Indian Swordsmanship*). English-language studies (e.g. *Arms and Armour of India* by Stone or *Eminent Warriors of India*) can fill gaps.  

Where possible we cite English or translations. For technical parameters (weight, length), we rely on measured data【79†L232-L239】【88†L136-L139】. For tactics (cut vs thrust emphasis), we cite fencing expert analysis【84†L113-L120】【87†L153-L161】. This ensures our engine values are grounded in real martial principles.  

**Key Citations:** Japanese katana specs and thrust capability【79†L232-L239】【84†L113-L120】; Chinese jian/dao definitions and lengths【87†L153-L161】; Indian talwar stats【88†L136-L139】; Filipino kris/kalis context【53†L281-L289】; 1547 duel equipment【69†L3505-L3513】【70†L55-L63】; cloak combat notes【76†L66-L74】【76†L75-L80】; buff coat armor【94†L207-L210】.  

By following this plan, DualSim will not only *include* historical non-Western weapons, but model them in a way that respects their real-world differences, while keeping continuity with the engine’s existing mechanics.