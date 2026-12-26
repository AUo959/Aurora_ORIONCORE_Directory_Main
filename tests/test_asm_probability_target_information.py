"""Tests for the G1.5 probability-target entropy measurement (queue item aurora-llm-asm-g15-tier-saturation)."""

from __future__ import annotations

import sys
from pathlib import Path
from unittest import TestCase

ROOT = Path(__file__).resolve().parents[1]
for _path in (str(ROOT / "GUMAS_SIM_2.5" / "SIM_ENGINE_OUTPUTS"), str(ROOT / "tools")):
    if _path not in sys.path:
        sys.path.insert(0, _path)

import asm_001_generator as generator  # noqa: E402

CHECK = TestCase()
CORNER = (0.66, 0.25, 0.09)


def test_a_constant_target_has_zero_entropy_and_is_scoped_out():
    info = generator.probability_target_information({"mask-full": [[CORNER] * 5, [CORNER] * 5]})
    row = info["mask-full"]
    CHECK.assertEqual((row["distinct_vectors"], row["joint_entropy_bits"], row["conditional_entropy_bits"]), (1, 0.0, 0.0))
    CHECK.assertIn("under mask-full the target carries no teacher signal", generator.probability_target_decision(info))


def test_a_moving_target_clears_the_floor():
    moving = [CORNER, (0.68, 0.25, 0.07), CORNER, (0.70, 0.24, 0.06), (0.68, 0.25, 0.07)]
    info = generator.probability_target_information({"mask-conflicts-treaties": [moving, list(reversed(moving))]})
    row = info["mask-conflicts-treaties"]
    CHECK.assertEqual(row["distinct_vectors"], 3)
    CHECK.assertGreater(row["conditional_entropy_bits"], generator.MIN_CONDITIONAL_ENTROPY_BITS)
    CHECK.assertIn("use as a signal under mask-conflicts-treaties", generator.probability_target_decision(info))


def test_tier_vector_orders_by_target_id_and_rounds():
    episode = {
        "targets": {
            "probability_targets": [
                {"target_id": "qsfe.tier2.x", "probability": 0.25},
                {"target_id": "qsfe.tier1.x", "probability": 0.6600000001},
                {"target_id": "qsfe.tier3.x", "probability": 0.09},
            ]
        }
    }
    CHECK.assertEqual(generator._tier_vector(episode), CORNER)
