"""Validate completed exploratory artifacts and build a compact batch inventory."""
import gzip
import hashlib
import json
import os
from pathlib import Path

ROOT = Path(os.environ.get('GUMAS_CLOUDBANK_ROOT', Path(__file__).resolve().parents[1]))
OUT = Path(os.environ.get('GUMAS_CAMPAIGN_OUT', ROOT / 'campaign/results'))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def analyze():
    rows = []
    validations = []
    for file in sorted(OUT.glob('*/summary.json')):
        s = json.loads(file.read_text())
        folder = file.parent
        chain = []
        trace = hashlib.sha256()
        launches, arrivals, changes = [], [], []
        first_fire = None
        shots = 0
        with gzip.open(folder / 'trace.ndjson.gz', 'rt') as stream:
            for line in stream:
                trace.update(line.encode())
                r = json.loads(line)
                e = r['ledger_entry']
                unsealed = {k: v for k, v in e.items() if k != 'ledger_entry_sha256'}
                encoded = json.dumps(unsealed, sort_keys=True, separators=(',', ':'), ensure_ascii=False).encode()
                assert hashlib.sha256(encoded).hexdigest() == e['ledger_entry_sha256']
                assert e['previous_ledger_entry_sha256'] == (chain[-1] if chain else 'GENESIS')
                chain.append(e['ledger_entry_sha256'])
                shots += r['weapon_attempts']
                if r['weapon_attempts'] and first_fire is None:
                    first_fire = r['elapsed_ms']
                launches.extend(dict(x, observed_elapsed_ms=r['elapsed_ms']) for x in r['boarding'].get('launches', []))
                arrivals.extend(dict(x, observed_elapsed_ms=r['elapsed_ms']) for x in r['boarding'].get('resolutions', []))
                changes.extend(r['disposition_changes'])
        assert len(chain) == s['macrosteps']
        assert hashlib.sha256('\n'.join(chain).encode('ascii')).hexdigest() == s['ledger_chain_sha256']
        assert shots == s['weapon_attempts'] and first_fire == s['first_fire_ms']
        assert launches == s['boarding_launches'] and arrivals == s['boarding_arrivals']
        assert changes == s['disposition_changes']
        final = json.loads((folder / 'final_state.json').read_text())
        recorded = final.pop('state_sha256')
        canonical = json.dumps(final, sort_keys=True, separators=(',', ':'), ensure_ascii=False).encode()
        assert hashlib.sha256(canonical).hexdigest() == recorded == s['final_state_sha256']
        s['decoded_trace_sha256'] = trace.hexdigest()
        s['terminal_standoff'] = r['resolution'].get('standoff')
        s['artifact_inventory'] = [{'name': p.name, 'bytes': p.stat().st_size, 'sha256': digest(p)}
                                   for p in sorted(folder.iterdir()) if p.is_file()]
        rows.append(s)
        validations.append({'case': s['case'], 'ledger_continuity': True, 'ledger_entry_hashes': True, 'final_state_hash': True,
                            'trace_summary_parity': True, 'trace_rows': len(chain)})
    by_case = {s['case']: s for s in rows}
    replay = None
    if 'control' in by_case and 'control_replay' in by_case:
        keys = ['run_identity_sha256', 't0_sha256', 'final_state_sha256', 'ledger_chain_sha256',
                'terminal_outcome', 'decoded_trace_sha256']
        replay = {k: by_case['control'][k] == by_case['control_replay'][k] for k in keys}
        assert all(replay.values())
    accepted = json.loads((ROOT / 'simulation/runs/gumas/GUMAS__EVIDENCE__RUN0_AND_CONTROLS__v1.0__2026-11-28.json').read_text())['run0_receipt']
    baseline = None
    if 'control' in by_case:
        baseline = {k: by_case['control'][k] == accepted[k] for k in
                    ['final_state_sha256', 'ledger_chain_sha256', 'terminal_outcome']}
        assert all(baseline.values())
    report = {'schema': 'aurora_exploratory_campaign_v1', 'classification': 'exploratory_non_canon',
              'formal_phase11_report_exports_verified': False,
              'cases': rows, 'artifact_validation': validations, 'repeatability': replay,
              'committed_baseline_match': baseline,
              'failures': [json.loads(p.read_text()) for p in OUT.glob('*_failure.json')]}
    (OUT / 'campaign_summary.json').write_text(json.dumps(report, indent=2, sort_keys=True)+'\n')
    for s in rows:
        print(s['case'], s['macrosteps'], s['first_fire_ms'], s['active_combat_ms'],
              s['terminal_outcome']['reason_code'], s['terminal_outcome']['victor_side_id'],
              'boarding', len(s['boarding_launches']), len(s['boarding_arrivals']))
    print('repeatability', replay, 'baseline', baseline)

if __name__ == '__main__':
    analyze()
