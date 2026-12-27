"""ORI-R02: reference acceptance checks for L1 research decisions.

Read-only, no runtime binding. Receipts are supplied by the relevant owner;
this module checks scope and completeness, not identity authentication.
A ready result is not authority to execute, promote canon, or write L2.
"""
from dataclasses import dataclass


@dataclass(frozen=True)
class Receipt:
    actor: str
    role: str
    study: str
    revision: str
    reference: str
    current: bool
    qualified: bool
    available: bool


@dataclass(frozen=True)
class Study:
    study: str
    revision: str
    investigator: str
    contributors: tuple = ()
    # Existing approved allocations may be used without additional reservation.
    new_resources: bool = False
    duty_change: bool = False
    ethics_review_required: bool = False
    exceptional: bool = False


def relevant(receipt, study, role):
    return (bool(receipt.actor and receipt.reference)
            and receipt.role == role and receipt.study == study.study
            and receipt.revision == study.revision and receipt.current
            and receipt.qualified and receipt.available)


def review_readiness(study, receipts):
    """Check a confirmatory study; informal inquiry is not subject to this gate.

    An unavailable reviewer leaves a study pending. Experiment results and
    research approval cannot authorize a protected state change.
    """
    if not (study.study and study.revision and study.investigator):
        raise ValueError("missing study identity")
    required = ["science", "independent_methods"]
    if study.new_resources:
        required.append("resource_custodian")
    if study.duty_change:
        required.append("roster")
    if study.ethics_review_required:
        required.append("ethics")
    if study.exceptional:
        required.append("operational_review")
    excluded = {study.investigator, *study.contributors}
    missing = []
    for role in required:
        if not any(relevant(r, study, role)
                   and (role != "independent_methods" or r.actor not in excluded)
                   for r in receipts):
            missing.append(role)
    return {"status": "pending" if missing else "ready_for_authorized_process",
            "missing": tuple(missing), "execute_authorized": False,
            "canon_authorized": False, "inquiry_requires_this_review": False}


@dataclass(frozen=True)
class Transfer:
    study: str
    revision: str
    outgoing: str
    incoming: str
    checkpoint: str
    incoming_receipt: Receipt
    outgoing_release_ref: str
    acknowledgment_ref: str
    acknowledged_by: str
    # Explicit acknowledgment of the reviewed checkpoint, not a belief.
    acknowledged_checkpoint: str


def handoff_readiness(study, transfer):
    """Validate research custody, not command succession or personal belief."""
    valid = (transfer.study == study.study and transfer.revision == study.revision
             and bool(transfer.outgoing and transfer.incoming and transfer.checkpoint
                      and transfer.outgoing_release_ref and transfer.acknowledgment_ref)
             and transfer.outgoing != transfer.incoming
             and transfer.incoming_receipt.actor == transfer.incoming
             and relevant(transfer.incoming_receipt, study, "research_relief")
             and transfer.acknowledged_by == transfer.incoming
             and transfer.acknowledged_checkpoint == transfer.checkpoint)
    return {"status": "custody_ready" if valid else "pending",
            "belief_changed": False, "command_changed": False,
            "execute_authorized": False}
