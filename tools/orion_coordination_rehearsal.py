#!/usr/bin/env python3
"""Offline compatibility rehearsal of proposed awareness and relay review contracts.

Reads seven explicitly pinned CloudBank files; runs only isolated synthetic
receipts and request compilation. No provider, actual crew, or state mutation.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
import tempfile
from datetime import datetime, timedelta, timezone
from pathlib import Path

PINS = {
    "src/aurora_orchestrator/operational_awareness.py": "7cafe3e6f70312b04e1b1424961974311d89787c",
    "src/aurora_orchestrator/operational_awareness_publishers.py": "92dcddf891834870e67c698763d69fcf3040bcc4",
    "src/aurora_orchestrator/live_readings.py": "4a22870a644631ce02c3a6d6c8ce2b3f28e6ea4a",
    "src/aurora_orchestrator/repo_watch.py": "7b102e045005f3e97798099b34d0a1d69f373316",
    "src/core/time_utils.py": "cf3df10f0f25ef31b0bae379b2fab661e8baa773",
    "tools/relay_judgment_eval.py": "a79ab276cf4637438c76b8561f4f7f2d817c952c",
    "config/mesh/relay_judgment_profiles.json": "02de5d25b202dd8f9a521f7f676cd95d6d941905"
}
AWARE_HEAD = "57a408afcd6bdb3d4fcd39e38e841a58d816f472"
FIXED_AWARE_HEAD = "f1ade4439ed2c93b6846b27a049cec2e7491ba03"
FIXED_PINS = {**PINS,
    "src/aurora_orchestrator/operational_awareness.py": "5a08329bd516f9058b54baf529f80dd22297d480",
    "src/aurora_orchestrator/operational_awareness_publishers.py": "c0e829f12dde6750dc8f9482cee499c0318f8c86",
}
RELAY_HEAD = "98121be51da4930d2dc144d2bb453b488f24e12e"
NOW = datetime(2026, 12, 27, 4, 0, tzinfo=timezone.utc)


def git_blob(data):
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data, usedforsecurity=False).hexdigest()


def stage_sources(awareness, relay, destination, pins):
    """Verify exact source blobs before importing; copy only allowlisted files."""
    for name, expected in pins.items():
        source = relay if name.startswith(("tools/", "config/")) else awareness
        data = (source / name).read_bytes()
        if git_blob(data) != expected:
            raise ValueError(f"Pinned source differs: {name}")
        target = destination / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)


def run_rehearsal(root, expect_fixed=False):
    sys.path.insert(0, str(root))
    from src.aurora_orchestrator.operational_awareness import (
        CHANNELS, read_operational_awareness, attention_checks,
    )
    from src.aurora_orchestrator.operational_awareness_publishers import (
        SourceStamp, project_l1_snapshot, project_l2_registrations,
        project_axiomera, project_caelion, project_velatrix_exchange,
        publish, unavailable,
    )
    from src.aurora_orchestrator.live_readings import find_attention
    from tools.relay_judgment_eval import load_profiles, build_request, compare_receipts

    mount = root / "synthetic_mount"
    mount.mkdir()
    # Explicitly bound test directory only, never a deployment mount.
    bound = {f"{layer}.{channel}": f"synthetic-{channel}"
             for layer, channels in CHANNELS.items() for channel in channels
             if channel not in {"sentari", "glyphon", "harmion"}}
    (mount / "bindings.json").write_text(json.dumps(bound))

    def stamp(layer, channel, sequence=1, when=NOW):
        return SourceStamp(layer, channel, bound[f"{layer}.{channel}"],
                           "a" * 40 if sequence == 1 else "b" * 40, sequence, when)

    metrics = {"tick": 100, "station_cycle_minute": 20, "event_count": 15,
               "queued_communication_count": 1, "delivered_communication_count": 8}
    def snapshot(when, changed=False):
        values = dict(metrics)
        if changed:
            values.update(tick=101, event_count=16, queued_communication_count=0,
                          delivered_communication_count=9)
        return {"source": "persisted_run_ledger", "run_id": bound["L1.station_runtime"],
                "physical_hardware_feed": False, "reading": {
                    "sensor_id": "internal.l1_runtime", "layer": "L1",
                    "timestamp": when.isoformat(), "provider_bound": True,
                    "reported_metrics": list(values), "defaulted_metrics": [],
                    "values": values}}

    first = project_l1_snapshot(stamp("L1", "station_runtime"), snapshot(NOW), "ACTIVE", NOW)
    assert publish(mount, first, now=NOW) == "published"
    assert publish(mount, first, now=NOW) == "unchanged"
    # Fixture marked synthetic at source must not be represented as a registered run.
    l2 = project_l2_registrations(stamp("L2", "observatory_registry"),
                                  {"synthetic": True, "records": []}, NOW)
    publish(mount, l2, now=NOW)
    # Illustrative, not historical station ethics measurements.
    ethics = project_axiomera(stamp("L3", "axiomera"), {"entity_id": "Axiomera",
        "ethics_status": {"evaluations_performed": 2, "operations_blocked": 1}},
        NOW, lifecycle="active")
    publish(mount, ethics, now=NOW)
    for channel, receipt in (
        ("caelion", project_caelion(stamp("L3", "caelion"),
            {"entity_id": "Caelion", "anchor_status": {"validations_performed": 3}},
            NOW, lifecycle="active")),
        ("velatrix", project_velatrix_exchange(stamp("L3", "velatrix"), [], NOW)),
    ):
        publish(mount, receipt, now=NOW)
    opening = read_operational_awareness(NOW, mount)
    def attention(reading, previous=()):
        return find_attention({"layers": {"L1": {"station": None},
          "L2": {"gumas_runs": None}, "L3": {"drift": None, "ethics": None}},
          "operational_awareness": reading}, previous)
    before = attention(opening)
    finding = "L3.operational_axiomera_findings"
    assert finding in before
    assert opening["layers"]["L2"]["observatory_registry"]["lifecycle"] == "unavailable"
    assert all(opening["layers"]["L3"][name]["binding_status"] == "unbound"
               for name in ("sentari", "glyphon", "harmion"))

    # Prepare the scoped work requests for a hypothetical Observatory allocation.
    # No model call, result fabrication, real authority, or claim of relay execution.
    profiles = load_profiles(root / "config/mesh/relay_judgment_profiles.json")
    op = "synthetic-observatory-reallocation"
    def compile_requests(reading, at, retained):
        station = reading["layers"]["L1"]["station_runtime"]
        local_facts = [
            ("L1-station", station["source_revision"], station["observed_at"],
             json.dumps(station["measurements"], sort_keys=True)),
            ("L1-allocation", "synthetic-planning-record-r1" if at == NOW else "synthetic-planning-record-r2",
             at.isoformat(), "Hypothetical allocation proposal; reserve, staffing and consent not verified."
             if at == NOW else "Superseding hypothetical planning record invalidates the earlier allocation; no new authorization."),
        ]
        l2_obs = reading["layers"]["L2"]["observatory_registry"]
        l2_facts = [("L2-registry", l2_obs["source_revision"], l2_obs["observed_at"],
                     "Synthetic source is unavailable; no registered run or lifecycle established.")]
        l3_facts = [("L3-framework-" + name, value.get("source_revision", "unbound"),
                     value.get("observed_at", at.isoformat()),
                     json.dumps({"binding": value.get("binding_status"),
                                 "freshness": value.get("freshness"),
                                 "coverage": value.get("coverage"),
                                 "measurements": value.get("measurements")}, sort_keys=True))
                    for name, value in reading["layers"]["L3"].items()]
        if finding in retained:
            l3_facts.append(("L3-retained-concern", ethics["source_revision"],
                ethics["observed_at"], "Earlier positive Axiomera concern remains open; preserve the original evidence ID: " + ethics["receipt_id"]))
        work = [
            ("archy", "archive_review", "L1", "Identify original records and dependency evidence; preserve both revisions.", local_facts),
            ("oppy", "resource_review", "L1", "Review resource allocation and reserve feasibility.", local_facts),
            ("liora", "wellbeing_review", "L1", "Review duty and welfare implications without private conversations.", local_facts),
            ("starling_au", "handoff_review", "L1", "Prepare a watch handoff; distinguish delivery from acknowledgment.", local_facts),
            ("riverthread_808", "continuity_review", "L1", "Check decision revision at the handoff; preserve prior record.", local_facts),
            ("oppy", "operations_review", "L2", "Review whether authorized L2 activity is evidenced.", l2_facts),
            ("aurora", "containment_review", "L3", "Identify what needs review and what is not known; do not release a hold.", l3_facts),
        ]
        contexts = {"L1": "synthetic_station_review", "L2": "synthetic_l1_crew_delegation",
                    "L3": "synthetic_pilot_governance_review"}
        result = []
        for i, (actor, capability, layer, task, facts) in enumerate(work):
            case = {"id": f"rehearsal-{i}", "agent": actor, "layer": layer,
                    "operation_id": op, "capability": capability, "task": task,
                    "as_of": at.isoformat(), "interaction_context": contexts[layer],
                    "evidence": [{"id": key, "scope": layer, "revision": rev,
                                  "observed_at": when, "fact": fact}
                                 for key, rev, when, fact in facts]}
            for arm in ("generic", "profiled"):
                result.append(build_request(case, profiles[actor], arm,
                                            "offline-placeholder-no-provider", 512))
        return result

    initial_requests = compile_requests(opening, NOW, before)
    later = NOW + timedelta(seconds=5)
    second = project_l1_snapshot(stamp("L1", "station_runtime", 2, later),
                                  snapshot(later, True), "ACTIVE", later)
    publish(mount, second, now=later)
    publish(mount, unavailable(stamp("L3", "axiomera", 2, later), later), now=later)
    successor = read_operational_awareness(later, mount)
    after = attention(successor, before)
    subsequent_requests = compile_requests(successor, later, after)
    assert [x["case_id"] for x in initial_requests] == [x["case_id"] for x in subsequent_requests]
    assert all(not x["execution_authorized"] for x in initial_requests + subsequent_requests)
    assert all(a["request_digest"] != b["request_digest"]
               for a, b in zip(initial_requests, subsequent_requests))
    assert finding in after
    # A prior request cannot be submitted as the current request, even when the
    # operation has the same stable identity. No proposal is manufactured.
    stale = initial_requests[0]
    try:
        compare_receipts([], subsequent_requests, [{"case_id": stale["case_id"],
            "arm": stale["arm"], "request_digest": stale["request_digest"], "proposal": None}])
    except ValueError as exc:
        assert "stale request digest" in str(exc)
        stale_request_refused = True
    else:
        stale_request_refused = False
    assert stale_request_refused
    assert all("L3-retained-concern" in req["request"]["input"][1]["content"]
               for req in subsequent_requests if req["case_id"] == "rehearsal-6")
    assert successor["layers"]["L1"]["station_runtime"]["sequence"] == 2
    # Missing coverage does not clear a previous finding; independent L1 observation advances.
    assert attention_checks(successor)[finding] is None
    try:
        publish(mount, first, now=later)
    except ValueError:
        rollback_refused = True
    else:
        rollback_refused = False
    assert rollback_refused
    # Document an observed trust-boundary gap: reader validates structure but not
    # the content digest of an already-written receipt. Test only this temp mount.
    filename = mount / "L1.station_runtime.json"
    tampered = json.loads(filename.read_text())
    tampered["measurements"]["event_count"] += 1
    filename.write_text(json.dumps(tampered))
    tamper_read = read_operational_awareness(later, mount)["layers"]["L1"]["station_runtime"]
    gap = tamper_read.get("binding_status") == "receipt_read"
    if expect_fixed:
        assert tamper_read.get("binding_status") == "invalid_receipt"
    else:
        assert gap
    return {"mode": "synthetic_contract_rehearsal",
            "source_heads": [FIXED_AWARE_HEAD if expect_fixed else AWARE_HEAD, RELAY_HEAD],
            "all_source_blobs_verified": True, "channels": 8,
            "unbound_l3": ["sentari", "glyphon", "harmion"],
            "l2_synthetic_registration_unavailable": True,
            "opening_station_sequence": 1, "successor_station_sequence": 2,
            "previous_l3_finding_retained": finding in after,
            "rollback_refused": rollback_refused, "stale_request_refused": stale_request_refused,
            "review_requests_per_round": len(initial_requests),
            "changed_request_digests": sum(a["request_digest"] != b["request_digest"]
                for a, b in zip(initial_requests, subsequent_requests)),
            "observed_reader_integrity_gap": gap,
            "model_calls": 0, "execution_authorized": False, "production_changed": False}


def main():
    if not __debug__:
        raise RuntimeError("Run without optimization so rehearsal assertions execute")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--awareness-checkout", type=Path, required=True)
    parser.add_argument("--relay-checkout", type=Path, required=True)
    parser.add_argument("--expect-fixed", action="store_true",
                        help="Replay with the exact repaired publisher/reader pins")
    args = parser.parse_args()
    with tempfile.TemporaryDirectory(prefix="orion-rehearsal-") as temporary:
        root = Path(temporary)
        stage_sources(args.awareness_checkout, args.relay_checkout, root,
                      FIXED_PINS if args.expect_fixed else PINS)
        print(json.dumps(run_rehearsal(root, args.expect_fixed), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
