"""A seeded simulation run settles open fields from canon-admissible options and writes a citable artifact."""

from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
TOOLS = REPO_ROOT / "tools"
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

from ace import core, field_completion, field_completion_runtime, simulation_evidence  # noqa: E402
from ace import simulation_field_producer as producer  # noqa: E402
import aurora_ace_field_sim  # noqa: E402
from ace.core import ACEError  # noqa: E402
from ace.generic_entity import VALIDATOR_REL  # noqa: E402
from ace.materialize import _git  # noqa: E402

OPEN_REL = "canon/L2/entities/mobile_assets/vessel_open.json"
SET_REL = "canon/L2/entities/mobile_assets/vessel_set.json"
SPECIES_REL = "canon/L2/entities/species/species_test.json"
COMMIT = ("-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "-m")
WHEN = "2026-12-21T06:00:00Z"


def _expect(condition: bool, message: str) -> None:
    """Fail the test with ``message`` unless ``condition`` holds."""
    if not condition:
        pytest.fail(message)


def _write(path: Path, payload: object) -> None:
    """Write ``payload`` as indented JSON, creating parents."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")


def _ship_class(entity_id: str, bindings: list[str], **extra: object) -> dict[str, object]:
    """Return a ship class record."""
    record: dict[str, object] = {
        "entity_id": entity_id,
        "entity_kind": "ship_class",
        "class_id": f"CLASS-{entity_id.upper()}-01",
        "name": entity_id,
        "aliases": [],
        "certainty": "CANON",
        "status": "active",
        "faction_bindings": bindings,
        "doc_sources": ["test:registry"],
    }
    record.update(extra)
    return record


def _vessel(entity_id: str, cls: str | None, **extra: object) -> dict[str, object]:
    """Return a Union vessel record, with its class or open."""
    record: dict[str, object] = {
        "entity_id": entity_id,
        "entity_kind": "mobile_asset",
        "name": f"G.U.S. {entity_id}",
        "aliases": [],
        "certainty": "CANON",
        "allegiance": "galactic_union",
        "class_id": None if cls is None else f"CLASS-{cls.upper()}-01",
        "class_entity_id": cls,
        "doc_sources": ["test:registry"],
    }
    record.update(extra)
    return record


def _seed_canon(canonrec: Path) -> None:
    """Write classes and vessels: two Union classes, one foreign, one retired."""
    classes = canonrec / "canon/L2/entities/ship_classes"
    _write(classes / "cls_alpha.json", _ship_class("cls_alpha", ["galactic_union"]))
    _write(classes / "cls_beta.json", _ship_class("cls_beta", ["galactic_union"]))
    _write(classes / "cls_raider.json", _ship_class("cls_raider", ["outer_colonies"]))
    _write(classes / "cls_old.json", _ship_class("cls_old", ["galactic_union"], status="retired"))
    _write(canonrec / OPEN_REL, _vessel("vessel_open", None, class_open_item="Class unknown.",
                                       undetermined=["Ship class", "Home port"]))
    _write(canonrec / SET_REL, _vessel("vessel_set", "cls_alpha"))
    _write(canonrec / SPECIES_REL, {"entity_id": "species_test", "entity_kind": "species", "name": "Test",
                                    "aliases": [], "certainty": "CANON", "nature": None})


@pytest.fixture
def workspace(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """A git root with the real schemas and validator, and a throwaway CanonRec repo."""
    rels = (field_completion_runtime.DETERMINATION_SCHEMA_REL, VALIDATOR_REL, simulation_evidence.SCHEMA_REL,
            producer.ASSIGNMENT_SCHEMA_REL)
    for rel in rels:
        target = tmp_path / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes((REPO_ROOT / rel).read_bytes())
    canonrec = tmp_path / core.CANONREC_REL
    _seed_canon(canonrec)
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


def _assignment(*fields: tuple[str, str]) -> dict[str, object]:
    """Return an assignment for the named fields."""
    pairs = fields or ((OPEN_REL, "class_id"),)
    return {
        "assignment_id": "fleet-class-gaps",
        "authority_ref": "operator:test-assignment",
        "target_layer": "L2",
        "scenario_id": "fleet_registry_v1",
        "fields": [{"target_ref": ref, "field": field} for ref, field in pairs],
    }


def _produce(root: Path, seed: int = 808, *fields: tuple[str, str]) -> dict[str, object]:
    """Run the producer with a fixed clock."""
    return producer.produce(root, _assignment(*fields), seed, "ORION.ROLE.PILOT", executed_at=WHEN)


def test_run_settles_an_open_class_from_admissible_options(workspace: Path) -> None:
    """The class comes from the Union's active canon classes, never a foreign or retired one."""
    result = _produce(workspace)
    rows = {row["field"]: row for row in result["determinations"]}
    _expect(set(rows) == {"class_id", "class_entity_id"}, f"unexpected fields: {sorted(rows)}")
    _expect(rows["class_entity_id"]["value"] in {"cls_alpha", "cls_beta"}, "class must be Union and active")
    _expect(rows["class_id"]["value"] == f"CLASS-{rows['class_entity_id']['value'].upper()}-01", "ids agree")
    _expect(rows["class_id"]["resolves_undetermined"] == ["Ship class"], "the class unknown is resolved")
    _expect(rows["class_id"]["retires_fields"] == ["class_open_item"], "the open-item note is retired")
    _expect("cls_alpha=2" in rows["class_id"]["basis"] and "cls_beta=1" in rows["class_id"]["basis"],
            "basis shows the census weights")
    artifact = json.loads((workspace / result["artifact_ref"]).read_text(encoding="utf-8"))
    _expect(artifact["provenance"]["seed"] == 808 and artifact["provenance"]["deterministic"], "provenance")
    _expect(result["artifact_ref"].startswith("reports/simulation/fleet_registry_v1__2026-12-21/"), "location")


def test_same_inputs_replay_the_same_answer(workspace: Path) -> None:
    """A replay with the same seed and commits decides the same way."""
    first = producer.plan(workspace, _assignment(), 808)
    second = producer.plan(workspace, _assignment(), 808)
    _expect(first == second, "plan must be deterministic")
    picks = {producer.plan(workspace, _assignment(), seed)["determinations"][0]["value"] for seed in range(40)}
    _expect(picks == {"CLASS-CLS_ALPHA-01", "CLASS-CLS_BETA-01"}, f"both admissible classes occur: {picks}")


def test_unsettled_fields_are_reported_not_invented(workspace: Path) -> None:
    """Set fields, fields with no resolver and missing records stay unresolved."""
    missing = "canon/L2/entities/mobile_assets/vessel_none.json"
    result = producer.plan(workspace, _assignment((SET_REL, "class_id"), (SPECIES_REL, "nature"),
                                                  (missing, "class_id")), 808)
    _expect(result["determinations"] == [], "nothing should be determined")
    reasons = [row["reason"] for row in result["unresolved"]]
    _expect("class_id already holds a value" in reasons, "set field reported")
    _expect("no simulation resolver for species.nature" in reasons, "missing resolver reported")
    _expect("the target record does not exist in CanonRec" in reasons, "missing record reported")


def test_a_run_with_nothing_settled_writes_no_artifact(workspace: Path) -> None:
    """No determinations means no artifact."""
    result = _produce(workspace, 808, (SPECIES_REL, "nature"))
    _expect(result["artifact_ref"] is None, "no artifact expected")
    _expect(not (workspace / "reports/simulation").exists(), "nothing written")


def test_no_admissible_class_is_unresolved(workspace: Path) -> None:
    """A vessel whose allegiance binds no class stays open."""
    canonrec = workspace / core.CANONREC_REL
    _write(canonrec / OPEN_REL, _vessel("vessel_open", None, allegiance="velar_imperium"))
    _git(canonrec, "add", ".")
    _git(canonrec, *COMMIT, "velar")
    result = producer.plan(workspace, _assignment(), 808)
    _expect(result["unresolved"][0]["reason"] == "no active CANON ship class is bound to velar_imperium", "reason")


def test_a_class_the_record_already_names_is_kept(workspace: Path) -> None:
    """An existing class_entity_id fixes the class; one outside the admissible set is reported."""
    canonrec = workspace / core.CANONREC_REL
    for named in ("cls_alpha", "cls_beta"):
        _write(canonrec / OPEN_REL, _vessel("vessel_open", None, class_entity_id=named))
        record = json.loads((canonrec / OPEN_REL).read_text(encoding="utf-8"))
        for seed in range(8):
            rows = producer.resolve_vessel_class(canonrec, record, producer.DrawKey(seed, "s", OPEN_REL, "class_id"))
            _expect([r["value"] for r in rows] == [f"CLASS-{named.upper()}-01"], f"{named} seed {seed}: {rows}")
    record["class_entity_id"] = "cls_raider"
    outcome = producer.resolve_vessel_class(canonrec, record, producer.DrawKey(1, "s", OPEN_REL, "class_id"))
    _expect(isinstance(outcome, str) and "cls_raider" in outcome, str(outcome))


@pytest.mark.parametrize("rel", [SET_REL, "canon/L2/entities/ship_classes/cls_new.json"])
def test_uncommitted_draw_inputs_are_refused(workspace: Path, rel: str) -> None:
    """The draw reads every class and vessel, so an edit or a new file there blocks the run."""
    _write(workspace / core.CANONREC_REL / rel, _ship_class("cls_new", ["galactic_union"]))
    with pytest.raises(ACEError, match="uncommitted"):
        _produce(workspace)


def test_uncommitted_targets_and_repeat_artifacts_are_refused(workspace: Path) -> None:
    """The run decides only against committed canon and never overwrites an artifact."""
    _produce(workspace)
    with pytest.raises(ACEError):
        _produce(workspace)
    (workspace / core.CANONREC_REL / OPEN_REL).write_text("{}", encoding="utf-8")
    with pytest.raises(ACEError):
        _produce(workspace, 9)


def test_committed_artifact_feeds_field_completion(workspace: Path) -> None:
    """The producer's artifact, once committed, yields a commit-ready revision."""
    result = _produce(workspace)
    _git(workspace, "add", result["artifact_ref"])
    _git(workspace, *COMMIT, "run")
    query = simulation_evidence.compile_simulation_field_query("Settle the vessel class", result["artifact_ref"],
                                                               OPEN_REL, root=workspace)
    receipt = field_completion_runtime.resolve_field_completion_query(query, workspace / "packet", root=workspace)
    _expect(receipt["materialization"]["status"] == "commit_ready", f"not commit-ready: {receipt}")
    candidate = json.loads((workspace / "packet/candidate_record.json").read_text(encoding="utf-8"))
    _expect(candidate["class_entity_id"] in {"cls_alpha", "cls_beta"}, "class entity filled")
    _expect("class_open_item" not in candidate, "open-item note removed")
    _expect(candidate["undetermined"] == ["Home port"], "class unknown resolved")


@pytest.mark.parametrize("layer", ["L1", "L3"])
def test_assignments_outside_l2_are_refused(workspace: Path, layer: str) -> None:
    """Only L2 assignments are accepted."""
    path = workspace / "assignment.json"
    _write(path, {**_assignment(), "target_layer": layer})
    with pytest.raises(ACEError):
        producer.load_assignment(workspace, path)


def test_run_refuses_inside_an_agent_session(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """The run command is operator-only."""
    path = tmp_path / "assignment.json"
    _write(path, _assignment())
    monkeypatch.setenv("CLAUDECODE", "1")
    code = aurora_ace_field_sim.main(
        ["run", "--assignment", str(path), "--seed", "808", "--operator", "ORION.ROLE.PILOT"]
    )
    _expect(code == 2, f"expected refusal, got {code}")
    _expect("operator-only" in capsys.readouterr().err, "refusal names the reason")
