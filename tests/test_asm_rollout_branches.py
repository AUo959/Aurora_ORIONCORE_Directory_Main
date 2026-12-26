"""Tests for the teacher branch rollouts of G4 metric 0.4.0."""

from __future__ import annotations

import hashlib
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
import asm_eval_harness as harness  # noqa: E402
import asm_origin_rollout as origins  # noqa: E402
import asm_rollout_branches as branches  # noqa: E402
import asm_world_adapter as adapter  # noqa: E402

SMALL = branches.BranchPlan(origins=((1, 3), (6, 2)), replicates=3)
HELD_OUT = "l2.scn-0004.equalizer-emerges"


def _expect(condition: object, message: object) -> None:
    """Fail the test with message when condition is falsy."""
    if not condition:
        pytest.fail(str(message))


def _config() -> adapter.WorldRunConfig:
    """Return the first held-out stream of asm-002d."""
    return branches.held_out_configs(grid.spec(), [HELD_OUT])[0]


def test_origins_match_the_scorer() -> None:
    """The branch tool and the scorer use the same predeclared origins."""
    _expect(branches.ORIGINS == origins.ORIGINS, (branches.ORIGINS, origins.ORIGINS))


def test_branches_start_from_the_real_stream_and_do_not_disturb_it() -> None:
    """Origin hashes equal the real stream's states, also for an origin reached after an earlier branching."""
    config = _config()
    records = list(branches.stream_branches(config, SMALL))
    _expect([(r["origin"], r["step"]) for r in records] == [(1, 1), (1, 2), (1, 3), (6, 1), (6, 2)], records)
    turns = {t.turn_index: t for t in adapter.iter_world_turns(adapter.start_world(config))}
    for record in records:
        before = turns[record["origin"]].world_state_before
        _expect(record["origin_state_hash"] == adapter.sha256_ref(before), record["origin"])
        _expect(all(0.0 < p <= 1.0 for p in record["event_probabilities"].values()), record["event_probabilities"])


def test_median_paths_are_leaves_the_scorer_reads() -> None:
    """Every median is keyed by a path the scoring harness also produces."""
    config = _config()
    record = next(branches.stream_branches(config, SMALL))
    first = next(iter(adapter.iter_world_turns(adapter.start_world(config))))
    known = set(harness.leaves(first.world_state_before))
    unknown = sorted(set(record["median_leaves"]) - known)
    _expect(record["median_leaves"] and not [p for p in unknown if p.startswith("/factions")], unknown)


def test_file_is_deterministic_and_independent_of_workers(tmp_path: Path) -> None:
    """One and two workers write the same bytes, and the returned hash is the file's."""
    configs = branches.held_out_configs(grid.spec(), [HELD_OUT])[:2]
    first, second = tmp_path / "one.jsonl", tmp_path / "two.jsonl"
    result = branches.write_branches(first, configs, SMALL, 1)
    _expect(result == branches.write_branches(second, configs, SMALL, 2), result)
    _expect(result == (hashlib.sha256(first.read_bytes()).hexdigest(), 10), result)


def test_branch_seeds_do_not_collide() -> None:
    """Seeds differ over every stream, origin and replicate of a grid."""
    seeds = {branches.branch_seed(w, o, k) for w in grid.WORLD_SEEDS for o, _ in branches.ORIGINS for k in range(64)}
    _expect(len(seeds) == len(grid.WORLD_SEEDS) * len(branches.ORIGINS) * 64, len(seeds))


def test_only_held_out_families_can_be_branched() -> None:
    """Training families are refused, and the default is every held-out family."""
    spec = grid.spec()
    roles = dict(spec.split_by_family)
    chosen = {c.scenario_family for c in branches.held_out_configs(spec)}
    _expect(chosen == {f for f, role in roles.items() if role != "train"}, chosen)
    _expect(len(generator.grid_configs(spec)) > len(branches.held_out_configs(spec)), "train streams were kept")
    with pytest.raises(ValueError):
        branches.held_out_configs(spec, [next(f for f, role in roles.items() if role == "train")])
