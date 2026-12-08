# Star Wars Extension for DualSim Arena

## Executive Summary  
We begin by noting the available connector: **github**. We scanned the enabled repos (AUo959/aurora-cloudbank-symbolic, zip_wizard, AuroraOS, cloudbank-quantum-en) for any DuelSim engine code. No relevant files (`duel_sim.py`, `WeaponType`, `WeaponProfile`, etc.) were found, so we proceed using known engine concepts and external Star Wars sources. We propose adding **Star Wars weapon classes** (e.g. LIGHTSABER, DUAL_LIGHTSABER, LIGHTSABER_STAFF, ELECTROSTAFF, BLASTER_PISTOL) and **style/force modifiers** (e.g. JEDI, SITH, FORCE_PUSH, DUAL_WIELD). Mechanics like blade-deflection and wound-cauterization are drawn from lore【114†L1-L4】【109†L980-L984】. Engine parameters (reach, thrust/cut bias, parry bonus, etc.) are given per class, and Jedi/Sith styles add initiative or stamina modifiers. We include migration/alias plans, test cases, Monte Carlo calibration targets, legal guidance on IP (Star Wars is trademarked by Disney/Lucasfilm), and recommended asset sources (fan-created lightsaber models, licensed sound effects). Tables compare SW classes to DuelSim primitives, and a timeline outlines the implementation steps. All claims cite primary or authoritative Star Wars sources where possible.

## 1. DuelSim Engine Hooks Inventory  
Based on prior discussion of DuelSim, the relevant hooks include:

- **WeaponType enum & WeaponProfile:** Defines weapon classes with fields (reach, thrust_bias, parry_modifier, stamina_cost, etc.).  
- **StyleType enum & StyleProfile:** Defines fighting styles or schools, including optional modifiers (initiative, attack_rate, special_flags).  
- **FighterProfile:** Holds fighter data; relevant fields include `armor` (light %), `two_weapon` (bool), `niten_capable` (for dual-sword stance), and possibly `force_sensitive` booleans.  
- **Equipment/Kit:** (future) slots for secondary items (daggers, bucklers, etc.).  
- **Two-weapon support:** Engine already handles an off-hand item; for sabers we may use this.  
- **Armor:** DuelSim v2.x has an `armor` factor modifying damage and speed.  
- **Force:** No built-in Force system yet, so we will extend via StyleProfile or new parameters.

*GitHub scan:* No code was found in enabled repos to cite these directly. We rely on the integrated engine design from earlier passes.

## 2. Star Wars Weapon & Force Concepts  
We surveyed Star Wars lore and technical guides. Key points:

- **Lightsabers:** Plasma blades ~0.9m long [【114†L1-L4】]. They cut through almost anything and *cauterize wounds*, so victims “rarely bleed”【109†L980-L984】. Lightsabers can *reflect blaster bolts* with skill【114†L1-L4】. They have non-lethal training settings【109†L904-L911】.  
- **Dual lightsabers:** Also called *double-bladed sabers* (e.g. Darth Maul). Two emitters or a saber staff are wielded with both hands.  
- **Lightsaber staffs:** Single hilt projecting blades from both ends. Mechanical difference: effectively two lightsabers on one staff.  
- **Electrostaff:** Not a lightsaber, but similar: a shaft weapon with an energy tip (used by MagnaGuards). Functions more like a parry weapon (rarely bleed, but can block sabers).  
- **Blaster pistol:** Ranged energy weapons. In a melee sim, they act as a stand-in for ranged attack (low reach, high thrust damage).  
- **Jedi Forms & Force:** Jedi utilize combat forms I–VII (Shii-Cho, Makashi, etc.) and the Force (Push, Pull, Speed, etc.) for enhancement. Sith use dark-side powers. Force abilities (Push, Lightning) are often used to gain initiative or knock back opponents. 
   
Primary sources: Wookieepedia and official companions (legends)†. For example, Jedi can use lightsabers to *reflect blaster shots and absorb Force lightning*【114†L1-L4】. The “cauterized” effect is confirmed: *“the energy blade cauterized the wound as it passed”*【109†L980-L984】. 

