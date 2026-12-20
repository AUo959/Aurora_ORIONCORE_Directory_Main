"""SPEC §6 — restatement rejection voids the flag and logs the dismissal."""

# Also guards SPEC §12: a dismissal must never change what the tool flags on a
# later run (no tone hardening, no learned suppression).

from __future__ import annotations

import json

import pytest

from warrant_lens.__main__ import main as cli_main
from warrant_lens.config_loader import load_app_config, load_fit_table, load_taxonomy
from warrant_lens.dismiss import (
    DISMISSAL_REASON,
    DismissalError,
    dismissal_log_filename,
    dismissed_trace_filename,
    load_rejections_csv,
    reject_restatements,
    run_dismissal,
)
from warrant_lens.emit_html import render_html
from warrant_lens.emit_trace import archive_version_tag, records_to_jsonable, write_trace
from warrant_lens.pipeline import analyze

def _expect(condition: object, message: object = "expectation failed") -> None:
    """Fail the test with message when condition is falsy."""
    if not condition:
        pytest.fail(str(message))


TEXT = (
    "Global coal consumption rose 7.4% in 2023. "
    "I think this is a bad trend. "
    "Solar capacity grew by 40% last year."
)


@pytest.fixture(scope="module")
def cfg():
    return load_taxonomy(), load_fit_table(), load_app_config()


@pytest.fixture()
def result(cfg):
    taxonomy, fit_table, app_config = cfg
    return analyze(TEXT, taxonomy=taxonomy, fit_table=fit_table, app_config=app_config)


@pytest.fixture()
def trace(result):
    return records_to_jsonable(result.records)


def _flagged_ids(rows):
    return [r["claim_id"] for r in rows if r["attention_flag"]["raised"]]


def test_fixture_has_at_least_two_flags(trace):
    _expect(len(_flagged_ids(trace)) >= 2)


def test_rejection_voids_only_the_named_flag(trace):
    target, other = _flagged_ids(trace)[:2]
    voided, dismissals = reject_restatements(trace, {target: ""})
    by_id = {r["claim_id"]: r for r in voided}
    voided_flag = {"raised": False, "reason_code": None, "human_handoff": None}
    _expect(by_id[target]["attention_flag"] == voided_flag)
    _expect(by_id[other]["attention_flag"]["raised"] is True)
    _expect(len(voided) == len(trace))  # nothing deleted
    _expect([d.claim_id for d in dismissals] == [target])


def test_dismissal_log_keeps_restatement_and_original_flag(trace):
    target = _flagged_ids(trace)[0]
    original = next(r for r in trace if r["claim_id"] == target)
    _, dismissals = reject_restatements(
        trace, {target: "it's about 2023 only"}, timestamp="2026-12-20T00:00:00Z",
    )
    d = dismissals[0].to_dict()
    _expect(d["reason"] == DISMISSAL_REASON)
    _expect(d["rejected_restatement"] == original["tool_restatement"])
    _expect(d["rejected_restatement"])  # Principle 7: there was one to reject
    _expect(d["original_flag"] == original["attention_flag"])
    _expect(d["claim_text"] == original["claim_text"])
    _expect(d["note"] == "it's about 2023 only")
    _expect(d["timestamp"] == "2026-12-20T00:00:00Z")
    _expect(d["tool_version"].startswith("warrant-lens-"))


def test_input_trace_is_not_mutated(trace):
    before = json.dumps(trace, sort_keys=True)
    reject_restatements(trace, {_flagged_ids(trace)[0]: ""})
    _expect(json.dumps(trace, sort_keys=True) == before)


def test_unknown_claim_id_is_an_error(trace):
    with pytest.raises(DismissalError, match="unknown"):
        reject_restatements(trace, {"c_does_not_exist": ""})


def test_unflagged_claim_cannot_be_dismissed(trace):
    silent = [r["claim_id"] for r in trace if not r["attention_flag"]["raised"]]
    _expect(silent, "fixture should include an unflagged (opinion) claim")
    with pytest.raises(DismissalError, match="no raised flag"):
        reject_restatements(trace, {silent[0]: ""})


