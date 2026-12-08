#!/usr/bin/env python3
"""
Historical Fencing Duel Simulator
===================================
Version: 1.0.3
Purpose: Monte Carlo simulation of historical sword duels.

Changelog:
    v1.0.3 — French Classical style + calibration corrections (Research v2.0):
        1. StyleType.FRENCH_CLASSICAL added to enum and STYLE_REGISTRY.
           Parameters sourced from Antoine La Boëssière 1818 and Angelo's
           L'école des Armes 1763. Highest riposte_rate (0.75) and strongest
           defense_penalty (-0.12) in registry. Affects Saint-Georges, Angelo,
           d'Éon, and La Boëssière presets in historical_presets.py.
        2. modern_duel max_exchanges raised from 20 → 30. French dueling code
           Rule 24 explicitly allows rest periods; Crawley analysis documents
           extended duels. Calibration run showed 8.8% exhaustion rate at 20
           exchanges in Jean-Louis vs Nadi — confirmed cap was too low.
        3. make_fencer() now accepts "french_classical" as style argument.

    v1.0.2 — Four targeted fixes (Perplexity v1.0.1 review):
        1. Feint drain normalized to shared BASE_FEINT_COST (0.008).
        2. Committed-miss exposure bonus reduced 0.15→0.10.
        3. Afterblow scratch rate reduced 0.70→0.57.
        4. Measure control made bidirectional via close_quarters_bonus.

    v1.0.1 — Three targeted fixes based on external analysis (Perplexity):
        1. ExchangeResult: replaced ambiguous `hit_landed` with explicit
           `attack_landed` and `riposte_landed` boolean fields.
        2. Stamina rebalance: longsword cost 0.055→0.047, German style
           efficiency 0.90→0.95. Reduces effective cost ratio from 1.92×
           to ~1.48×.
        3. Double-hit fix: mid-exchange afterblow check with double_hit_this_exchange
           flag on ExchangeResult.

This simulator models one thing and does it well: bilateral fencing duels
between two combatants using historically-grounded weapon, style, and era
parameters. It produces probability distributions over outcomes via repeated
seeded runs.

Weapons covered:
    longsword   — German/Italian schools, ~1350–1550
    rapier      — Italian/Spanish schools, ~1550–1650
    smallsword  — French school, ~1650–1750
    saber       — Military/dueling, ~1750–1900
    sidesword   — Transitional, ~1500–1580

Styles covered:
    aggressive  — high initiative, high attack rate, fatigue penalty
    defensive   — parry-first, counter-attack dependent, stamina efficient
    adaptive    — reads opponent, balanced modifiers
    destreza    — Spanish geometric school, measure control, linear
    german      — Liechtenauer binding tradition, crossing/half-swording

Public API:
    sim = DuelSimulator(seed=42)
    result = sim.run_duel(fencer_a, fencer_b, conditions)
    mc = sim.run_monte_carlo(fencer_a, fencer_b, conditions, n=1000)
    sim.print_report(mc)
    sim.export(mc, "results.json")

Design principles:
    - Stdlib only. No numpy, no scipy.
    - Seed-based reproducibility (exact replay guaranteed).
    - Full per-exchange audit trail.
    - Parametric model only (no ML, no black boxes).
    - Extension via registry dicts — no refactoring to add weapons/styles/eras.
    - Historically informed parameters with stub markers for future research.
"""

from __future__ import annotations

import json
import logging
import math
import random
import statistics
from dataclasses import dataclass, field, asdict
from datetime import datetime, timezone
from enum import Enum
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

logger = logging.getLogger(__name__)


# ============================================================================
# ENUMERATIONS
# ============================================================================

class WeaponType(str, Enum):
    LONGSWORD  = "longsword"
    RAPIER     = "rapier"
    SMALLSWORD = "smallsword"
    SABER      = "saber"
    SIDESWORD  = "sidesword"


class StyleType(str, Enum):
    AGGRESSIVE       = "aggressive"
    DEFENSIVE        = "defensive"
    ADAPTIVE         = "adaptive"
    DESTREZA         = "destreza"
    GERMAN           = "german"
    FRENCH_CLASSICAL = "french_classical"   # v1.0.3 — La Boëssière lineage


class EraType(str, Enum):
    MEDIEVAL        = "medieval"        # ~1350–1500
    RENAISSANCE     = "renaissance"     # ~1500–1600
    BAROQUE         = "baroque"         # ~1600–1700
    ENLIGHTENMENT   = "enlightenment"   # ~1700–1800
    MODERN_DUEL     = "modern_duel"     # ~1800–1900


class TerminationRule(str, Enum):
    FIRST_BLOOD     = "first_blood"      # Any wound ends it
    INCAPACITATION  = "incapacitation"   # Must be unable to continue
    DEATH           = "death"            # À l'outrance
    SATISFACTION    = "satisfaction"     # Seconds may call it (honor model)


class HitZone(str, Enum):
    HEAD     = "head"
    TORSO    = "torso"
    SWORD_ARM = "sword_arm"
    OFF_ARM  = "off_arm"
    LEG      = "leg"


class WoundSeverity(str, Enum):
    NONE           = "none"
    SCRATCH        = "scratch"         # Cosmetic, minor penalty
    WOUND          = "wound"           # Meaningful penalty
    INCAPACITATING = "incapacitating"  # Cannot effectively fight
    LETHAL         = "lethal"          # Fatal wound


class DuelOutcome(str, Enum):
    A_WINS              = "a_wins"
    B_WINS              = "b_wins"
    DOUBLE_HIT          = "double_hit"   # Both incapacitated simultaneously
    MUTUAL_SATISFACTION = "mutual_satisfaction"
    EXHAUSTION          = "exhaustion"   # Max exchanges reached, no resolution


# ============================================================================
# REGISTRIES — extend by adding entries here, no code changes needed
# ============================================================================

@dataclass(frozen=True)
class WeaponProfile:
    """Static characteristics of a historical weapon type."""
    name: str
    weapon_type: WeaponType

    # Reach modifier: longer reach gives distance advantage (0.0–1.0 scale)
    reach_modifier: float

    # Attack bias: how much the weapon favors thrust vs cut (0=pure cut, 1=pure thrust)
    thrust_bias: float

    # Base parry effectiveness when defending with this weapon
    parry_modifier: float

    # Off-hand pairing bonus (buckler, dagger, cloak) — era/convention dependent
    off_hand_bonus: float

    # Stamina cost per exchange (higher = tires fencer faster)
    stamina_cost: float

    # Historical note for audit / display
    historical_note: str


WEAPON_REGISTRY: Dict[WeaponType, WeaponProfile] = {
    WeaponType.LONGSWORD: WeaponProfile(
        name="Longsword",
        weapon_type=WeaponType.LONGSWORD,
        reach_modifier=0.85,
        thrust_bias=0.45,          # Both cut and thrust viable
        parry_modifier=1.10,       # Two-handed guard offers strong defense
        off_hand_bonus=0.0,        # No off-hand — two-handed weapon
        stamina_cost=0.047,        # Heavier than rapier but two-handed leverage is efficient
        historical_note="German/Italian schools. Liechtenauer, Fiore dei Liberi. "
                        "Cut-and-thrust, half-swording, binding work. ~1350–1550.",
    ),
    WeaponType.SIDESWORD: WeaponProfile(
        name="Sidesword",
        weapon_type=WeaponType.SIDESWORD,
        reach_modifier=0.75,
        thrust_bias=0.55,          # Transitional — thrust increasingly dominant
        parry_modifier=0.95,
        off_hand_bonus=0.12,       # Often paired with buckler
        stamina_cost=0.040,
        historical_note="Transitional weapon between arming sword and rapier. "
                        "Bolognese masters (Marozzo, Manciolino). ~1500–1580.",
    ),
    WeaponType.RAPIER: WeaponProfile(
        name="Rapier",
        weapon_type=WeaponType.RAPIER,
        reach_modifier=0.90,       # Long blade, dominant reach in era
        thrust_bias=0.80,          # Primarily thrusting by 1600s
        parry_modifier=0.85,       # Complex hilt helps, but one-handed
        off_hand_bonus=0.15,       # Common: dagger, cloak, buckler
        stamina_cost=0.035,        # Lighter than longsword
        historical_note="Italian/Spanish schools. Fabris, Capoferro, Destreza. "
                        "Thrust-dominant civilian weapon. ~1550–1650.",
    ),
    WeaponType.SMALLSWORD: WeaponProfile(
        name="Smallsword",
        weapon_type=WeaponType.SMALLSWORD,
        reach_modifier=0.70,       # Shorter than rapier
        thrust_bias=0.95,          # Almost purely thrusting
        parry_modifier=0.80,
        off_hand_bonus=0.05,       # Off-hand largely abandoned by this era
        stamina_cost=0.025,        # Lightest weapon — least tiring
        historical_note="French school. Elegant, fast, linear. First-blood convention "
                        "common. Ancestor of modern foil/épée. ~1650–1750.",
    ),
    WeaponType.SABER: WeaponProfile(
        name="Saber",
        weapon_type=WeaponType.SABER,
        reach_modifier=0.75,
        thrust_bias=0.30,          # Cut-dominant, but thrust viable
        parry_modifier=0.90,       # Good guard for cutting defense
        off_hand_bonus=0.0,        # Military/dueling — typically no off-hand
        stamina_cost=0.045,
        historical_note="Military and dueling saber. Cavalry-derived techniques. "
                        "19th-century dueling culture, France/Italy/Central Europe. ~1750–1900.",
    ),
}


