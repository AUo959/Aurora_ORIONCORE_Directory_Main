"""A committed, provenance-complete simulation run can be the cited source for field completion."""

from __future__ import annotations

import copy
import json
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
TOOLS = REPO_ROOT / "tools"
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

from ace import core, field_completion, field_completion_runtime, simulation_evidence  # noqa: E402
from ace.core import ACEError  # noqa: E402
from ace.generic_entity import VALIDATOR_REL  # noqa: E402
from ace.materialize import _git  # noqa: E402

VESSEL_REL = "canon/L2/entities/mobile_assets/vessel_test.json"
CLASS_REL = "canon/L2/entities/ship_classes/cls_test.json"
RUN_REL = "reports/simulation/fleet_registry_v1__2026-12-21/field_determinations.json"
COMMIT = ("-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "-m")


def _expect(condition: bool, message: str) -> None:
    """Fail the test with ``message`` unless ``condition`` holds."""
    if not condition:
        pytest.fail(message)


def _vessel(**overrides: object) -> dict[str, object]:
    """Return an open-class vessel record."""
    record: dict[str, object] = {
        "entity_id": "vessel_test",
        "entity_kind": "mobile_asset",
        "name": "G.U.S. Test",
        "aliases": [],
        "certainty": "CANON",
        "class_id": None,
        "undetermined": ["Ship class", "Commanding officer"],
        "doc_sources": ["test:registry"],
    }
    record.update(overrides)
    return record


def _write(path: Path, payload: object) -> None:
    """Write ``payload`` as indented JSON, creating parents."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")


def _run(root: Path, canonrec_head: str, **overrides: object) -> dict[str, object]:
    """Return a valid determination document for the test vessel."""
    document: dict[str, object] = {
        "record_type": "ace_simulation_field_determination",
        "schema_version": "1.0.0",
        "state_classification": {
            "canon_status": "current_canon",
            "layer": "L2",
            "execution_mode": "not_applicable",
            "evidence_authority": "operational_simulation_evidence",
            "data_treatment": "first_class_operational_data",
            "real_world_interaction": False,
            "independent_external_assurance": False,
            "substitutes_for_real_world_review": False,
        },
        "provenance": {
            "event_id": "evt.fleet.0001",
            "run_id": "run.fleet.0001",
            "scenario_id": "fleet_registry_v1",
            "deterministic": True,
            "seed": 808,
            "baseline_commit": _git(root, "rev-parse", "HEAD"),
            "canonrec_commit": canonrec_head,
            "tool": "tools/fleet_registry_sim.py",
            "tool_version": "1.0.0",
            "executed_at": "2026-12-21T05:00:00Z",
            "operator": "ORION.ROLE.PILOT",
        },
        "authority_ref": "assignment:fleet-registry-gaps",
        "determinations": [
            {
                "target_ref": VESSEL_REL,
                "field": "class_id",
                "value": "cls_test",
                "basis": "Registry tonnage and role resolve to the Test class.",
                "resolves_undetermined": ["Ship class"],
            }
        ],
    }
    document.update(overrides)
    return document


@pytest.fixture
def workspace(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """A git root with the real schemas and validator, and a throwaway CanonRec repo."""
    for rel in (field_completion_runtime.DETERMINATION_SCHEMA_REL, VALIDATOR_REL, simulation_evidence.SCHEMA_REL):
        target = tmp_path / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes((REPO_ROOT / rel).read_bytes())
    canonrec = tmp_path / core.CANONREC_REL
    _write(canonrec / VESSEL_REL, _vessel())
    _write(canonrec / CLASS_REL, {"entity_id": "cls_test", "entity_kind": "ship_class", "name": "Test",
                                  "aliases": [], "certainty": "CANON", "doc_sources": ["test:registry"]})
    _git(canonrec, "init", "-q", "-b", "main")
    _git(canonrec, "add", ".")
    _git(canonrec, *COMMIT, "seed")
    _git(tmp_path, "init", "-q", "-b", "main")
    (tmp_path / ".gitignore").write_text("GUMAS_SIM_2.5/\n", encoding="utf-8")
    _git(tmp_path, "add", ".")
    _git(tmp_path, *COMMIT, "baseline")
    baselines = [
        {"repository": "root", "path": ".", "commit_sha": "a" * 40, "authority_role": "control_plane"},
        {"repository": "CanonRec", "path": core.CANONREC_REL.as_posix(),
         "commit_sha": _git(canonrec, "rev-parse", "HEAD"), "authority_role": "canon"},
    ]
    monkeypatch.setattr(field_completion, "repository_baselines", lambda _root: baselines)
    return tmp_path


def _commit_run(root: Path, document: dict[str, object] | None = None) -> None:
    """Write and commit the run artifact."""
    head = _git(root / core.CANONREC_REL, "rev-parse", "HEAD")
    _write(root / RUN_REL, document or _run(root, head))
    _git(root, "add", RUN_REL)
    _git(root, *COMMIT, "run")


def _raises(code: str, workspace: Path, *, artifact: str = RUN_REL, target: str = VESSEL_REL) -> None:
    """Expect field_context to fail closed with ``code``."""
    with pytest.raises(ACEError) as caught:
        simulation_evidence.field_context(workspace, artifact, target)
    _expect(caught.value.code == code, f"expected {code}, got {caught.value.code}: {caught.value}")


def test_committed_run_becomes_the_cited_source(workspace: Path) -> None:
    """A verified run yields a commit-ready revision that cites the run and its provenance."""
    _commit_run(workspace)
    query = simulation_evidence.compile_simulation_field_query("Fill the vessel class", RUN_REL, VESSEL_REL,
                                                               root=workspace)
    receipt = field_completion_runtime.resolve_field_completion_query(query, workspace / "packet", root=workspace)

    _expect(receipt["materialization"]["status"] == "commit_ready", "run should yield a commit-ready packet")
    candidate = json.loads((workspace / "packet/candidate_record.json").read_text(encoding="utf-8"))
    _expect(candidate["class_id"] == "cls_test", "class_id should come from the run")
    _expect(candidate["undetermined"] == ["Commanding officer"], "the run resolves the ship-class unknown")
    entry = candidate["ace_field_revisions"][-1]
    commit = _git(workspace, "log", "-1", "--format=%H", "--", RUN_REL)
    _expect(entry["source_refs"][0].startswith(f"ORIONCORE:{RUN_REL}@{commit}#sha256="), "source cites run commit")
    _expect("run.fleet.0001" in entry["basis"] and "seed 808" in entry["basis"], "basis carries provenance")


def test_uncommitted_or_edited_runs_are_refused(workspace: Path) -> None:
    """Only a committed artifact with no local edits can be a source."""
    head = _git(workspace / core.CANONREC_REL, "rev-parse", "HEAD")
    _write(workspace / RUN_REL, _run(workspace, head))
    _raises("input_validation_failed", workspace)
    _commit_run(workspace)
    (workspace / RUN_REL).write_text("{}", encoding="utf-8")
    _raises("input_validation_failed", workspace)


def test_symlinked_artifacts_are_refused(workspace: Path) -> None:
    """Git tracks a link's target text, so a linked file or folder is not a committed artifact."""
    _commit_run(workspace)
    run = workspace / RUN_REL
    linked_dir = run.parent.with_name("linked_run")
    linked_dir.symlink_to(run.parent, target_is_directory=True)
    linked_file = run.with_name("linked.json")
    linked_file.symlink_to(run.name)
    _git(workspace, "add", ".")
    _git(workspace, *COMMIT, "links")
    for path in (linked_dir / run.name, linked_file):
        _raises("input_validation_failed", workspace, artifact=path.relative_to(workspace).as_posix())


def test_artifacts_outside_reports_simulation_are_refused(workspace: Path) -> None:
    """A run artifact must live under reports/simulation."""
    _raises("input_validation_failed", workspace, artifact="catalog/session_state.json")
    _raises("input_validation_failed", workspace, artifact="reports/simulation/../../x.json")


@pytest.mark.parametrize(
    ("section", "key", "value"),
    [
        ("provenance", "deterministic", False),
        ("state_classification", "substitutes_for_real_world_review", True),
        ("state_classification", "data_treatment", "reference_data"),
    ],
)
def test_runs_that_break_the_classification_contract_are_refused(
    workspace: Path, section: str, key: str, value: object
) -> None:
    """Nondeterministic, substituting or non-first-class runs cannot be sources."""
    document = _run(workspace, _git(workspace / core.CANONREC_REL, "rev-parse", "HEAD"))
    altered = copy.deepcopy(document[section])
    altered[key] = value
    document[section] = altered
    _commit_run(workspace, document)
    _raises("input_validation_failed", workspace)


def test_unknown_commits_are_refused(workspace: Path) -> None:
    """The baseline and CanonRec commits must exist."""
    _commit_run(workspace, _run(workspace, "b" * 40))
    _raises("input_validation_failed", workspace)


def test_record_changed_after_the_run_needs_a_rerun(workspace: Path) -> None:
    """A run decided against an older record cannot fill the current one."""
    _commit_run(workspace)
    canonrec = workspace / core.CANONREC_REL
    _write(canonrec / VESSEL_REL, _vessel(doc_sources=["test:registry", "test:later"]))
    _git(canonrec, *COMMIT[:4], "commit", "-qam", "later edit")
    _raises("baseline_drift", workspace)


def test_run_without_a_determination_for_the_target_is_refused(workspace: Path) -> None:
    """The run must decide something about the requested record."""
    _commit_run(workspace)
    _raises("input_validation_failed", workspace, target="canon/L2/entities/mobile_assets/vessel_other.json")


def test_simulation_cannot_overwrite_canon_without_a_ruling(workspace: Path) -> None:
    """A run's value still goes through the conflict check."""
    canonrec = workspace / core.CANONREC_REL
    _write(canonrec / VESSEL_REL, _vessel(class_id="cls_other", undetermined=["Ship class"]))
    _git(canonrec, *COMMIT[:4], "commit", "-qam", "class set")
    _commit_run(workspace)
    query = simulation_evidence.compile_simulation_field_query("Fill the vessel class", RUN_REL, VESSEL_REL,
                                                               root=workspace)
    receipt = field_completion_runtime.resolve_field_completion_query(query, workspace / "conflict", root=workspace)
    _expect(receipt["status"] == "TRUE_CONFLICT", "a canonical value is not overwritten by a run")
