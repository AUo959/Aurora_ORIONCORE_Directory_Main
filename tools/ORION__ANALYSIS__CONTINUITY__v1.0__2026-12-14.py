"""7J offline continuity adapter for the pinned advanced engine. No live imports."""
import dataclasses
import enum
import hashlib
import json
import os
from pathlib import Path
import resource
import subprocess
import sys
import tempfile
import time
import zlib

ROOT = Path(__file__).resolve().parents[1]
ENGINE = ROOT/'GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS'
REF = json.loads((ROOT/'catalog/ORION__RESULTS__CORE_OBSERVATORY__v1.0__2026-12-13.json').read_text())
sys.path.insert(0,str(ENGINE))
from engine_advanced import GUMASAdvancedEngine
from models import SimulationEvent, EventType

TYPES = {}
for module in ('models','models_v3_ext','l2_state','population','technology','negotiation',
               'intelligence','rebellion'):
    for cls in vars(sys.modules[module]).values():
        if isinstance(cls,type) and (dataclasses.is_dataclass(cls) or issubclass(cls,enum.Enum)):
            TYPES[cls.__module__+'.'+cls.__name__]=cls


def sha(data):
    return hashlib.sha256(data).hexdigest()


def encode(x):
    # Preserve iteration order, non-string keys, enum identity and RNG tuples.
    tag = type(x).__module__+'.'+type(x).__name__
    if isinstance(x,enum.Enum):
        return [tag,x.name]
    if dataclasses.is_dataclass(x):
        return [tag,encode(vars(x))]
    if isinstance(x,dict):
        return ['map',[[encode(k),encode(v)] for k,v in x.items()]]
    if isinstance(x,set):
        return ["set",sorted(map(encode,x),key=pack)]
    if isinstance(x,(list,tuple)):
        return [type(x).__name__,[encode(v) for v in x]]
    if type(x) not in (str,int,float,bool,type(None)):
        raise TypeError(tag)
    return x


def decode(x):
    if not isinstance(x,list):
        return x
    tag,body=x
    if tag=='map':
        return {decode(k):decode(v) for k,v in body}
    if tag in ('list','tuple','set'):
        return {'list':list,'tuple':tuple,'set':set}[tag](map(decode,body))
    cls=TYPES[tag]
    return cls[body] if issubclass(cls,enum.Enum) else cls(**decode(body))


def pack(x):
    return json.dumps(x,separators=(',',':'),allow_nan=False).encode()


def engine_id():
    return sha((ENGINE/'engine_advanced.py').read_bytes())


def snapshot(e):
    if e._ethics_callback is not None or engine_id()!=REF['engine_sha256']:
        raise ValueError('unsupported engine or callback')
    state=dataclasses.replace(e.get_state(),history=[])
    return pack(encode((state,e.get_v3_state(),e._rng.getstate(),e._ultimatum_counter)))


def resume(raw):
    base,v3,rng,counter=decode(json.loads(raw))
    e=GUMASAdvancedEngine(seed=base.seed)
    e.init_scenario(state=base)
    e._state=base
    e._v3_state=v3
    e._rng.setstate(rng)
    e._ultimatum_counter=counter
    return e


def store(root,data):
    blob=zlib.compress(data,6)
    key=sha(blob)
    path=root/key
    if not path.exists():
        with tempfile.NamedTemporaryFile(dir=root,delete=False) as f:
            f.write(blob)
            f.flush()
            os.fsync(f.fileno())
        os.replace(f.name,path)
    return key


def read(root,key):
    if len(key)!=64 or any(c not in '0123456789abcdef' for c in key):
        raise ValueError('invalid key')
    blob=(root/key).read_bytes()
    if sha(blob)!=key:
        raise ValueError('corrupt object')
    return zlib.decompress(blob)


def lineage(root,head):
    path=[]
    while head:
        node=json.loads(read(root,head))
        if node['engine']!=engine_id() or node['version']!=1:
            raise ValueError('incompatible checkpoint')
        path.append(node)
        head=node['parent']
    path.reverse()
    ledger=hashlib.sha256()
    records=0
    for i,node in enumerate(path,1):
        read(root,node["checkpoint"])
        history=json.loads(read(root,node['history']))
        if [t['turn'] for t in history]!=list(range((i-1)*240+1,i*240+1)):
            raise ValueError('invalid turn history')
        chunk=read(root,node['segment'])
        ledger.update(chunk)
        records+=chunk.count(b'\n')
        if (ledger.hexdigest()!=node['ledger'] or records!=node['records']
                or node['turn']!=i*240):
            raise ValueError('invalid history')
    return path,ledger