@dataclass(frozen=True)
class StyleProfile:
    """Fighting style — how a fencer tends to engage."""
    name: str
    style_type: StyleType

    # Initiative modifier: how often this style seizes the attack
    initiative_modifier: float

    # Attack rate: probability of launching an attack when having initiative
    attack_rate: float

    # Aggression penalty to parry (aggressive styles sacrifice defense)
    defense_penalty: float

    # Riposte probability after successful parry (counter-attack tendency)
    riposte_rate: float

    # Stamina efficiency (1.0 = normal, <1.0 = uses less stamina per exchange)
    stamina_efficiency: float

    # Measure control: ability to dictate engagement distance
    measure_control: float

    # Close-quarters bonus: hit probability bonus when distance collapses past
    # the defender's measure control. Rewards styles that intentionally close
    # distance (German school binding, half-swording) versus styles that prefer
    # to fight at optimal range (Destreza, French smallsword).
    close_quarters_bonus: float

    # Style notes
    historical_note: str


STYLE_REGISTRY: Dict[StyleType, StyleProfile] = {
    StyleType.AGGRESSIVE: StyleProfile(
        name="Aggressive",
        style_type=StyleType.AGGRESSIVE,
        initiative_modifier=0.25,
        attack_rate=0.85,
        defense_penalty=0.15,       # Sacrifices some defense for offense
        riposte_rate=0.35,
        stamina_efficiency=0.80,    # Burns stamina faster
        measure_control=0.50,
        close_quarters_bonus=0.08,  # Comfortable in close — presses advantages
        historical_note="High-pressure attacking game. Effective early, vulnerable late "
                        "as fatigue compounds defense penalty.",
    ),
    StyleType.DEFENSIVE: StyleProfile(
        name="Defensive",
        style_type=StyleType.DEFENSIVE,
        initiative_modifier=-0.15,
        attack_rate=0.40,
        defense_penalty=-0.10,      # Bonus to defense
        riposte_rate=0.70,          # Counter-attacks are the primary offense
        stamina_efficiency=1.20,    # Very efficient — lets opponent tire
        measure_control=0.65,
        close_quarters_bonus=0.03,  # Prefers range; close quarters is uncomfortable
        historical_note="Patient, counter-attack oriented. Effective in longer duels. "
                        "Vulnerable to overwhelming aggression if opponent skill is high.",
    ),
    StyleType.ADAPTIVE: StyleProfile(
        name="Adaptive",
        style_type=StyleType.ADAPTIVE,
        initiative_modifier=0.05,
        attack_rate=0.60,
        defense_penalty=0.0,
        riposte_rate=0.55,
        stamina_efficiency=1.0,
        measure_control=0.55,
        close_quarters_bonus=0.06,  # Adapts to whatever range the fight demands
        historical_note="Reads the opponent. Balanced across all phases. "
                        "No strong weakness but no strong specialization.",
    ),
    StyleType.DESTREZA: StyleProfile(
        name="Destreza (Spanish Geometric)",
        style_type=StyleType.DESTREZA,
        initiative_modifier=0.10,
        attack_rate=0.55,
        defense_penalty=-0.05,      # Geometric footwork aids defense
        riposte_rate=0.60,
        stamina_efficiency=1.10,    # Efficient movement philosophy
        measure_control=0.80,       # Exceptional measure control is core to Destreza
        close_quarters_bonus=0.0,   # Destreza explicitly avoids close measure — no bonus
        historical_note="Verdadera Destreza. Carranza, Pacheco. Circular footwork, "
                        "geometric measure theory. Fencer controls distance precisely. "
                        "When forced to close quarters, tactical advantage is lost.",
    ),
    StyleType.GERMAN: StyleProfile(
        name="German School (Liechtenauer)",
        style_type=StyleType.GERMAN,
        initiative_modifier=0.15,
        attack_rate=0.70,
        defense_penalty=0.05,
        riposte_rate=0.50,
        stamina_efficiency=0.95,
        measure_control=0.45,
        close_quarters_bonus=0.18,  # Highest in registry — binding/winding/half-swording
                                    # are explicitly designed for close measure dominance.
                                    # When distance collapses, this school gains its
                                    # primary tactical advantage (Krieg / Liechtenauer Bind).
        historical_note="Liechtenauer tradition. Vorschlag (first strike doctrine), "
                        "binding and winding, half-swording. Aggressive entry with "
                        "technical grappling elements. Deliberately closes to bind range.",
    ),
    StyleType.FRENCH_CLASSICAL: StyleProfile(
        # French Classical School — La Boëssière lineage (~1680–1800)
        # Codified by Nicolas Texier de La Boëssière (1723–1807) and documented
        # in his son Antoine's 1818 treatise. La Boëssière advocated that
        # fencers should not advance or retreat at all — positional discipline.
        # Eight-parry system; formal blade structure. The parry-riposte IS the
        # primary offensive action, not merely a counter-attack option.
        # Sources: Antoine La Boëssière 1818, Angelo L'école des Armes 1763.
        name="French Classical",
        style_type=StyleType.FRENCH_CLASSICAL,
        initiative_modifier=0.00,   # Neutral — tempo-based, not initiative-dominant.
                                    # Attacks launch when the opponent commits, not proactively.
        attack_rate=0.50,           # Moderate — attacks are structured, conditional on opening.
                                    # Direct attacks exist but are secondary to parry-riposte.
        defense_penalty=-0.12,      # Strongest defensive bonus in registry. Eight-parry system
                                    # and lightness/precision doctrine exceed even defensive
                                    # style's -0.10. Formal blade structure is the school's
                                    # core contribution.
        riposte_rate=0.75,          # Highest in registry. Parry-riposte is the primary
                                    # offensive action — trained as a first-class action, not
                                    # a defensive reflex. Exceeds defensive (0.70).
        stamina_efficiency=1.15,    # La Boëssière's positional discipline minimizes footwork.
                                    # Slightly below defensive (1.20) because the riposte
                                    # is actively executed, not passively waited for.
        measure_control=0.75,       # Second-highest after Destreza (0.80). Positional
                                    # discipline dictates distance through blade dominance
                                    # rather than geometric footwork.
        close_quarters_bonus=0.02,  # Prefers optimal fencing distance — close quarters
                                    # disrupts the formal parry structure.
        historical_note="French classical school (La Boëssière lineage). Parry-riposte "
                        "dominant, positional discipline, formal eight-parry blade structure. "
                        "Evolved from Italian rapier via smallsword refinement. ~1680–1800. "
                        "Foundation of modern sport fencing. Saint-Georges and d'Éon represent "
                        "aggressive and conservative variants within this tradition.",
    ),
}


@dataclass(frozen=True)
class EraConfig:
    """Historical era configuration — defaults and constraints."""
    name: str
    era_type: EraType
    valid_weapons: List[WeaponType]
    default_termination: TerminationRule
    off_hand_allowed: bool

    # How many exchanges before exhaustion/seconds intervene
    max_exchanges: int

    # Base lethality of the era's conventions (affects wound severity distribution)
    lethality_modifier: float

    historical_note: str


