"""Read-only independent probes for Claude's committed GUMAS audit summary."""
import copy
import json
import os
from pathlib import Path
import sys

ROOT = Path(os.environ['GUMAS_CLOUDBANK_ROOT'])
CANON = Path(os.environ['GUMAS_CANONREC_ROOT'])
sys.path.insert(0, str(ROOT))
from simulation.runtime.gumas_battle_controls.inputs import resolve_inputs
from simulation.runtime.canonrec_tactical.resolver import derive_capability
from simulation.runtime.gumas_battle_orchestrator.live_observation import _own_metrics
from simulation.runtime.gumas_physical_t0.constructor import _calibrate_physical

inputs = resolve_inputs(CANON, 'control')
vessels = inputs.initial_state['vessels']
low, high = copy.deepcopy(vessels), copy.deepcopy(vessels)
for vessel in low:
    vessel['capability_q1000']['carrier_projection_q1000'] = 0
for vessel in high:
    vessel['capability_q1000']['carrier_projection_q1000'] = 1000
carrier = [_own_metrics(low)['carrier_opportunity_q1000'], _own_metrics(high)['carrier_opportunity_q1000']]
assert carrier == [0, 1000]

sentinel = json.loads((CANON/'canon/L2/entities/ship_classes/cls_sentinel.json').read_text())
without = copy.deepcopy(sentinel)
without.pop('recovered_profile')
present_values = derive_capability(sentinel)['values']
absent_values = derive_capability(without)['values']
profile_effect = {key: [absent_values[key], present_values[key]]
                  for key in present_values if present_values[key] != absent_values[key]}

classes = {v['canonrec_class_id']: v['physical'] for v in vessels}
vectors = inputs.manifest['roster'][0]['resolved']['capability_vector']['values']
low_physical, _ = _calibrate_physical(dict(vectors, endurance=0), inputs.calibration)
high_physical, _ = _calibrate_physical(dict(vectors, endurance=1000), inputs.calibration)
endurance = {key: [low_physical[key], high_physical[key]]
             for key in low_physical if low_physical[key] != high_physical[key]}
assert set(endurance) == {'armor_integrity_milliunits', 'hull_integrity_milliunits'}

print(json.dumps({
    'classification': 'read_only_audit_probes_not_simulation_outcomes',
    'input_identities': inputs.identities(),
    'carrier_capability_0_1000_to_opportunity': carrier,
    'sentinel_recovered_profile_capability_effect_absent_present': profile_effect,
    'endurance_0_1000_to_physical': endurance,
    'class_physical_profiles': classes,
    'hull_capacity_max_min_ratio': max(v['hull_integrity_milliunits'] for v in classes.values()) /
                                   min(v['hull_integrity_milliunits'] for v in classes.values()),
    'peregrine_judicator_firepower_ratio': classes['cls_peregrine']['firepower_milliunits'] /
                                        classes['cls_judicator']['firepower_milliunits'],
    'no_canon_or_runtime_source_mutation': True,
}, sort_keys=True, indent=2))
