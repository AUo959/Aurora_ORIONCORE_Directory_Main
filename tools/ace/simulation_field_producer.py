"""Run a bounded simulation that settles open fields and write its determinations."""

# ACE v0.15 accepts a committed simulation run as the cited source for an open
# field (tools/ace/simulation_evidence.py). This module is the producer on the
# other side: given an operator's assignment, it runs a deterministic, seeded
# step for each named field and writes the determination artifact that the
# verifier reads.
#
# The step never invents a value. Each field has a resolver that draws only
# from canon-admissible options, and a field with no resolver, no options, or
# a value already set is reported as unresolved instead of filled. The only
# resolver today is a vessel's class: the options are the active CANON ship
# classes bound to the vessel's allegiance, weighted by how many canon vessels
# of that allegiance already fly each class (a fleet census, plus one so every
# admissible class can occur). The draw is a function of the seed, scenario,
# record and field, so a replay with the same inputs gives the same answer.
#
# The producer writes the artifact and stops. The operator commits it, and
# only then can `aurora_ace_field.py from-simulation` cite it.

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable, Mapping

from .core import CANONREC_REL, ACEError, semantic_sha256, validate_json_schema, write_json
from .field_completion import safe_target
from .materialize import _git
from .simulation_evidence import SCHEMA_REL as DETERMINATION_SCHEMA_REL
from .simulation_evidence import SIMULATION_ROOT

TOOL = "tools/aurora_ace_field_sim.py"
TOOL_VERSION = "1.0.0"
ASSIGNMENT_SCHEMA_REL = Path("catalog/schemas/aurora_ace_simulation_field_assignment.schema.json")
SHIP_CLASS_ROOT = Path("canon/L2/entities/ship_classes")
VESSEL_ROOT = Path("canon/L2/entities/mobile_assets")
CLASSIFICATION = {
    "canon_status": "current_canon",
    "layer": "L2",
    "execution_mode": "not_applicable",
    "evidence_authority": "operational_simulation_evidence",
    "data_treatment": "first_class_operational_data",
    "real_world_interaction": False,
    "independent_external_assurance": False,
    "substitutes_for_real_world_review": False,
}
_INVALID = "input_validation_failed"


@dataclass(frozen=True)
class Unresolved:
    """A field the run could not settle, with the reason."""

    target_ref: str
    field: str
    reason: str


@dataclass(frozen=True)
class DrawKey:
    """The inputs that fix one deterministic draw."""

    seed: int | str
    scenario_id: str
    target_ref: str
    field: str

    def fraction(self) -> float:
        """Return a replayable number in [0, 1) for this draw."""
        text = f"{self.seed}|{self.scenario_id}|{self.target_ref}|{self.field}"
        digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
        return int(digest[:16], 16) / float(1 << 64)

    def label(self) -> str:
        """Return a short fingerprint of the draw inputs."""
        return semantic_sha256([str(self.seed), self.scenario_id, self.target_ref, self.field])[:16]


def _load_json(path: Path) -> Any:
    """Read one JSON file."""
    return json.loads(path.read_text(encoding="utf-8"))


def _records(canonrec: Path, folder: Path) -> list[dict[str, Any]]:
    """Return the JSON records in one CanonRec folder, sorted by path."""
    rows = []
    for path in sorted((canonrec / folder).glob("*.json")):
        row = _load_json(path)
        if isinstance(row, dict):
            rows.append(row)
    return rows


def _is_open(record: Mapping[str, Any], field: str) -> bool:
    """Return True when the record leaves ``field`` unset."""
    return record.get(field) is None


def _admissible_classes(canonrec: Path, allegiance: str) -> list[dict[str, Any]]:
    """Return active CANON ship classes bound to ``allegiance``."""
    rows = []
    for row in _records(canonrec, SHIP_CLASS_ROOT):
        bound = allegiance in (row.get("faction_bindings") or [])
        usable = row.get("certainty") == "CANON" and row.get("status") == "active"
        if bound and usable and isinstance(row.get("class_id"), str):
            rows.append(row)
    return sorted(rows, key=lambda row: row["entity_id"])


def _census(canonrec: Path, allegiance: str) -> dict[str, int]:
    """Count canon vessels of ``allegiance`` by class entity."""
    counts: dict[str, int] = {}
    for row in _records(canonrec, VESSEL_ROOT):
        cls = row.get("class_entity_id")
        if row.get("allegiance") == allegiance and isinstance(cls, str):
            counts[cls] = counts.get(cls, 0) + 1
    return counts


