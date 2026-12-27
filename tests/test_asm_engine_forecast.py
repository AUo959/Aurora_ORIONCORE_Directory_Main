"""Tests for the engine forecaster and its check."""

from __future__ import annotations

import sys
from dataclasses import replace
from pathlib import Path
from typing import Any, Dict, Tuple

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT / "tools") not in sys.path:
    sys.path.insert(0, str(REPO_ROOT / "tools"))

import asm_engine_forecast_check as check  # noqa: E402

import asm_001_generator as generator  # noqa: E402
import asm_003_grid as grid  # noqa: E402
import asm_drawn_worlds as drawn  # noqa: E402
import asm_engine_forecaster as engine  # noqa: E402
import asm_world_adapter as adapter  # noqa: E402

GUESSES = 3
LABEL = "x"


def _expect(condition: object, message: object) -> None:
    """Fail the test with message when condition is falsy."""
    if not condition:
        pytest.fail(str(message))


@pytest.fixture(scope="module", name="config")
def _config() -> Any:
    """Return one train stream's config, with a scheduled event."""
    return next(c for c in generator.grid_configs(grid.spec()) if c.interventions)


@pytest.fixture(scope="module", name="stream")
def _stream(config: Any) -> check.rollout.Stream:
    """Return the config's true stream."""
    turns = list(adapter.iter_world_turns(adapter.start_world(config)))
    return check.rollout.Stream(
        "s", config.scenario_family, turns[0].world_state_before, tuple(t.turn_index for t in turns),
        tuple(t.world_state_after for t in turns),
        tuple(tuple(sorted({e["event_type"] for e in t.events})) for t in turns),
        tuple(t.intervention for t in turns))


def _scrambled(state: Dict[str, Any], scene: str) -> Dict[str, Any]:
    """Return the state with other values in everything the scene hides."""
    groups, names = check.scene_mask(state, scene)
    changed = {group: ({} if group in groups else dict(items)) for group, items in state.items()}
    if "factions" in groups:
        changed["factions"] = {name: dict(item, economic_strength=0.123) for name, item in state["factions"].items()}
    for name in names:
        changed["factions"][name] = dict(state["factions"][name], reputation=0.123, trust_scores={})
    return changed


@pytest.mark.parametrize("scene", ["every_second_faction_hidden", "all_factions_hidden"])
def test_forecast_cannot_depend_on_hidden_values(stream: check.rollout.Stream, scene: str,
                                                 monkeypatch: pytest.MonkeyPatch) -> None:
    """Hidden values, the family id and the labels can change without moving the forecast."""
    monkeypatch.setattr(check, "ORIGINS", ((1, 2), (3, 2)))
    other = replace(stream, family="l2.drawn.j25.s000001", labels=((),) * 20,
                    states=tuple(_scrambled(state, scene) for state in stream.states))
    _expect(check.forecast_scene(stream, scene, GUESSES) == check.forecast_scene(other, scene, GUESSES), scene)


def test_quiet_engine_plays_the_same_turns(config: Any) -> None:
    """Leaving out the audit trail changes neither the states nor the events."""
    true = adapter.start_world(config)
    quiet = engine.quiet_engine(config.gumas_version)(seed=config.world_seed)
    quiet.init_scenario(state=config.family.build_state(config.world_seed))
    for turn in adapter.iter_world_turns(true):
        labels = engine._step(quiet, config.interventions)  # noqa: SLF001
        _expect(adapter.world_slice(quiet.get_state()) == turn.world_state_after, turn.turn_index)
        _expect(labels == {event["event_type"] for event in turn.events}, turn.turn_index)


def test_guesses_agree_with_everything_shown(stream: check.rollout.Stream) -> None:
    """After every turn a guess holds the shown state, new conflicts and treaties included."""
    forecaster = engine.EngineForecaster(stream.initial, (), GUESSES)
    for state in stream.states:
        forecaster.observe(state)
        for guess in forecaster._engines:  # noqa: SLF001
            _expect(adapter.world_slice(guess.get_state()) == state, "guess differs from the evidence")


