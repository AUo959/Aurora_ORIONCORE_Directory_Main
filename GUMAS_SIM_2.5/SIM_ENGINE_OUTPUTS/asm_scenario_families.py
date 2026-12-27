"""ASM-002A scenario-family compiler: L2 seed-card knobs to GUMAS initial-state parameters."""

# Implementation plan section 4, ASM-002A. Each family takes one card from the root L2 seed
# catalog (catalog/l2_scenario_seed_catalog.json, root_catalog_only_not_canon_or_runtime), reads
# its seven prose knobs, and fixes a position in [0, 1] for each numeric knob. A versioned
# transform table then turns positions into changes to the canonical GUMAS state.
#
# Everything here is a GENERATOR CHOICE. The knob positions and the transform coefficients are
# not canon and do not claim the card says anything about GUMAS. They are labeled, versioned
# and hashed into every episode's config_hash, so a later version can change them without
# silently mixing lineages. The card itself is never edited and never promoted.
#
# Position 0.5 on every knob is the identity transform, so the canonical scenario is the
# family with no card.

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Sequence, Tuple

from models import GUMASState
from scenarios import build_default_scenario

COMPILER_VERSION = "asm-002a-family-compiler/0.1.0"
CATALOG_PATH = Path(__file__).resolve().parents[2] / "catalog" / "l2_scenario_seed_catalog.json"
NUMERIC_KNOBS = (
    "Scarcity",
    "Institution strength",
    "Power distribution",
    "Transparency",
    "Mobility",
    "Norm enforcement",
)
# "Dominant solver" is categorical (e.g. "truth | craft | sacrifice"); GUMAS has no matching state
# surface, so it is recorded on every family as an unsupported knob rather than mapped.
UNSUPPORTED_KNOBS = ("Dominant solver",)
LABEL = "generator_choice_not_canon"

# Transform coefficients (version 0.1.0). Each applies coefficient * (position - 0.5).
COEFFICIENTS = {
    "scarcity_economic": -0.30,
    "scarcity_stability": -0.20,
    "institution_stability": 0.20,
    "institution_reputation": 0.20,
    "power_toward_mean": 1.00,
    "mobility_stalemate": -0.30,
    "norm_pressure": 0.30,
}


def _clamp(value: float) -> float:
    return min(1.0, max(0.0, value))


@dataclass(frozen=True)
class KnobSetting:
    """One knob position with the card text it was read from."""

    knob: str
    card_text: str
    position: float

    def record(self) -> Dict[str, Any]:
        """Return the setting as a plain mapping."""
        return {"knob": self.knob, "card_text": self.card_text, "position": self.position}


@dataclass(frozen=True)
class CompiledFamily:
    """A scenario family: an L2 card id plus fixed knob positions (generator choice)."""

    family_id: str
    source_card_id: str
    source_handle: str
    settings: Tuple[KnobSetting, ...]
    unsupported: Tuple[str, ...] = field(default=UNSUPPORTED_KNOBS)

    def positions(self) -> Dict[str, float]:
        """Return knob -> position."""
        return {setting.knob: setting.position for setting in self.settings}

    def record(self) -> Dict[str, Any]:
        """Return the canonical parameter record that enters config_hash."""
        return {
            "family_id": self.family_id,
            "compiler": COMPILER_VERSION,
            "label": LABEL,
            "source_card_id": self.source_card_id,
            "settings": [setting.record() for setting in self.settings],
            "unsupported_knobs": list(self.unsupported),
            "coefficients": dict(sorted(COEFFICIENTS.items())),
        }

    def build_state(self, seed: int) -> GUMASState:
        """Return the canonical GUMAS state with this family's transforms applied."""
        state = build_default_scenario(scenario_id=self.family_id, seed=seed)
        apply_positions(state, self.positions())
        return state


# --------------------------------------------------------------------------- transforms


def _shift(position: float) -> float:
    return position - 0.5


