"""Set down what a published strategic GUMAS run was expected to give, from the same setup on other seeds."""

# Aurora compares run_expectation.json with the run_record.json beside it and tells Travis when the recorded result was
# surprising. The contract is catalog/schemas/gumas_run_expectation.schema.json; CloudBank owns it and does the
# comparing (simulation/runtime/gumas_run_expectation.py). The seed is the only difference between the runs, so the
# start needs no guessing and asm_engine_forecaster.py, which forecasts from a partly hidden world, is not used here.
# Expectations are L2 results: never canon.
#
# For a record that has none: python tools/gumas_run_expectation.py reports/analysis/<folder>

from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable, Dict, List, Mapping, Sequence

import gumas_run_record as records

FILE_NAME = "run_expectation.json"
OTHER_RUNS = 99
MAX_BYTES = 65_536
ENGINE_DIR = records.ROOT / "GUMAS_SIM_2.5" / "SIM_ENGINE_OUTPUTS"
Measured = Dict[str, Any]


def measure_galaxy(seed: int, turns: int) -> Measured:
    """Run the default galaxy on one seed and measure it as its record does."""
    if str(ENGINE_DIR) not in sys.path:
        sys.path.insert(0, str(ENGINE_DIR))
    from engine import GUMASEngine  # the entry point the run command uses

    engine = GUMASEngine(seed=seed)
    engine.init_scenario()
    before = records.indices(engine)
    engine.run(turns)
    return records.galaxy_measured(engine, before, records.indices(engine))


def measure_memory(seed: int, turns: int) -> Measured:
    """Run the memory comparison on one seed and measure it as its record does."""
    import gumas_memory_run

    return records.memory_measured(*[gumas_memory_run.run(seed, turns, memory_on=on) for on in (False, True)])


METHODS: Dict[str, Callable[[int, int], Measured]] = {
    "GUMAS.GALAXY.": measure_galaxy, "GUMAS.MEMORY_AB.": measure_memory,
}


def _method(run_id: str) -> Callable[[int, int], Measured]:
    """Find how to run this kind of record again."""
    for prefix, method in METHODS.items():
        if run_id.startswith(prefix):
            return method
    raise ValueError(f"No way to run {run_id} on other seeds is defined")


def other_seeds(own: int, count: int = OTHER_RUNS) -> List[int]:
    """Return the lowest seeds that are not the run's own, so nobody can pick them to suit a result."""
    return [seed for seed in range(1, count + 2) if seed != own][:count]


def expectation(record: Mapping[str, Any], count: int = OTHER_RUNS) -> Dict[str, Any]:
    """Run the record's setup on other seeds, once its own seed is shown to give the recorded result."""
    run_id, inputs = record["run_id"], record["replay"]["inputs"]
    measure, own, turns = _method(run_id), inputs["seed"], inputs["turns"]
    measured = record["what_happened"]["measured"]
    if measure(own, turns) != measured:
        raise ValueError("This engine no longer gives the recorded result, so its other runs say nothing about it")
    seeds = other_seeds(own, count)
    others = [measure(seed, turns) for seed in seeds]
    return {
        "schema": "aurora.gumas_run_expectation.v1", "run_id": run_id, "result_sha256": records.digest(measured),
        "layer": "L2", "canon_status": "non_canon_simulation_instance", "basis": "other_seeds",
        "made_on": datetime.now(timezone.utc).date().isoformat(),
        "made_by": {
            "repository": records.REPOSITORY, "commit": records.SAME_COMMIT, "clean": True,
            "command": "python tools/gumas_run_expectation.py <the record's folder>",
        },
        "seeds": [str(seed) for seed in seeds],
        "results": {name: [other[name] for other in others] for name in measured},
    }


def publish(record_path: Path) -> Path:
    """Write the expectation beside a published record; it reaches Aurora once both are on main."""
    if not records.code_state()[1]:
        raise ValueError("Commit the engine and tool changes first: a published expectation must be replayable")
    expected = expectation(json.loads(record_path.read_text(encoding="utf-8")))
    results = expected.pop("results")
    lines = [f"  {json.dumps(name)}: {json.dumps(expected[name], sort_keys=True)}" for name in sorted(expected)]
    columns = ",\n".join(f"    {json.dumps(name)}: {json.dumps(results[name])}" for name in sorted(results))
    text = "{\n" + ",\n".join([*lines, f'  "results": {{\n{columns}\n  }}']) + "\n}\n"
    if len(text.encode("utf-8")) > MAX_BYTES:
        raise ValueError("The expectation is too large for Aurora to read")
    target = record_path.parent / FILE_NAME
    target.write_text(text, encoding="utf-8")
    return target


def main(argv: Sequence[str] = ()) -> int:
    """Write the expectation of each named record folder."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folders", nargs="+", type=Path, help="folders that hold a published run_record.json")
    for folder in parser.parse_args(argv or None).folders:
        print(publish(folder / records.FILE_NAME))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
