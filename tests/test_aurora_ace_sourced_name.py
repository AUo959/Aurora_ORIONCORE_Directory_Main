"""Issue #143: recovered-source character names and per-character name seeds."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
TOOLS = REPO_ROOT / "tools"
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

from ace import engine  # noqa: E402
from ace.core import ACEError, allocate_character_id, validate_sourced_name  # noqa: E402

SOURCED = {"name": "Kryss Varnai", "source_refs": ["owner lore thread 2025-03"], "basis": "Named in the lore thread."}


def _expect(condition: bool, message: str) -> None:
    if not condition:
        pytest.fail(message)


class _Registry:
    def __init__(self, taken: set[str]) -> None:
        self.taken = taken

    def evaluate(self, candidate: str) -> list[dict[str, str]]:
        return [{"level": "BLOCK", "kind": "exact", "name": candidate}] if candidate in self.taken else []


class _Service:
    def __init__(self, registry: _Registry, max_attempts: int = 128) -> None:
        self.registry = registry
        self.max_attempts = max_attempts

    def resolve(self, request: object) -> str:
        candidate = request.constraints.get("candidate", "Generated Name")  # type: ignore[attr-defined]
        if self.registry.evaluate(candidate):
            raise RuntimeError("Unable to mint a collision-safe name")
        return candidate


class _Naming:
    NameService = _Service


class _Request:
    def __init__(self, constraints: dict[str, object]) -> None:
        self.constraints = constraints


def test_name_seed_differs_per_character_and_is_stable() -> None:
    first = engine._name_seed_hint(808, "char_operative_aaaa")
    second = engine._name_seed_hint(808, "char_operative_bbbb")
    _expect(first != second, "two characters with one query seed must not share a name seed")
    _expect(first == engine._name_seed_hint("808", "char_operative_aaaa"), "seed hint must be deterministic")


def test_sourced_name_is_a_forced_candidate() -> None:
    constraints = engine._sourced_name_constraints(validate_sourced_name(SOURCED))
    _expect(constraints["candidate"] == "Kryss Varnai", "sourced name must be the forced candidate")
    _expect(engine._sourced_name_constraints(None) == {}, "generated names carry no constraint")


def test_sourced_name_is_kept_when_free() -> None:
    sourced = validate_sourced_name(SOURCED)
    request = _Request(engine._sourced_name_constraints(sourced))
    _expect(
        engine._resolve_person_name(_Naming, _Registry(set()), request, sourced) == "Kryss Varnai",
        "a free sourced name must be kept, not replaced",
    )


def test_sourced_name_collision_fails_closed() -> None:
    sourced = validate_sourced_name(SOURCED)
    request = _Request(engine._sourced_name_constraints(sourced))
    with pytest.raises(ACEError, match="collides"):
        engine._resolve_person_name(_Naming, _Registry({"Kryss Varnai"}), request, sourced)


@pytest.mark.parametrize(
    "value",
    [
        "Kryss Varnai",
        {"name": "", "source_refs": ["x"], "basis": "b"},
        {"name": "Kryss Varnai", "source_refs": [], "basis": "b"},
        {"name": "Kryss Varnai", "source_refs": ["x"], "basis": " "},
    ],
)
def test_sourced_name_requires_provenance(value: object) -> None:
    with pytest.raises(ACEError):
        validate_sourced_name(value)


class _Resolution:
    def naming_receipt(self) -> dict[str, object]:
        return {"canonical_name": "Kryss Varnai", "selection_mode": "generated"}


def test_naming_receipt_marks_recovered_source_names() -> None:
    receipt = engine._naming_receipt(_Resolution(), validate_sourced_name(SOURCED))
    _expect(receipt["selection_mode"] == "recovered_source", "a sourced name must not be recorded as generated")
    plain = engine._naming_receipt(_Resolution(), None)
    _expect(plain["selection_mode"] == "generated", "generated names keep NameService's mode")


def test_sourced_name_carries_staged_aliases_into_candidate() -> None:
    sourced = validate_sourced_name({**SOURCED, "aliases": ["Varnai", "the Warden", "Varnai"]})
    candidate = {"aliases": ["K. Varnai"], "doc_sources": ["q"]}
    engine._apply_name_provenance(candidate, sourced)
    _expect(candidate["aliases"] == ["K. Varnai", "Varnai", "the Warden"], "staged aliases must be kept, deduplicated")


def test_sourced_name_allocates_name_based_character_id() -> None:
    context = {"role": "remnant_operative", "sourced_name": validate_sourced_name(SOURCED)}
    _expect(allocate_character_id("q", context, 808) == "char_kryss_varnai", "id must follow the sourced name")
    explicit = {**SOURCED, "entity_id": "char_kryss_varnai"}
    titled = {"role": "x", "sourced_name": validate_sourced_name({**explicit, "name": "High Warden Kryss Varnai"})}
    _expect(allocate_character_id("q", titled, 808) == "char_kryss_varnai", "an explicit entity_id wins over the title")
    generated = allocate_character_id("q", {"role": "remnant_operative"}, 808)
    _expect(generated.startswith("char_remnant_operative_"), "generated characters keep role-based ids")


@pytest.mark.parametrize(
    "extra",
    [{"aliases": "Varnai"}, {"aliases": [""]}, {"entity_id": "Kryss"}, {"entity_id": "char_../x"}],
)
def test_sourced_name_rejects_malformed_identity_extras(extra: dict[str, object]) -> None:
    with pytest.raises(ACEError):
        validate_sourced_name({**SOURCED, **extra})