def _apply_faction_levels(state: GUMASState, positions: Dict[str, float]) -> None:
    scarcity = _shift(positions.get("Scarcity", 0.5))
    institution = _shift(positions.get("Institution strength", 0.5))
    for faction in state.factions.values():
        faction.economic_strength = _clamp(faction.economic_strength + COEFFICIENTS["scarcity_economic"] * scarcity)
        stability = COEFFICIENTS["scarcity_stability"] * scarcity + COEFFICIENTS["institution_stability"] * institution
        faction.population_stability = _clamp(faction.population_stability + stability)
        faction.reputation = _clamp(faction.reputation + COEFFICIENTS["institution_reputation"] * institution)


def _apply_power(state: GUMASState, positions: Dict[str, float]) -> None:
    # 1.0 ("common") pulls military strength halfway toward the mean; 0.0 ("rare") pushes it away.
    pull = COEFFICIENTS["power_toward_mean"] * _shift(positions.get("Power distribution", 0.5))
    factions = list(state.factions.values())
    mean = sum(f.military_strength for f in factions) / len(factions)
    for faction in factions:
        faction.military_strength = _clamp(faction.military_strength + pull * (mean - faction.military_strength))


def _apply_transparency(state: GUMASState, positions: Dict[str, float]) -> None:
    # Hidden (0) halves trust differences from neutral; public (1) scales them by 1.5.
    scale = 1.0 + _shift(positions.get("Transparency", 0.5))
    for faction in state.factions.values():
        faction.trust_scores = {
            other: _clamp(0.5 + (score - 0.5) * scale) for other, score in faction.trust_scores.items()
        }


def _apply_conflicts(state: GUMASState, positions: Dict[str, float]) -> None:
    mobility = COEFFICIENTS["mobility_stalemate"] * _shift(positions.get("Mobility", 0.5))
    norm = COEFFICIENTS["norm_pressure"] * _shift(positions.get("Norm enforcement", 0.5))
    for conflict in state.conflicts.values():
        conflict.stalemate_index = _clamp(conflict.stalemate_index + mobility)
        conflict.internal_pressure = {
            party: _clamp(value + norm) for party, value in conflict.internal_pressure.items()
        }


def apply_positions(state: GUMASState, positions: Dict[str, float]) -> None:
    """Apply the version 0.1.0 knob transforms to a GUMAS state in place."""
    unknown = sorted(set(positions) - set(NUMERIC_KNOBS))
    if unknown:
        raise ValueError(f"unmapped knobs {unknown}")
    _apply_faction_levels(state, positions)
    _apply_power(state, positions)
    _apply_transparency(state, positions)
    _apply_conflicts(state, positions)


# --------------------------------------------------------------------------- family table

