"""7I: verify seed replay and price hypothetical workload envelopes separately."""
import hashlib
import json
import os
from pathlib import Path
import resource
import subprocess
import sys
import tempfile
import time

ROOT = Path(__file__).resolve().parents[1]
ENGINE = ROOT/'GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS'
REFERENCE = json.loads((ROOT/'catalog/ORION__RESULTS__CORE_OBSERVATORY__v1.0__2026-12-13.json').read_text())
FIELDS = ('state_sha256','ledger_sha256','turn','records')
RAM = 89.6e12
STORE = 6.4e15
SECONDS = 331.5


def cost(n, detailed, branches=1, interactions=16):
    """One logical copy, independent branches, no compression or sharing credit."""
    if not 0 <= detailed <= 1 or min(n,branches,interactions) < 1:
        raise ValueError('invalid workload')
    rows = n*branches
    def blend(cold, hot):
        return rows*((1-detailed)*cold + detailed*hot)
    memory = blend(4096,262144)
    history = 240*blend(.01*256,32768)
    work = blend(5e-6,.01)
    return dict(entities=n,detail=detailed,branches=branches,neighbors=interactions,
                working_TB=memory/1e12,read_write_GBs=2*memory/SECONDS/1e9,
                ledger_TB_day=history/1e12,days_to_fill=STORE/history,
                worker_equivalents=work/SECONDS,edge_visits_s=rows*interactions/SECONDS,
                fits_memory=memory<=RAM,fits_180_days=history*180<=STORE)


def check(row, expected):
    if any(row[key]!=expected[key] for key in FIELDS):
        raise ValueError('replay divergence at turn '+str(row['turn']))


def sha(data):
    return hashlib.sha256(data).hexdigest()


def observer(tick):
    # Only a fixed read-only projection. No event text, timestamps or model prompts.
    return (tick.turn,round(tick.stability_index,4),round(tick.risk_index,4))


def worker(path, mode):
    sys.path.insert(0,str(ENGINE))
    from engine_advanced import GUMASAdvancedEngine
    if sha((ENGINE/'engine_advanced.py').read_bytes()) != REFERENCE['engine_sha256']:
        raise ValueError('engine baseline changed')
    sim = GUMASAdvancedEngine(seed=808)
    state = sim.init_scenario()
    counts = [len(state.factions),len(state.leaders),len(sim.get_v3_state().population)]
    path.mkdir()
    out = path/'state.json'
    ledger = path/'advanced_event_ledger.ndjson'
    trace = []
    windows = []
    previous = b''
    started = time.perf_counter()
    for expected in REFERENCE['runs'][0]['windows']:
        batch_start = time.perf_counter()
        batch = sim.run(240)
        engine_seconds = time.perf_counter()-batch_start
        if mode=='continuous':
            trace.extend(map(observer,batch))
        sim.export_advanced_state(str(out),include_advanced_history=False,replay_artifacts=True)
        data = ledger.read_bytes()
        if not data.startswith(previous):
            raise ValueError('ledger is not append-preserving')
        row = dict(turn=batch[-1].turn,records=len(data.splitlines()),state_sha256=sha(out.read_bytes()),
                   ledger_sha256=sha(data),new_bytes=len(data)-len(previous),
                   engine_s=round(engine_seconds,6),wall_s=round(time.perf_counter()-started,6))
        check(row,expected)
        windows.append(row)
        previous = data
        if mode=='interrupt' and row['turn']==720:
            # Parent kills this disposable process after the complete export.
            print(json.dumps(dict(windows=windows)),flush=True)
            time.sleep(300)
            raise RuntimeError('interruption handshake expired')
        if mode=='recover' and row['turn']==720:
            for file in (out,ledger):
                if file.read_bytes()!=(path.parent/'interrupt'/file.name).read_bytes():
                    raise ValueError('interrupted artifact mismatch')
    if mode=='recover':
        trace=list(map(observer,sim.get_advanced_history()))
    print(json.dumps(dict(counts=counts,windows=windows,projection_sha256=sha(json.dumps(trace).encode()),
                          peak_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)))


def run():
    with tempfile.TemporaryDirectory() as temp:
        result = {}
        for mode in ('interrupt','recover','continuous'):
            args=[sys.executable,__file__,temp,mode]
            with subprocess.Popen(args,env=dict(os.environ,PYTHONHASHSEED='0'),
                                  stdout=subprocess.PIPE,text=True) as proc:
                try:
                    if mode=='interrupt':
                        line=proc.stdout.readline()
                        result[mode]=json.loads(line)
                        proc.kill()
                        result[mode]['exit']=proc.wait()
                        if proc.returncode>=0:
                            raise RuntimeError('child not interrupted')
                    else:
                        raw=proc.communicate(timeout=300)[0]
                        if proc.returncode:
                            raise RuntimeError(mode+' failed')
                        result[mode]=json.loads(raw)
                finally:
                    if proc.poll() is None:
                        proc.kill()
                        proc.wait()
        if result['recover']['projection_sha256']!=result['continuous']['projection_sha256']:
            raise ValueError('late projection diverged')
        result['assumptions'] = dict(room_bytes=RAM,logical_store_bytes=STORE,step_s=SECONDS)
        result['cases']=[cost(n,f) for n in (10**6,10**8,10**9,10**10)
                         for f in (0,.001,.01,.1,1)]
        result['branches']=[cost(10**9,.01,k) for k in (1,4,16)]
        return result


if __name__=='__main__':
    if len(sys.argv)==3:
        worker(Path(sys.argv[1])/sys.argv[2],sys.argv[2])
    else:
        print(json.dumps(run(),indent=2))
