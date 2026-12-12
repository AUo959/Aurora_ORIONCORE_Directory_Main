"""Aurora's read-only L1 path resolves L1 referents with cited evidence (ORIONCORE #182)."""

from __future__ import annotations

import json
import subprocess  # nosec B404 -- fixed local Git argv for a temporary repository.
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
TOOLS = REPO_ROOT / "tools"
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

import aurora_l1_resolve  # noqa: E402
from aurora_l1 import build_l1_index, node_names, resolve_l1  # noqa: E402

CHARACTER = """---
entity_id: "ORION.ENTITY.0020"
entity_type: "character"
layer: "L1"
name: "Julian Markov"
role: "Chief Security Officer"
certainty: "CANON_PROMOTE"
aliases:
  - "J. Markov"
doc_sources:
  - "reports/analysis/L1_ENTITY_LEDGER__2026-03-08.json"
---

# Julian Markov — Chief Security Officer
"""

STATION = """---
entity_id: ORION.ROLE.PILOT
entity_type: station_architecture
layer: L1
certainty: CANON
---

# Pilot — the User-Interface Role
"""

AURORA = """---
entity_id: "ORION.ENTITY.0048"
entity_type: "system_intelligence"
layer: "ALL"
name: "Aurora"
display_name: "Aurora (AU)"
role: "Simulation Director"
l1_seat: "ORION.STAFF_REGISTRY.technical_nodes.aurora_core"
certainty: "CANON"
---

# Aurora (AU) — Simulation Director
"""

REGISTRY = {
    "orion_station_staff_manifest": {
        "version": "v2.4.1",
        "technical_nodes": {
            "aurora_core": {
                "node": "Aurora (AU)",
                "description": "L1 station core computer, orchestration, mesh handshake, always-on arbitration",
                "type": "CORE_SYSTEM",
                "layer": "L1",
            },
            "archy_bridge": {"node": "ARCHY_BRIDGE_L1", "type": "BRIDGE_AGENT", "layer": "L1"},
        },
    }
}


def _expect(condition: bool, message: str) -> None:
    if not condition:
        pytest.fail(message)


def _canonrec(root: Path) -> Path:
    characters = root / "canon/L1/characters"
    station = root / "canon/L1/station"
    characters.mkdir(parents=True)
    station.mkdir(parents=True)
    (characters / "ORION.ENTITY.0020__julian-markov.md").write_text(CHARACTER, encoding="utf-8")
    (station / "PILOT_ROLE_DEFINITION.md").write_text(STATION, encoding="utf-8")
    registry = station / "ORION_STATION_CANONICAL_STAFF_REGISTRY.json"
    registry.write_text(json.dumps(REGISTRY), encoding="utf-8")
    return root


def test_aurora_resolves_to_staff_registry_node_untagged(tmp_path: Path) -> None:
    receipt = resolve_l1("Aurora", _canonrec(tmp_path))
    _expect(receipt["status"] == "RETRIEVED_L1", f"status {receipt['status']}")
    match = receipt["matches"][0]
    _expect(match["ref"] == "ORION.STAFF_REGISTRY.technical_nodes.aurora_core", f"ref {match['ref']}")
    _expect(match["certainty"] is None, "an untagged registry must not be reported with a certainty")
    _expect("owner ruling" in match["certainty_basis"], f"basis {match['certainty_basis']}")
    _expect(match["facts"]["layer"] == "L1", f"facts {match['facts']}")


def test_au_shorthand_and_node_key_resolve_to_aurora(tmp_path: Path) -> None:
    canonrec = _canonrec(tmp_path)
    for query in ("AU", "aurora_core", "Aurora (AU)"):
        refs = [match["ref"] for match in resolve_l1(query, canonrec)["matches"]]
        _expect(refs == ["ORION.STAFF_REGISTRY.technical_nodes.aurora_core"], f"{query!r} -> {refs}")


def test_aurora_record_is_the_identity_and_the_node_its_seat(tmp_path: Path) -> None:
    canonrec = _canonrec(tmp_path)
    (canonrec / "canon/AURORA.md").write_text(AURORA, encoding="utf-8")
    seat = "ORION.STAFF_REGISTRY.technical_nodes.aurora_core"
    for query in ("Aurora", "AU", "Aurora (AU)", "ORION.ENTITY.0048"):
        matches = resolve_l1(query, canonrec)["matches"]
        _expect([m["ref"] for m in matches] == ["ORION.ENTITY.0048"], f"{query!r}: {matches}")
        _expect(matches[0]["certainty"] == "CANON", f"{query!r}: certainty {matches[0]['certainty']}")
        facts = matches[0]["facts"]
        _expect((facts["layer"], facts["l1_seat"]) == ("ALL", seat), f"facts {facts}")
    _expect([m["ref"] for m in resolve_l1("aurora_core", canonrec)["matches"]] == [seat], "the seat must stay readable")


def test_character_by_name_alias_and_ref_keeps_record_certainty(tmp_path: Path) -> None:
    canonrec = _canonrec(tmp_path)
    for query in ("Julian Markov", "J. Markov", "ORION.ENTITY.0020"):
        receipt = resolve_l1(query, canonrec)
        _expect(receipt["status"] == "RETRIEVED_L1", f"{query!r}: {receipt['status']}")
        _expect(receipt["matches"][0]["certainty"] == "CANON_PROMOTE", f"{query!r}: certainty lost")


