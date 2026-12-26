"""10B. Conditional night capacity and scoped release checks, no appointments."""
import json
import runpy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
A = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__STATION_RECONCILIATION__v1.0__2026-12-20.py'))
J = A['source']('code','WORKING_COMPLEMENT',16)
F, N = A['F'], A['N']
OUT = ROOT/'catalog/ORION__RESULTS__OPERATIONAL_COMPLEMENT__v1.0__2026-12-20.json'
LEADS = {'watch':[8,25], 'systems':[19,26], 'science':[40,2],
         'security':[20], 'ethics':[3,12], 'medical':[32]}
NAMES = {r['entity_id']:r['name'] for r in N['M']['roster']()}


def schedule(ill=False, away=False):
    days = []
    for plan,_ in F['roster'](N['H']['XO'],True,ill):
        assert plan['owner']==N['H']['XO']
        days.append({k:s for k,s in plan['slots'] if not away or k not in J['FLEET']})
    return days


def ledger(counts, extra, work, posts):
    backlog = 0
    rows = []
    for count,add,need in zip(counts,extra,work,strict=True):
        free = count+add-posts
        backlog = max(0,backlog+need-2*max(0,free))
        rows.append(dict(short=max(0,-free),backlog=backlog))
    return rows


def solve(counts,work,posts,cap):
    # Anonymous capacity only. At most six distinct nights per reserve.
    for pool in range(8):
        states = {(0,0):()}
        for count,need in zip(counts,work,strict=True):
            nxt = {}
            for (queue,used),path in states.items():
                for n in range(pool+1):
                    free = count+n-posts
                    end = max(0,queue+need-2*free)
                    if free>=0 and end<=cap and used+n<=6*pool:
                        nxt.setdefault((end,used+n),path+(n,))
            states = nxt
        feasible = [(used,path) for (q,used),path in states.items() if q==0]
        if feasible:
            used,path = min(feasible)
            # Continuous round robin realizes this bound without double bookings.
            ids = [i%pool for i in range(used)]
            rows = [ids[sum(path[:i]):sum(path[:i+1])] for i in range(7)]
            return dict(pool=pool,shifts=used,slots=rows,trace=ledger(counts,path,work,posts))
    raise ValueError('outside seven-reserve trial')


def case(ill=False,away=False,posts=3,events=None):
    counts = [list(day.values()).count('Delta') for day in schedule(ill,away)]
    work = [4+(events or {}).get(i,0) for i in range(1,8)]
    return dict(delta=counts,units=work,posts=posts,unassisted=ledger(counts,[0]*7,work,posts),
                same_night=solve(counts,work,posts,0),carry_two=solve(counts,work,posts,2))


def return_window(label,checked):
    t = A['source']('data','MERIDIAN_TRAFFIC',17)[label]['Dedicated']
    p = A['probe'](t,checked)
    if p['transfer'] is None:
        return None
    r = N['example'](delay=p['extra_min'],method='fallback',checked=checked,floor=False)
    # Symmetric excess delay as a sensitivity, not a second dispatch trace.
    arrival = r['options']['rest_sector']+p['extra_min']
    return dict(transfer=p['transfer'],home=arrival,until_sleep=18*60-arrival,
                until_next_start=26*60-arrival)


def research():
    # Read recorded task receipts only. No simulation or station writes.
    feedback = json.loads((ROOT/'catalog/live_watch_scenario.json').read_text())['engine_ops']['feedback']
    archive = ROOT/'reports/simulation/powered_watch_v1__2026-06-13/engine_telemetry.json'
    tasks = json.loads(archive.read_text())['injected_tasks']
    return dict(receipts=len(tasks),estimated_minutes=60*len(tasks)*feedback['injected_task_hours'])


def study():
    days = schedule()
    leads = {}
    for domain,ids in LEADS.items():
        leads[domain] = {}
        for i in ids:
            k = N['M']['key'](i)
            leads[domain][NAMES[k]] = [day.get(k) for day in days]
    windows = []
    agenda = A['source']('data','STATION_RECONCILIATION',20)['week']['days']
    for i,item in enumerate(agenda):
        hour = item['hour']
        matched = []
        for name,shifts in leads['science'].items():
            if shifts[i]:
                start,end = N['C']['SHIFTS'][shifts[i]]['work']
                if start<=hour and hour+2<=end:
                    matched.append(name)
        windows.append(dict(day=i+1,proposer=item['proposer'],on_shift=matched,
                            independent=[n for n in matched if n!=item['proposer']]))
    beds = J['B']['PLAN']['private_cabins']
    return dict(science_windows=windows,research=research(),leads=leads,delta_names=[NAMES[k] for k in sorted(set().union(
                *[{k for k,v in d.items() if v=='Delta'} for d in days]))],
                cases=dict(leave=case(),ill=case(True),fleet=case(away=True),
                           combined=case(True,True),four_posts=case(posts=4),
                           loaded=case(True,True,events={2:1,4:2,6:2})),
                command={str(n):[J['rotation'](n,lost)['unfilled'] for lost in ([],[0])]
                         for n in (4,5,6)},
                travel={label:[return_window(label,c) for c in (True,False)]
                        for label in ('Watch exchange','Maintenance','Tow recovery')},
                beds=beds,spare_if_102_held=beds-102)


if __name__=='__main__':
    OUT.write_text(json.dumps(study(),indent=2)+'\n')