def test_dismissal_does_not_change_later_analysis(cfg, result, trace):
    """SPEC §12: tone must not harden (or soften) under dismissals."""
    taxonomy, fit_table, app_config = cfg
    reject_restatements(trace, {cid: "" for cid in _flagged_ids(trace)})
    again = analyze(TEXT, taxonomy=taxonomy, fit_table=fit_table, app_config=app_config)
    _expect(_flagged_ids(records_to_jsonable(again.records)) == _flagged_ids(trace))


def test_run_dismissal_writes_files_with_archival_names(tmp_path, result):
    trace_path = write_trace(result.records, tmp_path, "dismiss-demo")
    target = _flagged_ids(records_to_jsonable(result.records))[0]
    voided_path, log_path, dismissals = run_dismissal(trace_path, {target: ""})
    _expect(voided_path.name.startswith(f"WARRANTLENS__TRACE__dismiss-demo__{archive_version_tag()}__"))
    _expect(voided_path.name.endswith(".dismissed.jsonl"))
    _expect(log_path.name.endswith(".dismissals.jsonl"))
    _expect(len(dismissals) == 1)
    log_rows = [json.loads(x) for x in log_path.read_text().splitlines()]
    _expect([r["claim_id"] for r in log_rows] == [target])


def test_second_round_on_voided_trace_updates_same_files(tmp_path, result):
    trace_path = write_trace(result.records, tmp_path, "rounds")
    first, second = _flagged_ids(records_to_jsonable(result.records))[:2]
    voided_path, log_path, _ = run_dismissal(trace_path, {first: ""})
    voided_2, log_2, _ = run_dismissal(voided_path, {second: ""})
    _expect(voided_2 == voided_path)
    _expect(log_2 == log_path)
    rows = [json.loads(x) for x in voided_path.read_text().splitlines()]
    _expect(first not in _flagged_ids(rows))
    _expect(second not in _flagged_ids(rows))
    log_rows = [json.loads(x) for x in log_path.read_text().splitlines()]
    _expect([r["claim_id"] for r in log_rows] == [first, second])


def test_filenames_derive_from_trace_name(tmp_path):
    p = tmp_path / "WARRANTLENS__TRACE__t__v1.0__2026-12-20.jsonl"
    _expect(dismissed_trace_filename(p).name == "WARRANTLENS__TRACE__t__v1.0__2026-12-20.dismissed.jsonl")
    _expect(dismissal_log_filename(p).name == "WARRANTLENS__TRACE__t__v1.0__2026-12-20.dismissals.jsonl")


def test_rejections_csv_with_and_without_header(tmp_path):
    f = tmp_path / "r.csv"
    f.write_text("claim_id,note\nc_1,wrong scope\nc_2\n", encoding="utf-8")
    _expect(load_rejections_csv(f) == {"c_1": "wrong scope", "c_2": ""})


def test_cli_dismiss_round_trip(tmp_path, result, capsys):
    trace_path = write_trace(result.records, tmp_path, "cli")
    target = _flagged_ids(records_to_jsonable(result.records))[0]
    rc = cli_main(["dismiss", str(trace_path), "--reject", target, "--note", "misread"])
    _expect(rc == 0)
    log = dismissal_log_filename(trace_path)
    row = json.loads(log.read_text().splitlines()[0])
    _expect(row["claim_id"] == target and row["note"] == "misread")


def test_cli_dismiss_unknown_id_exits_2(tmp_path, result, capsys):
    trace_path = write_trace(result.records, tmp_path, "cli-bad")
    rc = cli_main(["dismiss", str(trace_path), "--reject", "c_nope"])
    _expect(rc == 2)
    _expect("unknown" in capsys.readouterr().err)
    _expect(not dismissal_log_filename(trace_path).exists())


def test_cli_dismiss_requires_a_rejection(tmp_path, result):
    trace_path = write_trace(result.records, tmp_path, "cli-empty")
    _expect(cli_main(["dismiss", str(trace_path)]) == 2)


def test_html_popover_shows_claim_id_for_rejection(cfg, result):
    _, _, app_config = cfg
    out = render_html(TEXT, result.records, app_config.delivery)
    for cid in _flagged_ids(records_to_jsonable(result.records)):
        _expect(f"claim_id: {cid}" in out.html)