ERA_REGISTRY: Dict[EraType, EraConfig] = {
    EraType.MEDIEVAL: EraConfig(
        name="Medieval (~1350–1500)",
        era_type=EraType.MEDIEVAL,
        valid_weapons=[WeaponType.LONGSWORD, WeaponType.SIDESWORD],
        default_termination=TerminationRule.INCAPACITATION,
        off_hand_allowed=False,
        max_exchanges=40,
        lethality_modifier=1.10,
        historical_note="Trial by combat and judicial duel traditions. Full plate armor "
                        "context for battlefield, but civilian longsword duels also documented.",
    ),
    EraType.RENAISSANCE: EraConfig(
        name="Renaissance (~1500–1600)",
        era_type=EraType.RENAISSANCE,
        valid_weapons=[WeaponType.SIDESWORD, WeaponType.RAPIER, WeaponType.LONGSWORD],
        default_termination=TerminationRule.INCAPACITATION,
        off_hand_allowed=True,
        max_exchanges=35,
        lethality_modifier=1.05,
        historical_note="Proliferation of civilian dueling culture. Italian masters dominant. "
                        "Honor codes formalized. Seconds begin to play a role.",
    ),
    EraType.BAROQUE: EraConfig(
        name="Baroque (~1600–1700)",
        era_type=EraType.BAROQUE,
        valid_weapons=[WeaponType.RAPIER, WeaponType.SMALLSWORD, WeaponType.SIDESWORD],
        default_termination=TerminationRule.FIRST_BLOOD,
        off_hand_allowed=True,
        max_exchanges=30,
        lethality_modifier=0.95,
        historical_note="Transition to smallsword. First-blood conventions begin. "
                        "French school rises. Dueling increasingly formalized.",
    ),
    EraType.ENLIGHTENMENT: EraConfig(
        name="Enlightenment (~1700–1800)",
        era_type=EraType.ENLIGHTENMENT,
        valid_weapons=[WeaponType.SMALLSWORD, WeaponType.RAPIER],
        default_termination=TerminationRule.FIRST_BLOOD,
        off_hand_allowed=False,
        max_exchanges=25,
        lethality_modifier=0.80,
        historical_note="Smallsword dominant. Duels increasingly to first blood rather "
                        "than death. French convention standard across Europe.",
    ),
    EraType.MODERN_DUEL: EraConfig(
        name="Modern Duel (~1800–1900)",
        era_type=EraType.MODERN_DUEL,
        valid_weapons=[WeaponType.SABER, WeaponType.SMALLSWORD],
        default_termination=TerminationRule.SATISFACTION,
        off_hand_allowed=False,
        max_exchanges=30,           # Raised from 20. French dueling code Rule 24 allowed
                                    # seconds to call rest periods; extended duels documented.
                                    # Crawley analysis: some saber duels ran 2.5 hours with
                                    # intermittent rest. 8.8% exhaustion rate at 20 exchanges
                                    # in Jean-Louis vs Nadi calibration run confirmed cap too low.
        lethality_modifier=0.70,
        historical_note="19th-century dueling. Saber common in Central Europe and military "
                        "circles. French code allows rest periods (Rule 24). Seconds active "
                        "and may call stops. Extended duels to mutual exhaustion documented.",
    ),
}


# Hit zone distribution per weapon — (zone, base_probability) — sums to 1.0
# More thrusting weapons concentrate on torso/arm; cutting weapons broader spread
ZONE_DISTRIBUTIONS: Dict[WeaponType, List[Tuple[HitZone, float]]] = {
    WeaponType.LONGSWORD: [
        (HitZone.HEAD,      0.15),
        (HitZone.TORSO,     0.30),
        (HitZone.SWORD_ARM, 0.25),
        (HitZone.OFF_ARM,   0.15),
        (HitZone.LEG,       0.15),
    ],
    WeaponType.SIDESWORD: [
        (HitZone.HEAD,      0.12),
        (HitZone.TORSO,     0.35),
        (HitZone.SWORD_ARM, 0.25),
        (HitZone.OFF_ARM,   0.15),
        (HitZone.LEG,       0.13),
    ],
    WeaponType.RAPIER: [
        (HitZone.HEAD,      0.08),
        (HitZone.TORSO,     0.50),  # Thrusting weapon concentrates on torso
        (HitZone.SWORD_ARM, 0.22),
        (HitZone.OFF_ARM,   0.12),
        (HitZone.LEG,       0.08),
    ],
    WeaponType.SMALLSWORD: [
        (HitZone.HEAD,      0.05),
        (HitZone.TORSO,     0.45),
        (HitZone.SWORD_ARM, 0.30),  # Arm hits common in first-blood era
        (HitZone.OFF_ARM,   0.12),
        (HitZone.LEG,       0.08),
    ],
    WeaponType.SABER: [
        (HitZone.HEAD,      0.20),  # Cuts to head frequent in saber duels
        (HitZone.TORSO,     0.30),
        (HitZone.SWORD_ARM, 0.25),
        (HitZone.OFF_ARM,   0.12),
        (HitZone.LEG,       0.13),
    ],
}


# Wound severity distribution per zone — (severity, base_probability)
# These are base rates; weapon lethality_modifier scales them
SEVERITY_BY_ZONE: Dict[HitZone, List[Tuple[WoundSeverity, float]]] = {
    HitZone.HEAD: [
        (WoundSeverity.SCRATCH,        0.15),
        (WoundSeverity.WOUND,          0.35),
        (WoundSeverity.INCAPACITATING, 0.30),
        (WoundSeverity.LETHAL,         0.20),
    ],
    HitZone.TORSO: [
        (WoundSeverity.SCRATCH,        0.10),
        (WoundSeverity.WOUND,          0.30),
        (WoundSeverity.INCAPACITATING, 0.35),
        (WoundSeverity.LETHAL,         0.25),
    ],
    HitZone.SWORD_ARM: [
        (WoundSeverity.SCRATCH,        0.25),
        (WoundSeverity.WOUND,          0.45),
        (WoundSeverity.INCAPACITATING, 0.25),  # Disarmed or unable to parry
        (WoundSeverity.LETHAL,         0.05),
    ],
    HitZone.OFF_ARM: [
        (WoundSeverity.SCRATCH,        0.30),
        (WoundSeverity.WOUND,          0.50),
        (WoundSeverity.INCAPACITATING, 0.17),
        (WoundSeverity.LETHAL,         0.03),
    ],
    HitZone.LEG: [
        (WoundSeverity.SCRATCH,        0.20),
        (WoundSeverity.WOUND,          0.45),
        (WoundSeverity.INCAPACITATING, 0.30),  # Fall/inability to maintain guard
        (WoundSeverity.LETHAL,         0.05),
    ],
}


# ============================================================================
# DATA STRUCTURES
# ============================================================================

@dataclass
class FencerProfile:
    """
    Static profile for a historical duel combatant.

    Skill is [0.0, 1.0] where:
        0.0 — complete novice
        0.3 — gentleman with some training
        0.6 — experienced duelist
        0.8 — accomplished master-level fencer
        1.0 — theoretical maximum (Fabris, Capoferro level)

    These are relative within the simulation. The skill differential
    drives outcome probability more than absolute values.
    """
    name: str
    weapon: WeaponType
    style: StyleType

    # Core skill [0.0, 1.0]
    skill: float = 0.5

    # Physical attributes [0.0, 1.0]
    fitness: float = 0.6         # Affects max stamina and recovery rate
    reach: float = 0.5           # Physical reach (arm + weapon) — 0=short, 1=tall/long

    # Experience modifier — affects composure under pressure
    experience: float = 0.5      # 0=first duel, 1=veteran

    def __post_init__(self) -> None:
        for attr, val in [("skill", self.skill), ("fitness", self.fitness),
                          ("reach", self.reach), ("experience", self.experience)]:
            if not 0.0 <= val <= 1.0:
                raise ValueError(f"FencerProfile.{attr} must be in [0.0, 1.0], got {val}")


