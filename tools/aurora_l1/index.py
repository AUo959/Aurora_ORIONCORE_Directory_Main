"""Index the committed CanonRec L1 sources that Aurora's L1 path reads."""

# Aurora's own record (canon/AURORA.md, layer ALL) is read first: it names the
# staff registry's aurora_core node as Aurora's L1 seat. Three source kinds are
# then read under canon/L1: character records
# (characters/*.md front matter), station definitions (station/*.md front
# matter with an entity_id), and the staff registry's technical nodes, which
# is where that seat (aurora_core) is recorded. Nothing here writes to
# CanonRec. A certainty is reported only when the record carries one;
# untagged sources say so in certainty_basis instead.

from __future__ import annotations

import hashlib
import json
import re
import unicodedata
from dataclasses import dataclass, field, replace
from pathlib import Path
from typing import Any, Iterable

AURORA_RECORD_REL = Path("canon/AURORA.md")
CHARACTERS_REL = Path("canon/L1/characters")
STATION_REL = Path("canon/L1/station")
STAFF_REGISTRY_REL = STATION_REL / "ORION_STATION_CANONICAL_STAFF_REGISTRY.json"
NODE_REF_PREFIX = "ORION.STAFF_REGISTRY.technical_nodes."
UNTAGGED_BASIS = "untagged; committed under canon/L1 (whether untagged L1 counts as CANON is an owner ruling)"

_SCALAR = re.compile(r'^([a-z][a-z0-9_]*):\s*"?(.*?)"?\s*$')
_LIST_ITEM = re.compile(r'^\s+-\s*"?(.*?)"?\s*$')
_PAREN = re.compile(r"^(.*?)\s*\((.*?)\)\s*$")


def normalize(value: str) -> str:
    """Return a case- and punctuation-insensitive matching key."""
    value = unicodedata.normalize("NFKD", value)
    value = "".join(ch for ch in value if not unicodedata.combining(ch)).casefold()
    return re.sub(r"[^a-z0-9]+", "", value)


@dataclass(frozen=True)
class L1Entry:
    """Describe one L1 referent and the committed source it came from."""

    ref: str
    kind: str
    display_name: str
    source_path: str
    source_sha256: str
    certainty: str | None
    certainty_basis: str
    facts: dict[str, Any] = field(default_factory=dict)
    names: frozenset[str] = frozenset()


def _sha256(path: Path) -> str:
    """Return the SHA-256 of a file's bytes."""
    return hashlib.sha256(path.read_bytes()).hexdigest()


