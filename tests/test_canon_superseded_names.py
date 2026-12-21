"""Conflict scans must read rename rulings, not just compare entity records.

The gap
-------
A conflict scan compares a candidate against existing ENTITY RECORDS. It never
reads the rulings that declare a name superseded, so a *rename* passes cleanly
while a duplicate string is caught.

On 2026-07-20 canon ruled ``"Galactic Security Bureau" -> canonical Union
Intelligence Bureau``. On 2026-07-21 ``char_sarina_vael`` was promoted as
"Director of the Galactic Security Bureau (GSB)" with a conflict scan recording
"zero name/office collisions". Both statements were true as written — no other
record used that string. The scan simply had not read the ruling issued the day
before, which is why that record's notes say "No GSB org record exists yet".

The precision that matters
--------------------------
A superseded name in an IDENTITY field is a finding; the same string in an
alias or a documented conflict block is CORRECT — that is canon recording its
own drift. ``char_zylox_rhaegos`` keeps "Zylox Verrin" among its aliases quite
deliberately, and a naive substring check would flag exactly the record that did
the right thing. These tests pin both directions, because a checker that punishes
good bookkeeping will be turned off.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "tools"))

CANON_L2 = REPO_ROOT / "GUMAS_SIM_2.5" / "CanonRec" / "canon" / "L2"

pytestmark = pytest.mark.skipif(
    not CANON_L2.is_dir(), reason="CanonRec not checked out"
)


@pytest.fixture(scope="module")
def rulings():
    from canon_superseded_names import load_rulings
    return load_rulings()


# --- the index ------------------------------------------------------------

def test_known_rulings_are_indexed(rulings):
    """The rename rulings and the retitled Marshals office must be found."""
    pairs = {(r["superseded"], r["canonical"]) for r in rulings}
    assert ("Galactic Security Bureau", "Union Intelligence Bureau") in pairs
    assert ("Zylox Verrin", "Zylox Rhaegos") in pairs
    assert ("Director of the Galactic Marshals", "Chief Marshal") in pairs


def test_retitle_form_is_parsed():
    """The Durn/Saros ruling uses 'earlier title ... retitled', not an arrow."""
    from canon_superseded_names import RETITLE
    text = (
        'led the Marshals under the earlier title **"Director of the Galactic Marshals"** (alias\n'
        '"The Iron Sentinel"). The office was subsequently retitled **Chief Marshal** and passed on.'
    )
    found = [(m.group(1), m.group(2)) for m in RETITLE.finditer(" ".join(text.split()))]
    assert found == [("Director of the Galactic Marshals", "Chief Marshal")]


def test_declarations_spanning_a_line_break_yield_clean_names(rulings):
    """Canon markdown wraps these declarations mid-sentence.

    Both real rulings straddle a hard line break. The failure this guards is
    subtler than "finds nothing": the pattern DOES match wrapped text, because
    `[^*]` matches newlines — it just captures 'Zylox\nRhaegos'. A canonical name
    carrying an embedded newline compares equal to nothing and would silently
    never match a record, so the checker would report zero findings and look
    healthy.

    Hence the parser normalises whitespace before matching, and this pins the
    property that actually matters: the captured names are clean.
    """
    from canon_superseded_names import RENAME
    wrapped = (
        'Superseded-draft notes (not canon): early surname "Zylox Verrin" → canonical **Zylox\n'
        'Rhaegos**; early agency name "Galactic Security Bureau" → canonical **Union Intelligence\n'
        'Bureau**.\n'
    )
    raw = [m.group(3) for m in RENAME.finditer(wrapped)]
    assert any("\n" in name for name in raw), "fixture no longer spans a break"

    clean = [m.group(3) for m in RENAME.finditer(" ".join(wrapped.split()))]
    assert clean == ["Zylox Rhaegos", "Union Intelligence Bureau"]
    assert all("\n" not in name for name in clean)

    # and the indexed rulings are clean for the same reason
    assert all("\n" not in r["canonical"] and "\n" not in r["superseded"] for r in rulings)


# --- the check ------------------------------------------------------------

def test_identity_field_use_is_a_violation(tmp_path):
    """The case that motivated this: a role asserting a superseded agency."""
    from canon_superseded_names import find_violations
    (tmp_path / "rulings.md").write_text(
        'early agency name "Galactic Security Bureau" -> canonical **Union Intelligence Bureau**',
        encoding="utf-8",
    )
    (tmp_path / "rec.json").write_text(json.dumps({
        "entity_kind": "character", "entity_id": "char_x",
        "role": "Analyst, Galactic Security Bureau",
    }), encoding="utf-8")
    hits = {(v["entity_id"], v["field"]) for v in find_violations(canon=tmp_path)}
    assert hits == {("char_x", "role")}


def test_documented_former_tenure_is_not_a_violation():
    """char_sarina_vael's GSB role is canon as her former tenure (ruling 2026-11-30).

    Her record marks the office former and the conflict RESOLVED, so the role is
    history rather than a live claim, and it is reported as a documented mention.
    """
    from canon_superseded_names import find_annotations, find_violations
    assert "char_sarina_vael" not in {v["entity_id"] for v in find_violations()}
    assert "char_sarina_vael" in {a["entity_id"] for a in find_annotations()}


def test_current_canon_has_no_violations():
    """Every L2 record is canonical or documents the superseded name as history."""
    from canon_superseded_names import find_violations
    assert find_violations() == []


def test_aliases_preserving_a_superseded_name_are_not_violations():
    """char_zylox_rhaegos keeps "Zylox Verrin" as an alias, correctly.

    This is the false positive a naive substring check produces, and it would
    land on the record that documented its own rename properly.
    """
    from canon_superseded_names import find_violations, find_annotations
    assert "char_zylox_rhaegos" not in {v["entity_id"] for v in find_violations()}
    assert "char_zylox_rhaegos" in {a["entity_id"] for a in find_annotations()}


def test_documented_conflict_blocks_are_not_violations(tmp_path):
    """A record may discuss a superseded name at length without asserting it.

    A conflict block that names both forms must not itself become a finding;
    only an identity field can.
    """
    from canon_superseded_names import find_violations
    (tmp_path / "rulings.md").write_text(
        'early agency name "Galactic Security Bureau" -> canonical **Union Intelligence Bureau**',
        encoding="utf-8",
    )
    (tmp_path / "rec.json").write_text(json.dumps({
        "entity_kind": "character", "entity_id": "char_y", "role": "Liaison",
        "agency_name_conflict": {"question": "Galactic Security Bureau or UIB?", "status": "OPEN"},
    }), encoding="utf-8")
    assert find_violations(canon=tmp_path) == []


def test_violations_carry_their_authority():
    """A finding must cite the ruling, or it cannot be acted on."""
    from canon_superseded_names import find_violations
    for v in find_violations():
        assert v["authority"].endswith(".md")
        assert v["canonical"] and v["superseded"]


def test_no_rulings_means_no_findings(tmp_path):
    """Fail quiet, not loud, when there is nothing to check against."""
    from canon_superseded_names import find_violations
    assert find_violations(canon=tmp_path) == []
