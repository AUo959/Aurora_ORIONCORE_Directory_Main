"""ASM-003 grid: 900 drawn start worlds with one stream each, half of them with one drawn intervention."""

# L2 only. Design: reports/analysis/aurora_llm/asm_003/ASM_003_VARIED_WORLDS_DESIGN__2026-12-27.md section 4.
# License: RULING-2026-12-27-ASM-003-LICENSE (internal use; generate, seal and measure; no training).
# No scenario card is used. Start worlds and interventions are generator choices, not canon. Every start world is its
# own family, so no world crosses a split. The wide test (jitter 0.25, "j25" in the family id) sits in the test split
# and is reported, never gated. Treaty violations are left out: none changed anything in the design study.

from __future__ import annotations

from typing import Any, Dict, List, Optional, Tuple

import asm_001_generator as generator
import asm_002d_grid as grid_002d
import asm_drawn_worlds as drawn
import asm_world_adapter as adapter
from models import EventType

FIRST_TURN, LAST_TURN = 2, 15
MIN_SEVERITY, MAX_SEVERITY = 0.3, 0.9
WIDE_JITTER = 0.25
# (split, first world seed, streams, jitter)
BLOCKS: Tuple[Tuple[str, int, int, float], ...] = (
    ("train", 30_000, 600, drawn.JITTER),
    ("validation", 30_600, 100, drawn.JITTER),
    ("test", 30_700, 100, drawn.JITTER),
    ("test", 30_800, 100, WIDE_JITTER),
)
TWO_PARTY = (
    EventType.MILITARY_ESCALATION, EventType.DIPLOMATIC_OVERTURE, EventType.ESPIONAGE_EXPOSURE,
    EventType.TRADE_AGREEMENT,
)
ONE_PARTY = (
    EventType.ECONOMIC_SHOCK, EventType.ECONOMIC_BOOM, EventType.TECHNOLOGY_BREAKTHROUGH,
    EventType.CULTURAL_MOVEMENT, EventType.INFRASTRUCTURE_INVESTMENT,
)
EVENT_TYPES = (*TWO_PARTY, *ONE_PARTY, EventType.MEDIATION_OFFER)


def _parties(draws: drawn.Draws, event_type: EventType, state: Any) -> Tuple[Optional[str], str, Dict[str, Any]]:
    """Return a drawn source, target and parameters that the engine's handler accepts."""
    factions = sorted(state.factions)
    if event_type is EventType.MEDIATION_OFFER:
        conflict = state.conflicts[draws.choice("event/conflict", sorted(state.conflicts))]
        mediator = draws.choice("event/source", [f for f in factions if f not in conflict.parties])
        return mediator, draws.choice("event/target", conflict.parties), {"conflict_id": conflict.conflict_id}
    target = draws.choice("event/target", factions)
    if event_type in ONE_PARTY:
        return None, target, {}
    return draws.choice("event/source", [f for f in factions if f != target]), target, {}


def interventions(world: drawn.DrawnWorld) -> Tuple[adapter.InterventionSpec, ...]:
    """Return the world's schedule: nothing for an even draw seed, one drawn event for an odd one."""
    if world.draw_seed % 2 == 0:
        return ()
    draws = drawn.Draws(world.draw_seed)
    event_type = draws.choice("event/type", EVENT_TYPES)
    turn = draws.choice("event/turn", range(FIRST_TURN, LAST_TURN + 1))
    source, target, parameters = _parties(draws, event_type, world.build_state(world.draw_seed))
    severity = round(draws.between("event/severity", MIN_SEVERITY, MAX_SEVERITY), 3)
    return (adapter.InterventionSpec(f"asm-003.{event_type.value}.t{turn:02d}", turn, event_type, source, target,
                                     severity, parameters),)


def worlds() -> List[Tuple[str, drawn.DrawnWorld]]:
    """Return every (split, start world) in seed order."""
    return [(split, drawn.DrawnWorld(seed, jitter))
            for split, first, count, jitter in BLOCKS for seed in range(first, first + count)]


def spec() -> generator.GridSpec:
    """Return the ASM-003 grid."""
    listed = worlds()
    return generator.GridSpec(
        "asm-003",
        "0.1.0",
        tuple(world for _, world in listed),
        tuple((world.family_id, split) for split, world in listed),
        world_seeds=tuple(world.draw_seed for _, world in listed),
        epistemic_seeds=grid_002d.EPISTEMIC_SEEDS,
        masks=grid_002d.MASKS,
        drawn_interventions=tuple(interventions(world) for _, world in listed),
    )
