"""Read-only L1 boundary guard for ACE character retrieval (RULING-ACE-SCOPE-L1)."""

# ACE is not meant for L1: Orion Station personnel are Aurora's prerogative
# (CanonRec DRIFT_LOG, RULING-ACE-SCOPE-L1, 2026-12-10). This module never
# retrieves or materializes L1 records. It only recognises that a lookup names
# an L1 referent, so ACE can route it out of scope instead of reporting
# ``no_prior_record`` and inviting a duplicate L2 character (ORIONCORE #181).
from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any, Iterable, Mapping

from .core import CANONREC_REL, normalize_name, semantic_sha256

L1_CHARACTERS_REL = Path("canon/L1/characters")
L1_STAFF_REGISTRY_REL = Path("canon/L1/station/ORION_STATION_CANONICAL_STAFF_REGISTRY.json")
L1_NODE_REF_PREFIX = "ORION.STAFF_REGISTRY.technical_nodes."
AURORA_L1_PATH = "python3 tools/aurora_l1_resolve.py"
L1_SCOPE_RULING_REF = "CanonRec:DRIFT_LOG.md#RULING-ACE-SCOPE-L1"
L1_ENTITY_PREFIX = "orion.entity."
_SCALAR = re.compile(r'^(entity_id|name|display_name):\s*"?(.*?)"?\s*$')
_LIST_ITEM = re.compile(r'^\s+-\s*"?(.*?)"?\s*$')
_NODE_LABEL = re.compile(r"^(.*?)\s*\((.*?)\)\s*$")


def _front_matter(text: str) -> list[str]:
    """Return the YAML front-matter lines of a markdown record."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return []
    for index, line in enumerate(lines[1:], start=1):
        if line.strip() == "---":
            return lines[1:index]
    return []


def _scalar_fields(lines: Iterable[str]) -> dict[str, str]:
    """Return entity_id, name and display_name scalars from front matter."""
    fields: dict[str, str] = {}
    for line in lines:
        match = _SCALAR.match(line)
        if match:
            fields[match.group(1)] = match.group(2)
    return fields


def _aliases(lines: Iterable[str]) -> list[str]:
    """Return the items of the front-matter ``aliases:`` list."""
    aliases: list[str] = []
    in_aliases = False
    for line in lines:
        item = _LIST_ITEM.match(line)
        if in_aliases and item:
            aliases.append(item.group(1))
            continue
        in_aliases = line.startswith("aliases:")
    return aliases


def _record_names(lines: list[str]) -> tuple[str | None, set[str]]:
    """Return the entity id and every name/display_name/alias in front matter."""
    fields = _scalar_fields(lines)
    names = [fields.get("name", ""), fields.get("display_name", ""), *_aliases(lines)]
    return fields.get("entity_id"), {normalize_name(name) for name in names if name.strip()}


def _character_names(root: Path) -> list[tuple[str, set[str]]]:
    """Return (entity id, names) for every L1 character record."""
    folder = root / CANONREC_REL / L1_CHARACTERS_REL
    if not folder.is_dir():
        return []
    texts = (path.read_text(encoding="utf-8") for path in sorted(folder.glob("*.md")))
    records = (_record_names(_front_matter(text)) for text in texts)
    return [(entity_id, names) for entity_id, names in records if entity_id]


def _node_label_names(label: str, key: str) -> set[str]:
    """Return names for a technical node label such as ``Aurora (AU)``."""
    names = {label, key}
    match = _NODE_LABEL.match(label)
    if match:
        names.update(match.groups())
    return {normalize_name(name) for name in names}


def _technical_node_names(root: Path) -> list[tuple[str, set[str]]]:
    """Return (ref, names) for the staff registry's L1 technical nodes, Aurora among them."""
    path = root / CANONREC_REL / L1_STAFF_REGISTRY_REL
    if not path.is_file():
        return []
    manifest = json.loads(path.read_text(encoding="utf-8")).get("orion_station_staff_manifest", {})
    nodes = manifest.get("technical_nodes") or {}
    return [
        (f"{L1_NODE_REF_PREFIX}{key}", _node_label_names(str(node.get("node") or key), key))
        for key, node in sorted(nodes.items())
    ]


def l1_name_index(root: Path) -> dict[str, list[str]]:
    """Map each normalized L1 name or alias to the L1 refs that carry it."""
    index: dict[str, set[str]] = {}
    for ref, names in [*_character_names(root), *_technical_node_names(root)]:
        for name in names - {""}:
            index.setdefault(name, set()).add(ref)
    return {name: sorted(ids) for name, ids in index.items()}