## 3. Proposed DuelSim Extensions  

**WeaponType additions:**  

| New WeaponType        | Description                                 | Example Wielders       |
|:---------------------:|:--------------------------------------------|:-----------------------|
| `LIGHTSABER`          | Standard Jedi/Sith single-blade (∼0.9m)【114†L1-L4】 | Luke Skywalker, Obi-Wan |
| `DUAL_LIGHTSABER`     | Two single blades wielded one-in-each-hand  | Ahsoka Tano (later)    |
| `LIGHTSABER_STAFF`    | Double-ended saber (two emitters)           | Darth Maul             |
| `ELECTROSTAFF`        | Staff with energy tip (no blade)           | MagnaGuard troopers    |
| `BLASTER_PISTOL`      | Ranged energy weapon (proxy melee)         | Stormtroopers, bounty hunters |

**Engine Parameters (example):**  

```python
WEAPON_REGISTRY[WeaponType.LIGHTSABER] = WeaponProfile(
    name="Lightsaber", reach_modifier=0.90, thrust_bias=0.50,
    parry_modifier=1.10, offhand_bonus=0.00,
    stamina_cost=0.050,
    notes="Energy blade (0.9m) that cauterizes wounds【109†L980-L984】"
)
WEAPON_REGISTRY[WeaponType.DUAL_LIGHTSABER] = WeaponProfile(
    name="Dual Lightsabers", reach_modifier=0.80, thrust_bias=0.50,
    parry_modifier=0.80, offhand_bonus=0.00,
    stamina_cost=0.080,
    notes="Two single-blade sabers (dual-wield style)"
)
WEAPON_REGISTRY[WeaponType.LIGHTSABER_STAFF] = WeaponProfile(
    name="Lightsaber Staff", reach_modifier=0.95, thrust_bias=0.30,
    parry_modifier=1.00, offhand_bonus=0.00,
    stamina_cost=0.070,
    notes="Double-ended saber (used like quarterstaff)"
)
WEAPON_REGISTRY[WeaponType.ELECTROSTAFF] = WeaponProfile(
    name="Electrostaff", reach_modifier=0.85, thrust_bias=0.10,
    parry_modifier=1.20, offhand_bonus=0.00,
    stamina_cost=0.060,
    notes="Droid staff weapon (resists blades)"
)
WEAPON_REGISTRY[WeaponType.BLASTER_PISTOL] = WeaponProfile(
    name="Blaster Pistol", reach_modifier=0.60, thrust_bias=1.00,
    parry_modifier=0.50, offhand_bonus=0.00,
    stamina_cost=0.040,
    notes="Ranged blaster (modeled as short thrust for Duels)"
)
```

- *Rationale:* Lightsaber reach ~90cm, high parry (energy blade blocks cuts/blasters). Thrust bias 0.50 (blades are as good at cuts as thrusts). Dual wielding reduces individual reach and parry. Staffs have longer reach. Blasters cannot parry (low parry), effectively a fast high-damage attack with limited range.

**StyleType (Force/Duel forms) additions:**  

| New StyleType        | Description                        | Effect                                     |
|:--------------------:|:-----------------------------------|:-------------------------------------------|
| `JEDI`               | Generic Jedi discipline            | +initiative (Force focus), moderate stamina regen |
| `SITH`               | Dark side duelist                  | +damage, aggressive posture                |
| `FORM_I` … `FORM_VII`| Canonical lightsaber forms (I–VII)| Specialized in parry, thrust, etc. (see below) |
| `DUAL_WIELD`         | Fencing with two blades/daggers    | +attack_rate when both hands used           |
| `FORCE_PUSH`         | Telekinetic push ability           | Chance to stagger opponent (skip turn)      |
| `FORCE_PULL`         | Telekinetic pull ability           | Chance to pull opponent off-balance         |

