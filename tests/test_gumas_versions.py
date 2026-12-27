"""Tests for the named GUMAS versions and the forecasts made with the June 2026 mechanics."""

from __future__ import annotations

import copy
import sys
from dataclasses import replace
from pathlib import Path
from typing import Any, List

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT / "tools") not in sys.path:
    sys.path.insert(0, str(REPO_ROOT / "tools"))

import asm_governed_forecast_check as check  # noqa: E402
import gumas_memory_run  # noqa: E402

import asm_001_generator as generator  # noqa: E402
import asm_003_grid as grid  # noqa: E402
import asm_engine_forecaster as engine  # noqa: E402
import asm_world_adapter as adapter  # noqa: E402
import gumas_versions as versions  # noqa: E402

SEED = 7
# Config hash of the first asm-003 stream, as sealed before the versions had names.
SEALED_HASH = "sha256:ed8aa29cc9c83d22884819f20d8a2e00355d99af28ef3ec7b305613b10830319"
TURNS = 12
GUESSES = 3


def _expect(condition: object, message: object) -> None:
    """Fail the test with message when condition is falsy."""
    if not condition:
        pytest.fail(str(message))


def _started(version: str) -> Any:
    """Return a started engine of a version."""
    started = versions.engine_class(version)(seed=SEED)
    started.init_scenario()
    return started


def _played(started: Any, turns: int = TURNS) -> List[Any]:
    """Return the world after each of the next turns."""
    states = []
    for _ in range(turns):
        started.step()
        states.append(copy.deepcopy(adapter.world_slice(started.get_state())))
    return states


@pytest.mark.parametrize("version,memory_on", [(versions.PLAIN, False), (versions.GOVERNED, True)])
def test_versions_match_the_memory_run(version: str, memory_on: bool) -> None:
    """Each version plays the same turns as its arm of tools/gumas_memory_run.py."""
    started, expected = _started(version), gumas_memory_run.run(SEED, TURNS, memory_on)["trajectory"]
    for row in expected:
        result = started.step().to_dict()
        _expect((result["stability_index"], result["risk_index"]) == (row["stability"], row["risk"]), row["turn"])


def test_the_two_versions_make_different_worlds() -> None:
    """The mechanics move the shown state, so results of one version cannot describe the other."""
    _expect(_played(_started(versions.PLAIN)) != _played(_started(versions.GOVERNED)), "the mechanics did nothing")


def test_reseeding_covers_the_dice_of_the_mechanics() -> None:
    """Copies with the same new dice agree, and all of the mechanics' dice are renewed."""
    started = _started(versions.GOVERNED)
    _played(started, 3)
    twins = [copy.deepcopy(started) for _ in range(2)]
    for twin in twins:
        versions.reseed(twin, 99)
    layer = twins[0].mechanics
    dice = (layer.mech.rng, layer.soc.rng, layer.resolver._rng, layer.treaty._rng, layer.succ._rng)  # noqa: SLF001
    states = {str(item.getstate()) for item in (*dice, twins[0]._rng)}  # noqa: SLF001
    _expect(len(states) == 1, "old dice left")
    _expect(_played(twins[0]) == _played(twins[1]), "same dice, different turns")


def test_unknown_version_is_refused() -> None:
    """A misspelled version is an error, never a silent plain run."""
    with pytest.raises(ValueError, match="unknown GUMAS version"):
        versions.engine_class("Governed")


def test_config_and_stream_name_their_version() -> None:
    """The plain config keeps the sealed hash; the governed one differs and names its engine."""
    plain = generator.grid_configs(grid.spec())[0]
    governed = replace(plain, gumas_version=versions.GOVERNED)
    _expect(plain.config_hash() == SEALED_HASH, plain.config_hash())
    _expect(governed.config_hash() != plain.config_hash(), "one hash for two versions")
    for config in (plain, governed):
        named = adapter.start_world(config).generator_versions["gumas_engine"]
        _expect(named == versions.ENGINE_NAMES[config.gumas_version], named)


def test_quiet_governed_engine_plays_the_same_turns() -> None:
    """Leaving out the audit trail changes nothing for the mechanics either."""
    config = check.configs("trial")[1]
    quiet = engine.quiet_engine(versions.GOVERNED)(seed=config.world_seed)
    quiet.init_scenario(state=config.family.build_state(config.world_seed))
    for turn in adapter.iter_world_turns(adapter.start_world(config)):
        engine._step(quiet, config.interventions)  # noqa: SLF001
        _expect(adapter.world_slice(quiet.get_state()) == turn.world_state_after, turn.turn_index)


def test_forecasts_carry_their_version(monkeypatch: pytest.MonkeyPatch) -> None:
    """The version is on every forecast record, and it changes the forecast."""
    monkeypatch.setattr(check.check, "ORIGINS", ((3, 3),))
    stream = check.play(check.configs("trial")[0])
    made = {version: check.check.forecast_scene(stream, "nothing_hidden", GUESSES, version)
            for version in check.FORECASTERS}
    for version, records in made.items():
        _expect({record["gumas_version"] for record in records} == {version}, version)
    _expect(made[versions.PLAIN][0]["medians"] != made[versions.GOVERNED][0]["medians"], "same forecast")


def test_blocks_use_fresh_worlds_only() -> None:
    """No world is shared between blocks or with asm-003, and every run is a governed one."""
    seeds = [config.world_seed for block in check.BLOCKS for config in check.configs(block)]
    _expect(len(set(seeds)) == len(seeds) == 760, len(seeds))
    _expect(min(seeds) > max(world.draw_seed for _, world in grid.worlds()), "a used seed")
    _expect({config.gumas_version for config in check.configs("test")} == {versions.GOVERNED}, "wrong version")


def test_version_marks_need_a_clear_lead() -> None:
    """The lead over the plain forecaster must reach its bar and exceed two standard errors."""
    saved = {"nothing_hidden": {"origin_1": {"step_1": {"share": 0.2, "error": 0.01},
                                             "step_5": {"share": 0.2, "error": 0.15},
                                             "step_10": {"share": 0.05, "error": 0.01}}}}
    _expect(list(check.version_marks(saved).values()) == [True, False, False], check.version_marks(saved))