@dataclass
class FencerState:
    """Mutable per-duel state of a fencer — resets each run."""
    profile: FencerProfile

    # Stamina: 1.0 = fresh, 0.0 = exhausted
    stamina: float = 1.0

    # Wounds accumulated this duel
    wounds: List[Tuple[HitZone, WoundSeverity]] = field(default_factory=list)

    # Computed penalty from wounds (cached, recalculated on each wound)
    _wound_attack_penalty: float = field(default=0.0, repr=False)
    _wound_defense_penalty: float = field(default=0.0, repr=False)
    _can_continue: bool = field(default=True, repr=False)

    def apply_wound(self, zone: HitZone, severity: WoundSeverity,
                    lethality_modifier: float = 1.0) -> None:
        """Apply a wound and recompute state penalties."""
        self.wounds.append((zone, severity))
        self._recompute_wound_state(lethality_modifier)

    def _recompute_wound_state(self, lethality_modifier: float) -> None:
        """Recalculate attack/defense penalties and can_continue status from all wounds."""
        atk_pen = 0.0
        def_pen = 0.0
        can_continue = True

        SEVERITY_ATTACK_PENALTY = {
            WoundSeverity.NONE:           0.00,
            WoundSeverity.SCRATCH:        0.02,
            WoundSeverity.WOUND:          0.08,
            WoundSeverity.INCAPACITATING: 0.40,
            WoundSeverity.LETHAL:         1.00,
        }
        SEVERITY_DEFENSE_PENALTY = {
            WoundSeverity.NONE:           0.00,
            WoundSeverity.SCRATCH:        0.02,
            WoundSeverity.WOUND:          0.10,
            WoundSeverity.INCAPACITATING: 0.50,
            WoundSeverity.LETHAL:         1.00,
        }
        ZONE_ATTACK_WEIGHT = {
            HitZone.HEAD:      1.5,
            HitZone.TORSO:     1.3,
            HitZone.SWORD_ARM: 1.8,   # Sword arm wound = major attack impairment
            HitZone.OFF_ARM:   0.6,
            HitZone.LEG:       0.9,
        }
        ZONE_DEFENSE_WEIGHT = {
            HitZone.HEAD:      1.4,
            HitZone.TORSO:     1.4,
            HitZone.SWORD_ARM: 1.0,
            HitZone.OFF_ARM:   0.8,
            HitZone.LEG:       1.2,
        }

        for zone, severity in self.wounds:
            if severity == WoundSeverity.LETHAL:
                can_continue = False
                atk_pen = 1.0
                def_pen = 1.0
                break
            if severity == WoundSeverity.INCAPACITATING:
                can_continue = False

            w_atk = SEVERITY_ATTACK_PENALTY[severity] * ZONE_ATTACK_WEIGHT[zone] * lethality_modifier
            w_def = SEVERITY_DEFENSE_PENALTY[severity] * ZONE_DEFENSE_WEIGHT[zone] * lethality_modifier
            atk_pen = min(1.0, atk_pen + w_atk)
            def_pen = min(1.0, def_pen + w_def)

        self._wound_attack_penalty = atk_pen
        self._wound_defense_penalty = def_pen
        self._can_continue = can_continue

    @property
    def is_incapacitated(self) -> bool:
        return not self._can_continue

    @property
    def is_dead(self) -> bool:
        return any(s == WoundSeverity.LETHAL for _, s in self.wounds)

    @property
    def has_any_blood(self) -> bool:
        return len(self.wounds) > 0 and any(
            s != WoundSeverity.NONE for _, s in self.wounds
        )

    @property
    def effective_attack_skill(self) -> float:
        """Skill adjusted for fatigue and wounds."""
        fatigue_pen = (1.0 - self.stamina) * 0.25  # max 25% penalty at full exhaustion
        raw = self.profile.skill - fatigue_pen - self._wound_attack_penalty
        return max(0.0, raw)

    @property
    def effective_defense_skill(self) -> float:
        """Defense effectiveness adjusted for fatigue and wounds."""
        fatigue_pen = (1.0 - self.stamina) * 0.20
        raw = self.profile.skill - fatigue_pen - self._wound_defense_penalty
        return max(0.0, raw)

    @property
    def worst_wound_severity(self) -> WoundSeverity:
        """Return the worst wound severity suffered."""
        if not self.wounds:
            return WoundSeverity.NONE
        order = [WoundSeverity.LETHAL, WoundSeverity.INCAPACITATING,
                 WoundSeverity.WOUND, WoundSeverity.SCRATCH, WoundSeverity.NONE]
        for sev in order:
            if any(s == sev for _, s in self.wounds):
                return sev
        return WoundSeverity.NONE


@dataclass
class DuelConditions:
    """
    Environmental and convention parameters for a specific duel.

    Seconds: historically, seconds could halt the duel if honor was satisfied.
    """
    era: EraType
    termination: Optional[TerminationRule] = None  # None → use era default
    max_exchanges: Optional[int] = None            # None → use era default

    # Environmental modifiers
    lighting: float = 1.0       # 1.0 = full daylight, 0.7 = lantern, 0.5 = darkness
    terrain: float = 1.0        # 1.0 = flat ground, 0.8 = cobblestones, 0.6 = uneven

    # Seconds present — can call satisfaction (applies to SATISFACTION termination)
    seconds_present: bool = True

    def resolved_termination(self) -> TerminationRule:
        if self.termination is not None:
            return self.termination
        return ERA_REGISTRY[self.era].default_termination

    def resolved_max_exchanges(self) -> int:
        if self.max_exchanges is not None:
            return self.max_exchanges
        return ERA_REGISTRY[self.era].max_exchanges


@dataclass
class Wound:
    zone: HitZone
    severity: WoundSeverity
    fencer_name: str


@dataclass
class ExchangeResult:
    """Complete record of one exchange within a duel."""
    exchange_number: int

    # Initiative
    initiative_holder: str      # name of fencer who seized initiative

    # Attack
    attacker: str
    attack_roll: float
    attack_hit: bool

    # Defense (if attack connected)
    defender: str
    defense_roll: float
    defense_parried: bool

    # Primary attack outcome — unambiguous: did the strike connect past defense?
    attack_landed: bool             # True only if attacker's strike connected AND was not parried
    attack_wound: Optional[Wound]   # Wound to defender from the primary attack (None if no hit)

    # Riposte outcome — separate field, separate semantics
    riposte_launched: bool = False
    riposte_hit: bool = False       # True if defender's counter landed on the attacker
    riposte_wound: Optional[Wound] = None  # Wound to attacker from the riposte

    # Double-hit flag: both parties incapacitated in the same exchange
    double_hit_this_exchange: bool = False

    # Stamina after exchange
    attacker_stamina_after: float = 1.0
    defender_stamina_after: float = 1.0

    # Narrative description (deterministic from seed)
    description: str = ""


@dataclass
class DuelResult:
    """Full result of one simulated duel."""
    seed: int
    fencer_a: str
    fencer_b: str
    weapon_a: str
    weapon_b: str
    style_a: str
    style_b: str
    era: str
    termination_rule: str

    outcome: DuelOutcome
    winner: Optional[str]       # None if double-hit, exhaustion, or satisfaction

    total_exchanges: int
    exchanges: List[ExchangeResult] = field(default_factory=list)

    # Final wound summary
    wounds_a: List[Tuple[str, str]] = field(default_factory=list)  # (zone, severity)
    wounds_b: List[Tuple[str, str]] = field(default_factory=list)

    final_stamina_a: float = 1.0
    final_stamina_b: float = 1.0

    termination_reason: str = ""
    timestamp: str = field(
        default_factory=lambda: datetime.now(timezone.utc).isoformat()
    )


@dataclass
class MonteCarloResult:
    """Aggregate statistics from N simulated duels."""
    fencer_a: str
    fencer_b: str
    n_runs: int
    seed_base: int

    # Outcome probabilities
    p_a_wins: float = 0.0
    p_b_wins: float = 0.0
    p_double_hit: float = 0.0
    p_mutual_satisfaction: float = 0.0
    p_exhaustion: float = 0.0

    # Exchange statistics
    mean_exchanges: float = 0.0
    median_exchanges: float = 0.0
    stdev_exchanges: float = 0.0
    min_exchanges: int = 0
    max_exchanges: int = 0

    # Wound statistics
    mean_wounds_a: float = 0.0
    mean_wounds_b: float = 0.0
    p_lethal_a: float = 0.0     # Probability A receives lethal wound
    p_lethal_b: float = 0.0
    p_incap_a: float = 0.0
    p_incap_b: float = 0.0

    # Stamina at duel end
    mean_final_stamina_a: float = 0.0
    mean_final_stamina_b: float = 0.0

    # Individual run results (for full audit)
    runs: List[DuelResult] = field(default_factory=list)

    timestamp: str = field(
        default_factory=lambda: datetime.now(timezone.utc).isoformat()
    )


# ============================================================================
# CORE SIMULATION ENGINE
# ============================================================================

