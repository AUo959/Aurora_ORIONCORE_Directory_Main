"""The GUMAS versions a run or a forecast can use, by name."""

# plain:    GUMASAdvancedEngine as it stands. It made every sealed asm dataset, asm-003 included.
# governed: the same engine followed, after every turn, by the June 2026 mechanics (faction memory, war weariness,
#           settlements, succession, economy, homeostat and the rest of tools/mech_gov_001.py), in the order of
#           tools/gumas_memory_run.py. The engine files are not changed; the mechanics wrap a turn from outside.
# The two make different worlds. A dataset, table or score belongs to the version that made it. L2 only.

from __future__ import annotations

import functools
import sys
from pathlib import Path
from typing import Any, Type

from engine_advanced import GUMASAdvancedEngine

PLAIN = "plain"
GOVERNED = "governed"
ENGINE_NAMES = {
    PLAIN: "GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/engine_advanced.GUMASAdvancedEngine",
    GOVERNED: "GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/gumas_versions.GovernedEngine",
}
TOOLS = Path(__file__).resolve().parents[2] / "tools"


@functools.lru_cache(maxsize=None)
def _mechanics_layer() -> Any:
    """Return the shipped mechanic stack; imported on first use, so plain runs do not need tools/."""
    if str(TOOLS) not in sys.path:
        sys.path.append(str(TOOLS))
    from gumas_memory_run import MechanicsLayer

    return MechanicsLayer


class GovernedEngine(GUMASAdvancedEngine):
    """The plain engine with the June 2026 mechanics applied after every turn."""

    def init_scenario(self, state: Any = None, scenario_id: str = "gumas_canonical_v1") -> Any:
        """Start the scenario with mechanics that remember nothing yet."""
        world = super().init_scenario(state=state, scenario_id=scenario_id)
        self.mechanics = _mechanics_layer()(world.seed)
        return world

    def step(self) -> Any:
        """Play one engine turn, then let the mechanics act on its outcome."""
        result = super().step()
        self.mechanics.after_turn(self.get_state(), self.get_v3_state(), result.v3_result.intelligence_ops)
        return result


def engine_class(version: str) -> Type[GUMASAdvancedEngine]:
    """Return the engine of a version."""
    classes = {PLAIN: GUMASAdvancedEngine, GOVERNED: GovernedEngine}
    if version not in classes:
        raise ValueError(f"unknown GUMAS version {version!r}; known: {sorted(classes)}")
    return classes[version]


def reseed(engine: GUMASAdvancedEngine, seed: int) -> None:
    """Give an engine, and its mechanics if it has any, new dice."""
    engine._rng.seed(seed)  # noqa: SLF001
    if isinstance(engine, GovernedEngine):
        engine.mechanics.reseed(seed)
