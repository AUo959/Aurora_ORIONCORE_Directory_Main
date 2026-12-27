"""Tests for the hidden-state measurement on drawn worlds."""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Any, List

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT / "tools") not in sys.path:
    sys.path.insert(0, str(REPO_ROOT / "tools"))

import asm_hidden_state_check as check  # noqa: E402

import asm_003_grid as grid  # noqa: E402
import asm_drawn_worlds as drawn  # noqa: E402

ECONOMY = "/factions/a/economic_strength"
STABILITY = "/factions/a/population_stability"
INDEX = "/conflicts/c/stalemate_index"
CASUALTIES = "/conflicts/c/casualty_index"
COPIES = 32


def _expect(condition: object, message: object) -> None:
    """Fail the test with message when condition is falsy."""
    if not condition:
        pytest.fail(str(message))


def _world(seed: int) -> check.World:
    """Return a world whose economy follows its stalemate index, and whose stability follows nothing."""
    draws = drawn.Draws(seed)
    level = draws.between("level", 0.1, 0.5)
    leaves = {ECONOMY: level, STABILITY: draws.between("free", 0.1, 0.5), INDEX: level,
              CASUALTIES: draws.between("other", 0.1, 0.5)}
    snaps = [check.tables.Snapshot({path: value + 0.01 * turn for path, value in leaves.items()}, {"c": "tension"})
             for turn in range(21)]
    return check.World(f"f{seed}", snaps, [["x"]] * 20, [{"x": level}] * 20)


def _halves(count: int = 200) -> List[List[Any]]:
    return check.split_halves([_world(seed) for seed in range(count)])


def test_seen_fields_cost_nothing_and_hidden_fields_cost_their_spread() -> None:
    """The table is exact when every change is the same, and only hidden levels add error."""
    entry = check.table_cost(_halves())["turn_1_step_10"]
    _expect(entry["nothing_hidden"]["state"] < 1e-6, entry)
    cost = entry["all_factions_hidden"]
    _expect(cost["hidden_fields_if_seen"] < 1e-6 and 0.08 < cost["hidden_fields"] < 0.12, cost)
    _expect(cost["state"] == pytest.approx(cost["hidden_fields"] / 2, abs=1e-5), cost)


def test_one_clue_finds_a_visible_copy_and_nothing_else() -> None:
    """A hidden field that a visible one mirrors is fully explained; an independent one is not."""
    shares = check.hidden_field_clues(_halves(), 5, "all_factions_hidden")
    _expect(shares["economic_strength"] == 1.0 and abs(shares["population_stability"]) < 0.1, shares)


def test_hidden_fields_are_never_clues() -> None:
    """No clue or average reads a hidden field, and hidden conflicts keep their phases to themselves."""
    worlds = [_world(seed) for seed in range(8)]
    _expect(set(check.clue_columns(worlds, 5, "all_factions_hidden")) == {
        "now/average/stalemate_index", "now/average/casualty_index", f"now{INDEX}", f"now{CASUALTIES}",
        "start/average/stalemate_index", "start/average/casualty_index", f"start{INDEX}", f"start{CASUALTIES}",
        "phase/c/tension", "events/x"}, "factions hidden")
    _expect(set(check.clue_columns(worlds, 5, "all_conflicts_hidden")) == {
        "now/average/economic_strength", "now/average/population_stability", f"now{ECONOMY}", f"now{STABILITY}",
        "start/average/economic_strength", "start/average/population_stability", f"start{ECONOMY}",
        f"start{STABILITY}", "events/x"}, "conflicts hidden")


def test_every_second_member_is_hidden() -> None:
    """The partial scene hides members two, four and so on, and leaves the other group alone."""
    paths = [f"/factions/{name}/reputation" for name in "abcde"] + [INDEX]
    _expect(check.hidden_paths(paths, "every_second_faction_hidden") == {paths[1], paths[3]}, paths)
    _expect(not check.hidden_paths(paths, "nothing_hidden"), "nothing")


def test_event_odds_leave_out_worlds_injected_on_that_turn() -> None:
    """A world whose own injected event is certain on the measured turn is not counted."""
    halves = _halves(40)
    first = halves[0][0]
    halves[0][0] = check.World(first.family, first.snaps, first.labels, [{"x": 1.0}] * 20, (6,))
    _expect(check.event_clues(halves, 5, COPIES)["worlds"] == 39, "turn 6")
    _expect(check.event_clues(halves, 0, COPIES)["worlds"] == 40, "turn 1")


def test_knob_limit_is_a_share_of_the_real_start_worlds() -> None:
    """Knobs explain part of the faction levels and all of the conflict levels."""
    limit = check.knob_limit([world.family_id for _, world in grid.worlds()[:60]], grid)
    _expect(0.0 < limit["faction_error_with_knobs"] < limit["faction_error_without_knobs"], limit)
    shares = limit["share"]
    _expect(0.2 < shares["economic_strength"] < 0.8 and shares["stalemate_index"] > 0.95, shares)
