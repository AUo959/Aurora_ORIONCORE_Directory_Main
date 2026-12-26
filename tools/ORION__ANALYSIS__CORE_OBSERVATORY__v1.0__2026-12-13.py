"""Offline 7H sizing trial. Run on Linux. Only aggregate measurements leave temp storage."""
from pathlib import Path
import hashlib
import json
import os
import resource
import subprocess
import sys
import tempfile
import time

ROOT = Path(__file__).resolve().parents[1]
ENGINE = ROOT/'GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS'


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def measure(seed):
    sys.path.insert(0, str(ENGINE))
    from engine_advanced import GUMASAdvancedEngine
    sim = GUMASAdvancedEngine(seed=seed)
    sim.init_scenario()
    rows = []
    with tempfile.TemporaryDirectory() as directory:
        state = Path(directory)/'state.json'
        ledger = state.with_name('advanced_event_ledger.ndjson')
        for step in range(1,7):
            start = time.perf_counter()
            result = sim.run(240)
            elapsed = time.perf_counter()-start
            sim.export_advanced_state(str(state),include_advanced_history=False,replay_artifacts=True)
            data = json.loads(state.read_text())
            assert len(result) == 240 and result[-1].turn == data['turn'] == step*240
            assert data['event_ledger']['record_count'] == len(ledger.read_bytes().splitlines())
            rows.append(dict(turn=data['turn'], batch_seconds=round(elapsed,6),
                             state_bytes=state.stat().st_size,ledger_bytes=ledger.stat().st_size,
                             records=data['event_ledger']['record_count'],state_sha256=digest(state),
                             ledger_sha256=digest(ledger),peak_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss))
    return rows


def study():
    runs=[]
    for seed in (808,808,42):
        raw = subprocess.check_output([sys.executable,__file__,str(seed)],
                                      env=dict(os.environ,PYTHONHASHSEED='0'))
        runs.append(dict(seed=seed,windows=json.loads(raw)))
    matches = [all(a[k]==b[k] for k in ('state_sha256','ledger_sha256'))
               for a,b in zip(runs[0]['windows'],runs[1]['windows'])]
    return dict(engine_sha256=digest(ENGINE/'engine_advanced.py'),python=sys.version.split()[0],
                runs=runs,repeat_matches=matches,reference_seconds_per_step=22.1*3600/240)


if __name__ == '__main__':
    print(json.dumps(measure(int(sys.argv[1])) if len(sys.argv)>1 else study(),indent=2))
