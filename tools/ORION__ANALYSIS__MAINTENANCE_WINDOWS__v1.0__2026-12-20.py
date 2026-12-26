"""10D. Offline Meridian and physical ORD-1 maintenance screens."""
import json
import runpy
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'catalog/ORION__RESULTS__MAINTENANCE_WINDOWS__v1.0__2026-12-20.json'
N = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__OVERNIGHT_STATION__v1.0__2026-12-20.py'))
BANK = N['B']['BANK']
sys.path.insert(0,str(BANK))
from l1_fleet import build_initial_fleet_state

SPEC = json.loads((BANK/'simulation/fleet/ORD_SERIES.json').read_text())['ord_1_gamma_swarm']
FLEET = build_initial_fleet_state(json.loads((BANK/'config/l1_fleet_authority_receipt.json').read_text()))
G = FLEET.entities['ORD-1']
TRIP = N['D']['BASE']//60
assert TRIP*60 == N['D']['BASE']
WALK = N['C']['APPROACH']
BRIEF = N['B']['BRIEF']


def gamma(*,ready=0, busy=0, emergency=False, route=False, authority=False,
          clear=False, units_offline=0, pads=0, confirmed=False):
    total = SPEC['composition']['unit_count']
    if not (0<=busy<=ready<=total-units_offline<=total and 0<=pads<=total):
        raise ValueError('invalid inventory')
    need = total if emergency else 6
    free = ready-busy
    missing = [key for key,ok in [('route',route),('authorization',authority),
               ('Janus clearance',clear),('ready units',free>=need)] if ok is not True]
    return dict(needed=need,free=free,holds=missing,eligible=not missing,
                charging=min(pads,total-ready-units_offline),
                intervention_review=not missing and confirmed is True,
                recall_requested=emergency and busy>0)


def traffic(seed,window=None,late=0,extra=0,ack=True,park=False,alpha=338,batch=False):
    """Minutes from midnight. No repositioning outside the trip ledger."""
    calls = N['prepare'](4,seed,True,late)
    if batch:
        calls = [max(calls)]*3
    # Three inbound team members in each wave. Separate return after acceptance.
    demand = [(t,0,'D') for t in calls]+[(alpha,0,'A')]*3
    cars = [[0,60],[0,60]]
    trips,done,transfers,home = [],{}, {},{}
    for t in range(60,401):
        for lane,car in enumerate(cars):
            side,free = car
            if free>t or (lane==0 and window and t<window[1] and t+TRIP>window[0]):
                continue
            waiting = sorted(x for x in demand if x[0]<=t)
            if not waiting:
                continue
            load = [x for x in waiting if x[1]==side][:6]
            if not load and any(c[0]!=side and c[1]<=t for c in cars if c is not car):
                # Only wait for another car if its lane is usable now.
                other = 1-lane
                if other or not window or t>=window[1] or t+TRIP<=window[0]:
                    continue
            if not load and any(c[0]!=side and c[1]>t for c in cars):
                continue
            end = t+TRIP
            trips.append([lane,t,end,side,len(load)])
            car[:] = [1-side,end]
            for job in load:
                demand.remove(job)
                tag = job[2]
                done.setdefault(tag,[]).append(end)
                if len(done[tag])!=3:
                    continue
                last = max(done[tag])
                if tag in ('D','A'):
                    due = 120 if tag=='D' else 360
                    at = max(due,last+WALK+BRIEF+(extra if tag=='D' else 0))
                    if at<=due+20 and (tag=='D' or ack) and (tag=='D' or 'D' in transfers):
                        transfers[tag] = at
                        demand.extend([(at+WALK,1,tag+'R')]*3)
                else:
                    home[tag] = last+2
        if park and t==300:
            # Pre-position one car at the wheel if a fixed-side car is idle.
            for i,(side,free) in enumerate(cars):
                if i==1 and side==1 and free<=t:
                    trips.append([i,t,t+TRIP,1,0])
                    cars[i]=[0,t+TRIP]
                    break
    return dict(trips=trips,transfer=transfers,home=home)


def labor(n,technician=False,independent=False):
    # 03:00–04:00. A 30-minute panel and 30-minute analysis request start together.
    spare = max(0,n-3)
    panel = n>=3 and technician and (independent or spare>=1)
    return dict(post_gap=max(0,3-n),panel=panel,
                analysis_capacity=n>=3 and spare-int(panel and not independent)>0)


def overlap(n,ready,*,emergency=False,technician=False,separate=False,clear=False,
            route=False,authority=False,reviewer=False):
    # A concurrent exterior job needs distinct oversight in this trial.
    staff = labor(n,technician,separate)
    team = gamma(ready=ready,emergency=emergency,route=route,authority=authority,clear=clear)
    if emergency:
        staff['panel'] = False
        staff['analysis_capacity'] = False
    return dict(staff=staff,formation=team,
                exterior_review_possible=reviewer and team['eligible'] and n>=3)


def study():
    permitted = dict(route=True,authority=True,clear=True)
    cases = dict(unverified=gamma(),routine=gamma(ready=6,pads=6,**permitted),
                 breach=gamma(ready=6,busy=6,emergency=True,pads=6,**permitted),
                 recalled=gamma(ready=12,emergency=True,confirmed=True,**permitted),
                 inspection=gamma(ready=11,units_offline=1,emergency=True,**permitted),
                 crew_near=gamma(ready=6,route=True,authority=True))
    trials = {}
    for name,window in [('open',None),('night',(90,120)),('between',(180,210)),('morning',(330,360))]:
        for stress in (False,True):
            rows = [traffic(i,window,10 if stress else 0,10 if stress else 0) for i in range(100)]
            trials[name+('_stress' if stress else '')]=dict(
                punctual=sum(r['transfer'].get('D')==120 for r in rows),
                both=sum(len(r['transfer'])==2 for r in rows),
                last=max((r['home'].get('AR',0) for r in rows),default=0),
                example=rows[8])
    for name,options in [('group',dict(batch=True,late=10,extra=10)),
                         ('late_alpha',dict(alpha=358)),('positioned',dict(alpha=358,park=True))]:
        window = (90,120) if name=='group' else (330,360)
        rows = [traffic(i,window,**options) for i in range(100)]
        trials[name]=dict(both=sum(len(r['transfer'])==2 for r in rows),example=rows[0])
    headcounts = {label:list(N['P']['schedule'](ill,away)[2].values()).count('Delta')
                  for label,ill,away in [('leave',False,False),('fleet',False,True),('absence',True,True)]}
    joint = {label:overlap(n,6,technician=True,reviewer=True,**permitted)
             for label,n in headcounts.items()}
    joint['separate'] = overlap(headcounts['leave'],6,technician=True,separate=True,
                                reviewer=True,**permitted)
    joint['emergency'] = overlap(headcounts['leave'],6,technician=True,reviewer=True,
                                 emergency=True,**permitted)
    power = SPEC['specifications']['power_system']
    return dict(joint=joint,identity=[G.fleet_id,G.status,G.docking_location_class],gamma=cases,
                base_hours=power['battery_capacity_kwh']*1000/power['power_consumption_watts'],
                trials=trials,staff={str(n):[labor(n),labor(n,True),labor(n,True,True)] for n in (2,3,4)},
                last_call=[traffic(8,alpha=i)['transfer'].get('A') for i in (358,359)])


if __name__=='__main__':
    OUT.write_text(json.dumps(study(),indent=2)+'\n')