def test_pressure_is_learned_from_the_shown_odds(config: Any) -> None:
    """One observed turn is enough to recover the unseen average pressure of every conflict."""
    true = adapter.start_world(config)
    first = adapter.world_slice(true.state)
    forecaster = engine.EngineForecaster(first, (), GUESSES)
    true.engine.step()
    forecaster.observe(adapter.world_slice(true.engine.get_state()))
    for name in first["conflicts"]:
        for guess in forecaster._engines:  # noqa: SLF001
            pair = [sum(state.conflicts[name].internal_pressure.values())
                    for state in (true.engine.get_state(), guess.get_state())]
            _expect(pair[0] == pytest.approx(pair[1], abs=0.09), (name, pair))


def test_only_fitting_knobs_are_kept() -> None:
    """A world's own prior seed fits its start exactly, so it is among the first kept."""
    seed = engine.PRIOR_SEED_BASE + 7
    shown = adapter.world_slice(drawn.DrawnWorld(seed, 0.0).build_state(seed))
    _expect(engine.fitting_seeds(shown, 1, 0.0) == [seed], "the exact knobs were not picked")
    _expect(engine.fitting_seeds({}, 3, 0.15) == [engine.PRIOR_SEED_BASE + i for i in range(3)], "no clue, no order")


def test_ids_name_their_parties() -> None:
    """Faction names may hold underscores; an id without two known names is refused."""
    names = ["a_b", "c", "b_c"]
    _expect(engine._parties("conflict_a_b_c_12", names) == ["a_b", "c"], "wrong parties")  # noqa: SLF001
    with pytest.raises(ValueError, match="no two factions"):
        engine._parties("treaty_a_z_1", names)  # noqa: SLF001


def _item(kinds: Tuple[str, ...]) -> check.Scored:
    """Return a stream whose true odds are 0.8 while the forecast says 1 on every step."""
    stream = check.rollout.Stream("s", "f", {}, tuple(range(1, 6)), ({},) * 5, ((),) * 5,
                                  tuple({"intervention_type": kind} for kind in kinds))
    branches = {(1, s): {"event_probabilities": {LABEL: 0.8}, "replicates": 10**9} for s in range(1, 6)}
    return check.Scored(stream, [], {("nothing_hidden", 1, s): {"odds": {LABEL: 1.0}} for s in range(1, 6)}, branches)


def test_event_share_blends_and_skips_injected_steps() -> None:
    """The odds are blended with the clock's, and the step of a scheduled event is not scored."""
    lookup = check.Lookup(None, [], [{LABEL: 0.6}] * 5)  # type: ignore[arg-type]
    plain, injected = _item(("gumas.none",) * 5), _item(("gumas.none", "gumas.economic_boom", *("gumas.none",) * 3))
    whole, less = (check._event_pair(i, lookup, "nothing_hidden", 1, 1.0) for i in (plain, injected))  # noqa: SLF001
    _expect(whole == pytest.approx((0.2, 0.2), abs=1e-6), whole)
    _expect(less == pytest.approx((0.16, 0.16), abs=1e-6), less)
    half = check.event_entry([plain, injected], lookup, "nothing_hidden", 1, 0.5)
    _expect(half["share"] == pytest.approx(1.0, abs=1e-6), half)


def test_saved_share_and_pass_marks() -> None:
    """A mark needs its size and, where a gain is asked for, two standard errors."""
    _expect(check.saved_share([(1.0, 2.0)] * 4) == {"share": 0.5, "error": 0.0}, "wrong share")
    _expect(check.saved_share([(0.0, 0.0)])["share"] is None, "no baseline error, no share")
    marks = [check._at_least({"share": share, "error": 0.04}, bar)  # noqa: SLF001
             for share, bar in ((0.2, 0.1), (0.07, 0.05), (0.05, 0.1), (-0.02, -0.05), (-0.06, -0.05))]
    _expect(marks == [True, False, False, True, False], marks)


def test_table_uses_the_usual_level_for_unseen_fields() -> None:
    """A hidden field gets the train median of the target turn, a seen one its own value plus the median change."""
    seen, unseen = "/factions/a/reputation", "/factions/b/reputation"
    window = (0, 1)
    medians = check.tables.Tables({window: {seen: 0.1, unseen: 0.1}}, {window: {}}, {window: {}})
    lookup = check.Lookup(medians, [{}, {seen: 0.9, unseen: 0.7}], [])
    before = check.tables.Snapshot({seen: 0.2, unseen: 0.3}, {})
    guess = check.table_guess(before, window, lookup, frozenset({unseen}))
    _expect(guess == pytest.approx({seen: 0.3, unseen: 0.7}), guess)
