"""Conflict scans must read rename rulings, not just compare entity records."""

# A conflict scan compares a candidate against existing entity records. It never
# reads the rulings that declare a name superseded, so a rename passes cleanly
# while a duplicate string is caught. On 2026-07-20 canon ruled "Galactic
# Security Bureau" -> canonical Union Intelligence Bureau; on 2026-07-21
# char_sarina_vael was promoted as "Director of the Galactic Security Bureau
# (GSB)" with a scan recording zero collisions.
#
# A superseded name in an identity field is a finding; the same string in an
# alias, a documented conflict block or a former-tenure record is canon recording
# its own drift. These tests pin both directions, because a checker that punishes
# good bookkeeping will be turned off.

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "tools"))

import canon_superseded_names as csn  # noqa: E402

CANON_L2 = REPO_ROOT / "GUMAS_SIM_2.5" / "CanonRec" / "canon" / "L2"
GSB_RULING = 'early agency name "Galactic Security Bureau" -> canonical **Union Intelligence Bureau**'


def _canon(tmp: str, record: dict) -> Path:
    """Write the GSB ruling and one record into a temporary canon tree."""
    canon = Path(tmp)
    (canon / "rulings.md").write_text(GSB_RULING, encoding="utf-8")
    (canon / "rec.json").write_text(json.dumps(record), encoding="utf-8")
    return canon


class RulingParsingTests(unittest.TestCase):
    """Both ruling shapes are read cleanly from wrapped markdown."""

    def test_wrapped_declarations_yield_clean_names(self):
        """Matching whitespace-normalised text keeps newlines out of captured names."""
        wrapped = (
            'Superseded-draft notes (not canon): early surname "Zylox Verrin" → canonical **Zylox\n'
            'Rhaegos**; early agency name "Galactic Security Bureau" → canonical **Union Intelligence\n'
            'Bureau**.\n'
        )
        raw = [m.group(3) for m in csn.RENAME.finditer(wrapped)]
        self.assertTrue(any("\n" in name for name in raw), "fixture no longer spans a break")
        clean = [m.group(3) for m in csn.RENAME.finditer(" ".join(wrapped.split()))]
        self.assertEqual(clean, ["Zylox Rhaegos", "Union Intelligence Bureau"])

    def test_retitle_form_is_parsed(self):
        """The Durn/Saros ruling uses 'earlier title ... retitled', not an arrow."""
        text = (
            'led the Marshals under the earlier title **"Director of the Galactic Marshals"** (alias\n'
            '"The Iron Sentinel"). The office was subsequently retitled **Chief Marshal** and passed on.'
        )
        found = [(m.group(1), m.group(2)) for m in csn.RETITLE.finditer(" ".join(text.split()))]
        self.assertEqual(found, [("Director of the Galactic Marshals", "Chief Marshal")])


