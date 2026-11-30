"""Exploratory batch observer; invokes unchanged pinned engine, never publishes."""
import copy
import dataclasses
import gzip
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import time

ROOT = Path(os.environ.get('GUMAS_CLOUDBANK_ROOT', Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(ROOT))
from simulation.runtime.gumas_battle_controls.authority import require
from simulation.runtime.gumas_battle_controls.inputs import resolve_inputs
from simulation.runtime.gumas_battle_controls.runner import engine_source_identity
from simulation.runtime.gumas_battle_orchestrator import execute_macrostep, initialize_run_context
from simulation.runtime.gumas_asymmetric.scenario import load_scenario, resolve_asymmetric_inputs
from simulation.runtime.gumas_asymmetric.run import side_summary
from simulation.runtime.gumas_movement_geometry.kernel import initialize_motion_state
from simulation.runtime.gumas_physical_t0.constructor import construct_t0_state

CANON = Path(os.environ.get('GUMAS_CANONREC_ROOT', ROOT.parent / 'aurora-sim-canonrec-20261129'))
OUT = Path(os.environ.get('GUMAS_CAMPAIGN_OUT', ROOT / 'campaign' / 'results'))
SCENARIO = 'simulation/drafts/velar_remnant/SCENARIO__P17_UNION_VS_VELAR_LOYALIST__v0.1__2026-11-28.json'

def dump(path, data):
    path.write_text(json.dumps(data, indent=2, sort_keys=True) + '\n')

def sha(data):
    return hashlib.sha256(json.dumps(data, sort_keys=True, separators=(',', ':'), ensure_ascii=False).encode()).hexdigest()

def prepare(case):
    if case.startswith('velar_'):
        return resolve_asymmetric_inputs(CANON, load_scenario(SCENARIO), mode='exploratory',
            doctrine_overrides={'rebel': 'derived'} if case.endswith('derived') else None)
    variant = case if case in ('class_substitution', 'polity_substitution') else 'control'
    inputs = resolve_inputs(CANON, variant)
    if case.startswith('seed_'):
        baseline = copy.deepcopy(inputs.baseline)
        baseline['determinism']['seed_u64'] = int(case.split('_')[1])
        t0 = construct_t0_state(baseline, inputs.calibration, inputs.manifest)
        state = initialize_motion_state(t0)
        context = initialize_run_context(t0, state, baseline, authority_doctrine_by_side=inputs.run_context['authority_doctrine_by_side'])
        inputs = dataclasses.replace(inputs, baseline=baseline, t0=t0, initial_state=state, run_context=context)
    return inputs

def run(case):
    target = OUT / case
    # Atomic exclusive creation prevents overlapping workers or accidental reruns.
    target.mkdir(parents=True, exist_ok=False)
    started = time.monotonic()
    inputs = prepare(case)
    dump(target / 'inputs.json', dataclasses.asdict(inputs))
    state, checkpoint = inputs.initial_state, None
    first_contact = first_fire = None
    attempts = 0
    launches, arrivals, losses = [], [], []
    chain = []
    dispositions = {v['ship_id']: v['disposition'] for v in state['vessels']}
    peak_attempts = 0
    with gzip.open(target / 'trace.ndjson.gz', 'wt', encoding='utf-8') as stream:
        for step in range(1, 2201):
            result = execute_macrostep(state, inputs.baseline, inputs.run_context, checkpoint)
            phase6 = result['phase6_receipt']
            state, checkpoint = result['committed_state'], result['checkpoint']
            elapsed = state['elapsed_ms']
            contacts = phase6.get('contacts', [])
            shots = phase6.get('weapon_attempts', [])
            boarding = phase6.get('boarding', {})
            if contacts and first_contact is None:
                first_contact = elapsed
            if shots and first_fire is None:
                first_fire = elapsed
                dump(target / 'first_fire_sample.json', shots[:2])
            attempts += len(shots)
            peak_attempts = max(peak_attempts, len(shots))
            launches.extend(dict(x, observed_elapsed_ms=elapsed) for x in boarding.get('launches', []))
            arrivals.extend(dict(x, observed_elapsed_ms=elapsed) for x in boarding.get('resolutions', []))
            changes = []
            for v in state['vessels']:
                prior = dispositions[v['ship_id']]
                if prior != v['disposition']:
                    changes.append({'ship_id': v['ship_id'], 'role': v['role'], 'from': prior,
                                    'to': v['disposition'], 'elapsed_ms': elapsed})
                dispositions[v['ship_id']] = v['disposition']
            losses.extend(changes)
            entry = result['ledger_entry']
            if chain and entry['previous_ledger_entry_sha256'] != chain[-1]:
                raise RuntimeError('ledger continuity failure')
            chain.append(entry['ledger_entry_sha256'])
            row = {'step': step, 'elapsed_ms': elapsed, 'ledger_entry': entry,
                   'contacts': len(contacts), 'weapon_attempts': len(shots),
                   'boarding': boarding, 'disposition_changes': changes,
                   'state_sha256': state['state_sha256'],
                   'resolution': result['phase8_resolution_state']}
            row['weapon_events'] = [{key: shot.get(key) for key in (
                'shooter_ship_id', 'target_ship_id', 'fired', 'hit',
                'delivered_effect_milliunits', 'rejection_reason')} for shot in shots]
            row['vessel_layers'] = [{
                'ship_id': v['ship_id'], 'role': v['role'], 'disposition': v['disposition'],
                'shield': v['physical']['shield_current_milliunits'],
                'armor': v['physical']['armor_current_milliunits'],
                'hull': v['physical']['hull_current_milliunits'],
            } for v in state['vessels']]
            row['shield_regeneration'] = result['phase7_receipt'].get('shield_regeneration', [])
            stream.write(json.dumps(row, sort_keys=True, separators=(',', ':')) + '\n')
            if step % 100 == 0:
                print(case, 'step', step, 'shots', attempts, flush=True)
            if not result['can_continue']:
                break
        else:
            raise RuntimeError('2200-step safety bound reached')
    dump(target / 'final_state.json', state)
    dump(target / 'final_checkpoint.json', checkpoint)
    summary = {'case': case, 'status': 'completed', 'classification': 'exploratory_non_canon',
        'accepted_control_evidence': False, 'canon_promotion': False,
        'cloudbank_sha': subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip(),
        'canonrec_sha': subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=CANON, text=True).strip(),
        'seed_u64': inputs.run_context['seed_u64'], 'run_identity_sha256': inputs.run_context['run_identity_sha256'],
        't0_sha256': inputs.t0['t0_sha256'], 'initial_state_sha256': inputs.initial_state['state_sha256'],
        'engine_source_identity': engine_source_identity(), 'macrosteps': step,
        'elapsed_ms': elapsed, 'first_contact_ms': first_contact, 'first_fire_ms': first_fire,
        'active_combat_ms': None if first_fire is None else elapsed-first_fire,
        'weapon_attempts': attempts, 'peak_attempts_per_step': peak_attempts,
        'boarding_launches': launches, 'boarding_arrivals': arrivals,
        'boarding_still_in_flight': len(state.get('boarding_operations', [])),
        'disposition_changes': losses, 'sides': side_summary(state),
        'terminal_outcome': result['phase8_resolution_state']['terminal_outcome'],
        'final_state_sha256': state['state_sha256'], 'ledger_head_sha256': chain[-1],
        'ledger_chain_sha256': hashlib.sha256('\n'.join(chain).encode('ascii')).hexdigest(),
        'wall_seconds': round(time.monotonic()-started, 3),
        'non_evidence_reasons': getattr(inputs, 'non_evidence_reasons', [])}
    dump(target / 'summary.json', summary)
    print('COMPLETED', case, step, summary['terminal_outcome'], flush=True)
    return summary

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    authority = json.loads((ROOT / 'simulation/authority/GUMAS__EXECUTION_AUTHORITY__RUN0_AND_CONTROLS__v1.0__2026-11-28.json').read_text())
    preflight = require(authority, 'gumas_battle_controls_execution', '2026-11-29')
    dump(OUT / 'authorization.json', {'existing_controls_preflight': preflight,
        'exploratory_batch_authority': {'source': 'Current Codex chat',
        'user_instruction': 'great, proceed', 'scope': 'bounded exploratory comparison batch proposed in preceding assistant message',
        'publication_authorized': False, 'canon_promotion_authorized': False}})
    cases = sys.argv[1:] or ['control', 'control_replay', 'class_substitution', 'polity_substitution', 'seed_42', 'seed_1337', 'velar_record', 'velar_derived']
    failed = False
    for case in cases:
        try:
            run(case)
        except Exception as exc:
            failed = True
            dump(OUT / (case + '_failure.json'), {'case': case, 'status': 'failed', 'error': repr(exc)})
            print('FAILED', case, repr(exc), flush=True)
    return 1 if failed else 0

if __name__ == '__main__':
    raise SystemExit(main())
