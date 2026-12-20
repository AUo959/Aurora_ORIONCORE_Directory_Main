"""Tests for precision_bias (SPEC §10) and the version-derived archival tag."""
from __future__ import annotations

import csv

import pytest

import warrant_lens
from warrant_lens.__main__ import main as cli_main
from warrant_lens.calibrate import (
    LabelledRecord,
    compute_report,
    load_trace,
    precision_by_reason,
    run_calibration,
)
from warrant_lens.config_loader import (
    load_app_config,
    load_fit_table,
    load_taxonomy,
    parse_precision_bias,
)
from warrant_lens.emit_trace import archive_version_tag, safe_topic_slug, trace_filename, write_trace
from warrant_lens.pipeline import analyze
from warrant_lens.warrant import ClaimContext


def _expect(condition: object, message: object = "expectation failed") -> None:
    """Fail the test with message when condition is falsy."""
    if not condition:
        pytest.fail(str(message))


def _flagged(reason: str, label: str | None) -> LabelledRecord:
    """Build a flagged labelled record with the given reason code and label."""
    raw = {"claim_id": f"c_{reason}", "attention_flag": {"raised": True, "reason_code": reason}}
    return LabelledRecord(raw=raw, worth_attention=label)


def _silent(label: str | None) -> LabelledRecord:
    """Build an unflagged labelled record with the given label."""
    return LabelledRecord(raw={"claim_id": "c_silent", "attention_flag": {"raised": False}}, worth_attention=label)


LABELLED = [
    _flagged("NO_SOURCE", "yes"),
    _flagged("NO_SOURCE", "yes"),
    _flagged("NO_SOURCE", "unsure"),
    _flagged("SOURCE_ROLE_MISMATCH", "yes"),
    _flagged("SOURCE_ROLE_MISMATCH", "no"),
    _flagged("FRONTIER_HANDOFF", None),
    _silent("yes"),
]


@pytest.fixture
def trace_path(tmp_path):
    """Write a real pipeline trace with a NO_SOURCE flag and a role_mismatch flag."""
    text = (
        "Global emissions rose 42% last year. "
        "Smoking causes lung cancer (Smith et al. 2003)."
    )
    ctxs = {
        1: ClaimContext(
            domain="general_empirical",
            observed_source_class="peer_reviewed_primary_body",
            source_text="Smith et al. 2003",
            source_role="primary",
            settled=True,
        ),
    }
    result = analyze(
        text,
        taxonomy=load_taxonomy(),
        fit_table=load_fit_table(),
        app_config=load_app_config(),
        contexts=ctxs,
    )
    return write_trace(result.records, tmp_path, topic="bias-fixture")


def _labels_csv(trace_path, tmp_path, labels: list[str]):
    """Write a labels CSV giving each flagged claim in trace_path the next label."""
    flagged = [r for r in load_trace(trace_path) if r["attention_flag"]["raised"]]
    path = tmp_path / "labels.csv"
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["claim_id", "worth_attention", "notes"])
        for rec, label in zip(flagged, labels, strict=True):
            writer.writerow([rec["claim_id"], label, ""])
    return path


# ---------- precision_by_reason ----------

def test_precision_by_reason_counts_only_flagged_yes_no_labels():
    """Unsure, unlabelled and silent records stay out of per-reason precision."""
    _expect(precision_by_reason(LABELLED) == {"NO_SOURCE": 1.0, "SOURCE_ROLE_MISMATCH": 0.5})


def test_precision_by_reason_empty_when_nothing_labelled():
    """No yes/no labels on flagged claims means no per-reason entries."""
    _expect(precision_by_reason([_flagged("NO_SOURCE", None), _silent("yes")]) == {})


# ---------- report target check ----------

def test_report_without_bias_skips_target_check():
    """compute_report with no precision_bias reports no verdict and no section."""
    report = compute_report(LABELLED)
    _expect(report.meets_precision_bias is None)
    _expect(report.reasons_below_bias == [])
    _expect("precision_bias" not in report.to_markdown())


def test_report_below_bias_names_reason_codes():
    """Overall 3/4 is below 0.8, and SOURCE_ROLE_MISMATCH (0.5) is named."""
    report = compute_report(LABELLED, precision_bias=0.8)
    _expect(report.precision == pytest.approx(0.75), report.precision)
    _expect(report.meets_precision_bias is False)
    _expect(report.reasons_below_bias == ["SOURCE_ROLE_MISMATCH"])


def test_report_meets_bias_at_lower_threshold():
    """The same labels meet a 0.75 target exactly; >= counts as met."""
    report = compute_report(LABELLED, precision_bias=0.75)
    _expect(report.meets_precision_bias is True)
    _expect(report.reasons_below_bias == ["SOURCE_ROLE_MISMATCH"])


def test_report_bias_not_computable_without_labels():
    """A target with no labelled flagged claims gives no verdict rather than a pass."""
    report = compute_report([_flagged("NO_SOURCE", None)], precision_bias=0.8)
    _expect(report.meets_precision_bias is None)
    _expect("not computable" in report.to_markdown())


