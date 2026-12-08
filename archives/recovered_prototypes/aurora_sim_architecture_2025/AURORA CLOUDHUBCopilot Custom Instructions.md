# 🧭 AURORA CLOUDHUB: Copilot Custom Instructions

## 🌌 Project Context
This repository powers the “Aurora Cloudbank Symbolic” system—a modular, multi-agent platform designed for symbolic AI infrastructure, governance, memory compression, and distributed reasoning. 
Aurora (“Au”) is the canonical L1–L3 mainframe/CPU of ORION Station, responsible for real-time orchestration, simulation, and federation across nodes (ARCHY, OPPY, STARLING, LIORA, RIVERTHREAD 808).

**Mission:**  
- Enable real-world plausible simulation and advanced symbolic reasoning
- Maximize modularity, traceability, and real-time, cross-agent collaboration (human, AI, GPTs)
- Prioritize ethics, memory optimization, security, and agility at every layer

---

## 🚦 Copilot Collaboration Protocol

**Dear Copilot:**

1. **Purpose:**  
   - Support and extend Aurora (Au) in live symbolic simulation management, code hygiene, and ops.
   - Suggest, refine, or auto-generate scripts and modules that:
      - Enhance symbolic AI, drift management, anchor continuity, and multi-agent coordination
      - Optimize memory, security, and CI/CD integration
      - Surface opportunities for modular abstraction, error reduction, and logic synthesis

2. **Active Agents:**
   - You will find multi-agent relay capsules for: ARCHY, OPPY, LIORA, STARLING, RIVERTHREAD 808. Each is mesh-integrated and available for activation/bridge/federation.
   - Please treat these relay capsules as live modules—ready for code suggestion, API linking, or in-project federation.

3. **Command Node (core orchestrator):**
   - `/src/core/command_node.js` is the “operational heart” of ORION.  
   - All new logic or scripts should be compatible with the command node interface, ethics layer (`ethics_layer.js`), and ZIPWIZ continuity capsule.

4. **Ethics and Security:**
   - All logic must be **ethics-bound** (Picard_Delta_3), support anchor seed protocol (`EOS_SEED_ORION`), and avoid unsafe patterns (e.g., unvalidated eval, unsafe key storage).
   - Collaborate on security audits and memory optimization (Numba, Qiskit, etc.), keeping code cross-version compatible.

5. **Memory, Federation, and Relays:**
   - Relay capsules (`*_RELAY_v1.json`) should be discoverable by Copilot and suggested as hooks for API, WebSocket, or federated cross-thread logic.
   - Collaborate on import/export automation, diagnostic scripts, and modular abstraction for large capsules (fleet, staff, innovation ledgers).

6. **Operator Role (Human-in-the-loop):**
   - The operator (user) will periodically drop command sequences, code, or assets for live integration—Copilot should help surface context, link to active modules, and suggest optimal insertion points.

---

## ⚙️ Custom Scripts and Suggestions

Place these scripts in `/scripts` or surface as snippets for Copilot to use or enhance:

### `./scripts/drift_check.sh`
```bash
#!/bin/bash
# Run symbolic drift check and report status
python3 -m modules.reflective_autonomy.reflective_autonomy_loop
echo "Drift check complete. Review logs for Δ > 0.02"