#!/usr/bin/env python3
"""
GUMAS L2 Simulation Engine
============================
Anchor: GUMAS-ENGINE-CORE-V1
Seed: EOS_SEED_ORION
Ethics: Picard_Delta_3
DLP: L2_ENGINE_CORE
Version: 1.0.0

The missing keystone: a turn-based simulation engine that loads
GUMAS entity definitions, initializes galactic state, and runs
multi-agent simulation ticks using the parametric models documented
in PR_L2_GUMAS_ARCHITECTURAL_ENHANCEMENTS and the Runtime Reference
Packet v0.4.

Public API:
    engine = GUMASEngine()
    engine.init_scenario()                       # or init_scenario(state)
    result = engine.step()                       # advance one turn
    state  = engine.get_state()                  # snapshot
    engine.inject_event(event)                   # queue external event
    engine.run(n_turns=10)                       # batch run
    engine.export_state("snapshot.json")         # JSON export

Integration points:
    - Consumes: modules.gumas.models (data structures)
    - Consumes: modules.gumas.formulas (pure simulation math)
    - Consumes: modules.gumas.scenarios (canonical entity loader)
    - Consumed by: src.aurora_orchestrator (as L2 workload)
    - Consumed by: src.bridges.l2_meta_agent_bridge (relay commands)
    - Monitored by: modules.gumas.api.routes (ethics evaluation)

Design Principles:
    - Stdlib only (no numpy/scipy required at runtime)
    - Seed-based reproducibility
    - Full DLP audit trail per tick
    - Every state mutation logged in TickResult
    - Ethics-checkable: every significant action can be routed to
      the existing GUMAS Ethics API for Picard_Delta_3 compliance
"""

from __future__ import annotations

import json
import logging
import random
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional

from modules.gumas.formulas import (
    apply_bias_hooks,
    calc_bias_evolution,
    calc_coalition_stability,
    calc_coalition_utility,
    calc_deescalation_probability,
    calc_double_agent_risk,
    calc_reputation_after_decay,
    calc_treaty_breach_score,
    calc_trust_update,
    is_treaty_breach,
)
from modules.gumas.models import (
    BiasType,
    CoalitionState,
    CoalitionType,
    ConflictPhase,
    ConflictState,
    EventType,
    FactionState,
    GUMASState,
    LeaderState,
    SimulationEvent,
    TickResult,
    TreatyPhase,
    TreatyState,
)
from modules.gumas.scenarios import build_default_scenario

logger = logging.getLogger(__name__)


# ============================================================================
# ENGINE
# ============================================================================