def _weighted_pick(options: list[tuple[dict[str, Any], int]], fraction: float) -> dict[str, Any]:
    """Pick from ``options`` by cumulative weight at ``fraction``."""
    point = fraction * sum(weight for _, weight in options)
    running = 0
    for row, weight in options:
        running += weight
        if point < running:
            return row
    return options[-1][0]


def _class_undetermined(record: Mapping[str, Any]) -> list[str]:
    """Return the record's undetermined items that name its class."""
    items = record.get("undetermined")
    if not isinstance(items, list):
        return []
    return [item for item in items if isinstance(item, str) and "class" in item.lower()]


def _class_basis(allegiance: str, options: list[tuple[dict[str, Any], int]], key: DrawKey, chosen: str) -> str:
    """Explain the admissible set, the weights and the draw."""
    listing = ", ".join(f"{row['entity_id']}={weight}" for row, weight in options)
    return (
        f"Fleet census draw over the {len(options)} active CANON ship classes bound to {allegiance}, "
        f"each weighted 1 + the canon {allegiance} vessels already of that class ({listing}). "
        f"Draw {key.label()} selected {chosen}."
    )


def _class_options(
    canonrec: Path, record: Mapping[str, Any], allegiance: str
) -> list[tuple[dict[str, Any], int]] | str:
    """Return the weighted classes the vessel may take, or say why there are none."""
    classes = _admissible_classes(canonrec, allegiance)
    if not classes:
        return f"no active CANON ship class is bound to {allegiance}"
    named = record.get("class_entity_id")
    if named is not None:
        classes = [row for row in classes if row["entity_id"] == named]
    if not classes:
        return f"the vessel already names {named}, which is not an active CANON ship class bound to {allegiance}"
    census = _census(canonrec, allegiance)
    return [(row, 1 + census.get(row["entity_id"], 0)) for row in classes]


def resolve_vessel_class(canonrec: Path, record: Mapping[str, Any], key: DrawKey) -> list[dict[str, Any]] | str:
    """Settle an open vessel class from the admissible classes, or say why not."""
    if not _is_open(record, "class_id"):
        return "class_id already holds a value"
    allegiance = record.get("allegiance")
    if not isinstance(allegiance, str):
        return "the vessel has no allegiance to bind a class to"
    options = _class_options(canonrec, record, allegiance)
    if isinstance(options, str):
        return options
    chosen = _weighted_pick(options, key.fraction())
    if _is_open(record, "class_entity_id"):
        basis = _class_basis(allegiance, options, key, chosen["entity_id"])
    else:
        basis = f"The record already names {chosen['entity_id']}, an active CANON ship class bound to {allegiance}."
    class_row = {"field": "class_id", "value": chosen["class_id"], "basis": basis}
    undetermined = _class_undetermined(record)
    if undetermined:
        class_row["resolves_undetermined"] = undetermined
    if "class_open_item" in record:
        class_row["retires_fields"] = ["class_open_item"]
    rows = [class_row]
    if _is_open(record, "class_entity_id"):
        rows.append({"field": "class_entity_id", "value": chosen["entity_id"], "basis": basis})
    return rows


Resolver = Callable[[Path, Mapping[str, Any], DrawKey], "list[dict[str, Any]] | str"]
RESOLVERS: dict[tuple[str, str], Resolver] = {("mobile_asset", "class_id"): resolve_vessel_class}


def load_assignment(root: Path, path: Path) -> dict[str, Any]:
    """Read and validate an operator's assignment file."""
    report = validate_json_schema(path, root / ASSIGNMENT_SCHEMA_REL, root=root)
    if not report.get("ok"):
        details = "; ".join(
            f"{'/'.join(map(str, e['path'])) or '<root>'}: {e['message']}" for e in report.get("errors", [])
        )
        raise ACEError(f"simulation assignment fails its contract: {details}", code=_INVALID)
    assignment = _load_json(path)
    pairs = [(row["target_ref"], row["field"]) for row in assignment["fields"]]
    if len(set(pairs)) != len(pairs):
        raise ACEError("the assignment names a field more than once", code=_INVALID)
    return assignment


def _target_record(canonrec: Path, target_ref: str) -> dict[str, Any] | None:
    """Return the committed target record, or None when it is missing."""
    rel = safe_target(target_ref)
    path = canonrec / rel
    return _load_json(path) if path.is_file() else None


def _require_clean(canonrec: Path, assignment: Mapping[str, Any]) -> None:
    """Refuse uncommitted CanonRec edits to the targets or to the classes and vessels the draw reads."""
    inputs = {SHIP_CLASS_ROOT.as_posix(), VESSEL_ROOT.as_posix()}
    refs = sorted({row["target_ref"] for row in assignment["fields"]} | inputs)
    dirty = _git(canonrec, "status", "--porcelain", "--", *refs, check=False)
    if dirty:
        raise ACEError(f"CanonRec targets or draw inputs have uncommitted changes: {dirty}", code=_INVALID)