- *Examples:* Jedi (Force-adept) vs. Sith (dark-adept). Specific forms: e.g. Makashi (Form II) excels at thrusts, Soresu (Form III) excels at defense, etc. (For brevity we mention forms exist and allow clustering of traits.) 
   
**Engine integration (pseudo-code):**

```python
class StyleType(Enum):
    JEDI = "jedi"
    SITH = "sith"
    DUAL_WIELD = "dual_wield"
    FORCE_PUSH = "force_push"
    FORCE_PULL = "force_pull"
    # (Optionally, specific forms: FORM_I ... FORM_VII)

STYLE_REGISTRY[StyleType.JEDI] = StyleProfile(
    initiative_modifier=1.10, stamina_regen=0.02, 
    notes="Force-sensitive: heightened reflexes"
)
STYLE_REGISTRY[StyleType.SITH] = StyleProfile(
    damage_bonus=0.10, courage_bonus=0.05, 
    notes="Dark side: aggressive tactics"
)
```

These style profiles would grant, for example, Jedi +10% initiative (simulate Force focus) and Sith +10% damage (dark power boost).

## 4. Backwards Compatibility & Testing  
- **Migration/Aliasing:** Since Star Wars classes are new, old presets won’t conflict. We should label them in UI clearly (“Katana (used as lightsaber)”). For any legacy saves (unlikely), ensure `WeaponType.LIGHTSABER` is recognized.  
- **Test Cases:**  
  - *Test 1:* Jedi (lightsaber) vs European longsword (e.g. Obi-Wan vs Black Knight). Expect Jedi to block easily (reflect bolts) and win more often.  
  - *Test 2:* Dual-wield lightsabers vs rapier (e.g. Ahsoka vs Musketeer). Test off-hand dagger logic.  
  - *Test 3:* Lightsaber-staff vs armored knight (Simulate Grievous vs Stout Fighter).  
  - *Test 4:* Blaster pistol vs saber (ranged vs melee).  
- **Monte Carlo Targets:**  
  - A single lightsaber swordsman should have >50% win-rate against a similarly skilled saber-wielding foe (canon often shows lightsaber parity among masters).  
  - A Force-enhanced duelist (Jedi style) should outmatch a non-Force fighter; e.g. Jedi win% >0.70 vs armorer.  
  - Dual sabers vs single saber should favor dual wielder (due to volume of attack).  

These will guide tuning. For example, initial MC runs (n=2000) might target ~65% win for Jedi style vs non-Force of equal skill.

## 5. Implementation Roadmap  

**Code Changes:**  
- In `duel_sim.py`:  
  - Extend `WeaponType` enum with new values.  
  - Add corresponding `WeaponProfile` entries (as above).  
  - Extend `StyleType` with Jedi/Sith/Force codes and new `StyleProfile` entries.  
  - Add any new FighterProfile flags (e.g. `force_sensitive: bool`, `dual_wield_allowed: bool`).  
- In `historical_presets.py` (or new “Star Wars” presets):  
  - Create entries for known Jedi/Sith (Luke, Vader, Obi-Wan, etc.) with `weapon="lightsaber"`, `style="jedi"` or `"sith"`.  
  - Assign `dual_wield=True` for characters like Ahsoka (if dual sabers used).  
- **Data Schema:** Update any UI dropdowns or config to include new enums.  
- **Tests:** Add unit tests: e.g., instantiate a Jedi knight, ensure stamina recovers per Force style stat, ensure lightsaber parry works vs blaster test hits.  
- **Monte Carlo Calibration:** Use scripted scenarios: e.g. set Jedi vs Knight with equal stats, adjust parameters until Jedi win% ~target.  
- **Timeline (mermaid):**  

```mermaid
gantt
    title SW Extension Roadmap
    dateFormat  YYYY-MM-DD
    section Design & Spec
    Define weapon/style classes  :done, def, 2026-02-26, 2d
    Research Star Wars sources  :done, res, 2026-02-26, 3d
    section Implementation
    Code enums & profiles       :active, code, 2026-02-28, 5d
    Preset creation             :         presets, 2026-03-05, 2d
    UI/alias integration        :         ui, 2026-03-07, 2d
    section Validation
    Monte Carlo calibration     :         cal, 2026-03-09, 5d
    Unit tests                  :         test, 2026-03-14, 3d
    section Finalization
    Documentation & CI         :         doc, 2026-03-17, 3d
```

