"""Write teacher world states without the scheduled intervention, for the G4 counterfactual sign-agreement report."""

# G4 reports (does not gate) counterfactual sensitivity: on each grid stream, the same world seed is re-run with no
# intervention, and the model's factual-minus-counterfactual sign is compared with the teacher's
# (tools/asm_rollout_harness.py). Engine only: no QSFE, no episode records, nothing changes in the engine. Records
# are keyed by the FACTUAL stream id so the harness can pair them; the output stays outside Git with the shards.

from __future__ import annotations

import argparse
import sys
from dataclasses import replace
from pathlib import Path
from typing import Any, Dict, Iterator, Optional, Sequence

import asm_001_generator as generator
import asm_world_adapter as adapter

RECORD_TYPE = "asm_counterfactual_teacher_state"


def factual_stream_id(config: adapter.WorldRunConfig) -> str:
    """Return the stream id the factual episodes of config share (episode id without the turn suffix)."""
    return "asm.episode." + config.episode_key(1).rsplit(".", 1)[0]


def counterfactual_states(config: adapter.WorldRunConfig) -> Iterator[Dict[str, Any]]:
    """Yield the teacher state after each turn of config's world with its interventions removed."""
    stream_id = factual_stream_id(config)
    bare = replace(config, interventions=())
    for step, turn in enumerate(adapter.iter_world_turns(adapter.start_world(bare)), start=1):
        yield {"record_type": RECORD_TYPE, "stream_id": stream_id, "step": step, "world_state": turn.world_state_after}


def main(argv: Optional[Sequence[str]] = None) -> int:
    """Write counterfactual teacher states for every stream of a grid's held-out families."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--grid", choices=tuple(generator.GRIDS), required=True)
    parser.add_argument("--out", type=Path, required=True, help="JSONL path outside Git")
    args = parser.parse_args(argv)
    spec = generator.GRIDS[args.grid]()
    held_out = {family for family, role in spec.split_by_family if role != "train"}
    with args.out.open("w", encoding="utf-8") as handle:
        for config in generator.grid_configs(spec):
            if config.scenario_family in held_out:
                for record in counterfactual_states(config):
                    handle.write(adapter.canonical_json(record) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
