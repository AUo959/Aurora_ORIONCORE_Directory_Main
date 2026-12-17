"""8J. Offline watch capacity, counted independently of residence."""
from collections import Counter
import json
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
H = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__COMMAND_CULTURE__v1.0__2026-12-16.py'))
F = H['F']
B = F['B']
E = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__NIGHT_WATCH__v1.0__2026-12-16.py'))
RESULT = ROOT/'catalog/ORION__RESULTS__WORKING_COMPLEMENT__v1.0__2026-12-16.json'
MANIFEST = B['CANON']/'canon/L1/station/reference_sources/ORION_STATION_CREW_MANIFEST.md'
POSTS = 4
DAYS = 7


def rotation(pool, unavailable=(), overlap=15):
    """Anonymous, preplanned weekly cycle. One watch per day, at most six per week."""
    if type(pool) is not int or pool<0 or type(overlap) is not int or not 0<=overlap<=60:
        raise ValueError('invalid trial')
    active = [k for k in range(pool) if k not in unavailable]
    book = []
    for day in range(DAYS):
        row = []
        for slot in range(POSTS):
            # Each fixed incumbent rests once. A fifth moves forward across the four starts.
            index = POSTS if day==slot else slot
            row.append(active[index] if index<len(active) else None)
        book.append(row)
    intervals = {k:[] for k in active}
    for day,row in enumerate(book):
        for slot,k in enumerate(row):
            if k is not None:
                start = (day*24+slot*6)*60
                intervals[k].append((start-overlap,start+360))
    gaps = []
    for times in intervals.values():
        if times:
            gaps.extend(t[0]-s[1] for s,t in zip(times,times[1:]))
            gaps.append(times[0][0]+7*1440-times[-1][1])
    loads = [len(v) for v in intervals.values()]
    return dict(schedule=book,unfilled=sum(r.count(None) for r in book),
                min_break_minutes=min(gaps,default=None),loads=loads,
                max_duty_minutes=max(loads,default=0)*(360+overlap))


FLEET = {p['entity_id'] for p in B['CREW'] if
         p['role'].startswith('Commanding Officer,') or 'ORS-05' in p['role']}


def trial(away=False, ill=False, fleet=False):
    """8F day boundaries. Do not add anonymous supervisors to the 42 seats."""
    names = {p['entity_id']:p['role'] for p in B['CREW']}
    rows = []
    for day,(plan,_) in enumerate(F['roster'](H['XO'],True,ill)):
        slots = {k:v for k,v in plan['slots'] if not (away and k==H['CO'])
                 and not (fleet and k in FLEET)}
        rows.append(dict(heads=dict(Counter(slots.values())),
                         bridge_candidates=[v for k,v in slots.items()
                                            if names[k]=='Bridge Operations Officer'],
                         command=any(k in slots for k in (H['CO'],H['XO']))))
    return dict(delta_distinct_post_deficit=sum(4*max(0,4-r['heads'].get('Delta',0))
                                               for r in rows),
                minimum={s:min(r['heads'].get(s,0) for r in rows) for s in H['C']['SHIFTS']},
                bridge_candidate_days=sum(bool(r['bridge_candidates']) for r in rows),
                neither_senior=[d+1 for d,r in enumerate(rows) if not r['command']],
                delta_below_four=[d+1 for d,r in enumerate(rows) if r['heads'].get('Delta',0)<4])


def study():
    if '4 personnel (rotating 6-hour shifts)' not in MANIFEST.read_text():
        raise ValueError('recheck manifest')
    plan = B['PLAN']
    beds = plan['private_cabins']*plan['occupants_per_cabin']
    _,rows = E['night']()
    return dict(leave=trial(),constancy=trial(True),combined=trial(True,True),
                fleet_stress=trial(True,True,True),
                rotation={str(n):rotation(n) for n in (4,5)},
                whole_week_loss={str(n):rotation(n,[0])['unfilled'] for n in (5,6)},
                beds=beds,occupancy=plan['current_occupancy'],
                margin_if_78_held_and_24_arrive=beds-78-24,
                exercise={str(t):E['opportunity'](rows,move=True,delay=t)['exercise_slots']
                          for t in (0,10)})


if __name__=='__main__':
    RESULT.write_text(json.dumps(study(),indent=2,sort_keys=True)+'\n')