class DuelSimulator:
    """
    Monte Carlo historical fencing duel simulator.

    Produces probability distributions over duel outcomes through
    repeated seeded simulation of individual exchanges.

    The model is parametric and explicit — every probability calculation
    is traceable to named inputs. No black boxes.

    Usage:
        sim = DuelSimulator(seed=42)
        a = FencerProfile("Fabris", WeaponType.RAPIER, StyleType.DEFENSIVE, skill=0.85)
        b = FencerProfile("Opponent", WeaponType.RAPIER, StyleType.AGGRESSIVE, skill=0.60)
        conds = DuelConditions(era=EraType.BAROQUE)
        mc = sim.run_monte_carlo(a, b, conds, n=1000)
        sim.print_report(mc)
    """

    def __init__(self, seed: int = 42) -> None:
        self._seed = seed
        self._rng = random.Random(seed)
        logger.info("DuelSimulator initialized (seed=%d)", seed)

    # ------------------------------------------------------------------ #
    # PUBLIC API                                                          #
    # ------------------------------------------------------------------ #

    def run_monte_carlo(
        self,
        fencer_a: FencerProfile,
        fencer_b: FencerProfile,
        conditions: DuelConditions,
        n: int = 1000,
    ) -> MonteCarloResult:
        """
        Run N independent seeded simulations and aggregate statistics.

        Each run uses seed = base_seed + run_index for full reproducibility.
        """
        logger.info(
            "Starting Monte Carlo: %s vs %s, n=%d, era=%s",
            fencer_a.name, fencer_b.name, n, conditions.era.value,
        )

        results: List[DuelResult] = []
        for i in range(n):
            run_seed = self._seed + i
            result = self._run_single_duel(fencer_a, fencer_b, conditions, run_seed)
            results.append(result)

        mc = self._aggregate(fencer_a, fencer_b, results)
        logger.info(
            "Monte Carlo complete: A wins=%.1f%%, B wins=%.1f%%, "
            "double=%.1f%%, mean_exchanges=%.1f",
            mc.p_a_wins * 100, mc.p_b_wins * 100,
            mc.p_double_hit * 100, mc.mean_exchanges,
        )
        return mc

    def run_duel(
        self,
        fencer_a: FencerProfile,
        fencer_b: FencerProfile,
        conditions: DuelConditions,
        seed: Optional[int] = None,
    ) -> DuelResult:
        """Run a single duel. Uses simulator seed if none provided."""
        run_seed = seed if seed is not None else self._seed
        return self._run_single_duel(fencer_a, fencer_b, conditions, run_seed)

    def print_report(self, mc: MonteCarloResult, verbose: bool = False) -> None:
        """Print a formatted Monte Carlo summary to stdout."""
        sep = "=" * 62
        print(f"\n{sep}")
        print(f"  DUEL SIMULATION REPORT")
        print(f"  {mc.fencer_a}  vs  {mc.fencer_b}")
        print(f"  N={mc.n_runs:,} runs  |  base seed={mc.seed_base}")
        print(sep)

        print(f"\n  OUTCOMES")
        print(f"  {'':2} {mc.fencer_a} wins:         {mc.p_a_wins*100:>6.1f}%")
        print(f"  {'':2} {mc.fencer_b} wins:         {mc.p_b_wins*100:>6.1f}%")
        print(f"  {'':2} Double hit:           {mc.p_double_hit*100:>6.1f}%")
        print(f"  {'':2} Mutual satisfaction:  {mc.p_mutual_satisfaction*100:>6.1f}%")
        print(f"  {'':2} Exhaustion (no result):{mc.p_exhaustion*100:>5.1f}%")

        print(f"\n  DUEL LENGTH (exchanges)")
        print(f"  {'':2} Mean:    {mc.mean_exchanges:.1f}")
        print(f"  {'':2} Median:  {mc.median_exchanges:.1f}")
        print(f"  {'':2} Std dev: {mc.stdev_exchanges:.1f}")
        print(f"  {'':2} Range:   {mc.min_exchanges}–{mc.max_exchanges}")

        print(f"\n  WOUNDS RECEIVED")
        print(f"  {'':2} {mc.fencer_a:20}  mean={mc.mean_wounds_a:.2f}  "
              f"lethal={mc.p_lethal_a*100:.1f}%  incap={mc.p_incap_a*100:.1f}%")
        print(f"  {'':2} {mc.fencer_b:20}  mean={mc.mean_wounds_b:.2f}  "
              f"lethal={mc.p_lethal_b*100:.1f}%  incap={mc.p_incap_b*100:.1f}%")

        print(f"\n  FINAL STAMINA (mean)")
        print(f"  {'':2} {mc.fencer_a}: {mc.mean_final_stamina_a:.3f}")
        print(f"  {'':2} {mc.fencer_b}: {mc.mean_final_stamina_b:.3f}")

        if verbose and mc.runs:
            print(f"\n  SAMPLE DUEL (run 0 exchange log):")
            run = mc.runs[0]
            for ex in run.exchanges[:15]:
                wound_str = ""
                if ex.attack_wound:
                    w = ex.attack_wound
                    wound_str += f" → {w.fencer_name} {w.zone.value} {w.severity.value}"
                if ex.riposte_wound:
                    w = ex.riposte_wound
                    wound_str += f" ↩ {w.fencer_name} {w.zone.value} {w.severity.value}"
                if ex.double_hit_this_exchange:
                    wound_str += " [DOUBLE HIT]"
                print(f"    [{ex.exchange_number:>2}] {ex.description}{wound_str}")
            if len(run.exchanges) > 15:
                print(f"    ... ({len(run.exchanges) - 15} more exchanges)")
            print(f"    RESULT: {run.outcome.value} — {run.termination_reason}")

        print(f"\n{sep}\n")

    def export(self, mc: MonteCarloResult, path: str) -> None:
        """Export full Monte Carlo result to JSON."""
        def _default(obj: Any) -> Any:
            if isinstance(obj, Enum):
                return obj.value
            if hasattr(obj, "__dataclass_fields__"):
                return asdict(obj)
            return str(obj)

        out = Path(path)
        out.write_text(json.dumps(asdict(mc), default=_default, indent=2))
        logger.info("Exported Monte Carlo result to %s", path)
        print(f"  Exported to {path}")

    # ------------------------------------------------------------------ #
    # CORE SIMULATION LOOP                                                #
    # ------------------------------------------------------------------ #

    def _run_single_duel(
        self,
        profile_a: FencerProfile,
        profile_b: FencerProfile,
        conditions: DuelConditions,
        seed: int,
    ) -> DuelResult:
        """Run one complete duel from initialization to termination."""
        rng = random.Random(seed)

        # Initialize mutable state
        state_a = FencerState(profile=profile_a, stamina=profile_a.fitness)
        state_b = FencerState(profile=profile_b, stamina=profile_b.fitness)

        era_cfg = ERA_REGISTRY[conditions.era]
        weapon_a = WEAPON_REGISTRY[profile_a.weapon]
        weapon_b = WEAPON_REGISTRY[profile_b.weapon]
        style_a = STYLE_REGISTRY[profile_a.style]
        style_b = STYLE_REGISTRY[profile_b.style]

        termination = conditions.resolved_termination()
        max_exchanges = conditions.resolved_max_exchanges()
        env_modifier = conditions.lighting * conditions.terrain

        exchanges: List[ExchangeResult] = []
        outcome = DuelOutcome.EXHAUSTION
        winner: Optional[str] = None
        termination_reason = "max exchanges reached without resolution"

        for exchange_num in range(1, max_exchanges + 1):
            ex = self._resolve_exchange(
                exchange_num, state_a, state_b,
                weapon_a, weapon_b, style_a, style_b,
                era_cfg, env_modifier, rng,
            )
            exchanges.append(ex)

            # Check termination
            done, outcome, winner, reason = self._check_termination(
                state_a, state_b, profile_a.name, profile_b.name,
                termination, conditions.seconds_present, rng,
            )
            if done:
                termination_reason = reason
                break

        return DuelResult(
            seed=seed,
            fencer_a=profile_a.name,
            fencer_b=profile_b.name,
            weapon_a=profile_a.weapon.value,
            weapon_b=profile_b.weapon.value,
            style_a=profile_a.style.value,
            style_b=profile_b.style.value,
            era=conditions.era.value,
            termination_rule=termination.value,
            outcome=outcome,
            winner=winner,
            total_exchanges=len(exchanges),
            exchanges=exchanges,
            wounds_a=[(z.value, s.value) for z, s in state_a.wounds],
            wounds_b=[(z.value, s.value) for z, s in state_b.wounds],
            final_stamina_a=state_a.stamina,
            final_stamina_b=state_b.stamina,
            termination_reason=termination_reason,
        )

    def _resolve_exchange(
        self,
        exchange_num: int,
        state_a: FencerState,
        state_b: FencerState,
        weapon_a: WeaponProfile,
        weapon_b: WeaponProfile,
        style_a: StyleProfile,
        style_b: StyleProfile,
        era_cfg: EraConfig,
        env_modifier: float,
        rng: random.Random,
    ) -> ExchangeResult:
        """
        Resolve one exchange between two fencers.

        Exchange sequence:
          1. Determine initiative (who attacks)
          2. Attacker launches attack — probability based on skill, style, reach
          3. Defender attempts parry/evasion
          4. If hit: determine zone and severity, apply wound
          5. If parried: defender may riposte
          6. Drain stamina from both parties
        """
        profile_a = state_a.profile
        profile_b = state_b.profile

        # --- 1. Initiative ---
        # Raw initiative score = experience + style modifier + small random component
        init_a = (profile_a.experience * 0.4
                  + style_a.initiative_modifier
                  + rng.gauss(0, 0.05))
        init_b = (profile_b.experience * 0.4
                  + style_b.initiative_modifier
                  + rng.gauss(0, 0.05))

        a_has_initiative = init_a >= init_b
        attacker_state  = state_a if a_has_initiative else state_b
        defender_state  = state_b if a_has_initiative else state_a
        atk_weapon      = weapon_a if a_has_initiative else weapon_b
        def_weapon      = weapon_b if a_has_initiative else weapon_a
        atk_style       = style_a  if a_has_initiative else style_b
        def_style       = style_b  if a_has_initiative else style_a
        attacker_name   = profile_a.name if a_has_initiative else profile_b.name
        defender_name   = profile_b.name if a_has_initiative else profile_a.name

        initiative_holder = attacker_name

        # --- 2. Attack decision ---
        attack_launched = rng.random() < atk_style.attack_rate

        if not attack_launched:
            # No meaningful attack — exchange of feints and probing actions.
            # Drain uses a shared base cost independent of weapon weight and
            # style efficiency. Previously both fencers paid their own weapon
            # cost even on non-committed exchanges, which compounded the stamina
            # asymmetry silently. Feinting is aerobic but not weapon-specific.
            BASE_FEINT_COST = 0.008
            attacker_state.stamina = max(0.0, attacker_state.stamina - BASE_FEINT_COST * 1.1)
            defender_state.stamina  = max(0.0, defender_state.stamina  - BASE_FEINT_COST * 0.9)
            return ExchangeResult(
                exchange_number=exchange_num,
                initiative_holder=initiative_holder,
                attacker=attacker_name,
                attack_roll=0.0,
                attack_hit=False,
                defender=defender_name,
                defense_roll=0.0,
                defense_parried=True,
                attack_landed=False,
                attack_wound=None,
                attacker_stamina_after=attacker_state.stamina,
                defender_stamina_after=defender_state.stamina,
                description=f"{attacker_name} feints; no committed attack",
            )

        # --- 3. Attack roll ---
        # Hit probability = attacker effective skill * reach advantage * weapon thrust bias
        # modified by environment and opponent style matchup.
        reach_advantage = _reach_advantage(
            attacker_state.profile, atk_weapon,
            defender_state.profile, def_weapon,
        )

        # Measure control — now bidirectional.
        #
        # Defensive side: defender's measure control penalizes the attacker by
        # maintaining optimal distance. High measure_control = attacker finds it
        # harder to close to effective range.
        measure_penalty = def_style.measure_control * 0.15
        measure_factor = 1.0 - measure_penalty

        # Offensive side: if the attacker's committed charge collapses distance
        # past the defender's ability to maintain range, the attacker gains a
        # close_quarters_bonus. This models the German school binding entry,
        # grappling-range dominance, and the general principle that some styles
        # are specifically designed to reward forcing close measure.
        #
        # Distance collapses when the attacker's initiative push overcomes the
        # defender's measure control — modeled as a probabilistic check.
        distance_collapsed = rng.random() > def_style.measure_control
        cq_bonus = atk_style.close_quarters_bonus * 0.10 if distance_collapsed else 0.0

        base_hit_p = (
            attacker_state.effective_attack_skill * 0.6   # skill dominates
            + reach_advantage * 0.20                       # reach matters
            + atk_weapon.thrust_bias * 0.10               # weapon fit
            + cq_bonus                                     # close-quarters bonus (bidirectional)
            + rng.gauss(0, 0.03)                           # natural variance
        ) * env_modifier * measure_factor

        base_hit_p = _clamp(base_hit_p, 0.05, 0.90)
        attack_roll = rng.random()
        attack_hit = attack_roll < base_hit_p

        if not attack_hit:
            # Miss — possible riposte opportunity but we'll handle that below
            # Attacker drains from committed attack; defender drains from evasion
            _drain_stamina(attacker_state, atk_weapon, atk_style, factor=1.0)
            _drain_stamina(defender_state, def_weapon, def_style, factor=0.5)

            # Check riposte from defender
            riposte_launched = rng.random() < def_style.riposte_rate
            riposte_hit = False
            riposte_wound: Optional[Wound] = None

            if riposte_launched:
                # Attacker is exposed after committed miss, but a controlled parry
                # (see parried path below) gives the defender an equally good or
                # better position. Exposure bonus reduced from 0.15 → 0.10 to
                # maintain correct probability ordering: parry riposte >= miss riposte.
                rip_p = (
                    defender_state.effective_attack_skill * 0.55
                    + 0.10  # exposure bonus after committed miss (was 0.15)
                    + rng.gauss(0, 0.04)
                ) * env_modifier
                rip_p = _clamp(rip_p, 0.05, 0.85)
                riposte_hit = rng.random() < rip_p

                if riposte_hit:
                    zone, sev = _roll_wound(
                        def_weapon, era_cfg.lethality_modifier, rng
                    )
                    riposte_wound = Wound(zone=zone, severity=sev,
                                         fencer_name=attacker_name)
                    attacker_state.apply_wound(zone, sev, era_cfg.lethality_modifier)

            # Mid-exchange double-hit check: attacker was already wounded by the
            # primary hit path above only if attack_hit was True. In the miss path
            # the attacker can only be wounded via riposte — so if the riposte
            # incapacitates the attacker, that's a clean single termination (B wins).
            # No double-hit is possible here; attacker missed, defender riposted.
            return ExchangeResult(
                exchange_number=exchange_num,
                initiative_holder=initiative_holder,
                attacker=attacker_name,
                attack_roll=round(attack_roll, 4),
                attack_hit=False,
                defender=defender_name,
                defense_roll=0.0,
                defense_parried=True,
                attack_landed=False,
                attack_wound=None,
                riposte_launched=riposte_launched,
                riposte_hit=riposte_hit,
                riposte_wound=riposte_wound,
                attacker_stamina_after=round(attacker_state.stamina, 4),
                defender_stamina_after=round(defender_state.stamina, 4),
                description=_describe_exchange(
                    attacker_name, defender_name, False, riposte_launched, riposte_hit
                ),
            )

        # --- 4. Defense roll ---
        # Parry probability = defender effective defense skill * weapon parry modifier
        # modified by attacker's weapon reach advantage reducing parry window
        off_hand_bonus = def_weapon.off_hand_bonus if era_cfg.off_hand_allowed else 0.0
        style_def_bonus = -def_style.defense_penalty   # penalty can be negative (=bonus)

        base_parry_p = (
            defender_state.effective_defense_skill * 0.55
            + def_weapon.parry_modifier * 0.20
            + off_hand_bonus * 0.10
            + style_def_bonus * 0.15
            - reach_advantage * 0.15   # opponent's reach reduces parry window
            + rng.gauss(0, 0.03)
        ) * env_modifier

        base_parry_p = _clamp(base_parry_p, 0.05, 0.88)
        defense_roll = rng.random()
        defense_parried = defense_roll < base_parry_p

        # Drain stamina regardless
        _drain_stamina(attacker_state, atk_weapon, atk_style, factor=1.0)
        _drain_stamina(defender_state, def_weapon, def_style, factor=0.8)

        if defense_parried:
            # Parried — possible riposte
            riposte_launched = rng.random() < def_style.riposte_rate
            riposte_hit = False
            riposte_wound = None

            if riposte_launched:
                rip_p = (
                    defender_state.effective_attack_skill * 0.50
                    + 0.10
                    + rng.gauss(0, 0.04)
                ) * env_modifier
                rip_p = _clamp(rip_p, 0.05, 0.80)
                riposte_hit = rng.random() < rip_p

                if riposte_hit:
                    zone, sev = _roll_wound(
                        def_weapon, era_cfg.lethality_modifier, rng
                    )
                    riposte_wound = Wound(zone=zone, severity=sev,
                                         fencer_name=attacker_name)
                    attacker_state.apply_wound(zone, sev, era_cfg.lethality_modifier)

            return ExchangeResult(
                exchange_number=exchange_num,
                initiative_holder=initiative_holder,
                attacker=attacker_name,
                attack_roll=round(attack_roll, 4),
                attack_hit=True,
                defender=defender_name,
                defense_roll=round(defense_roll, 4),
                defense_parried=True,
                attack_landed=False,
                attack_wound=None,
                riposte_launched=riposte_launched,
                riposte_hit=riposte_hit,
                riposte_wound=riposte_wound,
                attacker_stamina_after=round(attacker_state.stamina, 4),
                defender_stamina_after=round(defender_state.stamina, 4),
                description=_describe_exchange(
                    attacker_name, defender_name, True, riposte_launched, riposte_hit,
                    parried=True,
                ),
            )

        # --- 5. Hit lands — determine wound ---
        zone, severity = _roll_wound(
            atk_weapon, era_cfg.lethality_modifier, rng
        )
        attack_wound = Wound(zone=zone, severity=severity, fencer_name=defender_name)
        defender_state.apply_wound(zone, severity, era_cfg.lethality_modifier)

        # After a hit lands, check whether the defender can still riposte
        # (afterblow / simultaneous hit scenario — well-documented in HEMA).
        # A wounded fencer may still complete a committed counter before collapsing.
        # Probability of riposte attempt scales down with wound severity.
        AFTERBLOW_RATE = {
            WoundSeverity.SCRATCH:        0.57,   # Reduced from 0.70 — aligns net afterblow
                                                   # probability (~11%) with HEMA Scorecard
                                                   # longsword data (~10.7% double-hit avg).
            WoundSeverity.WOUND:          0.40,   # Pained but capable
            WoundSeverity.INCAPACITATING: 0.18,   # Committed motion may carry through
            WoundSeverity.LETHAL:         0.05,   # Rare but documented
        }
        afterblow_chance = AFTERBLOW_RATE.get(severity, 0.0)
        riposte_launched = rng.random() < (def_style.riposte_rate * afterblow_chance)
        riposte_hit = False
        riposte_wound: Optional[Wound] = None
        double_hit = False

        if riposte_launched:
            rip_p = (
                defender_state.effective_attack_skill * 0.45
                + rng.gauss(0, 0.04)
            ) * env_modifier
            rip_p = _clamp(rip_p, 0.03, 0.70)
            riposte_hit = rng.random() < rip_p

            if riposte_hit:
                rzone, rsev = _roll_wound(
                    def_weapon, era_cfg.lethality_modifier, rng
                )
                riposte_wound = Wound(zone=rzone, severity=rsev,
                                      fencer_name=attacker_name)
                attacker_state.apply_wound(rzone, rsev, era_cfg.lethality_modifier)

                # Mid-exchange double-hit check: if the riposte now incapacitates
                # the attacker AND the defender is also incapacitated from the
                # primary hit, this exchange produced simultaneous disabling wounds.
                if attacker_state.is_incapacitated and defender_state.is_incapacitated:
                    double_hit = True

        return ExchangeResult(
            exchange_number=exchange_num,
            initiative_holder=initiative_holder,
            attacker=attacker_name,
            attack_roll=round(attack_roll, 4),
            attack_hit=True,
            defender=defender_name,
            defense_roll=round(defense_roll, 4),
            defense_parried=False,
            attack_landed=True,
            attack_wound=attack_wound,
            riposte_launched=riposte_launched,
            riposte_hit=riposte_hit,
            riposte_wound=riposte_wound,
            double_hit_this_exchange=double_hit,
            attacker_stamina_after=round(attacker_state.stamina, 4),
            defender_stamina_after=round(defender_state.stamina, 4),
            description=_describe_exchange(
                attacker_name, defender_name, True, riposte_launched, riposte_hit,
                parried=False
            ),
        )

    def _check_termination(
        self,
        state_a: FencerState,
        state_b: FencerState,
        name_a: str,
        name_b: str,
        rule: TerminationRule,
        seconds_present: bool,
        rng: random.Random,
    ) -> Tuple[bool, DuelOutcome, Optional[str], str]:
        """
        Check whether the duel should end after the current exchange.

        Returns (done, outcome, winner_name, reason).
        """
        a_incap = state_a.is_incapacitated
        b_incap = state_b.is_incapacitated
        a_blood = state_a.has_any_blood
        b_blood = state_b.has_any_blood

        # Both incapacitated simultaneously → double hit regardless of rule
        if a_incap and b_incap:
            return (True, DuelOutcome.DOUBLE_HIT, None, "both fencers incapacitated simultaneously")

        # One incapacitated
        if a_incap:
            return (True, DuelOutcome.B_WINS, name_b,
                    f"{name_a} incapacitated ({state_a.worst_wound_severity.value})")
        if b_incap:
            return (True, DuelOutcome.A_WINS, name_a,
                    f"{name_b} incapacitated ({state_b.worst_wound_severity.value})")

        # First blood rule
        if rule == TerminationRule.FIRST_BLOOD:
            if a_blood and b_blood:
                return (True, DuelOutcome.DOUBLE_HIT, None, "both drew first blood simultaneously")
            if a_blood:
                return (True, DuelOutcome.B_WINS, name_b, f"first blood drawn on {name_a}")
            if b_blood:
                return (True, DuelOutcome.A_WINS, name_a, f"first blood drawn on {name_b}")

        # Satisfaction — seconds may call it with some probability once blood is drawn
        if rule == TerminationRule.SATISFACTION and seconds_present:
            if (a_blood or b_blood) and rng.random() < 0.08:
                return (True, DuelOutcome.MUTUAL_SATISFACTION, None,
                        "seconds declare honor satisfied")

        return (False, DuelOutcome.EXHAUSTION, None, "")

    # ------------------------------------------------------------------ #
    # AGGREGATION                                                         #
    # ------------------------------------------------------------------ #

    def _aggregate(
        self,
        profile_a: FencerProfile,
        profile_b: FencerProfile,
        results: List[DuelResult],
    ) -> MonteCarloResult:
        n = len(results)
        if n == 0:
            raise ValueError("No results to aggregate")

        counts: Dict[DuelOutcome, int] = {o: 0 for o in DuelOutcome}
        for r in results:
            counts[r.outcome] += 1

        exchange_counts = [r.total_exchanges for r in results]
        wounds_a = [len(r.wounds_a) for r in results]
        wounds_b = [len(r.wounds_b) for r in results]
        stamina_a = [r.final_stamina_a for r in results]
        stamina_b = [r.final_stamina_b for r in results]

        p_lethal_a = sum(
            1 for r in results if any(s == WoundSeverity.LETHAL.value for _, s in r.wounds_a)
        ) / n
        p_lethal_b = sum(
            1 for r in results if any(s == WoundSeverity.LETHAL.value for _, s in r.wounds_b)
        ) / n
        p_incap_a = sum(
            1 for r in results
            if any(s in (WoundSeverity.INCAPACITATING.value, WoundSeverity.LETHAL.value)
                   for _, s in r.wounds_a)
        ) / n
        p_incap_b = sum(
            1 for r in results
            if any(s in (WoundSeverity.INCAPACITATING.value, WoundSeverity.LETHAL.value)
                   for _, s in r.wounds_b)
        ) / n

        return MonteCarloResult(
            fencer_a=profile_a.name,
            fencer_b=profile_b.name,
            n_runs=n,
            seed_base=self._seed,
            p_a_wins=counts[DuelOutcome.A_WINS] / n,
            p_b_wins=counts[DuelOutcome.B_WINS] / n,
            p_double_hit=counts[DuelOutcome.DOUBLE_HIT] / n,
            p_mutual_satisfaction=counts[DuelOutcome.MUTUAL_SATISFACTION] / n,
            p_exhaustion=counts[DuelOutcome.EXHAUSTION] / n,
            mean_exchanges=statistics.mean(exchange_counts),
            median_exchanges=statistics.median(exchange_counts),
            stdev_exchanges=statistics.stdev(exchange_counts) if n > 1 else 0.0,
            min_exchanges=min(exchange_counts),
            max_exchanges=max(exchange_counts),
            mean_wounds_a=statistics.mean(wounds_a),
            mean_wounds_b=statistics.mean(wounds_b),
            p_lethal_a=p_lethal_a,
            p_lethal_b=p_lethal_b,
            p_incap_a=p_incap_a,
            p_incap_b=p_incap_b,
            mean_final_stamina_a=statistics.mean(stamina_a),
            mean_final_stamina_b=statistics.mean(stamina_b),
            runs=results,
        )