class GUMASEngine:
    """
    L2 GUMAS multi-agent galactic simulation engine.

    Manages a GUMASState and advances it turn-by-turn through
    conflict resolution, diplomacy, bias evolution, treaty
    enforcement, and espionage mechanics.

    Usage:
        engine = GUMASEngine(seed=42)
        engine.init_scenario()
        for _ in range(20):
            result = engine.step()
            print(f"Turn {result.turn}: {len(result.events_generated)} events")
        engine.export_state("output.json")
    """

    def __init__(
        self,
        seed: int = 42,
        ethics_callback: Optional[Callable[[str, Dict[str, Any]], bool]] = None,
    ):
        """
        Args:
            seed: RNG seed for reproducibility.
            ethics_callback: Optional callable(action_type, params) -> bool.
                If provided, called before significant state mutations.
                Return False to block the action (Picard_Delta_3 veto).
                If None, all actions proceed (ethics checked externally).
        """
        self._seed = seed
        self._rng = random.Random(seed)
        self._state: Optional[GUMASState] = None
        self._ethics_callback = ethics_callback
        self._initialized = False

        logger.info(
            "GUMASEngine created (seed=%d, ethics_callback=%s)",
            seed,
            "attached" if ethics_callback else "none",
        )

    # ------------------------------------------------------------------ #
    # PUBLIC API                                                          #
    # ------------------------------------------------------------------ #

    def init_scenario(
        self,
        state: Optional[GUMASState] = None,
        scenario_id: str = "gumas_canonical_v1",
    ) -> GUMASState:
        """
        Initialize the simulation with a scenario.

        Args:
            state: Pre-built GUMASState. If None, loads the canonical
                   default scenario from scenarios.py.
            scenario_id: Scenario identifier (used if state is None).

        Returns:
            The initialized GUMASState.
        """
        if state is not None:
            self._state = state
        else:
            self._state = build_default_scenario(
                scenario_id=scenario_id,
                seed=self._seed,
            )

        self._rng = random.Random(self._state.seed)
        self._initialized = True

        logger.info(
            "Scenario initialized: %s (factions=%d, leaders=%d, conflicts=%d, seed=%d)",
            self._state.scenario_id,
            len(self._state.factions),
            len(self._state.leaders),
            len(self._state.conflicts),
            self._state.seed,
        )

        return self._state

    def step(self) -> TickResult:
        """
        Advance the simulation by one turn.

        Tick lifecycle:
            1. Process injected events from queue
            2. Update leader bias hooks
            3. Evaluate conflicts (de-escalation, phase transitions)
            4. Evaluate treaties (breach detection, reputation decay)
            5. Run diplomacy tick (trust updates, espionage checks)
            6. Generate emergent events
            7. Record TickResult and append to history

        Returns:
            TickResult with full audit of what happened this turn.
        """
        self._require_init()
        assert self._state is not None  # for type checker

        self._state.turn += 1
        turn = self._state.turn

        result = TickResult(turn=turn)

        # Phase 1: Process injected events
        self._process_event_queue(result)

        # Phase 2: Update leader bias hooks
        self._update_leader_hooks(result)

        # Phase 3: Conflict evaluation
        self._evaluate_conflicts(result)

        # Phase 4: Treaty evaluation
        self._evaluate_treaties(result)

        # Phase 4.5: Peacetime recovery (the missing half)
        self._peacetime_recovery(result)

        # Phase 5: Diplomacy tick
        self._diplomacy_tick(result)

        # Phase 5.5: Coalition lifecycle
        self._coalition_lifecycle(result)

        # Phase 6: Emergent events
        self._generate_emergent_events(result)

        # Record
        self._state.history.append(result)

        logger.info(
            "Turn %d complete: %d events processed, %d generated, %d state changes",
            turn,
            len(result.events_processed),
            len(result.events_generated),
            len(result.state_changes),
        )

        return result

    def run(self, n_turns: int = 10) -> List[TickResult]:
        """Run n_turns of simulation. Returns list of TickResults."""
        self._require_init()
        results = []
        for _ in range(n_turns):
            results.append(self.step())
        return results

    def get_state(self) -> GUMASState:
        """Return the current simulation state."""
        self._require_init()
        assert self._state is not None
        return self._state

    def inject_event(self, event: SimulationEvent) -> None:
        """
        Queue an external event for processing on the next tick.

        Args:
            event: SimulationEvent to inject. event.injected will be
                   set to True automatically.
        """
        self._require_init()
        assert self._state is not None
        event.injected = True
        event.turn = self._state.turn + 1
        self._state.event_queue.append(event)

        logger.info(
            "Event injected: %s (type=%s, source=%s, target=%s)",
            event.event_id,
            event.event_type.value,
            event.source_faction,
            event.target_faction,
        )

    def export_state(self, path: str, include_history: bool = True) -> None:
        """Export current state to JSON file."""
        self._require_init()
        assert self._state is not None
        data = self._state.to_dict(include_history=include_history)
        data["dlp"] = {
            "anchor": "GUMAS-ENGINE-CORE-V1",
            "export_timestamp": datetime.now(timezone.utc).isoformat(),
            "seed": self._state.seed,
            "turns_completed": self._state.turn,
        }
        output = Path(path)
        output.parent.mkdir(parents=True, exist_ok=True)
        with open(output, "w") as f:
            json.dump(data, f, indent=2, default=str)
        logger.info("State exported to %s", path)

    # ------------------------------------------------------------------ #
    # PHASE 1: EVENT QUEUE                                                #
    # ------------------------------------------------------------------ #

    def _process_event_queue(self, result: TickResult) -> None:
        """Drain and process all queued events."""
        assert self._state is not None
        queue = self._state.event_queue
        self._state.event_queue = []

        for event in queue:
            self._apply_event(event, result)
            result.events_processed.append(event)

    def _apply_event(self, event: SimulationEvent, result: TickResult) -> None:
        """Apply a single event's effects to the world state."""
        assert self._state is not None
        handler = self._EVENT_HANDLERS.get(event.event_type)
        if handler:
            handler(self, event, result)
        else:
            logger.warning("No handler for event type: %s", event.event_type.value)

    def _handle_military_escalation(
        self, event: SimulationEvent, result: TickResult,
    ) -> None:
        assert self._state is not None
        src = event.source_faction
        tgt = event.target_faction
        if not src or not tgt:
            return

        severity = event.severity

        # Find or create conflict
        conflict = self._find_conflict(src, tgt)
        if conflict is None:
            cid = f"conflict_{src}_{tgt}_{self._state.turn}"
            conflict = ConflictState(
                conflict_id=cid,
                parties=[src, tgt],
                phase=ConflictPhase.ESCALATION,
            )
            self._state.conflicts[cid] = conflict
            result.state_changes.append({
                "type": "conflict_created",
                "conflict_id": cid,
                "parties": [src, tgt],
            })

        # Escalate phase
        phase_order = [
            ConflictPhase.PEACE, ConflictPhase.TENSION,
            ConflictPhase.ESCALATION, ConflictPhase.OPEN_CONFLICT,
        ]
        idx = phase_order.index(conflict.phase) if conflict.phase in phase_order else 2
        new_idx = min(idx + 1, len(phase_order) - 1)
        old_phase = conflict.phase
        conflict.phase = phase_order[new_idx]

        # Increase war costs
        conflict.war_cost_estimate[src] = min(
            1.0, conflict.war_cost_estimate.get(src, 0.3) + severity * 0.2
        )
        conflict.war_cost_estimate[tgt] = min(
            1.0, conflict.war_cost_estimate.get(tgt, 0.3) + severity * 0.3
        )

        # Trust hit
        self._adjust_trust(src, tgt, -severity * 0.15, result)

        result.state_changes.append({
            "type": "conflict_escalation",
            "conflict_id": conflict.conflict_id,
            "old_phase": old_phase.value,
            "new_phase": conflict.phase.value,
            "severity": severity,
        })

    def _handle_diplomatic_overture(
        self, event: SimulationEvent, result: TickResult,
    ) -> None:
        assert self._state is not None
        src = event.source_faction
        tgt = event.target_faction
        if not src or not tgt:
            return

        # Trust boost
        bonus = event.parameters.get("trust_bonus", 0.1)
        self._adjust_trust(src, tgt, bonus, result)

        # Check if this enables mediation on active conflicts
        for conflict in self._state.conflicts.values():
            if src in conflict.parties and tgt in conflict.parties:
                if not conflict.mediation_available:
                    mediator = event.parameters.get("mediator_id")
                    if mediator and mediator in self._state.factions:
                        conflict.mediation_available = True
                        conflict.mediator_id = mediator
                        result.state_changes.append({
                            "type": "mediation_enabled",
                            "conflict_id": conflict.conflict_id,
                            "mediator": mediator,
                        })

    def _handle_economic_shock(
        self, event: SimulationEvent, result: TickResult,
    ) -> None:
        assert self._state is not None
        tgt = event.target_faction
        if not tgt or tgt not in self._state.factions:
            return

        faction = self._state.factions[tgt]
        shock = event.severity * 0.3
        faction.economic_strength = max(0.05, faction.economic_strength - shock)
        faction.population_stability = max(0.05, faction.population_stability - shock * 0.5)

        # Stress the leader
        leader = self._get_faction_leader(tgt)
        if leader:
            leader.economic_shock += event.severity
            leader.war_pressure = min(1.0, leader.war_pressure + shock * 0.3)

        result.state_changes.append({
            "type": "economic_shock",
            "faction": tgt,
            "severity": event.severity,
            "new_economic_strength": faction.economic_strength,
        })

    def _handle_espionage_exposure(
        self, event: SimulationEvent, result: TickResult,
    ) -> None:
        assert self._state is not None
        src = event.source_faction  # the spy's origin
        tgt = event.target_faction  # the exposed target
        if not src or not tgt:
            return

        # Major trust hit
        self._adjust_trust(tgt, src, -0.25, result)

        # Leader stress
        leader = self._get_faction_leader(tgt)
        if leader:
            leader.betrayals += 1
            # Hyper-rationalism paranoia branch check (PR Section 5.2)
            if leader.dominant_bias == BiasType.HYPER_RATIONALISM:
                paranoia_threshold = event.parameters.get("paranoia_threshold", 0.4)
                institutional_trust = leader.institutional_control
                if institutional_trust < paranoia_threshold:
                    result.state_changes.append({
                        "type": "paranoia_purge_triggered",
                        "leader": leader.leader_id,
                        "institutional_trust": institutional_trust,
                    })
                    leader.oversight_resistance = min(1.0, leader.oversight_resistance + 0.2)

        result.state_changes.append({
            "type": "espionage_exposed",
            "spy_origin": src,
            "target": tgt,
            "severity": event.severity,
        })

    def _handle_treaty_violation(
        self, event: SimulationEvent, result: TickResult,
    ) -> None:
        assert self._state is not None
        violator = event.source_faction
        treaty_id = event.parameters.get("treaty_id")
        if not violator or not treaty_id:
            return

        treaty = self._state.treaties.get(treaty_id)
        if not treaty or not treaty.is_active:
            return

        # Run breach detection formula
        action_severity = event.severity
        is_direct = event.parameters.get("is_direct_action", True)
        trust = 0.5
        for other in treaty.parties:
            if other != violator and other in self._state.factions:
                trust = self._state.factions[other].trust_scores.get(violator, 0.5)
                break

        breach_score = calc_treaty_breach_score(
            action_severity=action_severity,
            is_direct_action=is_direct,
            treaty_ambiguity=treaty.ambiguity_tolerance,
            faction_trust=trust,
        )

        if is_treaty_breach(breach_score, treaty.violation_threshold):
            treaty.breach_count[violator] = treaty.breach_count.get(violator, 0) + 1
            treaty.breach_history.append({
                "turn": self._state.turn,
                "violator": violator,
                "breach_score": round(breach_score, 4),
                "severity": action_severity,
            })

            # Reputation hit
            faction = self._state.factions.get(violator)
            if faction:
                faction.reputation = calc_reputation_after_decay(
                    base_reputation=faction.reputation,
                    breach_penalty=-0.1,
                    breach_count=treaty.breach_count[violator],
                    turns_since_last_breach=0,
                )

            # Check treaty collapse threshold
            total_breaches = sum(treaty.breach_count.values())
            if total_breaches >= 3:
                treaty.phase = TreatyPhase.COLLAPSED
                treaty.is_active = False
                result.state_changes.append({
                    "type": "treaty_collapsed",
                    "treaty_id": treaty_id,
                    "total_breaches": total_breaches,
                })

            result.state_changes.append({
                "type": "treaty_breach_confirmed",
                "treaty_id": treaty_id,
                "violator": violator,
                "breach_score": round(breach_score, 4),
                "cumulative_breaches": treaty.breach_count[violator],
            })

    def _handle_mediation_offer(
        self, event: SimulationEvent, result: TickResult,
    ) -> None:
        assert self._state is not None
        mediator = event.source_faction
        conflict_id = event.parameters.get("conflict_id")
        if not mediator or not conflict_id:
            return

        conflict = self._state.conflicts.get(conflict_id)
        if not conflict:
            return

        # Check mediator neutrality (PR: neutrality_requirement 0.7)
        neutrality_ok = True
        for party in conflict.parties:
            trust = self._state.factions.get(party, FactionState(
                faction_id="", name="", faction_type=FactionType.FEDERATION
            )).trust_scores.get(mediator, 0.5)
            if trust < 0.3:
                neutrality_ok = False
                break

        if neutrality_ok:
            conflict.mediation_available = True
            conflict.mediator_id = mediator
            result.state_changes.append({
                "type": "mediation_accepted",
                "conflict_id": conflict_id,
                "mediator": mediator,
            })
        else:
            result.state_changes.append({
                "type": "mediation_rejected",
                "conflict_id": conflict_id,
                "mediator": mediator,
                "reason": "neutrality_insufficient",
            })

    # ------------------------------------------------------------------ #
    # CONSTRUCTIVE EVENT HANDLERS                                          #
    # ------------------------------------------------------------------ #

    def _handle_trade_agreement(
        self, event: SimulationEvent, result: TickResult,
    ) -> None:
        """
        Bilateral trade deal. Both parties gain economically.
        Trust improves. This is how economies grow between wars.

        Magnitude: +0.03-0.06 economic per party (modest).
        Compare to ECONOMIC_SHOCK: -0.10-0.25 (harsh).
        Trade builds slowly. Shocks hit fast. That's the asymmetry.
        """
        assert self._state is not None
        source = self._state.factions.get(event.source_faction or "")
        target = self._state.factions.get(event.target_faction or "")
        if not source or not target:
            return

        trade_value = event.parameters.get("trade_value", 0.04)

        for faction in (source, target):
            ceiling = faction.economic_potential
            if faction.economic_strength < ceiling:
                gain = min(trade_value, ceiling - faction.economic_strength)
                faction.economic_strength = min(
                    ceiling, faction.economic_strength + gain
                )

        # Trade builds trust
        self._adjust_trust(
            event.source_faction or "",
            event.target_faction or "",
            0.02,
            result,
        )

        result.state_changes.append({
            "type": "trade_agreement_executed",
            "source": event.source_faction,
            "target": event.target_faction,
            "trade_value": round(trade_value, 4),
        })

    def _handle_economic_boom(
        self, event: SimulationEvent, result: TickResult,
    ) -> None:
        """
        Domestic economic expansion. Requires peace and stability.

        Magnitude: +0.04-0.07 economic, +0.02 population stability.
        Capped at economic_potential.
        """
        assert self._state is not None
        faction = self._state.factions.get(event.target_faction or "")
        if not faction:
            return

        boom = event.severity * 0.10  # severity 0.3-0.7 → 0.03-0.07
        ceiling = faction.economic_potential
        if faction.economic_strength < ceiling:
            gain = min(boom, ceiling - faction.economic_strength)
            faction.economic_strength += gain

        faction.population_stability = min(
            1.0, faction.population_stability + 0.02
        )

        # Boom boosts leader legitimacy
        leader = self._get_faction_leader(event.target_faction or "")
        if leader:
            leader.public_legitimacy = min(
                1.0, leader.public_legitimacy + 0.02
            )

        result.state_changes.append({
            "type": "economic_boom_realized",
            "faction": event.target_faction,
            "gain": round(boom, 4),
            "new_econ": round(faction.economic_strength, 4),
        })

    def _handle_technology_breakthrough(
        self, event: SimulationEvent, result: TickResult,
    ) -> None:
        """
        Tech breakthrough. Boosts technology, small military and economic
        spillover. This is how factions differentiate over time.

        Magnitude: +0.03-0.05 tech, +0.01 military, +0.01 economic.
        """
        assert self._state is not None
        faction = self._state.factions.get(event.target_faction or "")
        if not faction:
            return

        tech_gain = 0.03 + event.severity * 0.04
        faction.technology_level = min(1.0, faction.technology_level + tech_gain)
        faction.military_strength = min(1.0, faction.military_strength + 0.01)
        ceiling = faction.economic_potential
        faction.economic_strength = min(ceiling, faction.economic_strength + 0.01)

        result.state_changes.append({
            "type": "technology_breakthrough_realized",
            "faction": event.target_faction,
            "tech_gain": round(tech_gain, 4),
            "new_tech": round(faction.technology_level, 4),
        })

    def _handle_cultural_movement(
        self, event: SimulationEvent, result: TickResult,
    ) -> None:
        """
        Cultural movement stabilizes population and builds soft power.

        Magnitude: +0.03-0.06 population stability, +0.01 trust with
        one neighbor. Culture is glue.
        """
        assert self._state is not None
        faction = self._state.factions.get(event.target_faction or "")
        if not faction:
            return

        stabilization = 0.03 + event.severity * 0.05
        faction.population_stability = min(
            1.0, faction.population_stability + stabilization
        )

        # Cultural soft power: small trust gain with a random neighbor
        partner = event.parameters.get("cultural_partner")
        if partner:
            self._adjust_trust(
                event.target_faction or "", partner,
                0.01, result,
            )

        leader = self._get_faction_leader(event.target_faction or "")
        if leader:
            leader.public_legitimacy = min(
                1.0, leader.public_legitimacy + 0.01
            )

        result.state_changes.append({
            "type": "cultural_movement_effect",
            "faction": event.target_faction,
            "stabilization": round(stabilization, 4),
        })

    def _handle_infrastructure_investment(
        self, event: SimulationEvent, result: TickResult,
    ) -> None:
        """
        Post-war reconstruction or peacetime infrastructure program.
        This is the discrete replacement for background recovery.

        Magnitude: +0.03-0.05 economic, +0.02 population stability,
        +0.01 leader legitimacy. Capped at economic_potential.
        """
        assert self._state is not None
        faction = self._state.factions.get(event.target_faction or "")
        if not faction:
            return

        investment = 0.03 + event.severity * 0.04
        ceiling = faction.economic_potential
        if faction.economic_strength < ceiling:
            gain = min(investment, ceiling - faction.economic_strength)
            faction.economic_strength += gain

        faction.population_stability = min(
            1.0, faction.population_stability + 0.02
        )

        leader = self._get_faction_leader(event.target_faction or "")
        if leader:
            leader.public_legitimacy = min(
                1.0, leader.public_legitimacy + 0.01
            )
            leader.elite_support = min(
                1.0, leader.elite_support + 0.01
            )

        result.state_changes.append({
            "type": "infrastructure_investment_executed",
            "faction": event.target_faction,
            "investment": round(investment, 4),
            "new_econ": round(faction.economic_strength, 4),
        })

    # ------------------------------------------------------------------ #
    # NEW HANDLERS: INTERNAL_COUP, LEADER_CHANGE, TREATY_PROPOSAL,       #
    #               INTELLIGENCE_LEAK, HUMANITARIAN_CRISIS, CUSTOM        #
    # ------------------------------------------------------------------ #

    def _handle_internal_coup(
        self, event: SimulationEvent, result: TickResult,
    ) -> None:
        """
        Internal coup attempt against the target faction's leader.

        Severity governs outcome:
          - severity > 0.7: coup succeeds → cascades to LEADER_CHANGE
          - severity <= 0.7: coup fails → scandal, instability, leader weakened

        Both outcomes damage faction stability and neighbor trust.
        """
        assert self._state is not None
        fid = event.target_faction
        if not fid or fid not in self._state.factions:
            return

        faction = self._state.factions[fid]
        leader = self._get_faction_leader(fid)
        if not leader:
            return

        coup_succeeds = event.severity > 0.7

        # Both outcomes: instability
        faction.population_stability = max(
            0.05, faction.population_stability - event.severity * 0.15
        )
        leader.scandals += 1

        # Neighbor trust wobble (instability is contagious)
        for other_fid in self._state.factions:
            if other_fid != fid:
                self._adjust_trust(other_fid, fid, -0.05, result)

        if coup_succeeds:
            # Leader overthrown — cascade to LEADER_CHANGE
            leader.elite_support = max(0.0, leader.elite_support - 0.4)
            leader.public_legitimacy = max(0.0, leader.public_legitimacy - 0.3)

            # Generate cascading leader change
            change_event = SimulationEvent(
                event_id=f"coup_succession_{fid}_{self._state.turn}",
                event_type=EventType.LEADER_CHANGE,
                turn=self._state.turn,
                target_faction=fid,
                severity=event.severity,
                parameters={
                    "reason": "coup_success",
                    "deposed_leader_id": leader.leader_id,
                },
                description=(
                    f"Successful coup in {faction.name}: "
                    f"{leader.name} overthrown"
                ),
            )
            self._stamp_provenance(change_event, parent=event)
            result.events_generated.append(change_event)
            self._apply_event(change_event, result)

            result.state_changes.append({
                "type": "coup_succeeded",
                "faction": fid,
                "deposed_leader": leader.leader_id,
                "severity": event.severity,
            })
        else:
            # Failed coup: leader survives but weakened
            leader.public_legitimacy = max(
                0.1, leader.public_legitimacy - 0.15
            )
            leader.elite_support = max(0.1, leader.elite_support - 0.2)
            leader.war_pressure = min(1.0, leader.war_pressure + 0.1)

            result.state_changes.append({
                "type": "coup_failed",
                "faction": fid,
                "leader": leader.leader_id,
                "severity": event.severity,
                "new_legitimacy": round(leader.public_legitimacy, 4),
                "new_elite_support": round(leader.elite_support, 4),
            })

    def _handle_leader_change(
        self, event: SimulationEvent, result: TickResult,
    ) -> None:
        """
        Leadership transition — orderly or post-coup.

        If parameters['new_leader_id'] is specified, use that leader.
        Otherwise, generate a successor with shifted bias and fresh metrics.

        Post-coup successions are harsher: lower starting legitimacy,
        higher oversight resistance.
        """
        assert self._state is not None
        fid = event.target_faction
        if not fid or fid not in self._state.factions:
            return

        faction = self._state.factions[fid]
        old_leader = self._get_faction_leader(fid)
        is_post_coup = event.parameters.get("reason") == "coup_success"

        # Check if a specific replacement was designated
        new_leader_id = event.parameters.get("new_leader_id")
        new_leader = self._state.leaders.get(new_leader_id or "")

        if new_leader and new_leader.faction_id == fid:
            # Designated successor exists in roster
            faction.leader_id = new_leader.leader_id
        elif old_leader:
            # Generate successor: shifted bias, fresh metrics
            # Pick a different bias from the pool
            bias_pool = [b for b in BiasType if b != old_leader.dominant_bias]
            new_bias = self._rng.choice(bias_pool)

            successor_id = f"successor_{fid}_{self._state.turn}"
            successor = LeaderState(
                leader_id=successor_id,
                name=f"New Leader of {faction.name}",
                role=f"Leader of {faction.name}",
                faction_id=fid,
                dominant_bias=new_bias,
                bias_intensity=0.4 + self._rng.random() * 0.3,
                plasticity=0.3 + self._rng.random() * 0.2,
                public_legitimacy=0.4 if is_post_coup else 0.6,
                elite_support=0.3 if is_post_coup else 0.5,
                institutional_control=0.3 if is_post_coup else 0.5,
                oversight_resistance=0.5 if is_post_coup else 0.3,
                war_pressure=old_leader.war_pressure * 0.5,
            )
            self._state.leaders[successor_id] = successor
            faction.leader_id = successor_id

            result.state_changes.append({
                "type": "leader_replaced",
                "faction": fid,
                "old_leader": old_leader.leader_id,
                "new_leader": successor_id,
                "new_bias": new_bias.value,
                "is_post_coup": is_post_coup,
                "new_legitimacy": round(successor.public_legitimacy, 4),
            })
        else:
            return  # No leader to replace, no-op

        # Neighbor trust uncertainty (new leader = unknown quantity)
        trust_wobble = -0.08 if is_post_coup else -0.03
        for other_fid in self._state.factions:
            if other_fid != fid:
                self._adjust_trust(other_fid, fid, trust_wobble, result)

    def _handle_treaty_proposal(
        self, event: SimulationEvent, result: TickResult,
    ) -> None:
        """
        One faction proposes a treaty to another.

        Accept/reject determined by: bilateral trust, leader diplomacy_openness,
        absence of active conflicts between them. Accepted treaties enter
        RATIFIED phase with a trust boost; rejections cause a mild trust penalty.

        Parameters:
            enforcement_level (float): 0.3-0.8, defaults to 0.5
            terms (dict): treaty terms, passed through
        """
        assert self._state is not None
        src = event.source_faction
        tgt = event.target_faction
        if not src or not tgt:
            return
        if src not in self._state.factions or tgt not in self._state.factions:
            return

        # Check for existing active treaty between these parties
        for treaty in self._state.treaties.values():
            if (treaty.is_active
                    and src in treaty.parties
                    and tgt in treaty.parties):
                return  # Already have an active treaty

        # Check for active conflict
        conflict = self._find_conflict(src, tgt)
        if conflict and conflict.phase in (
            ConflictPhase.OPEN_CONFLICT, ConflictPhase.ESCALATION,
        ):
            result.state_changes.append({
                "type": "treaty_proposal_rejected",
                "reason": "active_conflict",
                "proposer": src,
                "target": tgt,
            })
            return

        # Acceptance probability
        trust = self._state.factions[tgt].trust_scores.get(src, 0.5)
        target_leader = self._get_faction_leader(tgt)
        openness = target_leader.diplomacy_openness if target_leader else 0.5

        accept_p = (trust * 0.5 + openness * 0.3 + 0.1)
        accept_p = min(0.85, accept_p)  # Never certain

        if self._rng.random() < accept_p:
            # Treaty accepted → create and ratify
            enforcement = event.parameters.get("enforcement_level", 0.5)
            treaty_id = f"treaty_{src}_{tgt}_{self._state.turn}"
            treaty = TreatyState(
                treaty_id=treaty_id,
                parties=[src, tgt],
                phase=TreatyPhase.RATIFICATION,
                enforcement_level=max(0.3, min(0.8, enforcement)),
                is_active=True,
            )
            if "terms" in event.parameters:
                treaty.terms = event.parameters["terms"]

            self._state.treaties[treaty_id] = treaty

            # Trust boost from successful diplomacy
            self._adjust_trust(src, tgt, 0.08, result)

            result.state_changes.append({
                "type": "treaty_ratified",
                "treaty_id": treaty_id,
                "proposer": src,
                "acceptor": tgt,
                "enforcement_level": round(treaty.enforcement_level, 4),
            })
        else:
            # Rejected — mild trust penalty
            self._adjust_trust(src, tgt, -0.03, result)

            result.state_changes.append({
                "type": "treaty_proposal_rejected",
                "reason": "target_declined",
                "proposer": src,
                "target": tgt,
                "trust": round(trust, 4),
                "accept_probability": round(accept_p, 4),
            })

    def _handle_intelligence_leak(
        self, event: SimulationEvent, result: TickResult,
    ) -> None:
        """
        Classified intelligence leaked — damages institutions and trust.

        source_faction: origin of the leak (the leaking party)
        target_faction: whose intelligence was compromised

        Effects:
          - Target leader institutional_control drops
          - Bilateral trust drops (both directions)
          - Reputation damage for target (embarrassment)
          - If severity > 0.6 and espionage exists: cascade to ESPIONAGE_EXPOSURE
        """
        assert self._state is not None
        src = event.source_faction
        tgt = event.target_faction
        if not tgt or tgt not in self._state.factions:
            return

        # Target institution damage
        target_leader = self._get_faction_leader(tgt)
        if target_leader:
            target_leader.institutional_control = max(
                0.1,
                target_leader.institutional_control - event.severity * 0.15,
            )
            target_leader.betrayals += 1

        # Target reputation hit (embarrassment of leaked intel)
        faction = self._state.factions[tgt]
        faction.reputation = max(0.1, faction.reputation - event.severity * 0.08)

        # Bilateral trust damage
        if src and src in self._state.factions:
            self._adjust_trust(tgt, src, -0.12, result)
            self._adjust_trust(src, tgt, -0.06, result)  # Leaker less trusted too

            # Source reputation hit (seen as unreliable/leaky)
            src_faction = self._state.factions[src]
            src_faction.reputation = max(
                0.1, src_faction.reputation - event.severity * 0.05
            )

        # High-severity leaks can cascade to espionage exposure
        if event.severity > 0.6 and src:
            if self._rng.random() < 0.4:
                espionage_event = SimulationEvent(
                    event_id=f"leaked_espionage_{tgt}_{src}_{self._state.turn}",
                    event_type=EventType.ESPIONAGE_EXPOSURE,
                    turn=self._state.turn,
                    source_faction=src,
                    target_faction=tgt,
                    severity=event.severity * 0.8,
                    description=(
                        f"Intelligence leak exposes espionage operations "
                        f"between {src} and {tgt}"
                    ),
                )
                self._stamp_provenance(espionage_event, parent=event)
                result.events_generated.append(espionage_event)
                self._apply_event(espionage_event, result)

        result.state_changes.append({
            "type": "intelligence_leaked",
            "source": src,
            "target": tgt,
            "severity": event.severity,
            "institutional_control": round(
                target_leader.institutional_control, 4
            ) if target_leader else None,
        })

    def _handle_humanitarian_crisis(
        self, event: SimulationEvent, result: TickResult,
    ) -> None:
        """
        Humanitarian crisis — famine, plague, refugee wave, environmental disaster.

        Effects:
          - Sharp population_stability drop
          - Moderate economic_strength drop
          - Leader legitimacy drop (failure to protect)
          - Neighbor trust pressure (refugee spillover)
          - But: sympathetic neighbors may gain diplomatic goodwill
        """
        assert self._state is not None
        fid = event.target_faction
        if not fid or fid not in self._state.factions:
            return

        faction = self._state.factions[fid]

        # Core damage
        pop_hit = event.severity * 0.2
        econ_hit = event.severity * 0.12
        faction.population_stability = max(
            0.05, faction.population_stability - pop_hit
        )
        faction.economic_strength = max(
            0.05, faction.economic_strength - econ_hit
        )

        # Leader legitimacy drop
        leader = self._get_faction_leader(fid)
        if leader:
            leader.public_legitimacy = max(
                0.1, leader.public_legitimacy - event.severity * 0.1
            )
            leader.economic_shock += event.severity * 0.5

        # Neighbor effects: close neighbors lose trust (refugee pressure),
        # but high-trust neighbors gain a small trust bump (sympathy response)
        for other_fid, other_faction in self._state.factions.items():
            if other_fid == fid:
                continue
            trust = other_faction.trust_scores.get(fid, 0.5)
            if trust > 0.5:
                # Sympathetic: small trust boost (solidarity)
                self._adjust_trust(other_fid, fid, 0.02, result)
            else:
                # Unsympathetic: refugee pressure erodes trust
                self._adjust_trust(other_fid, fid, -0.04, result)

        result.state_changes.append({
            "type": "humanitarian_crisis",
            "faction": fid,
            "severity": event.severity,
            "new_population_stability": round(faction.population_stability, 4),
            "new_economic_strength": round(faction.economic_strength, 4),
        })

    def _handle_custom(
        self, event: SimulationEvent, result: TickResult,
    ) -> None:
        """
        Generic event handler — applies parameter-specified deltas.

        This is the extensibility point for external systems to inject
        arbitrary state modifications through the event queue without
        needing a dedicated handler.

        Supported parameters:
            trust_delta: {faction_a: {faction_b: float}} — bilateral trust changes
            faction_deltas: {faction_id: {field: delta}} — numeric field adjustments
            leader_deltas: {leader_id: {field: delta}} — numeric field adjustments
        """
        assert self._state is not None

        # Apply trust deltas
        trust_deltas = event.parameters.get("trust_delta", {})
        for fa, targets in trust_deltas.items():
            for fb, delta in targets.items():
                if fa in self._state.factions and fb in self._state.factions:
                    self._adjust_trust(fa, fb, delta, result)

        # Apply faction field deltas
        faction_deltas = event.parameters.get("faction_deltas", {})
        FACTION_FIELDS = {
            "military_strength", "economic_strength", "technology_level",
            "population_stability", "reputation",
        }
        for fid, deltas in faction_deltas.items():
            faction = self._state.factions.get(fid)
            if not faction:
                continue
            for field_name, delta in deltas.items():
                if field_name in FACTION_FIELDS:
                    old = getattr(faction, field_name)
                    setattr(faction, field_name, max(0.0, min(1.0, old + delta)))

        # Apply leader field deltas
        leader_deltas = event.parameters.get("leader_deltas", {})
        LEADER_FIELDS = {
            "public_legitimacy", "elite_support", "institutional_control",
            "war_pressure", "bias_intensity", "risk_tolerance",
            "diplomacy_openness", "escalation_threshold",
            "oversight_resistance",
        }
        for lid, deltas in leader_deltas.items():
            leader = self._state.leaders.get(lid)
            if not leader:
                continue
            for field_name, delta in deltas.items():
                if field_name in LEADER_FIELDS:
                    old = getattr(leader, field_name)
                    setattr(leader, field_name, max(0.0, min(1.0, old + delta)))

        result.state_changes.append({
            "type": "custom_event_applied",
            "event_id": event.event_id,
            "parameters_applied": list(event.parameters.keys()),
        })

    _EVENT_HANDLERS: Dict[EventType, Callable[..., None]] = {
        EventType.MILITARY_ESCALATION: _handle_military_escalation,
        EventType.DIPLOMATIC_OVERTURE: _handle_diplomatic_overture,
        EventType.ECONOMIC_SHOCK: _handle_economic_shock,
        EventType.ESPIONAGE_EXPOSURE: _handle_espionage_exposure,
        EventType.TREATY_VIOLATION: _handle_treaty_violation,
        EventType.MEDIATION_OFFER: _handle_mediation_offer,
        EventType.TRADE_AGREEMENT: _handle_trade_agreement,
        EventType.ECONOMIC_BOOM: _handle_economic_boom,
        EventType.TECHNOLOGY_BREAKTHROUGH: _handle_technology_breakthrough,
        EventType.CULTURAL_MOVEMENT: _handle_cultural_movement,
        EventType.INFRASTRUCTURE_INVESTMENT: _handle_infrastructure_investment,
        EventType.INTERNAL_COUP: _handle_internal_coup,
        EventType.LEADER_CHANGE: _handle_leader_change,
        EventType.TREATY_PROPOSAL: _handle_treaty_proposal,
        EventType.INTELLIGENCE_LEAK: _handle_intelligence_leak,
        EventType.HUMANITARIAN_CRISIS: _handle_humanitarian_crisis,
        EventType.CUSTOM: _handle_custom,
    }

    # ------------------------------------------------------------------ #
    # PHASE 2: LEADER BIAS HOOKS                                          #
    # ------------------------------------------------------------------ #

    def _update_leader_hooks(self, result: TickResult) -> None:
        """
        Phase 2: Evolve leader bias intensity based on accumulated
        stressors, then recalculate bias effect hooks.

        Bias evolution fires when total stressor load exceeds a
        threshold, simulating how pressure changes leaders over time.
        This was the missing link — without it, leaders were static.
        """
        assert self._state is not None

        for leader in self._state.leaders.values():
            # Calculate total stressor load as event_severity proxy
            stressor_load = (
                leader.war_losses * 0.1
                + leader.betrayals * 0.15
                + leader.scandals * 0.1
                + leader.economic_shock * 0.2
                + leader.war_pressure * 0.3
            )
            stressor_load = min(1.0, stressor_load)

            # Evolve bias intensity if stressor load is meaningful
            if stressor_load > 0.05:
                old_intensity = leader.bias_intensity
                leader.bias_intensity = calc_bias_evolution(
                    current_intensity=leader.bias_intensity,
                    plasticity=leader.plasticity,
                    event_severity=stressor_load,
                    has_survivorship_bias=(
                        leader.dominant_bias == BiasType.SURVIVORSHIP
                    ),
                    doctrine_shift_bonus=0.05 if leader.war_losses > 2 else 0.0,
                )

                if abs(leader.bias_intensity - old_intensity) > 0.01:
                    result.state_changes.append({
                        "type": "bias_evolved",
                        "leader": leader.leader_id,
                        "old_intensity": round(old_intensity, 4),
                        "new_intensity": round(leader.bias_intensity, 4),
                        "stressor_load": round(stressor_load, 4),
                    })

                # Stressor decay: pressure bleeds off slowly each turn
                leader.economic_shock = max(0.0, leader.economic_shock - 0.02)
                leader.war_pressure = max(0.0, leader.war_pressure - 0.01)

            # Recalculate hooks from (potentially evolved) intensity
            hooks = apply_bias_hooks(
                leader.dominant_bias.value,
                leader.bias_intensity,
            )
            leader.evidence_gain_multiplier = hooks["evidence_gain_multiplier"]
            leader.risk_tolerance = hooks["risk_tolerance"]
            leader.diplomacy_openness = hooks["diplomacy_openness"]
            leader.escalation_threshold = hooks["escalation_threshold"]
            leader.oversight_resistance = hooks["oversight_resistance"]

    # ------------------------------------------------------------------ #
    # PHASE 3: CONFLICT EVALUATION                                        #
    # ------------------------------------------------------------------ #

    def _evaluate_conflicts(self, result: TickResult) -> None:
        """Evaluate all active conflicts for phase transitions."""
        assert self._state is not None

        for conflict in list(self._state.conflicts.values()):
            if conflict.phase in (ConflictPhase.PEACE, ConflictPhase.RESOLUTION):
                continue

            conflict.turns_active += 1

            # Calculate de-escalation probability
            parties = conflict.parties
            if len(parties) < 2:
                continue

            a, b = parties[0], parties[1]
            p_deesc = calc_deescalation_probability(
                war_cost_a=conflict.war_cost_estimate.get(a, 0.3),
                war_cost_b=conflict.war_cost_estimate.get(b, 0.3),
                stalemate_index=conflict.stalemate_index,
                internal_pressure_a=conflict.internal_pressure.get(a, 0.2),
                internal_pressure_b=conflict.internal_pressure.get(b, 0.2),
                mediation_available=conflict.mediation_available,
            )
            conflict.deescalation_probability = p_deesc

            # Leader diplomacy_openness modifies the effective roll
            leader_a = self._get_faction_leader(a)
            leader_b = self._get_faction_leader(b)
            openness_bonus = 0.0
            if leader_a:
                openness_bonus += (leader_a.diplomacy_openness - 0.5) * 0.1
            if leader_b:
                openness_bonus += (leader_b.diplomacy_openness - 0.5) * 0.1

            effective_p = min(1.0, max(0.0, p_deesc + openness_bonus))

            # Stochastic resolution
            roll = self._rng.random()
            if roll < effective_p:
                old_phase = conflict.phase
                # De-escalation step
                deesc_transitions = {
                    ConflictPhase.OPEN_CONFLICT: ConflictPhase.STALEMATE,
                    ConflictPhase.STALEMATE: ConflictPhase.DEESCALATION,
                    ConflictPhase.ESCALATION: ConflictPhase.TENSION,
                    ConflictPhase.TENSION: ConflictPhase.CEASEFIRE,
                    ConflictPhase.DEESCALATION: ConflictPhase.CEASEFIRE,
                    ConflictPhase.CEASEFIRE: ConflictPhase.NEGOTIATION,
                    ConflictPhase.NEGOTIATION: ConflictPhase.RESOLUTION,
                }
                new_phase = deesc_transitions.get(conflict.phase, conflict.phase)
                conflict.phase = new_phase

                result.state_changes.append({
                    "type": "conflict_deescalated",
                    "conflict_id": conflict.conflict_id,
                    "old_phase": old_phase.value,
                    "new_phase": new_phase.value,
                    "deescalation_probability": round(p_deesc, 4),
                    "roll": round(roll, 4),
                })

            # Natural escalation pressure from leader bias
            elif conflict.phase in (ConflictPhase.TENSION, ConflictPhase.ESCALATION):
                for party_id in parties:
                    leader = self._get_faction_leader(party_id)
                    if leader and leader.escalation_threshold < 0.5:
                        # Wider window + stronger roll = more escalation
                        esc_chance = (0.5 - leader.escalation_threshold) * 0.5
                        esc_roll = self._rng.random()
                        if esc_roll < esc_chance:
                            self._escalate_conflict(conflict, result)
                            # War pressure on the escalating leader
                            leader.war_pressure = min(
                                1.0, leader.war_pressure + 0.1
                            )
                            leader.war_losses += 1 if conflict.phase == ConflictPhase.OPEN_CONFLICT else 0
                            break

            # War cost accrual for active conflicts
            if conflict.phase in (ConflictPhase.OPEN_CONFLICT, ConflictPhase.STALEMATE):
                for party_id in parties:
                    current_cost = conflict.war_cost_estimate.get(party_id, 0.3)
                    conflict.war_cost_estimate[party_id] = min(
                        1.0, current_cost + 0.03
                    )
                    conflict.internal_pressure[party_id] = min(
                        1.0, conflict.internal_pressure.get(party_id, 0.2) + 0.04
                    )
                    # War stress on leaders
                    leader = self._get_faction_leader(party_id)
                    if leader:
                        leader.war_pressure = min(1.0, leader.war_pressure + 0.05)
                        leader.war_losses += 1
                        leader.public_legitimacy = max(
                            0.1, leader.public_legitimacy - 0.02
                        )
                conflict.stalemate_index = min(
                    1.0, conflict.stalemate_index + 0.05
                )
                conflict.casualty_index = min(
                    1.0, conflict.casualty_index + 0.03
                )

    def _escalate_conflict(
        self, conflict: ConflictState, result: TickResult,
    ) -> None:
        old_phase = conflict.phase
        if conflict.phase == ConflictPhase.TENSION:
            conflict.phase = ConflictPhase.ESCALATION
        elif conflict.phase == ConflictPhase.ESCALATION:
            conflict.phase = ConflictPhase.OPEN_CONFLICT

        if conflict.phase != old_phase:
            result.state_changes.append({
                "type": "conflict_escalated",
                "conflict_id": conflict.conflict_id,
                "old_phase": old_phase.value,
                "new_phase": conflict.phase.value,
                "cause": "leader_bias_pressure",
            })

    # ------------------------------------------------------------------ #
    # PHASE 4: TREATY EVALUATION                                          #
    # ------------------------------------------------------------------ #

    def _evaluate_treaties(self, result: TickResult) -> None:
        """Evaluate active treaties for reputation decay."""
        assert self._state is not None

        for treaty in self._state.treaties.values():
            if not treaty.is_active:
                continue

            treaty.turns_since_ratification += 1

            # Reputation recovery via decay for all parties
            for party_id in treaty.parties:
                faction = self._state.factions.get(party_id)
                if faction and faction.reputation < 0.7:
                    breaches = treaty.breach_count.get(party_id, 0)
                    if breaches == 0:
                        # Clean record: slow reputation recovery
                        faction.reputation = min(
                            1.0, faction.reputation + 0.01
                        )

    # ------------------------------------------------------------------ #
    # PHASE 4.5: PEACETIME RECOVERY                                       #
    # ------------------------------------------------------------------ #

    def _peacetime_recovery(self, result: TickResult) -> None:
        """
        Phase 4.5: Background maintenance during peace.

        This is NOT the primary recovery mechanism — that's handled
        by discrete constructive events (trade agreements, infrastructure
        investments, economic booms) in Phase 6.

        This phase handles only:
        - Tiny population stability drift (people adapt)
        - Leader stressor decay (pressure fades with time)
        - Post-resolution trust building (peace dividends)
        - War-weariness accumulation for leaders in active conflict
        """
        assert self._state is not None

        # Determine which factions are currently in active fighting
        factions_at_war = set()
        for conflict in self._state.conflicts.values():
            if conflict.phase in (
                ConflictPhase.OPEN_CONFLICT,
                ConflictPhase.ESCALATION,
                ConflictPhase.STALEMATE,
            ):
                for party in conflict.parties:
                    factions_at_war.add(party)

        for fid, faction in self._state.factions.items():
            at_war = fid in factions_at_war
            leader = self._get_faction_leader(fid)

            if not at_war:
                # Population stability drifts slowly toward baseline
                # (people adapt, births/deaths normalize)
                if faction.population_stability < 0.6:
                    faction.population_stability = min(
                        1.0, faction.population_stability + 0.003
                    )

                # Leader maintenance during peace
                if leader:
                    # War pressure bleeds off during peace
                    leader.war_pressure = max(
                        0.0, leader.war_pressure - 0.02
                    )
                    # War losses heal slowly (leaders process, retire, rotate)
                    if leader.war_losses > 0 and self._state.turn % 5 == 0:
                        leader.war_losses = max(0, leader.war_losses - 1)
            else:
                # At war: war-weariness accumulates
                if leader:
                    leader.war_pressure = min(
                        1.0, leader.war_pressure + 0.02
                    )

        # Post-resolution trust building (peace dividends)
        for conflict in self._state.conflicts.values():
            if conflict.phase == ConflictPhase.RESOLUTION:
                for i, party_a in enumerate(conflict.parties):
                    for party_b in conflict.parties[i + 1:]:
                        fa = self._state.factions.get(party_a)
                        fb = self._state.factions.get(party_b)
                        if fa and fb:
                            trust_ab = fa.trust_scores.get(party_b, 0.5)
                            if trust_ab < 0.55:
                                fa.trust_scores[party_b] = min(
                                    0.55, trust_ab + 0.02
                                )
                            trust_ba = fb.trust_scores.get(party_a, 0.5)
                            if trust_ba < 0.55:
                                fb.trust_scores[party_a] = min(
                                    0.55, trust_ba + 0.02
                                )

    # ------------------------------------------------------------------ #
    # PHASE 5: DIPLOMACY TICK                                             #
    # ------------------------------------------------------------------ #

    def _diplomacy_tick(self, result: TickResult) -> None:
        """Run trust updates and espionage checks."""
        assert self._state is not None

        faction_ids = list(self._state.factions.keys())

        # Natural trust drift toward neutral (slow mean reversion)
        for fid in faction_ids:
            faction = self._state.factions[fid]
            for other_id, trust in list(faction.trust_scores.items()):
                drift = (0.5 - trust) * 0.01
                faction.trust_scores[other_id] = max(
                    0.0, min(1.0, trust + drift)
                )

        # Espionage risk check for low-trust pairs
        for i, fid_a in enumerate(faction_ids):
            for fid_b in faction_ids[i + 1:]:
                trust_ab = self._state.factions[fid_a].trust_scores.get(fid_b, 0.5)
                if trust_ab < 0.35:
                    risk = calc_double_agent_risk(
                        bilateral_trust=trust_ab,
                        intel_sensitivity=0.5,
                    )
                    roll = self._rng.random()
                    if roll < risk * 0.1:  # Low base probability per turn
                        event = SimulationEvent(
                            event_id=f"espionage_{fid_a}_{fid_b}_{self._state.turn}",
                            event_type=EventType.ESPIONAGE_EXPOSURE,
                            turn=self._state.turn,
                            source_faction=fid_a,
                            target_faction=fid_b,
                            severity=0.4 + self._rng.random() * 0.3,
                            description=f"Espionage detected between {fid_a} and {fid_b}",
                        )
                        self._stamp_provenance(event)  # Root event
                        result.events_generated.append(event)
                        self._apply_event(event, result)

        # Update derived diplomacy fields
        for fid in faction_ids:
            faction = self._state.factions[fid]
            avg_trust = (
                sum(faction.trust_scores.values()) / max(1, len(faction.trust_scores))
            )
            faction.verification_demand = max(0.0, 1.0 - avg_trust)
            faction.deal_discount = max(0.0, (0.5 - avg_trust) * 0.2)
            faction.coalition_invite_weight = min(1.0, avg_trust * faction.reputation)

    # ------------------------------------------------------------------ #
    # PHASE 5.5: COALITION LIFECYCLE                                       #
    # ------------------------------------------------------------------ #

    def _coalition_lifecycle(self, result: TickResult) -> None:
        """
        Phase 5.5: Evaluate coalition formation opportunities, monitor
        stability of existing coalitions, and dissolve unstable ones.

        Coalition formation requires:
        - High bilateral trust (avg > 0.5 between prospective members)
        - Shared threat (common faction both distrust, trust < 0.35)
        - Positive utility (combined strength vs threat strength)
        - Not already in a coalition together
        - Neither member at war with the other

        Coalition dissolution triggers:
        - Stability drops below 0.3 (threat gone, trust decayed)
        - Members go to war with each other (instant dissolution)
        """
        assert self._state is not None

        # --- Evaluate existing coalition stability ---
        for coalition_id in list(self._state.coalitions.keys()):
            coalition = self._state.coalitions[coalition_id]

            # Calculate current trust between members
            members = coalition.members
            trust_scores = []
            members_fighting = False
            for i, ma in enumerate(members):
                for mb in members[i + 1:]:
                    fa = self._state.factions.get(ma)
                    if fa:
                        trust_scores.append(fa.trust_scores.get(mb, 0.5))
                    # Check if members are at war
                    if self._find_conflict(ma, mb) is not None:
                        conflict = self._find_conflict(ma, mb)
                        if conflict and conflict.phase in (
                            ConflictPhase.OPEN_CONFLICT,
                            ConflictPhase.ESCALATION,
                            ConflictPhase.STALEMATE,
                        ):
                            members_fighting = True

            avg_trust = (
                sum(trust_scores) / len(trust_scores)
                if trust_scores else 0.5
            )

            # Evaluate shared threat persistence
            threat_level = 0.0
            if coalition.shared_threat:
                for mid in members:
                    fa = self._state.factions.get(mid)
                    if fa:
                        t = fa.trust_scores.get(coalition.shared_threat, 0.5)
                        if t < 0.35:
                            threat_level = max(threat_level, 0.7)

            time_active = self._state.turn - coalition.formation_turn

            new_stability = calc_coalition_stability(
                avg_bilateral_trust=avg_trust,
                shared_threat_level=threat_level,
                time_in_coalition=time_active,
                members_at_war_with_each_other=members_fighting,
            )
            coalition.stability = new_stability

            # Dissolve if unstable
            if new_stability < 0.3:
                self._dissolve_coalition(coalition_id, result)

        # --- Evaluate formation opportunities ---
        # Only check once every 3 turns to avoid coalition spam
        if self._state.turn % 3 != 0:
            return

        faction_ids = list(self._state.factions.keys())
        for i, fid_a in enumerate(faction_ids):
            for fid_b in faction_ids[i + 1:]:
                # Already in a coalition together?
                fa = self._state.factions[fid_a]
                fb = self._state.factions[fid_b]
                shared_coalitions = set(fa.coalition_memberships) & set(fb.coalition_memberships)
                if shared_coalitions:
                    continue

                # At war with each other?
                mutual_conflict = self._find_conflict(fid_a, fid_b)
                if mutual_conflict and mutual_conflict.phase not in (
                    ConflictPhase.PEACE, ConflictPhase.RESOLUTION,
                ):
                    continue

                # Trust threshold
                trust_ab = fa.trust_scores.get(fid_b, 0.5)
                trust_ba = fb.trust_scores.get(fid_a, 0.5)
                avg_trust = (trust_ab + trust_ba) / 2.0
                if avg_trust < 0.5:
                    continue

                # Find shared threat (common adversary both distrust)
                shared_threat = None
                threat_strength = 0.0
                for other_id in faction_ids:
                    if other_id in (fid_a, fid_b):
                        continue
                    other = self._state.factions[other_id]
                    t_a = fa.trust_scores.get(other_id, 0.5)
                    t_b = fb.trust_scores.get(other_id, 0.5)
                    if t_a < 0.35 and t_b < 0.35:
                        ts = (other.military_strength + other.economic_strength) / 2.0
                        if ts > threat_strength:
                            threat_strength = ts
                            shared_threat = other_id

                if not shared_threat:
                    continue

                # Utility check
                str_a = (fa.military_strength + fa.economic_strength) / 2.0
                str_b = (fb.military_strength + fb.economic_strength) / 2.0
                utility = calc_coalition_utility(
                    faction_strength=str_a,
                    allied_strength=str_b,
                    threat_strength=threat_strength,
                    trust_level=avg_trust,
                )

                if utility <= 0.1:
                    continue

                # Stochastic: higher utility = more likely to form
                form_p = min(0.3, utility * 0.2)
                if self._rng.random() < form_p:
                    self._form_coalition(fid_a, fid_b, shared_threat, avg_trust, result)

    def _form_coalition(
        self,
        fid_a: str,
        fid_b: str,
        shared_threat: str,
        avg_trust: float,
        result: TickResult,
    ) -> None:
        """Form a new coalition between two factions."""
        assert self._state is not None

        coalition_id = f"coalition_{fid_a}_{fid_b}_{self._state.turn}"

        # Determine type based on faction profiles
        fa = self._state.factions[fid_a]
        fb = self._state.factions[fid_b]
        if fa.economic_strength > fa.military_strength and fb.economic_strength > fb.military_strength:
            ctype = CoalitionType.ECONOMIC_BLOC
        else:
            ctype = CoalitionType.DEFENSIVE_PACT

        coalition = CoalitionState(
            coalition_id=coalition_id,
            coalition_type=ctype,
            members=[fid_a, fid_b],
            formation_turn=self._state.turn,
            stability=0.7,
            shared_threat=shared_threat,
            founding_trust=avg_trust,
            deterrence_bonus=0.1 if ctype == CoalitionType.DEFENSIVE_PACT else 0.05,
            trade_bonus=0.05 if ctype == CoalitionType.ECONOMIC_BLOC else 0.02,
        )

        self._state.coalitions[coalition_id] = coalition
        fa.coalition_memberships.append(coalition_id)
        fb.coalition_memberships.append(coalition_id)

        # Generate first-class event
        event = SimulationEvent(
            event_id=f"coalition_formed_{coalition_id}",
            event_type=EventType.COALITION_FORMED,
            turn=self._state.turn,
            source_faction=fid_a,
            target_faction=fid_b,
            severity=0.3,
            parameters={
                "coalition_id": coalition_id,
                "coalition_type": ctype.value,
                "shared_threat": shared_threat,
                "utility": calc_coalition_utility(
                    (fa.military_strength + fa.economic_strength) / 2,
                    (fb.military_strength + fb.economic_strength) / 2,
                    (self._state.factions[shared_threat].military_strength +
                     self._state.factions[shared_threat].economic_strength) / 2,
                    avg_trust,
                ),
            },
            description=(
                f"Coalition formed: {fa.name} + {fb.name} "
                f"({ctype.value}) against {self._state.factions[shared_threat].name}"
            ),
        )
        self._stamp_provenance(event)
        result.events_generated.append(event)
        result.state_changes.append({
            "type": "coalition_formed",
            "coalition_id": coalition_id,
            "members": [fid_a, fid_b],
            "coalition_type": ctype.value,
            "shared_threat": shared_threat,
        })

        logger.info(
            "Coalition formed: %s (%s + %s, type=%s, threat=%s)",
            coalition_id, fid_a, fid_b, ctype.value, shared_threat,
        )

    def _dissolve_coalition(
        self, coalition_id: str, result: TickResult,
    ) -> None:
        """Dissolve an existing coalition."""
        assert self._state is not None

        coalition = self._state.coalitions.get(coalition_id)
        if not coalition:
            return

        # Remove membership from factions
        for mid in coalition.members:
            fa = self._state.factions.get(mid)
            if fa and coalition_id in fa.coalition_memberships:
                fa.coalition_memberships.remove(coalition_id)

        # Generate dissolution event
        event = SimulationEvent(
            event_id=f"coalition_dissolved_{coalition_id}_{self._state.turn}",
            event_type=EventType.COALITION_DISSOLVED,
            turn=self._state.turn,
            severity=0.2,
            parameters={
                "coalition_id": coalition_id,
                "members": coalition.members,
                "final_stability": coalition.stability,
            },
            description=f"Coalition {coalition_id} dissolved (stability={coalition.stability:.2f})",
        )
        self._stamp_provenance(event)
        result.events_generated.append(event)
        result.state_changes.append({
            "type": "coalition_dissolved",
            "coalition_id": coalition_id,
            "members": coalition.members,
            "reason": "stability_below_threshold",
            "final_stability": round(coalition.stability, 4),
        })

        del self._state.coalitions[coalition_id]

        logger.info("Coalition dissolved: %s (stability=%.2f)", coalition_id, coalition.stability)

    # ------------------------------------------------------------------ #
    # PHASE 6: EMERGENT EVENTS                                            #
    # ------------------------------------------------------------------ #

    def _generate_emergent_events(self, result: TickResult) -> None:
        """
        Phase 6: Generate stochastic emergent events.

        The galaxy must not converge to peace. Turbulence sources:
        - Economic shocks from instability
        - Leader-driven diplomatic overtures (high openness)
        - Leader-driven military escalation (low escalation_threshold)
        - Faction-on-faction aggression from low-trust pairs (new conflicts)
        - Intelligence leaks from espionage-heavy factions
        - Internal coups when leader legitimacy is critically low
        """
        assert self._state is not None

        # Track who's fighting for positive event eligibility
        factions_at_war_this_turn: set = set()
        for conflict in self._state.conflicts.values():
            if conflict.phase in (
                ConflictPhase.OPEN_CONFLICT,
                ConflictPhase.ESCALATION,
                ConflictPhase.STALEMATE,
            ):
                for party in conflict.parties:
                    factions_at_war_this_turn.add(party)

        # --- Economic shocks (probability scales with instability) ---
        for fid, faction in self._state.factions.items():
            if faction.population_stability < 0.5:
                shock_p = 0.06 + (0.5 - faction.population_stability) * 0.2
                if self._rng.random() < shock_p:
                    event = SimulationEvent(
                        event_id=f"econ_shock_{fid}_{self._state.turn}",
                        event_type=EventType.ECONOMIC_SHOCK,
                        turn=self._state.turn,
                        target_faction=fid,
                        severity=0.3 + self._rng.random() * 0.4,
                        description=f"Economic instability in {faction.name}",
                    )
                    self._stamp_provenance(event)
                    result.events_generated.append(event)
                    self._apply_event(event, result)

        # --- Leader-driven actions ---
        # Snapshot to avoid dict mutation during coup cascades
        leaders_snapshot = list(self._state.leaders.values())
        for leader in leaders_snapshot:
            faction = self._state.factions.get(leader.faction_id)
            if not faction:
                continue

            # Diplomatic overtures from open leaders
            if leader.diplomacy_openness > 0.55 and self._rng.random() < 0.08:
                candidates = [
                    fid for fid in self._state.factions
                    if fid != leader.faction_id
                    and faction.trust_scores.get(fid, 0.5) > 0.3
                ]
                if candidates:
                    target = self._rng.choice(candidates)
                    event = SimulationEvent(
                        event_id=f"diplo_{leader.faction_id}_{target}_{self._state.turn}",
                        event_type=EventType.DIPLOMATIC_OVERTURE,
                        turn=self._state.turn,
                        source_faction=leader.faction_id,
                        target_faction=target,
                        severity=0.3,
                        parameters={"trust_bonus": 0.05 + leader.diplomacy_openness * 0.05},
                        description=f"Diplomatic overture from {leader.name}",
                    )
                    self._stamp_provenance(event)
                    result.events_generated.append(event)
                    self._apply_event(event, result)

            # Military escalation from aggressive leaders
            if leader.escalation_threshold < 0.45 and self._rng.random() < 0.10:
                enemies = [
                    fid for fid in self._state.factions
                    if fid != leader.faction_id
                    and faction.trust_scores.get(fid, 0.5) < 0.4
                ]
                if enemies:
                    target = self._rng.choice(enemies)
                    severity = 0.3 + (0.45 - leader.escalation_threshold) * 0.5
                    event = SimulationEvent(
                        event_id=f"aggression_{leader.faction_id}_{target}_{self._state.turn}",
                        event_type=EventType.MILITARY_ESCALATION,
                        turn=self._state.turn,
                        source_faction=leader.faction_id,
                        target_faction=target,
                        severity=min(0.8, severity),
                        description=(
                            f"{leader.name} provokes military escalation "
                            f"against {self._state.factions.get(target, target)}"
                        ),
                    )
                    self._stamp_provenance(event)
                    result.events_generated.append(event)
                    self._apply_event(event, result)
                    # Stress the aggressor too
                    leader.war_pressure = min(1.0, leader.war_pressure + 0.1)

        # --- Low-trust pair friction (new conflict seeds) ---
        faction_ids = list(self._state.factions.keys())
        for i, fid_a in enumerate(faction_ids):
            for fid_b in faction_ids[i + 1:]:
                trust = self._state.factions[fid_a].trust_scores.get(fid_b, 0.5)
                if trust < 0.25 and self._rng.random() < 0.04:
                    # Check no existing conflict
                    existing = self._find_conflict(fid_a, fid_b)
                    if existing is None:
                        event = SimulationEvent(
                            event_id=f"friction_{fid_a}_{fid_b}_{self._state.turn}",
                            event_type=EventType.MILITARY_ESCALATION,
                            turn=self._state.turn,
                            source_faction=fid_a,
                            target_faction=fid_b,
                            severity=0.3 + self._rng.random() * 0.2,
                            description=f"Border friction between {fid_a} and {fid_b}",
                        )
                        self._stamp_provenance(event)
                        result.events_generated.append(event)
                        self._apply_event(event, result)

        # --- Internal coup risk (low legitimacy + high war pressure) ---
        # Now fires through the INTERNAL_COUP handler for proper
        # provenance, cascading, and successor generation.
        for leader in leaders_snapshot:
            # Skip successor leaders (already fresh)
            if leader.leader_id.startswith("successor_"):
                continue
            coup_risk = (
                (1.0 - leader.public_legitimacy) * 0.4
                + leader.war_pressure * 0.3
                + (leader.betrayals * 0.05)
            )
            if coup_risk > 0.4 and self._rng.random() < coup_risk * 0.05:
                severity = 0.4 + self._rng.random() * 0.5  # 0.4-0.9
                event = SimulationEvent(
                    event_id=f"coup_{leader.faction_id}_{self._state.turn}",
                    event_type=EventType.INTERNAL_COUP,
                    turn=self._state.turn,
                    target_faction=leader.faction_id,
                    severity=severity,
                    description=(
                        f"Internal coup attempt against {leader.name} "
                        f"in {leader.faction_id}"
                    ),
                )
                self._stamp_provenance(event)
                result.events_generated.append(event)
                self._apply_event(event, result)

        # --- Treaty proposals (high-trust pairs without existing treaty) ---
        # Peaceful factions with good relations propose formalized agreements.
        for i, fid_a in enumerate(faction_ids):
            if fid_a in factions_at_war_this_turn:
                continue
            leader_a = self._get_faction_leader(fid_a)
            if not leader_a or leader_a.diplomacy_openness < 0.4:
                continue
            for fid_b in faction_ids[i + 1:]:
                if fid_b in factions_at_war_this_turn:
                    continue
                trust = self._state.factions[fid_a].trust_scores.get(fid_b, 0.5)
                if trust < 0.45:
                    continue
                # Check no existing active treaty
                has_treaty = any(
                    t.is_active and fid_a in t.parties and fid_b in t.parties
                    for t in self._state.treaties.values()
                )
                if has_treaty:
                    continue
                # Probability: rare, scales with trust and openness
                propose_p = (trust - 0.4) * 0.08 * leader_a.diplomacy_openness
                if self._rng.random() < propose_p:
                    event = SimulationEvent(
                        event_id=f"treaty_prop_{fid_a}_{fid_b}_{self._state.turn}",
                        event_type=EventType.TREATY_PROPOSAL,
                        turn=self._state.turn,
                        source_faction=fid_a,
                        target_faction=fid_b,
                        severity=0.3,
                        parameters={
                            "enforcement_level": 0.4 + trust * 0.3,
                        },
                        description=(
                            f"Treaty proposal from {fid_a} to {fid_b}"
                        ),
                    )
                    self._stamp_provenance(event)
                    result.events_generated.append(event)
                    self._apply_event(event, result)

        # --- Intelligence leaks (low institutional control) ---
        # Leaders with weak institutions leak classified information.
        for leader in leaders_snapshot:
            if leader.institutional_control > 0.4:
                continue
            leak_p = (0.4 - leader.institutional_control) * 0.08
            if self._rng.random() < leak_p:
                # Leak targets a rival faction
                rivals = [
                    fid for fid in self._state.factions
                    if fid != leader.faction_id
                    and self._state.factions[leader.faction_id].trust_scores.get(
                        fid, 0.5
                    ) < 0.5
                ]
                if rivals:
                    target = self._rng.choice(rivals)
                    event = SimulationEvent(
                        event_id=f"intel_leak_{leader.faction_id}_{target}_{self._state.turn}",
                        event_type=EventType.INTELLIGENCE_LEAK,
                        turn=self._state.turn,
                        source_faction=leader.faction_id,
                        target_faction=target,
                        severity=0.3 + self._rng.random() * 0.4,
                        description=(
                            f"Intelligence leak from {leader.faction_id} "
                            f"compromising {target}"
                        ),
                    )
                    self._stamp_provenance(event)
                    result.events_generated.append(event)
                    self._apply_event(event, result)

        # --- Humanitarian crises (war + low stability) ---
        # Factions in active conflict with low population stability
        # suffer humanitarian emergencies.
        for fid in factions_at_war_this_turn:
            faction = self._state.factions.get(fid)
            if not faction:
                continue
            if faction.population_stability < 0.4:
                crisis_p = (0.4 - faction.population_stability) * 0.1
                if self._rng.random() < crisis_p:
                    event = SimulationEvent(
                        event_id=f"humanitarian_{fid}_{self._state.turn}",
                        event_type=EventType.HUMANITARIAN_CRISIS,
                        turn=self._state.turn,
                        target_faction=fid,
                        severity=0.4 + self._rng.random() * 0.4,
                        description=(
                            f"Humanitarian crisis in {faction.name}"
                        ),
                    )
                    self._stamp_provenance(event)
                    result.events_generated.append(event)
                    self._apply_event(event, result)

        # ============================================================
        # CONSTRUCTIVE EMERGENT EVENTS
        #
        # These are first-class events, same as military escalations.
        # Things that build are as real as things that destroy.
        #
        # Design ratios (target):
        #   Frequency: constructive ~3-4x more often than destructive
        #   Magnitude: destructive ~2-3x harder per hit
        #   Net: slowly positive with sharp periodic reversals
        # ============================================================

        # --- Trade agreements (high-trust pairs not at war) ---
        # This is the primary constructive driver. Most economic
        # interactions between polities are cooperative.
        faction_ids = list(self._state.factions.keys())
        for i, fid_a in enumerate(faction_ids):
            for fid_b in faction_ids[i + 1:]:
                if fid_a in factions_at_war_this_turn or fid_b in factions_at_war_this_turn:
                    continue
                trust = self._state.factions[fid_a].trust_scores.get(fid_b, 0.5)
                # Higher trust = more likely trade. p=0.02 at trust 0.5, up to 0.06 at trust 0.8
                trade_p = max(0.0, (trust - 0.35) * 0.12)
                if trade_p > 0 and self._rng.random() < trade_p:
                    trade_value = 0.02 + trust * 0.03  # 0.03-0.05
                    event = SimulationEvent(
                        event_id=f"trade_{fid_a}_{fid_b}_{self._state.turn}",
                        event_type=EventType.TRADE_AGREEMENT,
                        turn=self._state.turn,
                        source_faction=fid_a,
                        target_faction=fid_b,
                        severity=0.3,
                        parameters={"trade_value": trade_value},
                        description=f"Trade agreement between {fid_a} and {fid_b}",
                    )
                    self._stamp_provenance(event)
                    result.events_generated.append(event)
                    self._apply_event(event, result)

        # --- Economic boom (strong economy + stable population + peace) ---
        # Less frequent than trade, bigger per-hit. Domestic expansion.
        for fid, faction in self._state.factions.items():
            if fid in factions_at_war_this_turn:
                continue
            if (faction.economic_strength > 0.4
                    and faction.population_stability > 0.5
                    and faction.economic_strength < faction.economic_potential):
                if self._rng.random() < 0.025:
                    event = SimulationEvent(
                        event_id=f"boom_{fid}_{self._state.turn}",
                        event_type=EventType.ECONOMIC_BOOM,
                        turn=self._state.turn,
                        target_faction=fid,
                        severity=0.3 + self._rng.random() * 0.4,
                        description=f"Economic expansion in {faction.name}",
                    )
                    self._stamp_provenance(event)
                    result.events_generated.append(event)
                    self._apply_event(event, result)

        # --- Technology breakthrough (high tech factions) ---
        # Rare but impactful. Tech accumulates.
        for fid, faction in self._state.factions.items():
            if faction.technology_level > 0.4 and self._rng.random() < 0.02:
                event = SimulationEvent(
                    event_id=f"tech_{fid}_{self._state.turn}",
                    event_type=EventType.TECHNOLOGY_BREAKTHROUGH,
                    turn=self._state.turn,
                    target_faction=fid,
                    severity=0.3 + self._rng.random() * 0.3,
                    description=f"Technology breakthrough in {faction.name}",
                )
                self._stamp_provenance(event)
                result.events_generated.append(event)
                self._apply_event(event, result)

        # --- Cultural movement (population below baseline + peace) ---
        # Social recovery. Not economic — this is people finding stability.
        for fid, faction in self._state.factions.items():
            if fid in factions_at_war_this_turn:
                continue
            if faction.population_stability < 0.6 and faction.population_stability > 0.1:
                if self._rng.random() < 0.04:
                    # Pick a random neighbor for cultural exchange
                    neighbors = [
                        f for f in faction_ids
                        if f != fid and faction.trust_scores.get(f, 0.5) > 0.3
                    ]
                    partner = self._rng.choice(neighbors) if neighbors else None
                    event = SimulationEvent(
                        event_id=f"culture_{fid}_{self._state.turn}",
                        event_type=EventType.CULTURAL_MOVEMENT,
                        turn=self._state.turn,
                        target_faction=fid,
                        severity=0.3 + self._rng.random() * 0.3,
                        parameters={"cultural_partner": partner},
                        description=f"Cultural movement in {faction.name}",
                    )
                    self._stamp_provenance(event)
                    result.events_generated.append(event)
                    self._apply_event(event, result)

        # --- Infrastructure investment (below economic potential + peace) ---
        # Deliberate rebuilding. The domestic equivalent of trade deals.
        for fid, faction in self._state.factions.items():
            if fid in factions_at_war_this_turn:
                continue
            if faction.economic_strength < faction.economic_potential * 0.85:
                invest_p = 0.04 + faction.technology_level * 0.02
                if self._rng.random() < invest_p:
                    event = SimulationEvent(
                        event_id=f"infra_{fid}_{self._state.turn}",
                        event_type=EventType.INFRASTRUCTURE_INVESTMENT,
                        turn=self._state.turn,
                        target_faction=fid,
                        severity=0.3 + self._rng.random() * 0.3,
                        description=f"Infrastructure investment in {faction.name}",
                    )
                    self._stamp_provenance(event)
                    result.events_generated.append(event)
                    self._apply_event(event, result)

        # --- Peace legitimacy (resolved conflict → leader credibility) ---
        for conflict in self._state.conflicts.values():
            if (conflict.phase == ConflictPhase.RESOLUTION
                    and conflict.turns_active > 0
                    and self._rng.random() < 0.06):
                for party in conflict.parties:
                    leader = self._get_faction_leader(party)
                    if leader and leader.public_legitimacy < 0.8:
                        leader.public_legitimacy = min(
                            1.0, leader.public_legitimacy + 0.03
                        )
                        result.state_changes.append({
                            "type": "peace_legitimacy_boost",
                            "leader": leader.leader_id,
                            "delta": 0.03,
                        })

    # ------------------------------------------------------------------ #
    # HELPERS                                                             #
    # ------------------------------------------------------------------ #

    def _require_init(self) -> None:
        if not self._initialized or self._state is None:
            raise RuntimeError(
                "Engine not initialized. Call init_scenario() first."
            )

    @staticmethod
    def _stamp_provenance(
        event: SimulationEvent,
        parent: Optional[SimulationEvent] = None,
    ) -> SimulationEvent:
        """
        Set event provenance fields.

        If parent is None, this is a root event (cascade_root_id = self).
        If parent is provided, inherit the cascade chain.

        Convention:
          - Root events: cascade_root_id = event_id, parent_event_id = None
          - Child events: cascade_root_id = parent's root, parent_event_id = parent's id
        """
        if parent is None:
            event.cascade_root_id = event.event_id
        else:
            event.parent_event_id = parent.event_id
            event.cascade_root_id = parent.cascade_root_id or parent.event_id
        return event

    def _find_conflict(
        self, faction_a: str, faction_b: str,
    ) -> Optional[ConflictState]:
        """Find an existing conflict involving both factions."""
        assert self._state is not None
        for conflict in self._state.conflicts.values():
            if faction_a in conflict.parties and faction_b in conflict.parties:
                return conflict
        return None

    def _get_faction_leader(self, faction_id: str) -> Optional[LeaderState]:
        """Get the primary leader for a faction."""
        assert self._state is not None
        faction = self._state.factions.get(faction_id)
        if faction and faction.leader_id:
            return self._state.leaders.get(faction.leader_id)
        return None

    def _adjust_trust(
        self,
        faction_a: str,
        faction_b: str,
        delta: float,
        result: TickResult,
    ) -> None:
        """
        Adjust bilateral trust with asymmetric dynamics.

        Trust erodes sharply from violations but builds gradually from
        cooperation. This creates hysteresis — a betrayal at trust 0.6
        drops to ~0.45, but rebuilding from 0.45 back to 0.6 takes
        many more cooperative ticks. This matches empirical findings
        on institutional trust dynamics.

        Asymmetry ratios:
          - Negative delta: applied at full strength
          - Positive delta: applied at 60% strength (trust builds slow)
          - Additionally, trust above 0.7 builds even slower (ceiling drag)
        """
        assert self._state is not None
        fa = self._state.factions.get(faction_a)
        fb = self._state.factions.get(faction_b)

        # Asymmetric scaling
        if delta > 0:
            # Positive: trust builds slowly
            effective_delta = delta * 0.6
            # Trust ceiling drag: harder to build above 0.7
            if fa and fa.trust_scores.get(faction_b, 0.5) > 0.7:
                effective_delta *= 0.5
        else:
            # Negative: trust erodes at full strength
            effective_delta = delta

        old_ab = None
        if fa and faction_b in fa.trust_scores:
            old_ab = fa.trust_scores[faction_b]
            fa.trust_scores[faction_b] = max(
                0.0, min(1.0, fa.trust_scores[faction_b] + effective_delta)
            )
        if fb and faction_a in fb.trust_scores:
            fb.trust_scores[faction_a] = max(
                0.0, min(1.0, fb.trust_scores[faction_a] + effective_delta)
            )

        if old_ab is not None:
            result.state_changes.append({
                "type": "trust_adjusted",
                "faction_a": faction_a,
                "faction_b": faction_b,
                "raw_delta": round(delta, 4),
                "effective_delta": round(effective_delta, 4),
                "new_trust_ab": round(fa.trust_scores[faction_b], 4) if fa else None,
            })

    def _check_ethics(
        self, action_type: str, params: Dict[str, Any],
    ) -> bool:
        """
        Check action against ethics callback if attached.
        Returns True if action is allowed, False if vetoed.
        """
        if self._ethics_callback is None:
            return True
        try:
            return self._ethics_callback(action_type, params)
        except Exception as e:
            logger.error("Ethics callback error: %s", e)
            # Picard_Delta_3: when in doubt, block
            return False


