"""10G. Optical maintenance sensitivity, local metres, no operational writes."""
import math
import json
import runpy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'catalog/ORION__RESULTS__OBSERVATORY_SERVICE__v1.0__2026-12-23.json'
Y = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__HOLOPHOTONICS__v1.0__2026-12-15.py'))
F = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__MONTHLY_MAINTENANCE__v1.0__2026-12-22.py'))
Z = F['E']
R = 60
FLOOR = abs(Y['FLOOR'])
EDGE_MARGIN = 2.62  # reported 7Z underside radial margin


def envelope(depth):
    # Disk underside corner versus inward optical boundary. No space credit outside.
    inner = R-depth
    return dict(depth=depth,edge_gap=EDGE_MARGIN-depth,
                lower_entry_shift=math.sqrt(R**2-FLOOR**2)-math.sqrt(inner**2-FLOOR**2),
                outer_added_m3=4*math.pi*((R+depth)**3-R**3)/3,
                lower_outer_extension=math.sqrt((R+depth)**2-FLOOR**2)-math.sqrt(R**2-FLOOR**2))


def modules(side):
    # Equivalent area, not a tessellation. Corner departure from tangent plane.
    return dict(side=side,count=math.ceil(Y['AREA']/side**2),
                sag_mm=1000*(R-math.sqrt(R**2-side**2/2)),
                round_port_m=math.hypot(side,.18),
                mass_kg=side**2*8)


def rays():
    return [Y['trace']([e[0],e[1],e[2]+offset],Y['TARGET'])
            for e in Y['EYES'] for offset in (-.032,.032)]


def outage(surface,centre,radius,obstacle=False):
    def classify(r):
        state = Y['render'](r,obstacle=obstacle)
        if state=='visible' and r['surface']==surface and math.dist(r['source'],centre)<=radius:
            return 'unavailable'
        return state
    return [classify(r) for r in rays()]


def backlog(side,rate,minutes,windows):
    # One pair. Carry unused minutes inside a window only. No opening backlog.
    count = modules(side)['count']
    demand = math.ceil(count*rate)
    capacity = windows*((240-60)//minutes)
    return dict(side=side,rate=rate,minutes=minutes,requested=demand,capacity=capacity,
                pending=max(0,demand-capacity),area_limit_m2=max(0,demand-capacity)*side**2)


def access(tracks, speed):
    # Equatorial depot on every meridian, transfer to worksite along latitude.
    r = R+1
    vertical = math.pi*r/2
    cross = math.pi*r/tracks
    return dict(tracks=tracks,speed=speed,pole_m=vertical,equator_max_m=cross,
                round_trip_bound_min=2*(vertical+cross)/speed/60)


def study():
    jobs = F['month']()['jobs']
    dates = [1+j['start']//6 for j in jobs if j['kind']=='optics' and 'start' in j]
    centres = [Y['trace'](eye,Y['TARGET'])['source'] for eye in Y['EYES']]
    probes = {}
    for label,i in [('walker_a',0),('walker_b',1),('bridge',2)]:
        surface = 'floor' if i==2 else 'shell'
        probes[label] = dict(centre=centres[i],local=outage(surface,centres[i],.5),
                             obstacle=outage(surface,centres[i],.5,True))
    agenda = F['E']['D']['N']['P']['A']['source']('data','STATION_RECONCILIATION',20)
    conflicts = [j['day'] for j in agenda['week']['days'] if j['day'] in dates
                 and j['hour']<20 and j['hour']+2>16]
    return dict(edge_margin=EDGE_MARGIN,conflicts=conflicts,
                access=[access(t,v) for t in (4,8,16) for v in (.1,.3)],
                area=Y['AREA'],dates=dates,profiles=[envelope(x) for x in (1,2,2.5,3)],
                modules=[modules(s) for s in (.5,1,2)],
                cases=[backlog(s,r,m,len(dates)) for s in (.5,1,2)
                       for r in (.0005,.001,.005) for m in (30,60,120)],
                rays=rays(),probes=probes,
                split_eye=outage('floor',rays()[4]['source'],.0001),
                remote=outage('shell',[0,60,0],1),
                gamma=[Z['route'](100,w) for w in (.45,.8)],
                alignment_mm={str(distance):1000*distance*math.tan(math.radians(1/60))
                              for distance in (1,5,60)})


if __name__=='__main__':
    OUT.write_text(json.dumps(study(),indent=2)+'\n')