class CheckTests(unittest.TestCase):
    """Identity fields count; documented history does not."""

    def test_identity_field_use_is_a_violation(self):
        """A role asserting a superseded agency is reported."""
        with tempfile.TemporaryDirectory() as tmp:
            canon = _canon(tmp, {"entity_kind": "character", "entity_id": "char_x",
                                 "role": "Analyst, Galactic Security Bureau"})
            hits = {(v["entity_id"], v["field"]) for v in csn.find_violations(canon=canon)}
        self.assertEqual(hits, {("char_x", "role")})

    def test_documented_conflict_blocks_are_not_violations(self):
        """A conflict block naming both forms is not itself a finding."""
        with tempfile.TemporaryDirectory() as tmp:
            canon = _canon(tmp, {
                "entity_kind": "character", "entity_id": "char_y", "role": "Liaison",
                "agency_name_conflict": {"question": "Galactic Security Bureau or UIB?", "status": "OPEN"},
            })
            self.assertEqual(csn.find_violations(canon=canon), [])

    def test_former_tenure_is_a_documented_mention(self):
        """A role under the earlier name marked former is history, not a claim."""
        with tempfile.TemporaryDirectory() as tmp:
            canon = _canon(tmp, {
                "entity_kind": "character", "entity_id": "char_z",
                "role": "Director of the Galactic Security Bureau (GSB)",
                "office_tenure": {"office": "Director of the Galactic Security Bureau (GSB)",
                                  "tenure": "former"},
            })
            self.assertEqual(csn.find_violations(canon=canon), [])
            self.assertEqual([a["entity_id"] for a in csn.find_annotations(canon=canon)], ["char_z"])

    def test_former_tenure_does_not_excuse_other_fields(self):
        """The exemption covers the documented office, not the record's name or another title."""
        office = "Director of the Galactic Security Bureau"
        with tempfile.TemporaryDirectory() as tmp:
            canon = _canon(tmp, {
                "entity_kind": "character", "entity_id": "char_w", "role": office,
                "name": "Galactic Security Bureau", "title": "Chief, Galactic Security Bureau",
                "office_tenure": {"office": office, "tenure": "former"},
            })
            fields = [v["field"] for v in csn.find_violations(canon=canon)]
        self.assertEqual(fields, ["name", "title"])

    def test_resolved_note_does_not_excuse_an_asserted_name(self):
        """A settled conflict means the record should have changed, not that it may stay."""
        with tempfile.TemporaryDirectory() as tmp:
            canon = _canon(tmp, {
                "entity_kind": "organization", "entity_id": "org_v", "name": "Galactic Security Bureau",
                "agency_name_conflict": {"question": "Galactic Security Bureau or UIB?",
                                         "status": "RESOLVED 2026-11-30: UIB"},
            })
            fields = [v["field"] for v in csn.find_violations(canon=canon)]
        self.assertEqual(fields, ["name"])

    def test_violations_carry_their_authority(self):
        """A finding cites the ruling, or it cannot be acted on."""
        with tempfile.TemporaryDirectory() as tmp:
            canon = _canon(tmp, {"entity_kind": "character", "entity_id": "char_x",
                                 "title": "Galactic Security Bureau chief"})
            violations = csn.find_violations(canon=canon)
        self.assertEqual([v["authority"] for v in violations], ["rulings.md"])

    def test_no_rulings_means_no_findings(self):
        """Fail quiet, not loud, when there is nothing to check against."""
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(csn.find_violations(canon=Path(tmp)), [])


@unittest.skipUnless(CANON_L2.is_dir(), "CanonRec not checked out")
class LiveCanonTests(unittest.TestCase):
    """Properties of the committed CanonRec canon at the registry pin."""

    def test_known_rulings_are_indexed(self):
        """The rename rulings and the retitled Marshals office are found."""
        pairs = {(r["superseded"], r["canonical"]) for r in csn.load_rulings()}
        for pair in (("Galactic Security Bureau", "Union Intelligence Bureau"),
                     ("Zylox Verrin", "Zylox Rhaegos"),
                     ("Director of the Galactic Marshals", "Chief Marshal")):
            self.assertIn(pair, pairs)

    def test_aliases_preserving_a_superseded_name_are_mentions(self):
        """char_zylox_rhaegos keeps "Zylox Verrin" as an alias, correctly."""
        self.assertNotIn("char_zylox_rhaegos", {v["entity_id"] for v in csn.find_violations()})
        self.assertIn("char_zylox_rhaegos", {a["entity_id"] for a in csn.find_annotations()})

    def test_sarina_vael_former_tenure_is_documented(self):
        """Her GSB tenure is canon under the 2026-11-30 sequence ruling."""
        self.assertIn("char_sarina_vael", {a["entity_id"] for a in csn.find_annotations()})

    def test_current_canon_has_no_violations(self):
        """Every L2 record is canonical or documents the superseded name as history."""
        self.assertEqual(csn.find_violations(), [])


if __name__ == "__main__":
    unittest.main()