# ============================================================================
# HELPER FUNCTIONS
# ============================================================================

def _reach_advantage(
    atk_profile: FencerProfile,
    atk_weapon: WeaponProfile,
    def_profile: FencerProfile,
    def_weapon: WeaponProfile,
) -> float:
    """
    Compute attacker's reach advantage in [-0.3, 0.3].

    Combines physical reach (arm length / height proxy) with weapon reach modifier.
    Positive = attacker has reach advantage; negative = defender has reach.
    """
    atk_total = atk_profile.reach * 0.5 + atk_weapon.reach_modifier * 0.5
    def_total = def_profile.reach * 0.5 + def_weapon.reach_modifier * 0.5
    return _clamp(atk_total - def_total, -0.3, 0.3)


def _drain_stamina(
    state: FencerState,
    weapon: WeaponProfile,
    style: StyleProfile,
    factor: float = 1.0,
) -> None:
    """Drain stamina from one exchange. Factor scales commitment level."""
    cost = weapon.stamina_cost * factor / style.stamina_efficiency
    state.stamina = max(0.0, state.stamina - cost)


def _roll_wound(
    weapon: WeaponProfile,
    lethality_modifier: float,
    rng: random.Random,
) -> Tuple[HitZone, WoundSeverity]:
    """
    Determine zone and severity of a landed hit.

    Uses weapon-specific zone distributions and zone-specific severity
    tables, scaled by era lethality modifier.
    """
    # Select zone via weighted random draw
    zones = ZONE_DISTRIBUTIONS[weapon.weapon_type]
    zone = _weighted_choice(zones, rng)

    # Select severity via weighted random draw, applying lethality modifier
    base_severities = SEVERITY_BY_ZONE[zone]

    # Shift weight toward more severe outcomes with lethality > 1.0
    if abs(lethality_modifier - 1.0) > 0.01:
        adjusted = []
        for sev, p in base_severities:
            if sev in (WoundSeverity.INCAPACITATING, WoundSeverity.LETHAL):
                adjusted.append((sev, p * lethality_modifier))
            else:
                adjusted.append((sev, p * (2.0 - lethality_modifier)))
        total = sum(p for _, p in adjusted)
        adjusted = [(s, p / total) for s, p in adjusted]
    else:
        adjusted = base_severities

    severity = _weighted_choice(adjusted, rng)
    return zone, severity