def l1_boundary_matches(subject_ref: str | None, name_anchors: set[str], root: Path) -> list[str]:
    """Return the L1 entity ids a lookup names, by ORION.ENTITY ref or by name/alias."""
    matches: set[str] = set()
    if _is_l1_ref(subject_ref):
        matches.add(str(subject_ref))
    index = l1_name_index(root) if name_anchors else {}
    for name in name_anchors:
        matches.update(index.get(name, []))
    return sorted(matches)


L1_CONTEXT_MARKER = "L1:explicit-layer-context"


def _sourced_name_anchors(context: Mapping[str, Any]) -> set[str]:
    """Return normalized sourced_name.name and sourced_name.aliases values."""
    sourced = context.get("sourced_name")
    if not isinstance(sourced, Mapping):
        return set()
    raw = [sourced.get("name"), *(sourced.get("aliases") or [])]
    return {normalize_name(item) for item in raw if isinstance(item, str) and item.strip()}


def _explicit_l1_layer(context: Mapping[str, Any]) -> bool:
    """Return whether the caller explicitly scoped the lookup to L1."""
    layers = context.get("layers")
    return isinstance(layers, list) and "L1" in layers


def l1_matches_for_context(
    context: Mapping[str, Any], subject_ref: str | None, name_anchors: set[str], root: Path
) -> list[str]:
    """Return L1 matches from refs, names, sourced names and explicit L1 layer context."""
    matches = l1_boundary_matches(subject_ref, name_anchors | _sourced_name_anchors(context), root)
    if not matches and _explicit_l1_layer(context):
        return [L1_CONTEXT_MARKER]
    return matches


def l1_out_of_scope_outcome(query_id: str, l1_matches: list[str]) -> tuple[str, dict[str, Any], dict[str, Any]]:
    """Return the summary, blocker and semantic answer for an L1 referent."""
    summary = (
        "The lookup names Orion Station (L1) personnel. L1 is outside ACE's scope by design and "
        "is Aurora's prerogative; ACE neither retrieved nor will generate this person."
    )
    blocker = {
        "blocker_id": f"ace.blocker.character.l1-out-of-scope.{semantic_sha256([query_id, l1_matches])[:12]}",
        "kind": "out_of_scope_layer",
        "capability_ref": None,
        "reason": (
            f"Lookup matches L1 referent(s) {', '.join(l1_matches)}; "
            f"per {L1_SCOPE_RULING_REF} ACE does not own L1."
        ),
        "recovery_action": (
            f"Route this subject to Aurora's L1 path (`{AURORA_L1_PATH} <name or ref>`). "
            "Do not compile the ACE character completion flow."
        ),
    }
    return summary, blocker, {"out_of_scope_layer": "L1", "l1_referents": l1_matches}


Outcome = tuple[str, dict[str, Any], dict[str, Any]]


def _cross_layer_outcome(query_id: str, l1_matches: list[str], l2_ids: list[str]) -> Outcome:
    """Return the outcome for a name that matches both an L1 person and L2 characters."""
    summary = (
        "The lookup name matches both Orion Station (L1) personnel and L2 characters; ACE does not "
        "pick a layer for an ambiguous name."
    )
    blocker = {
        "blocker_id": (
            f"ace.blocker.character.cross-layer-ambiguous.{semantic_sha256([query_id, l1_matches, l2_ids])[:12]}"
        ),
        "kind": "semantic_coverage_incomplete",
        "capability_ref": None,
        "reason": f"Name matches L1 referent(s) {', '.join(l1_matches)} and L2 character(s) {', '.join(l2_ids)}.",
        "recovery_action": (
            "Give an explicit L2 canonical id to retrieve the L2 character, or route the L1 person to Aurora."
        ),
    }
    return summary, blocker, {"cross_layer_candidates": {"L1": l1_matches, "L2": l2_ids}}


def _is_l1_ref(ref: str | None) -> bool:
    """Return whether a subject ref names an L1 ORION.ENTITY record or staff registry node."""
    folded = str(ref or "").casefold()
    return folded.startswith(L1_ENTITY_PREFIX) or folded.startswith(L1_NODE_REF_PREFIX.casefold())


def _has_id_match(direct: list[dict[str, Any]]) -> bool:
    """Return whether any L2 candidate matched on an explicit canonical id."""
    return any(item["match"]["canonical_id"] for item in direct)


def l1_precheck(query_id: str, discovery: dict[str, Any]) -> Outcome | None:
    """Return the L1 boundary outcome, if any, before ACE selects an L2 candidate."""
    l1_matches = list(discovery["l1_boundary_matches"])
    if not l1_matches:
        return None
    direct = list(discovery["direct_candidates"])
    if _is_l1_ref(discovery["subject_ref"]) or not direct:
        return l1_out_of_scope_outcome(query_id, l1_matches)
    if _has_id_match(direct):
        return None
    return _cross_layer_outcome(query_id, l1_matches, [str(item["canonical_id"]) for item in direct])
