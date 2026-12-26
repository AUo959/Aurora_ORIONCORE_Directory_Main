"""7D. Offline fault screens for the 7C section."""
import json
import runpy
from pathlib import Path

HERE = Path(__file__).resolve().parent
B = runpy.run_path(str(HERE / 'ORION__ANALYSIS__STATION_INTERVAL__v1.0__2026-12-13.py'))
A = B['A']
C = A['load']('STATION_ARCHITECTURE')['section']()


def access(layout, closed=()):
    paths = A['routes'](True)['paths']
    branches = [['watch_lobby', 'tube1']]
    if layout == 'parallel':
        branches.append(['watch_lobby', 'tube2'])
    elif layout == 'separate':
        branches.append(['refuge', 'tube2'])
    elif layout != 'current':
        raise ValueError(layout)
    lost = set(closed)
    spokes = {'north', 'south'} - lost
    options = [['ring', s, 'transfer', *branch, 'observatory']
               for s in sorted(spokes) for branch in branches]
    known = set().union(*paths.values(), *branches, {'north','south'})
    if lost - known:
        raise ValueError(lost - known)
    available = A['routes'](True, lost.intersection(paths['replacement']))['available']
    viable = [p for p in options if not lost.intersection(p)]
    walk = C['rings']['readout']['max_walk_m']
    return dict(relief=len(viable), freight=available['replacement'],
                refuge=any('refuge' in p and not lost.intersection(p[p.index('refuge'):])
                           for p in [branch + ['observatory'] for branch in branches]),
                walk_m=walk[2-len(spokes)] if spokes else None)


def traffic(start, duration, independent=False):
    # One-hour reception slot, maintenance already committed at hour 0.
    if duration <= 0:
        raise ValueError(duration)
    wait = duration-start if not independent and 0 <= start < duration else 0
    return dict(wait_h=wait, reception_end_h=start+wait+1)


def shelter(v, people, days, recovery):
    demand = people*days
    return dict(person_days=demand, food_kg=round(B['P']['FOOD']*demand, 3),
                makeup_l=round(sum(v['ration'][k] for k in ('drink','hygiene'))*
                               (1-recovery)*demand, 3),
                places_per_zone=(people+1)//2,
                without_seat=max(0, people-24))


def study():
    v = B['inputs']()
    faults = [(), ('north',), ('south',), ('north','south'), ('transfer',),
              ('tube1',), ('watch_lobby',), ('observatory',), ('tube1','tube2'),
              ('north','watch_lobby'), ('dock',)]
    banks = C['ideal_MW']['300']
    load = A['screen'](cooling=banks[1])
    heat = load['heat_fixture_MW']
    return dict(access={layout:{'+'.join(f) or 'normal': access(layout,f)
                                for f in faults if layout != 'current' or 'tube2' not in f}
                        for layout in ('current','parallel','separate')},
                heat=dict(gaps=load['watch_gaps'], deficit_MW=heat-banks[1],
                          stored_MWh_6h=6*(heat-banks[1]),
                          after_lab_factory_stop_MW=heat-A['LOADS']['labs']-
                          A['LOADS']['manufacturing']-banks[1],
                          three_banks_one_lost_105m_MW=2*banks[1]*.9*105/90,
                          surviving_two_at_90pct_MW=2*banks[1]*.9),
                reception={str(n):{str(h):traffic(h,n) for h in range(-1,n+1)}
                           for n in (2,4,8)},
                separate_reception=traffic(0,4,True),
                shelter={str(n):{str(days):{k:shelter(v,n,days,x)
                                             for k,x in [('normal',v['loop']),('lost',0)]}
                                 for days in (3,7,14)} for n in (48,56,150)})


if __name__ == '__main__':
    print(json.dumps(study(),indent=2))