def _weighted_choice(
    items: List[Tuple[Any, float]],
    rng: random.Random,
) -> Any:
    """Random weighted selection from list of (item, weight) tuples."""
    total = sum(w for _, w in items)
    r = rng.random() * total
    cumulative = 0.0
    for item, weight in items:
        cumulative += weight
        if r <= cumulative:
            return item
    return items[-1][0]  # fallback


def _clamp(value: float, lo: float, hi: float) -> float:
    return max(lo, min(hi, value))


def _describe_exchange(
    attacker: str,
    defender: str,
    attack_hit: bool,
    riposte_launched: bool,
    riposte_hit: bool,
    parried: bool = False,
) -> str:
    """Generate a concise textual description of an exchange."""
    if not attack_hit:
        base = f"{attacker} attacks but misses"
    elif parried:
        base = f"{attacker} attacks; {defender} parries"
    else:
        base = f"{attacker} attacks and connects"

    if riposte_launched:
        if riposte_hit:
            base += f"; {defender} ripostes and lands"
        else:
            base += f"; {defender} ripostes but misses"

    return base


# ============================================================================
# CONVENIENCE FACTORY FUNCTIONS
# ============================================================================

def make_fencer(
    name: str,
    weapon: str,
    style: str,
    skill: float = 0.5,
    fitness: float = 0.6,
    reach: float = 0.5,
    experience: float = 0.5,
) -> FencerProfile:
    """
    Convenience constructor with string weapon/style names.

    Example:
        a = make_fencer("Capoferro", "rapier", "defensive", skill=0.82)
    """
    return FencerProfile(
        name=name,
        weapon=WeaponType(weapon),
        style=StyleType(style),
        skill=skill,
        fitness=fitness,
        reach=reach,
        experience=experience,
    )