def test_markdown_shows_target_and_per_reason_table():
    """The markdown report carries the target, the verdict and the per-reason table."""
    md = compute_report(LABELLED, precision_bias=0.8).to_markdown()
    _expect("## Precision target (precision_bias)" in md, md)
    _expect("- Target: 0.800" in md, md)
    _expect("below target" in md, md)
    _expect("| SOURCE_ROLE_MISMATCH | 0.500 |" in md, md)
    _expect("| NO_SOURCE | 1.000 |" in md, md)


def test_precision_bias_never_changes_which_claims_are_flagged(trace_path, tmp_path):
    """The bias is a calibration target only; analyze output does not depend on it."""
    csv_path = _labels_csv(trace_path, tmp_path, ["yes", "no"])
    _, _, low = run_calibration(trace_path, labels_csv=csv_path, out_dir=tmp_path / "a", precision_bias=0.1)
    _, _, high = run_calibration(trace_path, labels_csv=csv_path, out_dir=tmp_path / "b", precision_bias=1.0)
    _expect(low.n_flagged == high.n_flagged)
    _expect(low.precision == high.precision)
    _expect(low.meets_precision_bias is True)
    _expect(high.meets_precision_bias is False)


# ---------- run_calibration / config wiring ----------

def test_run_calibration_defaults_to_config_bias(trace_path, tmp_path):
    """Without an explicit value, run_calibration uses config.yaml precision_bias."""
    csv_path = _labels_csv(trace_path, tmp_path, ["yes", "no"])
    _, rep_path, report = run_calibration(trace_path, labels_csv=csv_path)
    _expect(report.precision_bias == pytest.approx(load_app_config().precision_bias))
    _expect(report.meets_precision_bias is False)
    _expect("## Precision target (precision_bias)" in rep_path.read_text(encoding="utf-8"))


def test_config_bias_is_spec_default():
    """config.yaml ships the SPEC §10 value 0.8."""
    _expect(load_app_config().precision_bias == pytest.approx(0.8))


@pytest.mark.parametrize("value", [0, -0.1, 1.5, "abc"])
def test_parse_precision_bias_rejects_out_of_range(value):
    """Values outside (0, 1] or non-numbers are rejected at load."""
    with pytest.raises(ValueError):
        parse_precision_bias(value)


@pytest.mark.parametrize("value, expected", [(1, 1.0), ("0.8", 0.8), (0.05, 0.05)])
def test_parse_precision_bias_accepts_valid(value, expected):
    """Values in (0, 1] parse to floats."""
    _expect(parse_precision_bias(value) == pytest.approx(expected))


def test_load_app_config_rejects_bad_bias(tmp_path):
    """A config.yaml with precision_bias out of range fails to load."""
    cfg = tmp_path / "config.yaml"
    cfg.write_text("precision_bias: 1.2\n", encoding="utf-8")
    with pytest.raises(ValueError):
        load_app_config(cfg)


def test_cli_calibrate_reports_precision_bias(trace_path, tmp_path, capsys):
    """The calibrate command prints the target verdict and the reason codes below it."""
    csv_path = _labels_csv(trace_path, tmp_path, ["yes", "no"])
    code = cli_main(["calibrate", str(trace_path), "--labels", str(csv_path), "--precision-bias", "0.9"])
    err = capsys.readouterr().err
    _expect(code == 0, err)
    _expect("precision_bias: 0.900 (below target)" in err, err)
    _expect("below target:" in err, err)


def test_cli_calibrate_rejects_bad_precision_bias(trace_path, tmp_path):
    """An out-of-range --precision-bias is an argument error."""
    csv_path = _labels_csv(trace_path, tmp_path, ["yes", "no"])
    with pytest.raises(SystemExit):
        cli_main(["calibrate", str(trace_path), "--labels", str(csv_path), "--precision-bias", "2"])


# ---------- archival version tag ----------

@pytest.mark.parametrize(
    "version, tag",
    [("1.1.0", "v1.1"), ("2.0", "v2.0"), ("3", "v3.0"), ("1.10.4rc1", "v1.10")],
)
def test_archive_version_tag_is_major_minor(version, tag):
    """The archival tag keeps major.minor and drops patch and pre-release parts."""
    _expect(archive_version_tag(version) == tag, archive_version_tag(version))


def test_trace_filename_follows_package_version():
    """The trace filename carries the installed package's major.minor tag."""
    major, minor = warrant_lens.__version__.split(".")[:2]
    name = trace_filename("demo")
    _expect(f"__v{major}.{minor}__" in name, name)
    _expect("__v1.0__" not in name or warrant_lens.__version__.startswith("1.0"), name)


def test_safe_topic_slug_falls_back_to_untopiced():
    """Topics with no safe characters fall back to 'untopiced'."""
    _expect(safe_topic_slug("a b/c") == "a-b-c")
    _expect(safe_topic_slug("///") == "untopiced")
