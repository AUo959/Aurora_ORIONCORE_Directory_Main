"""Tests for the ASM-002D grid and the replicate-rollout event-odds sidecar."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
SIM_DIR = REPO_ROOT / "GUMAS_SIM_2.5" / "SIM_ENGINE_OUTPUTS"
FORGE_DIR = REPO_ROOT / "GUMAS_SIM_2.5" / "FORGE__GUMAS_v3.0__2026-02-19"
for _path in (str(SIM_DIR), str(FORGE_DIR), str(REPO_ROOT / "tools")):
    if _path not in sys.path:
        sys.path.insert(0, _path)

import asm_001_generator as generator  # noqa: E402
import asm_002d_grid as grid  # noqa: E402
import asm_event_odds as odds  # noqa: E402
import asm_world_adapter as adapter  # noqa: E402


def _expect(condition: object, message: object) -> None:
    """Fail the test with message when condition is falsy."""
    if not condition:
        pytest.fail(str(message))


def test_asm_002d_grid_shape_and_fresh_held_out_families() -> None:
    spec = grid.spec()
    roles = dict(spec.split_by_family)
    _expect(len(spec.families) == 13 and len(generator.grid_configs(spec)) == 13 * 50, len(spec.families))
    _expect(roles["l2.scn-0004.equalizer-emerges"] == "validation", roles)
    _expect(roles["l2.scn-0010.oath-vs-outcome"] == "test", roles)
    seen = {
        "l2.scn-0005.summit-that-must-hold",
        "l2.scn-0006.infiltration-test",
        "l2.scn-0009.disaster-with-a-human-cause",
    }
    _expect(all(roles[family] == "train" for family in seen), "families scored in runs 2 and 3 only train")


def test_earlier_grid_hashes_are_unchanged() -> None:
    expected = "sha256:cf27d0675316bdeabb69a4f8ac75a8bc6666c26d4a07d6baee0a9be6cb78eda8"
    _expect(generator.grid_hash(generator.GRIDS["asm-002c"]()) == expected, "asm-002c grid hash moved")


def test_odds_stream_matches_the_generator_stream() -> None:
    config = generator.grid_configs(grid.spec())[-1]
    records = list(odds.stream_odds(config, 4))
    turns = list(adapter.iter_world_turns(adapter.start_world(config)))
    _expect(len(records) == len(turns) == config.total_turns, len(records))
    for record, turn in zip(records, turns):
        _expect(record["episode_id"] == f"asm.episode.{turn.episode_key}", record["episode_id"])
        _expect(record["world_state_before_hash"] == adapter.sha256_ref(turn.world_state_before), turn.turn_index)
        _expect(record["realized_labels"] == sorted({e["event_type"] for e in turn.events}), turn.turn_index)
        _expect(all(0.0 <= p <= 1.0 for p in record["event_probabilities"].values()), record)


def test_odds_are_deterministic_and_seeds_distinct() -> None:
    config = generator.grid_configs(grid.spec())[0]
    first = [r["event_probabilities"] for r in odds.stream_odds(config, 4)]
    _expect(first == [r["event_probabilities"] for r in odds.stream_odds(config, 4)], "odds are not reproducible")
    seeds = {odds.replicate_seed(w, t, k) for w in grid.WORLD_SEEDS for t in range(1, 21) for k in range(64)}
    _expect(len(seeds) == len(grid.WORLD_SEEDS) * 20 * 64, "replicate seeds collide")