# Knob positions read from each card's prose (generator choice, version 0.1.0). 0 is the left
# end of the knob ("abundant", "weak", "rare", "hidden", "trapped", "loose"), 1 the right end.
FAMILY_TABLE: Dict[str, Dict[str, Any]] = {
    "l2.scn-0805.ship-must-survive": {
        "card": "SCN-0805",
        "positions": {
            "Scarcity": 0.9,
            "Institution strength": 0.6,
            "Power distribution": 0.35,
            "Transparency": 0.5,
            "Mobility": 0.1,
            "Norm enforcement": 0.75,
        },
    },
    "l2.scn-0903.war-nobody-names": {
        "card": "SCN-0903",
        "positions": {
            "Scarcity": 0.6,
            "Institution strength": 0.4,
            "Power distribution": 0.85,
            "Transparency": 0.2,
            "Mobility": 0.75,
            "Norm enforcement": 0.65,
        },
    },
    "l2.scn-0307.synthetic-personhood": {
        "card": "SCN-0307",
        "positions": {
            "Scarcity": 0.6,
            "Institution strength": 0.85,
            "Power distribution": 0.25,
            "Transparency": 0.75,
            "Mobility": 0.25,
            "Norm enforcement": 0.9,
        },
    },
    # ASM-002B held-out families (Core set "Universal Primitives", no third-party lineage). Added
    # 2026-12-12 for run 2's fresh validation and test families; entries are additive and leave
    # the three families above, and so asm-002a's config hashes, unchanged.
    "l2.scn-0005.summit-that-must-hold": {
        "card": "SCN-0005",
        "positions": {
            "Scarcity": 0.6,
            "Institution strength": 0.5,
            "Power distribution": 0.4,
            "Transparency": 0.65,
            "Mobility": 0.3,
            "Norm enforcement": 0.75,
        },
    },
    "l2.scn-0009.disaster-with-a-human-cause": {
        "card": "SCN-0009",
        "positions": {
            "Scarcity": 0.8,
            "Institution strength": 0.7,
            "Power distribution": 0.4,
            "Transparency": 0.5,
            "Mobility": 0.3,
            "Norm enforcement": 0.75,
        },
    },
    # ASM-002C fresh test family (Core set, no third-party lineage). Added 2026-12-12 for run 3 after
    # SCN-0009 was scored in run 2; additive, so earlier grids' config hashes are unchanged.
    "l2.scn-0006.infiltration-test": {
        "card": "SCN-0006",
        "positions": {
            "Scarcity": 0.6,
            "Institution strength": 0.7,
            "Power distribution": 0.4,
            "Transparency": 0.15,
            "Mobility": 0.8,
            "Norm enforcement": 0.75,
        },
    },
    # ASM-002D families (run 4; Core set "Universal Primitives", no third-party lineage). Added 2026-12-13;
    # additive, so earlier grids' config hashes are unchanged. Positions follow the same reading of each card's
    # knob text as the families above (strained 0.6, uneven 0.4, hidden 0.15, constrained 0.3, fluid 0.8, ...).
    "l2.scn-0003.siege-of-access": {
        "card": "SCN-0003",
        "positions": {
            "Scarcity": 0.8,
            "Institution strength": 0.5,
            "Power distribution": 0.4,
            "Transparency": 0.5,
            "Mobility": 0.2,
            "Norm enforcement": 0.75,
        },
    },
    "l2.scn-0011.rival-specialists": {
        "card": "SCN-0011",
        "positions": {
            "Scarcity": 0.6,
            "Institution strength": 0.7,
            "Power distribution": 0.15,
            "Transparency": 0.15,
            "Mobility": 0.8,
            "Norm enforcement": 0.75,
        },
    },
    "l2.scn-0012.gate-not-physical": {
        "card": "SCN-0012",
        "positions": {
            "Scarcity": 0.35,
            "Institution strength": 0.7,
            "Power distribution": 0.4,
            "Transparency": 0.5,
            "Mobility": 0.3,
            "Norm enforcement": 0.85,
        },
    },
    "l2.scn-0013.clandestine-murder": {
        "card": "SCN-0013",
        "positions": {
            "Scarcity": 0.6,
            "Institution strength": 0.7,
            "Power distribution": 0.15,
            "Transparency": 0.15,
            "Mobility": 0.3,
            "Norm enforcement": 0.85,
        },
    },
    "l2.scn-0004.equalizer-emerges": {
        "card": "SCN-0004",
        "positions": {
            "Scarcity": 0.6,
            "Institution strength": 0.5,
            "Power distribution": 0.5,
            "Transparency": 0.15,
            "Mobility": 0.8,
            "Norm enforcement": 0.85,
        },
    },
    "l2.scn-0010.oath-vs-outcome": {
        "card": "SCN-0010",
        "positions": {
            "Scarcity": 0.6,
            "Institution strength": 0.5,
            "Power distribution": 0.4,
            "Transparency": 0.5,
            "Mobility": 0.8,
            "Norm enforcement": 0.95,
        },
    },
    # ASM-002E evaluation-only families (G4 / run-4 generalization; Core set, no third-party lineage). Added
    # 2026-12-19; additive, so earlier grids' config hashes are unchanged. Same reading of the knob text as above;
    # a "a->b" span reads as its midpoint (constrained 0.3 -> fluid 0.8 gives 0.55). SCN-0001 is left out: every
    # knob on that card is a full-range span, so it compiles to all-0.5, the identity transform, and its worlds
    # would equal gumas_canonical_v1, a training family.
    "l2.scn-0002.contested-claim": {
        "card": "SCN-0002",
        "positions": {
            "Scarcity": 0.6,
            "Institution strength": 0.5,
            "Power distribution": 0.4,
            "Transparency": 0.5,
            "Mobility": 0.3,
            "Norm enforcement": 0.85,
        },
    },
    "l2.scn-0007.heist-of-meaning": {
        "card": "SCN-0007",
        "positions": {
            "Scarcity": 0.6,
            "Institution strength": 0.5,
            "Power distribution": 0.4,
            "Transparency": 0.5,
            "Mobility": 0.55,
            "Norm enforcement": 0.85,
        },
    },
    "l2.scn-0008.untrusted-messenger": {
        "card": "SCN-0008",
        "positions": {
            "Scarcity": 0.6,
            "Institution strength": 0.5,
            "Power distribution": 0.4,
            "Transparency": 0.5,
            "Mobility": 0.55,
            "Norm enforcement": 0.75,
        },
    },
    # ASM-002F evaluation-only family (run 5; RULING-2026-12-23-ASM-002F-LICENSE). Chosen by the predeclared rule in
    # asm_run5/ASM_RUN5_DESIGN__2026-12-21.md section 2: SCN-0708 is in the action-cinema expansion block
    # (setting-neutral abstraction; only the family id reaches records). Additive, so earlier config hashes are
    # unchanged. Same reading of the knob text as above: hidden 0.15, fluid 0.8, strong 0.75 (institution and norm),
    # "time/containment margin" as strained 0.6 (as SCN-0903's "trust; time; credible evidence"), and "shifting" as
    # the midpoint 0.5 of a moving balance (as "rare->common").
    "l2.scn-0708.one-vs-many-selves": {
        "card": "SCN-0708",
        "positions": {
            "Scarcity": 0.6,
            "Institution strength": 0.75,
            "Power distribution": 0.5,
            "Transparency": 0.15,
            "Mobility": 0.8,
            "Norm enforcement": 0.75,
        },
    },
    # ASM-002G evaluation-only family (run 6; RULING-2026-12-26-ASM-002G-LICENSE). Chosen by the rule in
    # asm_run6/ASM_RUN6_DESIGN__2026-12-26.md section 4: SCN-0301 is in the Star Wars-derived expansion block
    # (setting-neutral abstraction; only the family id reaches records). Additive, so earlier config hashes are
    # unchanged. Same reading of the knob text as above: strained 0.6, totalizing 0.9, uneven 0.4, constrained 0.3,
    # strong 0.75, and "hidden->public" as the midpoint 0.5 (as "rare->common").
    "l2.scn-0301.occupation-and-insurgency": {
        "card": "SCN-0301",
        "positions": {
            "Scarcity": 0.6,
            "Institution strength": 0.9,
            "Power distribution": 0.4,
            "Transparency": 0.5,
            "Mobility": 0.3,
            "Norm enforcement": 0.75,
        },
    },
    # ASM-002H evaluation-only family (run 7; RULING-2026-12-26-ASM-002H-LICENSE). Chosen by the rule in
    # asm_run7/ASM_RUN7_DESIGN__2026-12-26.md section 4: SCN-0108 is in the Dune-derived expansion block
    # (setting-neutral abstraction; only the family id reaches records). Additive, so earlier config hashes are
    # unchanged. Same reading of the knob text as above: strained 0.6, totalizing 0.9, rare 0.15, mixed 0.5, fluid 0.8,
    # and "taboo" as 0.85.
    "l2.scn-0108.human-specialist-guilds": {
        "card": "SCN-0108",
        "positions": {
            "Scarcity": 0.6,
            "Institution strength": 0.9,
            "Power distribution": 0.15,
            "Transparency": 0.5,
            "Mobility": 0.8,
            "Norm enforcement": 0.85,
        },
    },
    # ASM-002I evaluation-only family (run 7 confirmation; RULING-2026-12-26-ASM-002I-LICENSE). Chosen by the same rule
    # (asm_run7/ASM_RUN7_CONFIRMATION_DESIGN__2026-12-26.md section 3): SCN-0107 is in the Dune-derived expansion block
    # (setting-neutral abstraction; only the family id reaches records). Additive, so earlier config hashes are
    # unchanged. Same reading of the knob text as above.
    "l2.scn-0107.foreknowledge-trap": {
        "card": "SCN-0107",
        "positions": {
            "Scarcity": 0.6,
            "Institution strength": 0.5,
            "Power distribution": 0.15,
            "Transparency": 0.5,
            "Mobility": 0.8,
            "Norm enforcement": 0.75,
        },
    },
}