def test_station_definition_resolves_by_heading(tmp_path: Path) -> None:
    receipt = resolve_l1("Pilot", _canonrec(tmp_path))
    _expect([m["ref"] for m in receipt["matches"]] == ["ORION.ROLE.PILOT"], f"matches {receipt['matches']}")


def test_unknown_subject_gets_owner_ruling_next_step_and_no_writes(tmp_path: Path) -> None:
    receipt = resolve_l1("Nobody Recorded", _canonrec(tmp_path))
    _expect(receipt["status"] == "NO_L1_RECORD", f"status {receipt['status']}")
    _expect("owner ruling" in receipt["next_step"], f"next step {receipt['next_step']}")
    _expect(receipt["writes"] == [], "the L1 path must never write")


def test_shared_alias_is_ambiguous(tmp_path: Path) -> None:
    canonrec = _canonrec(tmp_path)
    twin = CHARACTER.replace("0020", "0099").replace("Julian Markov", "Jules Markov")
    (canonrec / "canon/L1/characters/ORION.ENTITY.0099__jules-markov.md").write_text(twin, encoding="utf-8")
    receipt = resolve_l1("J. Markov", canonrec)
    _expect(receipt["status"] == "AMBIGUOUS_L1", f"status {receipt['status']}")


def test_receipt_paths_are_repo_relative(tmp_path: Path) -> None:
    receipt = resolve_l1("Aurora", _canonrec(tmp_path))
    text = json.dumps(receipt)
    _expect(str(tmp_path) not in text, "receipts must not carry absolute or home-folder paths")
    _expect(receipt["receipt_id"] == resolve_l1("aurora", tmp_path)["receipt_id"], "receipt id must be stable")


def test_node_names_split_label_and_shorthand() -> None:
    _expect(node_names("Aurora (AU)", "aurora_core") == {"auroraau", "aurora", "au", "auroracore"}, "node names")


def test_index_covers_all_three_source_kinds(tmp_path: Path) -> None:
    kinds = {entry.kind for entry in build_l1_index(_canonrec(tmp_path))}
    _expect(kinds == {"character", "station_definition", "technical_node"}, f"kinds {kinds}")


def test_cli_writes_receipt_and_signals_status(tmp_path: Path) -> None:
    canonrec = _canonrec(tmp_path / "CanonRec")
    out = tmp_path / "receipt.json"
    code = aurora_l1_resolve.main(["Aurora", "--canonrec", str(canonrec), "--out", str(out)])
    _expect(code == 0, f"exit code {code}")
    _expect(json.loads(out.read_text(encoding="utf-8"))["status"] == "RETRIEVED_L1", "receipt not written")
    missing = aurora_l1_resolve.main(["Nobody", "--canonrec", str(canonrec), "--out", str(out)])
    _expect(missing == 1, f"a miss must exit 1, got {missing}")


def test_canonrec_commit_reads_git_files_without_subprocess(tmp_path: Path) -> None:
    from aurora_l1.resolve import canonrec_commit

    git_dir = tmp_path / ".git"
    (git_dir / "refs/heads").mkdir(parents=True)
    (git_dir / "HEAD").write_text("ref: refs/heads/main\n", encoding="utf-8")
    (git_dir / "packed-refs").write_text(f"{'a' * 40} refs/heads/main\n", encoding="utf-8")
    _expect(canonrec_commit(tmp_path) == "a" * 40, "packed ref not read")
    (git_dir / "refs/heads/main").write_text(f"{'b' * 40}\n", encoding="utf-8")
    _expect(canonrec_commit(tmp_path) == "b" * 40, "loose ref not read")
    _expect(canonrec_commit(tmp_path / "missing") is None, "a non-checkout must give None")


def _git(repo: Path, *args: str) -> None:
    identity = ["-c", "user.name=test", "-c", "user.email=test@example.invalid", "-c", "commit.gpgsign=false"]
    argv = ["git", "-C", str(repo), *identity, *args]
    subprocess.run(argv, check=True, capture_output=True)  # noqa: S603 -- fixed Git argv. # nosemgrep: python.lang.security.audit.dangerous-subprocess-use-audit.dangerous-subprocess-use-audit # nosec B603


def test_uncommitted_l1_sources_are_never_reported_as_committed(tmp_path: Path) -> None:
    canonrec = _canonrec(tmp_path)
    _git(canonrec, "init", "-q")
    _git(canonrec, "add", "-A")
    _git(canonrec, "commit", "-q", "-m", "canon")
    clean = resolve_l1("Julian Markov", canonrec)
    _expect(clean["status"] == "RETRIEVED_L1" and bool(clean["canonrec_commit"]), f"clean: {clean}")

    record = canonrec / "canon/L1/characters/ORION.ENTITY.0020__julian-markov.md"
    record.write_text(CHARACTER.replace("Chief Security Officer", "Unapproved Role"), encoding="utf-8")
    edited = resolve_l1("Julian Markov", canonrec)
    _expect(edited["status"] == "UNCOMMITTED_L1_SOURCES" and edited["matches"] == [], f"edited: {edited}")

    record.write_text(CHARACTER, encoding="utf-8")
    (record.parent / "ORION.ENTITY.0099__new.md").write_text(CHARACTER.replace("0020", "0099"), encoding="utf-8")
    untracked = resolve_l1("ORION.ENTITY.0099", canonrec)
    _expect(untracked["status"] == "UNCOMMITTED_L1_SOURCES", f"untracked: {untracked}")
