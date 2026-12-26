"""Tests for the Orion design test runner."""

from __future__ import annotations

import hashlib

import pytest

from tools import orion_design_tests as runner


def _expect(condition: bool, message: str) -> None:
    """Fail the test with a message unless the condition holds."""
    if not condition:
        pytest.fail(message)


def test_pins_name_full_revisions() -> None:
    """Every pin is a full commit SHA."""
    for name, pin in runner.load_pins()["sources"].items():
        _expect(len(pin["revision"]) == 40, f"{name} pin is not a full SHA")


def test_runner_finds_the_design_tests() -> None:
    """The runner collects the scripts pytest skips."""
    _expect(len(runner.design_tests()) >= 126, "design tests are missing")


def test_missing_source_is_reported() -> None:
    """An unset source is an error, not a skip."""
    errors = runner.source_errors(runner.load_pins(), {})
    _expect(len(errors) == 3, f"expected three errors, got {errors}")


def test_changed_fixture_is_reported(tmp_path) -> None:
    """A fixture with the wrong digest is refused."""
    fixture = tmp_path / "fixture.py"
    fixture.write_bytes(b"right")
    digest = hashlib.sha256(b"right").hexdigest()
    pins = {"sources": {"PORT": {"revision": "0" * 40, "sha256": digest}}}
    _expect(runner.source_errors(pins, {"PORT": str(fixture)}) == [], "matching fixture refused")
    fixture.write_bytes(b"wrong")
    _expect(len(runner.source_errors(pins, {"PORT": str(fixture)})) == 1, "changed fixture accepted")


def test_failing_script_is_reported(tmp_path) -> None:
    """A failing script keeps its exit code and output."""
    script = tmp_path / "bad.py"
    script.write_text("import sys\nprint('broken')\nsys.exit(3)\n", encoding="utf-8")
    name, code, output = runner.run_one(script, {})
    _expect((name, code) == ("bad.py", 3), "exit code lost")
    _expect("broken" in output, "output lost")
