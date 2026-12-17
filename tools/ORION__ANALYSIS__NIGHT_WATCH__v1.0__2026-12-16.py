"""8E | Read-only night availability and relief audit, in station minutes."""
from collections import Counter
import json
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
D = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__OFF_WATCH__v1.0__2026-12-16.py'))
C, B = D['C'], D['B']
RESULT = ROOT/'catalog/ORION__RESULTS__NIGHT_WATCH__v1.0__2026-12-16.json'


def night(start=14):
    plan = D['proposal'](C['XO'], D['FREE'])
    slots = dict(plan['slots'])
    shifts = {p['name']:slots[p['entity_id']] for p in B['CREW']}
    length = 24-start+8
    watch = B['LIFE']['simulate'](shifts,B['CREW'],B['CLOCK'],start,length)
    rows = [(s,tuple(h['activity'] for h in watch['state'][n]['hours'][-6:]))
            for n,s in shifts.items()]
    return plan, rows


def opportunity(rows, move=False, stations=8, travel=15, delay=0, exercise=4):
    """Conservative intersection. Check pooled capacity before permitting a swap."""
    if min(stations,travel,delay,exercise)<0:
        raise ValueError('negative resource or time')
    group = [(s,list(r)) for s,r in rows if s in ('Bravo','Charlie')]
    if move:
        for s,r in group:
            if s=='Charlie' and r[1:3]==['hygiene','personal']:
                r[1:3] = r[2],r[1]
    peak = max(sum(r[i]=='hygiene' for _,r in group) for i in range(3))
    if peak>stations*4:
        return dict(feasible=False,peak_washes=peak)
    starts = {D['FREE'][s] for s,_ in group}
    if len(starts)!=1 or not 120<=min(starts)<=240:
        raise ValueError('expected common overnight window')
    start = min(starts)
    streak = longest = 0
    for t in range(start,start+120):
        free = all(r[t//60-2] in ('personal','recreation') for _,r in group)
        streak = streak+1 if free else 0
        longest = max(longest,streak)
    usable = max(0,longest-2*travel-delay)
    return dict(feasible=True,peak_washes=peak,continuous=longest,usable=usable,
                exercise_slots=exercise*(usable//30))


def relief(plan, connected, confirmed, early=320, **capacity):
    trials = [C['morning']((plan,),i,connected=connected,
                           confirmations=confirmed,early=early,**capacity) for i in range(100)]
    return dict(complete=sum(t['uncovered']==0 for t in trials),
                punctual=sum(t['transfers']==[360]*3 for t in trials),
                latest=max((m for t in trials for m in t['transfers']),default=None),
                min_portions=min(t['breakfast_portions'] for t in trials))


def study():
    plan,rows = night()
    yes = (True,)*3
    return dict(hourly={str(i+2):dict(Counter(r[i] for _,r in rows)) for i in range(6)},
                service=B['CLOCK']['meal_services'],
                access={k:opportunity(rows,**opt) for k,opt in {
                    'baseline':{}, 'swap':dict(move=True), 'six':dict(move=True,stations=6),
                    'five':dict(move=True,stations=5), 'delay':dict(move=True,delay=10),
                    'closed_gym':dict(move=True,exercise=0)}.items()},
                relief={'closed':relief(plan,False,yes),
                        'missing':relief(plan,True,(True,None,True)),
                        'regular':relief(plan,True,yes,None),
                        'pickup':relief(plan,True,yes),
                        "two_lanes":relief(plan,True,yes,lanes=2),
                        "expanded":relief(plan,True,yes,lanes=2,washers=8)})


if __name__=='__main__':
    RESULT.write_text(json.dumps(study(),indent=2,sort_keys=True)+'\n')