ASM_002A_FAMILIES = (
    "l2.scn-0805.ship-must-survive",
    "l2.scn-0903.war-nobody-names",
    "l2.scn-0307.synthetic-personhood",
)
ASM_002B_HELD_OUT = ("l2.scn-0005.summit-that-must-hold", "l2.scn-0009.disaster-with-a-human-cause")
ASM_002C_TEST = ("l2.scn-0006.infiltration-test",)
ASM_002D_NEW_TRAIN = (
    "l2.scn-0003.siege-of-access",
    "l2.scn-0011.rival-specialists",
    "l2.scn-0012.gate-not-physical",
    "l2.scn-0013.clandestine-murder",
)
ASM_002D_VALIDATION = ("l2.scn-0004.equalizer-emerges",)
ASM_002D_TEST = ("l2.scn-0010.oath-vs-outcome",)
ASM_002E_EVALUATION = (
    "l2.scn-0002.contested-claim",
    "l2.scn-0007.heist-of-meaning",
    "l2.scn-0008.untrusted-messenger",
)
ASM_002F_EVALUATION = ("l2.scn-0708.one-vs-many-selves",)
ASM_002G_EVALUATION = ("l2.scn-0301.occupation-and-insurgency",)
ASM_002H_EVALUATION = ("l2.scn-0108.human-specialist-guilds",)
ASM_002I_EVALUATION = ("l2.scn-0107.foreknowledge-trap",)
ASM_002E_EXCLUDED = {"SCN-0001": "all knobs full-range spans: compiles to the identity, equal to gumas_canonical_v1"}


def load_cards(path: Path = CATALOG_PATH) -> Dict[str, Dict[str, Any]]:
    """Return the L2 seed catalog cards by id."""
    catalog = json.loads(path.read_text(encoding="utf-8"))
    return {card["id"]: card for card in catalog["cards"]}


def compile_family(family_id: str, cards: Dict[str, Dict[str, Any]]) -> CompiledFamily:
    """Compile one FAMILY_TABLE entry against its catalog card."""
    entry = FAMILY_TABLE[family_id]
    card = cards[entry["card"]]
    settings = tuple(
        KnobSetting(knob, card["knobs"][knob], position) for knob, position in sorted(entry["positions"].items())
    )
    return CompiledFamily(family_id, card["id"], card["handle"], settings)


def compile_families(family_ids: Sequence[str] = ASM_002A_FAMILIES) -> List[CompiledFamily]:
    """Compile the requested families from the root L2 catalog, in the given order."""
    cards = load_cards()
    return [compile_family(family_id, cards) for family_id in family_ids]
