"""10E. Offline ORD-1 capacity study on 10D fleet projection."""
import json
import math
import runpy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'catalog/ORION__RESULTS__ROBOTIC_WORKFORCE__v1.0__2026-12-22.json'
D = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__MAINTENANCE_WINDOWS__v1.0__2026-12-20.py'))
S = D['SPEC']['specifications']
POWER = S['power_system']
WH = round(1000*POWER['battery_capacity_kwh'])
W = POWER['power_consumption_watts']
TEAM = D['SPEC']['composition']['unit_count']
ACTIVE = TEAM//2
BLOCK = 240


def route(distance,opening,clear=False):
    """Optimistic rest-to-rest point mass, no obstacles or target rotation."""
    dims = S['dimensions_per_unit']
    diameter = math.hypot(dims['width_m'],dims['height_m'])
    speed = S['propulsion']['typical_velocity_m_s']
    accel = 8/S['mass_per_unit_kg']
    seconds = (2*math.sqrt(distance/accel) if distance<speed**2/accel
               else distance/speed+speed/accel)
    return dict(envelope_m=round(diameter,4),fits=opening>=diameter,
                review_possible=opening>=diameter and clear is True,
                round_trip_s=round(2*(seconds+30),2))


def week(total,pads=6,reserve=12,offline=0,spacing=1,charge=240,weld=0):
    """Fully recharge before reuse. Book the entire pad cycle per sortie."""
    if not (0<=offline<=total and pads>=0 and spacing>=1 and charge in (120,240)
            and 0<=weld<=BLOCK and reserve>=0):
        raise ValueError('invalid trial')
    # Store energy in watt-minutes. Welding sensitivity assumes additive input.
    cost = W*BLOCK+2000*weld
    units = list(range(total-offline))
    energy = [WH*60]*len(units)
    uses = [0]*len(units)
    jobs = {}
    queue = []
    events = []
    for t in range(0,7*1440+1,120):
        for u in list(jobs):
            if jobs[u]==t:
                energy[u] = WH*60
                del jobs[u]
        if t%BLOCK==0 and t:
            for u in active:
                energy[u] -= cost
                queue.append(u)
            active = []
        while queue and len(jobs)<pads:
            jobs[queue.pop(0)] = t+charge
        if t==7*1440:
            break
        if t%BLOCK==0:
            ready = sorted((u for u in units if energy[u]==WH*60),key=lambda u:uses[u])
            due = (t//BLOCK)%spacing==0
            active = []
            if due and len(ready)>=ACTIVE+reserve and cost<=WH*60:
                active = ready[:ACTIVE]
                for u in active:
                    uses[u]+=1
            events.append(dict(start=t,due=due,work=active,charging=sorted(jobs),
                               queued=list(queue),free=len(ready)-len(active)))
    return dict(requested=sum(x['due'] for x in events),served=sum(bool(x['work']) for x in events),
                min_free=min(x['free'] for x in events),unit_hours=[n*4 for n in uses],
                draw_kwh=sum(uses)*cost/60000,first_day=events[:6],
                end_unready=len(queue)+len(jobs))


def study():
    fleet = json.loads((D['BANK']/'simulation/fleet/ORD_SERIES.json').read_text())
    return dict(identity=[D['G'].fleet_id,D['G'].status,D['G'].docking_location_class],
                counts={k:v['composition']['unit_count'] for k,v in fleet.items() if k.startswith('ord_') and 'composition' in v},
                declared=fleet['vessel_registry']['total_individual_drones'],
                routes=[route(d,w) for d,w in [(100,.45),(100,.8),(250,.8)]],
                max_mean_36h=WH/36,base_hours=WH/W,
                hours_minimum={str(h):math.ceil(365*15*h*ACTIVE/20000) for h in (4,8,12,24)},
                cases=dict(rotation=week(12,reserve=0),twelve=week(12),eighteen=week(18),
                           alternate=week(18,spacing=2),fast=week(18,charge=120),
                           twenty_four=week(24),inspection=week(24,offline=1),
                           spare=week(25,offline=1),half_pads=week(24,pads=3),
                           fast_half=week(24,pads=3,charge=120),daily=week(18,spacing=6),
                           no_host=week(24,pads=0),tool=week(24,weld=10)))


if __name__=='__main__':
    OUT.write_text(json.dumps(study(),indent=2)+'\n')
