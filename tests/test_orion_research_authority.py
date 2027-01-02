import unittest
from dataclasses import replace

from tools.orion_research_authority import (
    Receipt, Study, Transfer, handoff_readiness, review_readiness,
)


def receipt(role, actor=None):
    return Receipt(actor or role, role, "Q1", "rev1", "receipt-" + role,
                   True, True, True)


class ResearchAuthorityTests(unittest.TestCase):
    def setUp(self):
        self.study = Study("Q1", "rev1", "investigator", ("designer",))
        self.receipts = [receipt("science"), receipt("independent_methods")]

    def test_invalid_review_identity_or_contributors(self):
        for field in ("study", "revision", "investigator"):
            with self.subTest(field=field), self.assertRaises(ValueError):
                review_readiness(replace(self.study, **{field: " "}), self.receipts)
        with self.assertRaisesRegex(ValueError, "contributors must be a tuple"):
            review_readiness(replace(self.study, contributors="designer"), self.receipts)

    def test_routine_confirmatory_review(self):
        result = review_readiness(self.study, self.receipts)
        self.assertEqual(result["status"], "ready_for_authorized_process")
        self.assertFalse(result["execute_authorized"])
        self.assertFalse(result["canon_authorized"])

    def test_inquiry_is_not_blocked_when_reviewer_unavailable(self):
        result = review_readiness(
            self.study, [self.receipts[0], replace(self.receipts[1], available=False)])
        self.assertEqual(result["missing"], ("independent_methods",))
        self.assertFalse(result["inquiry_requires_this_review"])

    def test_author_and_contributor_are_not_independent(self):
        for actor in ("investigator", "designer"):
            result = review_readiness(
                self.study, [self.receipts[0], receipt("independent_methods", actor)])
            self.assertEqual(result["status"], "pending")

    def test_resources_roster_and_ethics_are_separate(self):
        study = replace(self.study, new_resources=True, duty_change=True,
                        ethics_review_required=True, exceptional=True)
        result = review_readiness(study, self.receipts)
        self.assertEqual(result["missing"],
                         ("resource_custodian", "roster", "ethics", "operational_review"))
        all_receipts = self.receipts + [receipt(role) for role in result["missing"]]
        self.assertFalse(review_readiness(study, all_receipts)["execute_authorized"])

    def test_stale_or_unqualified_receipt(self):
        for invalid in (replace(self.receipts[1], revision="old"),
                        replace(self.receipts[1], qualified=False),
                        replace(self.receipts[1], current=False),
                        replace(self.receipts[1], study="other"),
                        replace(self.receipts[1], actor="  "),
                        replace(self.receipts[1], reference="\t")):
            self.assertEqual(review_readiness(self.study, [self.receipts[0], invalid])
                             ["status"], "pending")

    def test_handoff_is_not_assent_or_command_transfer(self):
        transfer = Transfer("Q1", "rev1", "A", "B", "checkpoint-1",
                            receipt("research_relief", "B"),
                            "release-A", "ack-B", "B", "checkpoint-1")
        valid = handoff_readiness(self.study, transfer, current_custodian="A")
        self.assertEqual(
            handoff_readiness(self.study, transfer, current_custodian="investigator")["status"],
            "pending",
        )
        for blank in ("", " "):
            with self.assertRaisesRegex(ValueError, "missing study identity"):
                handoff_readiness(replace(self.study, study=blank), transfer,
                                  current_custodian="A")
        self.assertEqual(valid["status"], "custody_ready")
        self.assertFalse(valid["belief_changed"])
        self.assertFalse(valid["command_changed"])
        self.assertFalse(valid["execute_authorized"])
        for invalid in (replace(transfer, acknowledgment_ref=""),
                        replace(transfer, outgoing_release_ref=""),
                        replace(transfer, acknowledged_by="A"),
                        replace(transfer, acknowledged_checkpoint="old"),
                        replace(transfer, incoming_receipt=receipt("research_relief", "C")),
                        replace(transfer, incoming_receipt=replace(
                            transfer.incoming_receipt, available=False)),
                        replace(transfer, incoming_receipt=replace(
                            transfer.incoming_receipt, reference="  "))):
            self.assertEqual(handoff_readiness(self.study, invalid, current_custodian="A")["status"], "pending")


if __name__ == "__main__":
    unittest.main()
