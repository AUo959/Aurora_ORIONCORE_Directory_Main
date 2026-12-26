"""10C. Offline 01:00 to 06:40 watch continuity probes."""
import json
import math
import random
import runpy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'catalog/ORION__RESULTS__OVERNIGHT_STATION__v1.0__2026-12-20.json'
P = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__OPERATIONAL_COMPLEMENT__v1.0__2026-12-20.py'))
F = P['F']
C, B = F['C'], F['B']
D = P['A']['source']('code','MERIDIAN_TRAFFIC',17)
WAKE = (C['SHIFTS']['Delta']['sleep'][1]%24)*60
DUE = C['SHIFTS']['Delta']['work'][0]*60
YES = (True,)*3


def prepare(n, seed, pickup, late):
    # Synthetic cabin positions and two pickup lanes. Preserve time to eat.
    ready = []
    for i in range(n):
        sector = (1,3,5,7)[i%4]
        wash = 0 if sector in (1,7) else 4
        draw = random.Random(f'{seed}/{i}/night')
        start = WAKE+5+draw.choice([0,0,0,2,5])+(late if i==0 else 0)
        dressed = start+B['walk'](B['arc'](sector,wash))+15
        dest = wash if pickup=='local' else (6 if pickup else 2)
        walk = B['walk'](B['arc'](wash,dest))
        ready.append((max(dressed+walk,
                          WAKE if pickup else B['OPEN']),i,wash,walk,draw.choice([8,8,10,13])))
    lanes = {0:0,4:0}
    calls = []
    for t,i,wash,walk,eat in sorted(ready):
        lane = wash if pickup=='local' else min(lanes,key=lanes.get)
        lanes[lane] = max(lanes[lane],t)+2
        if i<3:
            calls.append(lanes[lane]+eat+walk)
    return sorted(calls)


def relief(n,seed,*,pickup=True,late=0,lanes=2,cover=20,connected=True,
           approved=YES,accept=YES,release=YES,extra=0,fault=None):
    if n<3:
        return dict(status='short',missing=3-n)
    if not connected:
        return dict(status='unverified route')
    calls = prepare(n,seed,pickup,late)
    if calls[-1]>=DUE+cover:
        return dict(status='not ready',last_call=calls[-1])
    requests = [((t-calls[0])*60,0,1,'watch') for t in calls]
    def dispatch(jobs):
        return D['simulate'](jobs,False,lanes=lanes,fault=fault)
    trip = dispatch(requests)
    if trip['held'] or trip['waiting']:
        return dict(status='arrival unresolved')
    arrival = calls[0]+math.ceil(trip['last']/60)+C['APPROACH']
    # Conservative team briefing, never infer individual consent.
    end = max(DUE,arrival+B['BRIEF']+extra)
    result = dict(calls=calls,bridge=arrival,earliest=end)
    if end>DUE+cover:
        return dict(result,status='overlap expired')
    if any(len(row)!=3 or any(v is not True for v in row) for row in (approved,accept,release)):
        return dict(result,status='authorization or handoff open')
    back = dispatch(requests+[((end+C['APPROACH']-calls[0])*60,1,3,'relief')])
    home = None if back['held'] or back['waiting'] else calls[0]+math.ceil(back['last']/60)+2
    return dict(result,status='transferred',transfer=end,charlie_home=home)


def night(day,seed,*,ill=False,away=False,confirm=YES,early=320,**kw):
    slots = P['schedule'](ill,away)[day-1]
    # Charlie's assignment starts on the preceding station day.
    prev = P['schedule'](ill,away)[(day-2)%7]
    n = list(slots.values()).count('Delta')
    first = relief(n,seed,**kw) if list(prev.values()).count('Charlie')>=3 else dict(status='Charlie short')
    row = dict(day=day,delta=n,inbound=first)
    if first['status']!='transferred':
        return row
    plan = list(F['roster'](P['N']['H']['XO'],True,ill))[day-1][0]
    # Retain preceding Charlie cohort for 8C's optional coffee demand.
    plan = dict(plan,slots=tuple((k,v) for k,v in slots.items() if v!='Charlie')+
                tuple((k,v) for k,v in prev.items() if v=='Charlie'))
    m = C['morning']((plan,),seed,connected=True,washers=8,lanes=kw.get('lanes',2),
                     confirmations=confirm,early=early)
    row.update(transfers=m['transfers'],open_posts=m['uncovered'])
    if not m['uncovered']:
        # Separate grouped return sensitivity. Empty cars start at the wheel.
        trip = D['simulate']([(0,1,3,'relief')],False,lanes=kw.get('lanes',2))
        row['delta_home'] = max(m['transfers'])+C['APPROACH']+math.ceil(trip['last']/60)+2
    return row


def analysis_request(row,qualified_release=False):
    # Independent analysis task. A posted observer may not be diverted.
    if row['inbound'].get('transfer',999)>180:
        return 'coverage unresolved'
    if row['delta']<=3 or qualified_release is not True:
        return 'pending'
    return 'conditional window'


def study():
    cases = dict(pickup={},local=dict(pickup="local"),regular=dict(pickup=False),no_cover=dict(cover=0),
                 late=dict(late=10),maintenance=dict(lanes=1),live=dict(extra=10),stress=dict(lanes=1,late=10,extra=10),
                 no_breakfast_pickup=dict(early=None),missing=dict(confirm=(True,None,True)),
                 fleet=dict(away=True),combined=dict(ill=True,away=True))
    sweep = {}
    for label,kw in cases.items():
        rows = [night(3,i,**kw) for i in range(100)]
        ok = [r for r in rows if 'delta_home' in r]
        sweep[label] = dict(inbound=sum('transfer' in r['inbound'] for r in rows),
                            punctual=sum(r['inbound'].get('transfer')==120 for r in rows),
                            both=len(ok),home=sum(r['delta_home']<=400 for r in ok),
                            charlie_by_0230=sum(r['inbound'].get('charlie_home',999)<=150 for r in rows),
                            last_inbound=max((r['inbound'].get('transfer',0) for r in rows),default=0) or None,
                            last_home=max((r['delta_home'] for r in ok),default=None))
    requests = {}
    for label in ('pickup','fleet','combined'):
        row = night(3,8,**cases[label])
        states = [analysis_request(row,release) for release in (False,True)]
        # Gross unposted person-minutes during 03:00–04:00, before normal work.
        available = None if 'coverage unresolved' in states else 60*(row['delta']-3)
        cost = P['research']()['estimated_minutes']
        requests[label] = dict(states=states,unposted_minutes=available,
                               after_if_released=available-cost if states[1]=='conditional window' else None)
    return dict(sweep=sweep,requests=requests,week=[night(i,7+i) for i in range(1,8)],
                missing=night(3,8,confirm=(True,None,True)),combined=night(3,8,ill=True,away=True),
                task_minutes=P['research']()['estimated_minutes'])


if __name__=='__main__':
    OUT.write_text(json.dumps(study(),indent=2)+'\n')
