"""Drawn L2 start worlds: random knobs, per-faction jitter and conflict phases, reproducible from one seed."""

# A drawn world uses no scenario card. It is the canonical GUMAS state moved by drawn knob positions (the ASM-002A
# transforms) and small per-faction shifts. Everything here is a GENERATOR CHOICE, not canon. Each value is drawn by
# hashing its own name with the seed, so it depends neither on the order of the draws nor on the Python version.

from __future__ import annotations

import hashlib
from dataclasses import dataclass
from typing import Any, Dict, Sequence

import asm_scenario_families as families
from models import ConflictPhase, GUMASState
from scenarios import build_default_scenario

DRAW_VERSION = "asm-drawn-worlds/0.1.0"
JITTER = 0.15
LEVELS = ("economic_strength", "population_stability", "military_strength", "reputation")
START_PHASES = (ConflictPhase.TENSION, ConflictPhase.ESCALATION, ConflictPhase.OPEN_CONFLICT)


@dataclass(frozen=True)
class Draws:
    """Named draws from one seed."""

    seed: int

    def unit(self, name: str) -> float:
        """Return a value in [0, 1) that depends only on the seed and the name."""
        digest = hashlib.sha256(f"{DRAW_VERSION}|{self.seed}|{name}".encode("utf-8")).digest()
        return int.from_bytes(digest[:6], "big") / 2**48

    def between(self, name: str, low: float, high: float) -> float:
        """Return a value between low and high, rounded to 6 places."""
        return round(low + (high - low) * self.unit(name), 6)

    def choice(self, name: str, options: Sequence[Any]) -> Any:
        """Return one of the options."""
        return options[int(self.unit(name) * len(options))]


@dataclass(frozen=True)
class DrawnWorld:
    """One drawn start world; jitter 0 moves only the knobs and keeps the canonical conflict phases."""

    draw_seed: int
    jitter: float = JITTER

    @property
    def family_id(self) -> str:
        """Return the family id: every drawn world is its own family."""
        return f"l2.drawn.j{round(self.jitter * 100):02d}.s{self.draw_seed:06d}"

    def positions(self) -> Dict[str, float]:
        """Return the drawn position of every knob."""
        draws = Draws(self.draw_seed)
        return {knob: round(draws.between(f"knob/{knob}", 0.0, 1.0), 3) for knob in families.NUMERIC_KNOBS}

    def record(self) -> Dict[str, Any]:
        """Return the canonical parameter record that enters config_hash."""
        return {
            "family_id": self.family_id,
            "compiler": families.COMPILER_VERSION,
            "draw_version": DRAW_VERSION,
            "draw_seed": self.draw_seed,
            "jitter": self.jitter,
            "label": families.LABEL,
            "positions": self.positions(),
            "coefficients": dict(sorted(families.COEFFICIENTS.items())),
        }

    def build_state(self, seed: int) -> GUMASState:
        """Return the canonical GUMAS state moved by this world's draws."""
        state = build_default_scenario(scenario_id=self.family_id, seed=seed)
        families.apply_positions(state, self.positions())
        if self.jitter:
            self._shift_factions(state)
            self._draw_phases(state)
        return state

    def _shifted(self, name: str, value: float) -> float:
        shift = Draws(self.draw_seed).between(name, -self.jitter, self.jitter)
        return min(1.0, max(0.0, value + shift))

    def _shift_factions(self, state: GUMASState) -> None:
        for faction_id, faction in state.factions.items():
            for level in LEVELS:
                setattr(faction, level, self._shifted(f"{faction_id}/{level}", getattr(faction, level)))
            faction.trust_scores = {
                other: self._shifted(f"{faction_id}/trust/{other}", score)
                for other, score in faction.trust_scores.items()
            }

    def _draw_phases(self, state: GUMASState) -> None:
        for conflict_id, conflict in state.conflicts.items():
            conflict.phase = Draws(self.draw_seed).choice(f"{conflict_id}/phase", START_PHASES)
