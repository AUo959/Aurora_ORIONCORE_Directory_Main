"""
Agent Mode Bootstrap Demonstration
---------------------------------

This script simulates a bootstrap sequence for Aurora's symbolic relay network
without requiring any existing relay configuration files on disk. It
demonstrates how an Agent Mode integration could activate idle relays,
inject narrative firewall rules, validate anchoring and ethics protocols,
and perform a basic drift check for each relay.

Usage:
    python agent_mode_bootstrap_demo.py

Outputs:
    The script prints the status of each relay before and after the
    bootstrap operation. It also reports whether the anchor seed and
    ethics protocol are valid and whether the drift lock constraint is
    satisfied. No files are modified on disk; all operations occur in
    memory to provide a safe demonstration environment.
"""

import json
from datetime import datetime


def create_sample_relays():
    """Return a list of sample relay configuration objects.

    Each relay is modelled after the structure used in Aurora's symbolic
    infrastructure, with sensible default values for anchor seed,
    ethics protocol, drift lock, and metadata. These objects are
    intentionally simplified for demonstration purposes.
    """
    base_relays = [
        {
            "capsule_id": "ARCHY_LIVE_RELAY_v1",
            "role": "bridge_coordinator",
        },
        {
            "capsule_id": "OPPY_LIVE_RELAY_v1",
            "role": "vector_processor",
        },
        {
            "capsule_id": "STARLING_AU_LIVE_RELAY_v1",
            "role": "simulation_coordinator",
        },
        {
            "capsule_id": "LIORA_LIVE_RELAY_v1",
            "role": "handshake_coordinator",
        },
        {
            "capsule_id": "RIVERTHREAD_808_LIVE_RELAY_v1",
            "role": "stream_processor",
        },
    ]

    # Populate default fields common to all relays
    relays = []
    for relay in base_relays:
        relays.append(
            {
                **relay,
                "anchor_seed": "EOS_SEED_ORION",
                "ethics_protocol": "Picard_Delta_3",
                "glyph_agents": [
                    "Glyphon",
                    "Axiomera",
                    "Sentari",
                    "Caelion",
                    "Velatrix",
                    "Harmion",
                ],
                "relay_protocol": {
                    "drift_lock": "Δ 0.000",
                    "mesh_mode": "federated, ethics-bound",
                    "activation_phrase": f"ORION_{relay['capsule_id'].split('_')[0]}_RELAY_ACTIVATE//",
                },
                "meta": {
                    "status": "ready",
                    "last_synced": "2025-08-20T00:00:00Z",
                },
                # placeholder for narrative firewall; will be added during bootstrap
                "narrative_firewall": None,
            }
        )
    return relays


def activate_relays(relays):
    """Mark all relays as active and insert narrative firewall rules.

    Args:
        relays: List of relay configuration dicts.
    Returns:
        None (modifies relays in-place).
    """
    for relay in relays:
        meta = relay.get("meta", {})
        meta["status"] = "active"
        meta["last_synced"] = datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ")
        relay["meta"] = meta
        # Add a minimal narrative firewall rule
        relay["narrative_firewall"] = {
            "enabled": True,
            "reject_if_symbolic_without_grounding": True,
            "rules": [
                {
                    "when": {
                        "event.symbolic": True,
                        "requires": ["grounded_translation"],
                    },
                    "action": "reject",
                    "reason": "Symbolic content requires grounded translation for L1/L2 ingestion.",
                }
            ],
        }


def validate_anchor_and_ethics(relay):
    """Validate the anchor seed and ethics protocol of a relay.

    Args:
        relay: A relay configuration dict.
    Returns:
        A tuple (anchor_ok, ethics_ok) indicating whether the relay's
        anchor and ethics settings match the expected values.
    """
    anchor_ok = relay.get("anchor_seed") == "EOS_SEED_ORION"
    ethics_ok = relay.get("ethics_protocol") == "Picard_Delta_3"
    return anchor_ok, ethics_ok


def check_drift(relay):
    """Check the drift lock constraint for a relay.

    Args:
        relay: A relay configuration dict.
    Returns:
        True if the drift lock is set to Δ 0.000, False otherwise.
    """
    drift_lock = relay.get("relay_protocol", {}).get("drift_lock")
    return drift_lock == "Δ 0.000"


def run_bootstrap_demo():
    """Run the bootstrap demonstration and print results."""
    print("=== ORION Agent Mode Bootstrap Demo ===")
    relays = create_sample_relays()

    print("\nInitial relay statuses:")
    for relay in relays:
        print(f"  {relay['capsule_id']}: status = {relay['meta']['status']}")

    # Activate relays and inject narrative firewall
    activate_relays(relays)

    print("\nAfter activation:")
    for relay in relays:
        print(f"  {relay['capsule_id']}: status = {relay['meta']['status']}, last_synced = {relay['meta']['last_synced']}")

    # Validate anchor, ethics, and drift; print results
    print("\nValidation results:")
    for relay in relays:
        anchor_ok, ethics_ok = validate_anchor_and_ethics(relay)
        drift_ok = check_drift(relay)
        print(
            f"  {relay['capsule_id']}: anchor_ok={anchor_ok}, ethics_ok={ethics_ok}, drift_ok={drift_ok}, narrative_firewall={'enabled' if relay['narrative_firewall'] else 'disabled'}"
        )

    print("\nDemo complete. All relays have been activated and validated.\n")


if __name__ == "__main__":
    run_bootstrap_demo()