def restore(root,head):
    nodes,digest=lineage(root,head)
    last=nodes[-1]
    e=resume(read(root,last['checkpoint']))
    if e.get_state().turn!=last['turn']:
        raise ValueError('wrong checkpoint turn')
    return e,digest,last['records']


def advance(root,e,parent,digest,records,branch,inputs=()):
    for event in inputs:
        e.inject_event(event)
    history=[]
    for _ in range(240):
        tick=e.step().to_dict()
        tick.pop('timestamp')
        tick['base_result'].pop('timestamp')
        f=e.get_state().factions['galactic_union']
        tick['probe']=[f.economic_strength,f.population_stability]
        history.append(tick)
    trace=store(root,pack(history))
    state=root/'state.json'
    e.export_advanced_state(str(state),include_advanced_history=False,replay_artifacts=True)
    chunk=(root/'advanced_event_ledger.ndjson').read_bytes()
    digest.update(chunk)
    records+=chunk.count(b'\n')
    obj=json.loads(state.read_text())
    obj['event_ledger']['record_count']=records
    # Preserve cumulative depth after evicting verified windows from RAM.
    previous_depth=json.loads(read(root,parent))['history_depth'] if parent else 0
    obj['base_state']['history_depth']+=previous_depth
    e._atomic_write_json(state,obj)
    raw=snapshot(e)
    node=dict(version=1,engine=engine_id(),turn=obj['turn'],parent=parent,branch=branch,
              history=trace,inputs=encode(list(inputs)),checkpoint=store(root,raw),segment=store(root,chunk),
              history_depth=obj['base_state']['history_depth'],records=records,ledger=digest.hexdigest(),state=sha(state.read_bytes()))
    if branch=='main':
        ref=REF['runs'][0]['windows'][obj['turn']//240-1]
        if (node['state'],node['ledger'])!=(ref['state_sha256'],ref['ledger_sha256']):
            raise ValueError('baseline mismatch at '+str(obj['turn'])+' '+str((node['state'],node['ledger'])))
    key=store(root,pack(node))
    e._event_ledger_records.clear()
    e._advanced_history.clear()
    e.get_state().history.clear()
    return dict(head=key,history=trace,history_bytes=(root/trace).stat().st_size,turn=node['turn'],records=records,state=node['state'],ledger=node['ledger'],
                bytes=len(chunk),compressed=(root/node['segment']).stat().st_size,
                checkpoint=(root/node['checkpoint']).stat().st_size)


def child(root,head):
    start=time.perf_counter()
    if head:
        e,digest,count=restore(root,head)
        load=time.perf_counter()-start
    else:
        e=GUMASAdvancedEngine(seed=808)
        e.init_scenario()
        digest,count,load=hashlib.sha256(),0,0
    rows=[]
    for _ in range(3):
        row=advance(root,e,head,digest,count,'main')
        rows.append(row)
        head,count=row['head'],row['records']
    report=dict(rows=rows,restore_s=round(load,6),peak_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    if not load:
        e.step()
        incomplete=snapshot(e)
        with (root/'pending.tmp').open('wb') as f:
            f.write(incomplete[:len(incomplete)//2])
            f.flush()
            os.fsync(f.fileno())
            print(json.dumps(report),flush=True)
            time.sleep(240)
            raise RuntimeError('interruption timeout')
    print(json.dumps(report))


def projection():
    engine=GUMASAdvancedEngine(seed=808)
    engine.init_scenario()
    event=next(v for v in engine.step().v3_result.v3_events if v['type']=='POPULATION_MIGRATION')
    ids=range(64)
    key=event['event_id']
    # Illustrative delivery entitlements. The migration gives a namespace only.
    def due(i):
        return 3 if int(sha(pack([key,i,'early'])),16)%2 else 5
    reference={i:due(i) for i in ids}
    early=sum(1<<i for i in ids if due(i)==3)
    paid=0
    rows=[]
    for turn in range(1,7):
        detailed=set(range(8)) if turn in (2,4,5) else set()
        active={i:(3 if early>>i&1 else 5,bool(paid>>i&1)) for i in detailed}
        mask=(1<<64)-1
        for i in active:
            mask ^= 1<<i
        arrivals=mask & (early if turn==3 else ~early if turn==5 else 0)
        for i,(date,done) in active.items():
            if date==turn and not done:
                arrivals |= 1<<i
        if paid & arrivals:
            raise ValueError('duplicate delivery')
        paid |= arrivals
        raw=pack([key,early,paid])
        key,early,paid=json.loads(raw)
        if ([i for i in ids if paid>>i&1]!=[i for i in ids if reference[i]<=turn]
                or [i for i in ids if arrivals>>i&1]!=[i for i in ids if reference[i]==turn]):
            raise ValueError('obligation mismatch')
        rows.append(dict(turn=turn,detailed=len(active),arrivals=arrivals.bit_count(),
                         pending=64-paid.bit_count(),compact_bytes=len(raw),
                         expanded_bytes=len(pack([key,[[i,reference[i],reference[i]<=turn] for i in ids]]))))
    return dict(namespace=key,rows=rows)


def run():
    with tempfile.TemporaryDirectory() as d:
        root=Path(d)
        cmd=[sys.executable,__file__,d]
        env=dict(os.environ,PYTHONHASHSEED='0')
        with subprocess.Popen(cmd,stdout=subprocess.PIPE,text=True,env=env) as proc:
            try:
                before=json.loads(proc.stdout.readline())
            finally:
                if proc.poll() is None:
                    proc.kill()
                proc.wait()
            if proc.returncode!=-9:
                raise RuntimeError('not interrupted')
        head=before['rows'][-1]['head']
        after=json.loads(subprocess.check_output(cmd+[head],env=env))
        e,digest,count=restore(root,head)
        event=SimulationEvent('7j-investment',EventType.INFRASTRUCTURE_INVESTMENT,721,
                              target_faction='galactic_union')
        fork=advance(root,e,head,digest,count,'investment',[event])
        nodes,_=lineage(root,fork['head'])
        main=after['rows'][0]
        original=json.loads(read(root,main['history']))
        changed=json.loads(read(root,fork['history']))
        differences=[x['turn'] for x,y in zip(original,changed) if x['probe']!=y['probe']]
        comparison=dict(end_state_match=main['state']==fork['state'],
                        ledger_match=main['ledger']==fork['ledger'],
                        probe_changes=len(differences),first=differences[:1],last=differences[-1:],
                        first_base_probe=original[0]['probe'],first_branch_probe=changed[0]['probe'])
        if nodes[-1]['parent']!=head or main['history']==fork['history']:
            raise ValueError('branch check failed')
        def objects(tip):
            keys=set()
            while tip:
                node=json.loads(read(root,tip))
                keys.update([tip,node['checkpoint'],node['segment'],node['history']])
                tip=node['parent']
            return keys
        left,right=objects(after['rows'][-1]['head']),objects(fork['head'])
        size=lambda keys:sum((root/k).stat().st_size for k in keys)
        sizes=dict(shared=size(left & right),unique=size(left | right),main=size(left),fork=size(right))
        e,digest,count=restore(root,head)
        trade=SimulationEvent('7j-trade',EventType.TRADE_AGREEMENT,721,
                              source_faction='zyphari_compact',target_faction='galactic_union')
        other=advance(root,e,head,digest,count,'trade',[trade])
        third=objects(other['head'])
        sizes.update(prefix=size(objects(head)),all_unique=size(left|right|third),third=size(third))
        comparison.update(trade_state_match=main['state']==other['state'],
                          trade_history_match=main['history']==other['history'])
        return dict(projection=projection(),trade=other,comparison=comparison,sizes=sizes,before=before,after=after,fork=fork,interrupted_exit=proc.returncode,
                    partial_bytes=(root/'pending.tmp').stat().st_size)


if __name__=='__main__':
    if len(sys.argv)>1:
        child(Path(sys.argv[1]),sys.argv[2] if len(sys.argv)>2 else None)
    else:
        print(json.dumps(run(),indent=2))
