#!/usr/bin/env python3
"""Serialize a sealed ASM dataset into fixed-width features and targets for the run-1 baseline (TR-12)."""

# Training-readiness gate TR-12 (charter section 3.1). Pure Python and deterministic: the same
# frozen manifest, shard and split file always give the same rows and the same serialization hash.
# Vocabularies are fitted on the train split only. The serializer reads records and trains
# nothing; it refuses a manifest that is not frozen (G2 passed) or a shard whose hash differs.
#
# Run 1 is a privileged-observer world model (decision D2): its input is world_state_before plus
# the previous turn's targets of the same stream, never the epistemic trace. Targets are the
# minimum run-1 set: state_delta increments, event_labels, belief_delta_summary.

from __future__ import annotations

import hashlib
import json
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

sys.path.insert(0, str(Path(__file__).resolve().parent))

import asm_eval_harness as harness  # noqa: E402

SERIALIZER_VERSION = "asm-run1-serializer/0.1.0"
Episode = Dict[str, Any]


@dataclass(frozen=True)
class Vocabulary:
    """Fixed column orders, fitted on the train split."""

    state_paths: Tuple[str, ...]
    increment_paths: Tuple[str, ...]
    labels: Tuple[str, ...]
    belief_keys: Tuple[str, ...]

    def feature_width(self) -> int:
        """Return the number of feature columns (bias included)."""
        return len(self.state_paths) + len(self.increment_paths) + len(self.labels) + len(self.belief_keys) + 3

    def record(self) -> Dict[str, List[str]]:
        """Return the vocabulary as plain lists."""
        return {
            "state_paths": list(self.state_paths),
            "increment_paths": list(self.increment_paths),
            "labels": list(self.labels),
            "belief_keys": list(self.belief_keys),
        }


def _increments(episode: Episode) -> Dict[str, float]:
    return {op["path"]: float(op["value"]) for op in episode["targets"]["state_delta"] if op["op"] == "increment"}


def _is_number(value: Any) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def _numeric_leaves(state: Dict[str, Any]) -> Dict[str, float]:
    return {path: float(value) for path, value in harness.leaves(state).items() if _is_number(value)}


def fit_vocabulary(train: Sequence[Episode]) -> Vocabulary:
    """Return the column vocabularies seen in the train split, sorted."""
    state, increments, labels, beliefs = set(), set(), set(), set()
    for episode in train:
        state.update(_numeric_leaves(episode["input"]["world_state_before"]))
        increments.update(_increments(episode))
        labels.update(episode["targets"].get("event_labels", []))
        beliefs.update(episode["targets"].get("belief_delta_summary", {}))
    return Vocabulary(tuple(sorted(state)), tuple(sorted(increments)), tuple(sorted(labels)), tuple(sorted(beliefs)))


def previous_turns(episodes: Sequence[Episode]) -> Dict[str, Episode]:
    """Return episode_id -> the previous turn of the same stream."""
    by_turn = {(harness.stream_key(e), e["scenario"]["turn_index"]): e for e in episodes}
    return {
        episode["episode_id"]: by_turn[(key, turn - 1)]
        for (key, turn), episode in by_turn.items()
        if (key, turn - 1) in by_turn
    }


def _column(values: Dict[str, float], order: Sequence[str]) -> List[float]:
    return [values.get(name, 0.0) for name in order]


def features(episode: Episode, prior: Optional[Episode], vocab: Vocabulary) -> List[float]:
    """Return the feature row: state, previous increments, labels and beliefs, intervention, turn, bias."""
    targets = prior["targets"] if prior else {"state_delta": [], "event_labels": [], "belief_delta_summary": {}}
    previous = {"targets": targets}
    labels = set(targets.get("event_labels", []))
    scenario = episode["scenario"]
    return (
        _column(_numeric_leaves(episode["input"]["world_state_before"]), vocab.state_paths)
        + _column(_increments(previous), vocab.increment_paths)
        + [1.0 if label in labels else 0.0 for label in vocab.labels]
        + _column(targets.get("belief_delta_summary", {}), vocab.belief_keys)
        + [1.0 if episode["input"].get("intervention") else 0.0]
        + [scenario["turn_index"] / scenario["total_turns"], 1.0]
    )


def targets(episode: Episode, vocab: Vocabulary) -> List[float]:
    """Return the target row: increments, label indicators, belief deltas."""
    labels = set(episode["targets"].get("event_labels", []))
    return (
        _column(_increments(episode), vocab.increment_paths)
        + [1.0 if label in labels else 0.0 for label in vocab.labels]
        + _column(episode["targets"].get("belief_delta_summary", {}), vocab.belief_keys)
    )


@dataclass(frozen=True)
class SerializedDataset:
    """Rows per split plus the vocabulary and the content hash of the serialization."""

    vocab: Vocabulary
    rows: Dict[str, List[Dict[str, Any]]]
    dataset_id: str
    serialization_sha256: str


def _rows(episodes: Sequence[Episode], prior: Dict[str, Episode], vocab: Vocabulary) -> List[Dict[str, Any]]:
    return [
        {
            "episode_id": e["episode_id"],
            "x": features(e, prior.get(e["episode_id"]), vocab),
            "y": targets(e, vocab),
        }
        for e in sorted(episodes, key=lambda item: item["episode_id"])
    ]


def _digest(vocab: Vocabulary, rows: Dict[str, List[Dict[str, Any]]]) -> str:
    body = json.dumps({"version": SERIALIZER_VERSION, "vocab": vocab.record(), "rows": rows}, sort_keys=True)
    return hashlib.sha256(body.encode("utf-8")).hexdigest()


def load_sealed(manifest_path: Path, episodes_path: Path, splits_path: Path) -> Tuple[Dict[str, Any], Dict]:
    """Return (manifest, episodes grouped by split) after checking the seal and both hashes."""
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if manifest.get("status") != "frozen":
        raise ValueError("manifest is not frozen; run 1 reads only a sealed dataset (G2 passed)")
    harness.verify_shard(manifest, episodes_path)
    harness.verify_artifact(manifest, splits_path, "splits.json")
    splits = json.loads(splits_path.read_text(encoding="utf-8"))
    return manifest, harness.split_episodes(harness.read_jsonl(episodes_path), splits["families"])


def serialize(manifest_path: Path, episodes_path: Path, splits_path: Path) -> SerializedDataset:
    """Return the deterministic run-1 serialization of a sealed dataset."""
    manifest, grouped = load_sealed(manifest_path, episodes_path, splits_path)
    return serialize_grouped(manifest, grouped)


def serialize_grouped(manifest: Dict[str, Any], grouped: Dict[str, List[Episode]]) -> SerializedDataset:
    """Return the serialization of episodes already grouped by split."""
    vocab = fit_vocabulary(grouped.get("train", []))
    prior = previous_turns([e for split in grouped.values() for e in split])
    rows = {split: _rows(episodes, prior, vocab) for split, episodes in sorted(grouped.items())}
    return SerializedDataset(vocab, rows, manifest["dataset_id"], _digest(vocab, rows))
