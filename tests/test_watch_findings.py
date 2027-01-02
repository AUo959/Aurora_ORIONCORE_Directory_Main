"""Check that a finished analysis on a watch ends in a finding that can be traced and can be wrong."""

import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import station_chronicle  # noqa: E402
import watch_findings as wf  # noqa: E402

ENGINE_DIR = str(ROOT / "GUMAS_SIM_2.5" / "SIM_ENGINE_OUTPUTS")
SEED = 808
CELL = "Analysis cell: test"


def _check(condition, message):
    if not condition:
        pytest.fail(message)


def _log(turns=11):
    sys.path.insert(0, ENGINE_DIR)
    from engine_advanced import GUMASAdvancedEngine

    engine = GUMASAdvancedEngine(seed=SEED)
    engine.init_scenario()
    told = [result.to_dict() for result in engine.run(turns)]
    return [{"hour": 1 + number // 4, **{key: turn[key] for key in ("turn", "stability_index", "risk_index")}}
            for number, turn in enumerate(told)]


@pytest.fixture(name="watch")
def _watch():
    scenario = {"name": "test_watch", "seed": SEED, "engine_ops": {"_engine_dir_abs": ENGINE_DIR}}
    sim = {"work_records": [{"agent": "Varya Lin", "task": CELL, "note": "✓ COMPLETE"}], "task_names": {"E3": CELL},
           "engine": {"log": _log(), "injected_tasks": [{"id": "E3", "hour_injected": 3}]}}
    return sim, scenario


@pytest.fixture(autouse=True)
def _few_copies(monkeypatch):
    monkeypatch.setattr(wf.compare, "__defaults__", (24,))


def test_a_finished_cell_ends_in_a_linked_finding(watch):
    """Question, plan, start, end and finding must point at one another in order."""
    found = wf.investigate(*watch, {})
    _check(len(found) == 1 and found[0]["found_by"] == "Varya Lin", "expected one finding by Varya Lin")
    records = found[0]["records"]
    _check([r["kind"] for r in records] == ["question", "plan", "run_started", "run_ended", "finding"], "wrong records")
    _check([r["previous"] for r in records[1:]] == [r["event_id"] for r in records[:-1]], "broken chain")
    _check(records[4]["data"]["run_end_ids"] == [records[3]["event_id"]], "finding does not cite its run")
    _check(records[4]["data"]["claim"] == found[0]["claim"], "claims differ")
    _check(records[2]["source_layer"] == "L1", "the record belongs to the station")
    telemetry = "L2:gumas:test_watch:808/engine_telemetry.json"
    _check(records[2]["data"]["input_refs"] == [telemetry], "galaxy data must be marked L2")
    _check(records[4]["data"]["replication_class"] == "not_replicated", "wrong replication class")


def test_an_unfinished_cell_files_nothing(watch):
    """Nobody can report on an analysis that nobody finished."""
    sim, scenario = watch
    sim["work_records"][0]["note"] = "progress"
    _check(wf.investigate(sim, scenario, {}) == [], "filed a finding for unfinished work")


def test_a_galaxy_that_does_not_replay_gives_no_finding(watch, tmp_path):
    """A finding about some other galaxy would be worse than none, so say why there is none."""
    sim, scenario = watch
    sim["engine"]["log"][3]["risk_index"] += 0.01
    wf.record(sim, scenario, tmp_path / "missing.json", tmp_path)
    _check(sim["findings"] == [] and "turn 4" in sim["findings_error"], "mismatch was not reported")


def test_changing_nothing_shows_no_difference(watch):
    """With no cause raised, both arms must be the same runs."""
    before, _ = wf.rebuild(ENGINE_DIR, SEED, watch[0]["engine"]["log"])
    same = wf.compare(before[5], "null", "REBELLION_ONSET", "galactic_union", None)
    _check(same["difference"] == same["standard_error"] == 0, "the null comparison moved")
    _check(wf.judge(same) == "unresolved", "no difference is unresolved")


@pytest.mark.parametrize("difference, error, verdict", [
    (-0.3, 0.05, "supported"), (0.3, 0.05, "contradicted"), (-0.3, 0.2, "unresolved"), (-0.05, 0.001, "unresolved"),
])
def test_a_verdict_can_go_either_way(difference, error, verdict):
    """An expectation can hold, fail, or stay open."""
    _check(wf.judge({"difference": difference, "standard_error": error}) == verdict, "wrong verdict")


def test_what_someone_found_shapes_their_next_question():
    """A person moves on to what they have not tested; somebody else's finding does not count for them."""
    _check(wf.pick_cause([]) == "legitimacy", "unexpected first question")
    _check(wf.pick_cause([{"cause": "legitimacy"}]) == "control", "asked the same question again")


def test_the_station_remembers_who_found_what(watch):
    """Persistent state keeps each finding with its finder, and the chronicle keeps it as STAGING."""
    sim = watch[0]
    sim["findings"] = wf.investigate(*watch, {})
    held = station_chronicle.crew_findings([sim["findings"], []])
    _check(list(held) == ["Varya Lin"] and held["Varya Lin"][0]["claim"] == sim["findings"][0]["claim"], "not held")
    atom = station_chronicle.finding_atoms("2026-12-27", "x/sim_raw.json", sim["findings"])[0]
    _check(atom["tier"] == "STAGING" and atom["participants"] == ["Varya Lin"], json.dumps(atom))


def test_a_second_watch_on_the_same_day_keeps_the_first_finding(watch, tmp_path):
    """Watches of one day share a folder, so filing must add to it, and repeating a watch must not add twice."""
    sim, scenario = watch
    state = tmp_path / "state.json"
    wf.record(sim, {**scenario, "name": "earlier"}, state, tmp_path)
    state.write_text(json.dumps({"crew_findings": station_chronicle.crew_findings([sim["findings"]])}))
    wf.record(sim, scenario, state, tmp_path)
    held = station_chronicle.crew_findings([station_chronicle.filed_findings(tmp_path)])
    state.write_text(json.dumps({"crew_findings": held}))
    wf.record(sim, scenario, state, tmp_path)
    kept = station_chronicle.filed_findings(tmp_path)
    _check([found["watch"] for found in kept] == ["earlier:808", "test_watch:808"], "a finding was lost or doubled")
    _check(sim["findings"][0]["cause"] == "control", "the earlier watch should have moved the question on")


def test_repeating_a_watch_repeats_its_finding(watch, tmp_path):
    """The person's memory of this same watch must not change the question the second time."""
    sim, scenario = watch
    own = {"crew_findings": {"Varya Lin": [{"watch": "test_watch:808", "cause": "legitimacy"}]}}
    state = tmp_path / "state.json"
    state.write_text(json.dumps(own))
    wf.record(sim, scenario, state, tmp_path)
    _check(sim["findings"][0]["cause"] == "legitimacy", "the repeat asked a different question")