def _settle(
    canonrec: Path, request: Mapping[str, str], seed: int | str, scenario: str
) -> list[dict[str, Any]] | Unresolved:
    """Run one field's resolver and tag its rows with the target."""
    target_ref, field = request["target_ref"], request["field"]
    record = _target_record(canonrec, target_ref)
    if record is None:
        return Unresolved(target_ref, field, "the target record does not exist in CanonRec")
    resolver = RESOLVERS.get((str(record.get("entity_kind")), field))
    if resolver is None:
        return Unresolved(target_ref, field, f"no simulation resolver for {record.get('entity_kind')}.{field}")
    outcome = resolver(canonrec, record, DrawKey(seed, scenario, target_ref, field))
    if isinstance(outcome, str):
        return Unresolved(target_ref, field, outcome)
    return [{"target_ref": target_ref, **row} for row in outcome]


def plan(root: Path, assignment: Mapping[str, Any], seed: int | str) -> dict[str, Any]:
    """Run every assigned field's resolver without writing anything."""
    canonrec = root / CANONREC_REL
    determinations: list[dict[str, Any]] = []
    unresolved: list[dict[str, str]] = []
    for request in assignment["fields"]:
        outcome = _settle(canonrec, request, seed, assignment["scenario_id"])
        if isinstance(outcome, Unresolved):
            unresolved.append(outcome.__dict__)
        else:
            determinations.extend(outcome)
    return {"determinations": determinations, "unresolved": unresolved}


def _provenance(
    root: Path, assignment: Mapping[str, Any], seed: int | str, operator: str, executed_at: str
) -> dict[str, Any]:
    """Return the section 8 provenance block for this run."""
    baseline = _git(root, "rev-parse", "HEAD")
    canonrec = _git(root / CANONREC_REL, "rev-parse", "HEAD")
    digest = semantic_sha256([assignment, str(seed), baseline, canonrec])[:12]
    scenario = assignment["scenario_id"]
    return {
        "event_id": f"evt.{scenario}.{digest}",
        "run_id": f"run.{scenario}.{digest}",
        "scenario_id": scenario,
        "deterministic": True,
        "seed": seed,
        "baseline_commit": baseline,
        "canonrec_commit": canonrec,
        "tool": TOOL,
        "tool_version": TOOL_VERSION,
        "executed_at": executed_at,
        "operator": operator,
    }


def _artifact_rel(provenance: Mapping[str, Any]) -> Path:
    """Return where this run's artifact goes under reports/simulation."""
    day = provenance["executed_at"][:10]
    folder = f"{provenance['scenario_id']}__{day}"
    return SIMULATION_ROOT / folder / f"field_determinations__{provenance['run_id'].rsplit('.', 1)[-1]}.json"


def _write_checked(root: Path, rel: Path, document: Mapping[str, Any]) -> None:
    """Write the artifact and keep it only if it meets the determination contract."""
    path = root / rel
    if path.exists():
        raise ACEError(f"a run artifact already exists at {rel.as_posix()}", code=_INVALID)
    write_json(path, document)
    report = validate_json_schema(path, root / DETERMINATION_SCHEMA_REL, root=root)
    if not report.get("ok"):
        path.unlink()
        raise ACEError(f"the run produced an artifact that fails its contract: {report.get('errors')}", code=_INVALID)


def _now() -> str:
    """Return the current UTC time in RFC 3339 form."""
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def produce(
    root: Path,
    assignment: Mapping[str, Any],
    seed: int | str,
    operator: str,
    *,
    executed_at: str | None = None,
) -> dict[str, Any]:
    """Run the assignment and write its determination artifact when any field is settled."""
    if not isinstance(operator, str) or not operator.strip():
        raise ACEError("a simulation run needs a named operator", code=_INVALID)
    canonrec = root / CANONREC_REL
    _require_clean(canonrec, assignment)
    outcome = plan(root, assignment, seed)
    result: dict[str, Any] = {"artifact_ref": None, **outcome}
    if not outcome["determinations"]:
        return result
    provenance = _provenance(root, assignment, seed, operator.strip(), executed_at or _now())
    document = {
        "record_type": "ace_simulation_field_determination",
        "schema_version": "1.0.0",
        "state_classification": dict(CLASSIFICATION),
        "provenance": provenance,
        "authority_ref": assignment["authority_ref"],
        "determinations": outcome["determinations"],
    }
    rel = _artifact_rel(provenance)
    _write_checked(root, rel, document)
    result.update(artifact_ref=rel.as_posix(), run_id=provenance["run_id"])
    return result
