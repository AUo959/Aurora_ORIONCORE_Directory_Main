"""Tests for tools/asm_trace_compare.py (cross-platform trace equivalence)."""

from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))

import asm_trace_compare as compare  # noqa: E402

BASE = {
    "network": {"network_hash": "sha256:aa", "agent_count": 551},
    "forecast": {"outcomes": [{"label": "tier1", "probability": 0.66}]},
    "snapshots": [{"aggregate_beliefs": [{"belief_mean": 0.1 + 0.2, "belief_variance": 1e-3}]}],
}


def _write(tmp_path: Path, name: str, records) -> Path:
    path = tmp_path / name
    path.write_text("".join(json.dumps(r, sort_keys=True) + "\n" for r in records), encoding="utf-8")
    return path


def _variant(**changes):
    record = json.loads(json.dumps(BASE))
    for key, value in changes.items():
        if key == "mean":
            record["snapshots"][0]["aggregate_beliefs"][0]["belief_mean"] = value
        elif key == "hash":
            record["network"]["network_hash"] = value
        elif key == "probability":
            record["forecast"]["outcomes"][0]["probability"] = value
        elif key == "extra":
            record["extra"] = value
    return record


def test_identical_shards_are_byte_identical(tmp_path):
    left = _write(tmp_path, "a.jsonl", [BASE])
    report = compare.compare(left, _write(tmp_path, "b.jsonl", [BASE]))
    assert report["byte_identical"] and report["equivalent"]


def test_last_place_float_and_network_hash_differences_are_equivalent(tmp_path):
    import math

    moved = math.nextafter(BASE["snapshots"][0]["aggregate_beliefs"][0]["belief_mean"], 1.0)
    left = _write(tmp_path, "a.jsonl", [BASE])
    right = _write(tmp_path, "b.jsonl", [_variant(mean=moved, hash="sha256:bb")])
    report = compare.compare(left, right)
    assert not report["byte_identical"]
    assert report["equivalent"]
    assert report["platform_field_differences"] == {"/network/network_hash": 1}
    assert 0 < report["max_float_gap_within_tolerance"] < 1e-15


def test_a_real_difference_is_not_equivalent(tmp_path):
    left = _write(tmp_path, "a.jsonl", [BASE])
    report = compare.compare(left, _write(tmp_path, "b.jsonl", [_variant(probability=0.65)]))
    assert not report["equivalent"]
    assert report["mismatches"] == {"/forecast/outcomes[]/probability": 1}


def test_extra_keys_or_records_are_not_equivalent(tmp_path):
    left = _write(tmp_path, "a.jsonl", [BASE])
    assert not compare.compare(left, _write(tmp_path, "b.jsonl", [_variant(extra=1)]))["equivalent"]
    assert not compare.compare(left, _write(tmp_path, "c.jsonl", [BASE, BASE]))["equivalent"]
    assert compare.main([str(left), str(_write(tmp_path, "d.jsonl", [_variant(probability=0.5)]))]) == 1
