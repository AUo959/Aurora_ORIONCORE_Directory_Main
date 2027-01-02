"""
ORI-R02: reference acceptance checks for L1 research decisions.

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


def _nonblank(value):
    return isinstance(value, str) and bool(value.strip())


def validate_study_identity(study):
    if not all(_nonblank(value)
               for value in (study.study, study.revision, study.investigator)):
        raise ValueError("missing study identity")


def relevant(receipt, study, role):
    return (_nonblank(receipt.actor) and _nonblank(receipt.reference)
            and receipt.role == role and receipt.study == study.study
            and receipt.revision == study.revision and receipt.current
            and receipt.qualified and receipt.available)


def review_readiness(study, receipts):
    """
    Check a confirmatory study; informal inquiry is not subject to this gate.

    An unavailable reviewer leaves a study pending. Experiment results and
    research approval cannot authorize a protected state change.
    """
    validate_study_identity(study)
    if not isinstance(study.contributors, tuple):
        raise ValueError("contributors must be a tuple")
    required = ["science", "independent_methods"]
    requirements = {
        "resource_custodian": study.new_resources,
        "roster": study.duty_change,
        "ethics": study.ethics_review_required,
        "operational_review": study.exceptional,
    }
    required.extend(role for role, needed in requirements.items() if needed)
    excluded = {study.investigator, *study.contributors}
    covered = _covered_roles(study, receipts, excluded)
    missing = tuple(role for role in required if role not in covered)
    return {"status": "pending" if missing else "ready_for_authorized_process",
            "missing": missing, "execute_authorized": False,
            "canon_authorized": False, "inquiry_requires_this_review": False}


def _covered_roles(study, receipts, excluded):
    return {
        receipt.role for receipt in receipts
        if relevant(receipt, study, receipt.role)
        and (receipt.role != "independent_methods" or receipt.actor not in excluded)
    }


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


def handoff_readiness(study, transfer, *, current_custodian):
    """Validate research custody, not command succession or personal belief."""
    validate_study_identity(study)
    fields = (transfer.outgoing, transfer.incoming, transfer.checkpoint,
              transfer.outgoing_release_ref, transfer.acknowledgment_ref)
    checks = (
        all(_nonblank(value) for value in fields),
        transfer.outgoing == current_custodian,
        (transfer.study, transfer.revision) == (study.study, study.revision),
        transfer.outgoing != transfer.incoming,
        transfer.incoming_receipt.actor == transfer.incoming,
        relevant(transfer.incoming_receipt, study, "research_relief"),
        transfer.acknowledged_by == transfer.incoming,
        transfer.acknowledged_checkpoint == transfer.checkpoint,
    )
    valid = all(checks)
    return {"status": "custody_ready" if valid else "pending",
            "belief_changed": False, "command_changed": False,
            "execute_authorized": False}