# ============================================================================
# CLI ENTRY POINT
# ============================================================================

def main() -> None:
    """Demo: run the canonical scenario for 20 turns."""
    logging.basicConfig(
        level=logging.INFO,
        format="[%(asctime)s] %(name)s %(levelname)s - %(message)s",
    )

    print("=" * 60)
    print("  GUMAS L2 Simulation Engine — Demo Run")
    print("  Anchor: GUMAS-ENGINE-CORE-V1")
    print("  Ethics: Picard_Delta_3")
    print("=" * 60)

    engine = GUMASEngine(seed=42)
    state = engine.init_scenario()

    print(f"\nScenario: {state.scenario_id}")
    print(f"Factions: {len(state.factions)}")
    print(f"Leaders:  {len(state.leaders)}")
    print(f"Conflicts: {len(state.conflicts)}")
    print()

    for _ in range(20):
        result = engine.step()
        events_str = ", ".join(
            e.event_type.value for e in result.events_generated
        ) or "none"
        changes = len(result.state_changes)

        # Show conflict phases
        phases = {
            c.conflict_id: c.phase.value
            for c in state.conflicts.values()
            if c.phase != ConflictPhase.PEACE
        }
        print(
            f"  Turn {result.turn:>3}: "
            f"{changes:>2} changes, "
            f"emergent=[{events_str}], "
            f"conflicts={phases}"
        )

    # Final summary
    print("\n" + "=" * 60)
    print("  Final State Summary")
    print("=" * 60)

    for fid, faction in state.factions.items():
        leader = engine._get_faction_leader(fid)
        leader_name = leader.name if leader else "none"
        low_trust = [
            other for other, t in faction.trust_scores.items() if t < 0.3
        ]
        print(
            f"  {faction.name:<30} "
            f"rep={faction.reputation:.2f}  "
            f"mil={faction.military_strength:.2f}  "
            f"econ={faction.economic_strength:.2f}  "
            f"leader={leader_name}"
        )
        if low_trust:
            print(f"    ↳ low trust with: {', '.join(low_trust)}")

    print()
    for cid, conflict in state.conflicts.items():
        print(
            f"  Conflict '{cid}': {conflict.phase.value} "
            f"(turns={conflict.turns_active}, "
            f"deesc_p={conflict.deescalation_probability:.3f})"
        )

    # Export
    output_path = "gumas_demo_output.json"
    engine.export_state(output_path)
    print(f"\nState exported to {output_path}")


if __name__ == "__main__":
    main()