def front_matter(text: str) -> list[str]:
    """Return the YAML front-matter lines of a markdown record."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return []
    for index, line in enumerate(lines[1:], start=1):
        if line.strip() == "---":
            return lines[1:index]
    return []


def parse_front_matter(lines: Iterable[str]) -> tuple[dict[str, str], list[str]]:
    """Return top-level scalars and the ``aliases`` list from front matter."""
    scalars: dict[str, str] = {}
    aliases: list[str] = []
    current_list = None
    for line in lines:
        item = _LIST_ITEM.match(line)
        if item and current_list == "aliases":
            aliases.append(item.group(1))
            continue
        match = _SCALAR.match(line)
        if match:
            current_list = match.group(1) if not match.group(2) else None
            scalars[match.group(1)] = match.group(2)
    return scalars, aliases


def heading_names(text: str) -> list[str]:
    """Return the first markdown H1 and its short form before an em dash."""
    for line in text.splitlines():
        if line.startswith("# "):
            title = line[2:].strip()
            return [title, title.split(" \u2014 ")[0].strip()]
    return []


def _certainty(value: str | None) -> tuple[str | None, str]:
    """Return a record certainty and the basis for it."""
    if value:
        return value, "record certainty field"
    return None, UNTAGGED_BASIS


def _record_entry(path: Path, canonrec: Path, kind: str) -> L1Entry | None:
    """Return the entry for one front-matter record, or None when it has no id."""
    text = path.read_text(encoding="utf-8")
    scalars, aliases = parse_front_matter(front_matter(text))
    ref = scalars.get("entity_id")
    if not ref:
        return None
    titles = heading_names(text)
    names = {scalars.get("name", ""), scalars.get("display_name", ""), ref, *aliases, *titles}
    certainty, basis = _certainty(scalars.get("certainty"))
    facts = {key: scalars[key] for key in ("layer", "role", "status", "entity_type", "l1_seat") if scalars.get(key)}
    return L1Entry(
        ref=ref,
        kind=kind,
        display_name=_display_name(scalars, titles, ref),
        source_path=path.relative_to(canonrec).as_posix(),
        source_sha256=_sha256(path),
        certainty=certainty,
        certainty_basis=basis,
        facts=facts,
        names=_name_keys(names),
    )


def _display_name(scalars: dict[str, str], titles: list[str], ref: str) -> str:
    """Return the best display name: front matter first, then the H1, then the ref."""
    return scalars.get("display_name") or scalars.get("name") or (titles[0] if titles else ref)


def _name_keys(names: Iterable[str]) -> frozenset[str]:
    """Return the non-empty matching keys for a set of names."""
    keys = (normalize(name) for name in names if name)
    return frozenset(key for key in keys if key)


def _record_entries(canonrec: Path, folder: Path, kind: str) -> list[L1Entry]:
    """Return entries for every markdown record with an entity_id in a folder."""
    directory = canonrec / folder
    if not directory.is_dir():
        return []
    entries = (_record_entry(path, canonrec, kind) for path in sorted(directory.glob("*.md")))
    return [entry for entry in entries if entry is not None]


def _aurora_entry(canonrec: Path) -> list[L1Entry]:
    """Return the entry for Aurora's own all-layer record, when present."""
    path = canonrec / AURORA_RECORD_REL
    entry = _record_entry(path, canonrec, "all_layer_identity") if path.is_file() else None
    return [replace(entry, names=entry.names | node_names(entry.display_name, entry.ref))] if entry else []


def node_names(node: str, key: str) -> set[str]:
    """Return the matching keys for a technical node label such as ``Aurora (AU)``."""
    names = {node, key}
    match = _PAREN.match(node)
    if match:
        names.update({match.group(1), match.group(2)})
    return {normalize(name) for name in names if normalize(name)}


def _technical_nodes(canonrec: Path) -> list[L1Entry]:
    """Return entries for the staff registry's technical nodes."""
    path = canonrec / STAFF_REGISTRY_REL
    if not path.is_file():
        return []
    manifest = json.loads(path.read_text(encoding="utf-8")).get("orion_station_staff_manifest", {})
    digest = _sha256(path)
    certainty, basis = _certainty(manifest.get("certainty"))
    entries = []
    for key, node in sorted((manifest.get("technical_nodes") or {}).items()):
        label = str(node.get("node") or key)
        entries.append(
            L1Entry(
                ref=f"{NODE_REF_PREFIX}{key}",
                kind="technical_node",
                display_name=label,
                source_path=STAFF_REGISTRY_REL.as_posix(),
                source_sha256=digest,
                certainty=certainty,
                certainty_basis=f"{basis}; registry {manifest.get('version', 'unversioned')}",
                facts={name: node[name] for name in ("description", "type", "status", "layer") if name in node},
                names=frozenset(node_names(label, key)),
            )
        )
    return entries


def build_l1_index(canonrec: Path) -> list[L1Entry]:
    """Return every L1 referent Aurora's path can read, in a stable order."""
    return [
        *_aurora_entry(canonrec),
        *_record_entries(canonrec, CHARACTERS_REL, "character"),
        *_record_entries(canonrec, STATION_REL, "station_definition"),
        *_technical_nodes(canonrec),
    ]
