#!/usr/bin/env python3
"""Run the Orion Station design tests against their pinned sources."""
# The design tests are named ORION__TEST__*.py, so pytest never collects them.
# Each file is a standalone unittest script and runs in its own process. Pins
# live in catalog/orion_design_pins.json. The hash seed is fixed because some
# studies iterate over sets, so their stored results depend on it.

from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import subprocess  # nosec B404
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PINS = ROOT / "catalog" / "orion_design_pins.json"
TIMEOUT_SECONDS = 600


def load_pins(path: Path = PINS) -> dict:
    """Return the pinned source record."""
    return json.loads(path.read_text(encoding="utf-8"))


def design_tests(root: Path = ROOT) -> list[Path]:
    """List every design test script."""
    return sorted((root / "tests").glob("ORION__TEST__*.py"))


def _head(checkout: Path) -> str:
    """Return the checked-out revision, or an empty string."""
    done = subprocess.run(  # noqa: S603  # nosec B603
        [shutil.which("git") or "git", "-C", str(checkout), "rev-parse", "HEAD"],
        capture_output=True, text=True, check=False,
    )
    return done.stdout.strip()


def source_errors(pins: dict, env: dict) -> list[str]:
    """Report every source that is missing or not at its pin."""
    errors = []
    for name, pin in pins["sources"].items():
        value = env.get(name, "")
        if not value or not Path(value).exists():
            errors.append(f"{name} is not set to an existing path")
        elif "sha256" in pin:
            if hashlib.sha256(Path(value).read_bytes()).hexdigest() != pin["sha256"]:
                errors.append(f"{name} does not match its pinned digest")
        elif _head(Path(value)) != pin["revision"]:
            errors.append(f"{name} is not checked out at {pin['revision']}")
    return errors


def archive_env(pins: dict, root: Path = ROOT) -> dict:
    """Return the variables that point at the archives stored in this repository."""
    return {name: str(root / pin["path"]) for name, pin in pins.get("archives", {}).items()}


def archive_errors(pins: dict, env: dict) -> list[str]:
    """Report every stored archive that is missing or changed."""
    errors = []
    for name, pin in pins.get("archives", {}).items():
        path = Path(env[name])
        if not path.is_file():
            errors.append(f"{name} is not an existing file")
        elif hashlib.sha256(path.read_bytes()).hexdigest() != pin["sha256"]:
            errors.append(f"{name} does not match its pinned digest")
    return errors


def run_one(script: Path, env: dict) -> tuple[str, int, str]:
    """Run one test script and return its name, exit code and output."""
    try:
        done = subprocess.run(  # noqa: S603  # nosec B603
            [sys.executable, str(script)],
            cwd=ROOT, env=env, capture_output=True, text=True, timeout=TIMEOUT_SECONDS, check=False,
        )
    except subprocess.TimeoutExpired:
        return script.name, 124, f"timed out after {TIMEOUT_SECONDS} seconds"
    return script.name, done.returncode, done.stdout + done.stderr


def main(argv: list[str] | None = None) -> int:
    """Check the pins, run every design test and report failures."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jobs", type=int, default=os.cpu_count() or 2)
    args = parser.parse_args(argv)

    pins = load_pins()
    env = {**archive_env(pins), **os.environ, "PYTHONHASHSEED": pins["python_hash_seed"]}
    errors = source_errors(pins, env) + archive_errors(pins, env)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 2

    scripts = design_tests()
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        results = list(pool.map(lambda script: run_one(script, env), scripts))
    failed = [result for result in results if result[1] != 0]
    for name, code, output in failed:
        print(f"FAIL {name} (exit {code})\n{output[-4000:]}\n")
    print(f"{len(results) - len(failed)} of {len(results)} design test files passed")
    return 1 if failed or not results else 0


if __name__ == "__main__":
    sys.exit(main())