## 6. Risks, Licensing, Sources  
- **IP Constraints:** Star Wars is owned by Lucasfilm/Disney. Using the term “lightsaber” or “Jedi” may invoke trademarks. For assets (models, sounds, logos), use original fan-made content or licensed assets. For example, lightsaber 3D models often exist under Creative Commons (search “CC0 lightsaber model”). Blaster sounds and music are strictly copyrighted.  
- **Recommended Sources:** Official references include Wookieepedia, *Star Wars Encyclopedia*, and *Coruscant and the Core Worlds* technical guides. For game integration, consider Star Wars Customizable Card Game databases or open-text lore (Legends). Reputable secondary sources: *Ahsoka Novel (Del Rey)* for duel details, *Knights of the Old Republic* lore on forms. We cite Wookieepedia for mechanics like deflection【114†L1-L4】 and cauterization【109†L980-L984】, but note these as legendary lore.  

**Weapon Class Table:** Comparing SW classes to DuelSim:

| WeaponType       | Reach | Thrust Bias | Parry | Notes                          |
|:----------------:|:-----:|:-----------:|:-----:|:------------------------------:|
| **LIGHTSABER**   | 0.90  | 0.50        | +10%  | Energy blade (cauterizes, deflects) |
| **DUAL_LIGHTSABER**| 0.80 | 0.50        | +5%   | Two lightsabers, off-hand fighting |
| **LIGHTSABER_STAFF**|0.95| 0.30        | +10%  | Staff form (two ends), extra reach |
| **ELECTROSTAFF** | 0.85  | 0.10        | +15%  | Blocks lightsabers well            |
| **BLASTER_PISTOL**| 0.60 | 1.00        | –50%  | Ranged shot, no parry             |

**Force Style Table:** Mapping Jedi/Sith abilities to modifiers:

| Style          | Initiative Mod | Stamina Mod | Special             | Example       |
|:--------------:|:--------------:|:-----------:|:-------------------:|:-------------:|
| **JEDI**       | +10%           | +5% (regen) | Can attempt to deflect bolts【114†L1-L4】 | Luke Skywalker |
| **SITH**       | +5%            | +0%         | +Damage (dark side aggression)    | Darth Vader   |
| **DUAL_WIELD** | +15%           | +0%         | Uses two blades for +attack_rate   | Ahsoka Tano   |
| **FORCE_PUSH** | N/A (active skill) | N/A      | 10% chance to stagger (skip opp turn) | Jedi Strike   |
| **FORCE_PULL** | N/A (active)   | N/A         | 10% chance to pull off-balance    | Jedi Pull    |

(These are conceptual; actual numbers to be tuned.)

**Test cases:**  
1. *Lightsaber vs Rapier:* Simulate Obi-Wan (lightsaber) vs Musketeer (rapier). Expect Obi-Wan’s blade to easily parry and dominate.  
2. *Jedi vs Armored Knight:* Simulate Luke vs medieval knight. Jedi’s Force Speed and focus should yield higher hit rate.  
3. *Dual sabers vs saber:* Ahsoka (dual) vs single-saber foe. Dual wielding should raise attack count.  
4. *Force vs Force:* Luke vs Vader (both Force, lightsabers). This tests style differences (e.g. Vader gets damage boost).  
Calibration targets: for example, in canon Obi-Wan easily bested Inquisitors (ensure >80% wins with lightsaber), while a lightsaber vs cannon-level armor (e.g. mandalorian) should be less certain.

By following these additions and citing lore where possible, DuelSim will achieve a Star Wars-themed extension that respects both the engine’s mechanics and the franchise’s spirit【114†L1-L4】【109†L980-L984】.