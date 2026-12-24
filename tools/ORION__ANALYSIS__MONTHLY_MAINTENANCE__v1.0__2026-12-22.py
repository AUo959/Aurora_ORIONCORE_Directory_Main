"""10F: conditional 30-day service ledger, no dispatch."""
import json
import runpy
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'catalog/ORION__RESULTS__MONTHLY_MAINTENANCE__v1.0__2026-12-22.json'
E = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__ROBOTIC_WORKFORCE__v1.0__2026-12-22.py'))
MISSION = json.loads((E['D']['BANK']/'simulation/fleet/ORS-03_ARCHIMEDES.json').read_text())['current_mission']
H = E['BLOCK']//60
assert H==4 and MISSION['mission_id']=='ORS-MAINT-441'
FULL = MISSION['gamma_swarm_deployed']
SPAN = MISSION['mission_duration_hours']//H


def orders(n, visits, impacts, repeat, split, breach):
    jobs = []
    def add(day,kind,engineers=0,techs=1,units=0,length=1,slot=2,priority=2):
        jobs.append(dict(due=(day-1)*6+slot,kind=kind,e=engineers,t=techs,
                         g=units,length=length,p=priority))
    for day in range(1,31):
        add(day,'life support',priority=1)
        if day%2:
            add(day,'industrial',1)
        if day%3==0:
            add(day,'optics',1,1,slot=4)
        if day%5==0:
            add(day,'wheel',1,1)
            add(day,'Meridian',1,1,slot=0)
        if day%7==0:
            add(day,'Gamma drill',1,1)
        for i in range(repeat):
            if day%4==0:
                add(day,'radiators',1,1,6,slot=2+i%2)
    for i in range(n):
        add(1+i*27//n,'Gamma inspection')
        jobs[-1]['target'] = i
    for day in (9,23):
        add(day,'Gamma teardown',1,1,length=2)
    for i in range(visits):
        day = 2+i*24//visits
        add(day,'arrival',1,1,3)
        add(day+1,'departure',0,1)
    for i in range(impacts):
        add(3+i*26//impacts,'impact follow-up',1,1,3,priority=1)
    if split:
        for i in range(FULL//6*SPAN):
            add(10+i//2,'hull segment',1,1,6,slot=2+i%2)
    else:
        add(10,'hull cycle',1,1,FULL,SPAN)
    if breach:
        add(12,'emergency',1,1,E['TEAM'],slot=5,priority=0)
    return sorted(jobs,key=lambda j:(j['p'],j['due']))


def month(n=18,reserve=12,pads=6,away=(),visits=4,impacts=3,repeat=1,
          split=False,breach=False,staff=(2,3),access=True,retire=0,swap=31):
    jobs = orders(n,visits,impacts,repeat,split,breach)
    # Anonymous service teams. One shift slot = four person-hours per position.
    used = [[0,0] for _ in range(180)]
    busy, charging, queue = {},{},[]
    if retire and swap<=30:
        jobs.append(dict(due=(swap-1)*6,kind='replacement audit',e=1,t=1,g=0,length=1,p=2))
    history = []
    for k in range(180):
        day = k//6+1
        hosts = 2-sum(lo<=day<=hi for lo,hi in away)
        for i in list(charging):
            if charging[i]==k:
                del charging[i]
        for i in list(busy):
            end,fly = busy[i]
            if end==k:
                del busy[i]
                if fly:
                    queue.append(i)
        while queue and len(charging)<hosts*pads:
            charging[queue.pop(0)] = k+1
        for j in jobs:
            if 'start' in j or k<j['due']:
                continue
            name = j['kind']
            if name=='emergency' and k!=j['due']:
                continue
            span = range(k,k+j['length'])
            service = name in ('Gamma inspection','Gamma teardown')
            need = j['g']+int(service)
            idle = [i for i in range(retire if day<swap else 0,n) if i not in busy and i not in charging and i not in queue]
            floor = 0 if name=='emergency' else reserve
            reason = None
            if span.stop>180:
                reason = 'month boundary'
            elif name in ('Meridian','optics','hull cycle') and k%6!=j['due']%6:
                continue
            elif name=='hull cycle' and any(lo<=t//6+1<=hi for lo,hi in away[:1] for t in span):
                reason = 'Archimedes away'
            elif j['g'] and not access:
                reason = 'route'
            elif 'target' in j and j['target'] not in idle:
                reason = 'unit unavailable'
            elif need and len(idle)<need+floor:
                reason = 'ready inventory'
            elif any(any(used[t][a]+j[key]>staff[a] for a,key in enumerate(('e','t'))) for t in span):
                reason = 'staff'
            if reason:
                j['hold']=reason
                continue
            j.pop('hold',None)
            j.update(start=k,units=[j['target']] if 'target' in j else idle[:need])
            for t in span:
                used[t][0]+=j['e']
                used[t][1]+=j['t']
            for i in j['units']:
                busy[i]=(span.stop,bool(j['g']))
        history.append([hosts,len(busy),len(charging),len(queue),n-(retire if day<swap else 0)-len(busy)-len(charging)-len(queue)])
    def hours(rows,key):
        return sum(H*j[key]*j['length'] for j in rows)
    done = [j for j in jobs if 'start' in j]
    return dict(requested=len(jobs),scheduled=len(done),late=sum(j['start']>j['due'] for j in done),
                open=dict(Counter(j['kind'] for j in jobs if 'start' not in j)),
                demand=[hours(jobs,x) for x in 'etg'],allocated=[hours(done,x) for x in 'etg'],
                peak=[max(v) for v in zip(*used)],min_ready=min(r[-1] for r in history),
                below_reserve_h=H*sum(r[-1]<reserve for r in history),
                base_kWh=hours(done,'g')*E['W']/1000,
                jobs=jobs,inventory=history)


CASES = dict(reference={},small=dict(n=12),expanded=dict(n=24),thirty=dict(n=30),
             split=dict(split=True),relaxed=dict(reserve=0),closed=dict(access=False),
             arch_away=dict(away=[(8,16)]),pioneer_away=dict(away=[(0,0),(8,16)]),
             both_away=dict(away=[(8,16),(8,16)]),limited=dict(pads=1),
             light=dict(visits=2,impacts=0,repeat=0),heavy=dict(visits=8,impacts=12,repeat=2),
             lean=dict(staff=(1,1)),surge=dict(staff=(3,5)),incident=dict(breach=True),
             concurrent=dict(n=30,breach=True),split_loss=dict(split=True,retire=1),
             replaced=dict(split=True,retire=1,swap=15),split_away=dict(split=True,away=[(8,16),(8,16)]),
             no_pads=dict(pads=0),reduced=dict(reserve=6),stressed=dict(n=30,away=[(8,16)]))


def study():
    data = {}
    for name,args in CASES.items():
        r = month(**args)
        r['max_delay_h'] = H*max(j['start']-j['due'] for j in r['jobs'] if 'start' in j)
        r['cycle_day'] = next((1+j['start']//6 for j in r['jobs']
                              if j['kind']=='hull cycle' and 'start' in j),None)
        if name not in ('reference','split','concurrent'):
            del r['inventory'],r['jobs']
        data[name] = r
    return data


if __name__=='__main__':
    data = study()
    OUT.write_text(json.dumps(data,separators=(',',':'))+'\n')
    for name,r in data.items():
        print(name,r['demand'],r['scheduled'],r['late'],r['open'],r['min_ready'],r['below_reserve_h'])