def make_conditions(
    era: str,
    termination: Optional[str] = None,
    lighting: float = 1.0,
    terrain: float = 1.0,
    seconds_present: bool = True,
) -> DuelConditions:
    """
    Convenience constructor with string era/termination names.

    Example:
        conds = make_conditions("baroque", termination="first_blood")
    """
    return DuelConditions(
        era=EraType(era),
        termination=TerminationRule(termination) if termination else None,
        lighting=lighting,
        terrain=terrain,
        seconds_present=seconds_present,
    )


# ============================================================================
# CLI DEMO
# ============================================================================

def main() -> None:
    logging.basicConfig(
        level=logging.WARNING,
        format="[%(asctime)s] %(levelname)s — %(message)s",
    )

    print("=" * 62)
    print("  Historical Fencing Duel Simulator — Demo")
    print("=" * 62)

    sim = DuelSimulator(seed=1642)

    # ---- Scenario 1: Classic Italian rapier duel, baroque era ----
    print("\n[SCENARIO 1] Italian Rapier Duel — Baroque Era")
    print("  Master vs. Skilled Student, first blood convention\n")

    master = make_fencer(
        "Salvatore Fabris (Master)",
        weapon="rapier",
        style="defensive",
        skill=0.85,
        fitness=0.70,
        reach=0.55,
        experience=0.90,
    )
    student = make_fencer(
        "Giulio Romano (Student)",
        weapon="rapier",
        style="aggressive",
        skill=0.60,
        fitness=0.80,
        reach=0.50,
        experience=0.35,
    )
    baroque_duel = make_conditions("baroque", lighting=0.85, seconds_present=True)

    mc1 = sim.run_monte_carlo(master, student, baroque_duel, n=2000)
    sim.print_report(mc1, verbose=True)

    # ---- Scenario 2: Matched smallsword duel, enlightenment era ----
    print("[SCENARIO 2] Matched Smallsword Duel — Enlightenment Era")
    print("  Two gentlemen of similar skill, dawn conditions\n")

    chevalier_a = make_fencer(
        "Chevalier Dubois",
        weapon="smallsword",
        style="adaptive",
        skill=0.65,
        fitness=0.65,
        reach=0.50,
        experience=0.60,
    )
    chevalier_b = make_fencer(
        "Chevalier Marchand",
        weapon="smallsword",
        style="adaptive",
        skill=0.67,
        fitness=0.62,
        reach=0.52,
        experience=0.55,
    )
    dawn_duel = make_conditions("enlightenment", lighting=0.75, terrain=0.90)

    mc2 = sim.run_monte_carlo(chevalier_a, chevalier_b, dawn_duel, n=2000)
    sim.print_report(mc2)

    # ---- Scenario 3: Longsword vs. rapier — transitional period ----
    print("[SCENARIO 3] Longsword vs. Rapier — Renaissance Era")
    print("  German school vs. Italian school, matched skill\n")

    german = make_fencer(
        "Heinrich von Lichtenberg",
        weapon="longsword",
        style="german",
        skill=0.72,
        fitness=0.75,
        reach=0.60,
        experience=0.70,
    )
    italian = make_fencer(
        "Marco della Porta",
        weapon="rapier",
        style="destreza",
        skill=0.72,
        fitness=0.68,
        reach=0.50,
        experience=0.65,
    )
    renaissance_duel = make_conditions("renaissance", termination="incapacitation")

    mc3 = sim.run_monte_carlo(german, italian, renaissance_duel, n=2000)
    sim.print_report(mc3)

    # Export last result as example
    sim.export(mc3, "/mnt/user-data/outputs/duel_scenario3_results.json")


if __name__ == "__main__":
    main()
