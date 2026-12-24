"""10H. Local tangent frame. Positive z is outward, away from observers."""
import math
import json
import runpy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
G = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__OBSERVATORY_SERVICE__v1.0__2026-12-23.py'))
OUT = ROOT/'catalog/ORION__RESULTS__CASSETTE_BAY__v1.0__2026-12-23.json'
W = .976
R = G['R']
SAG = R-math.sqrt(R**2-W**2/2)
DEPTH = .18
ALPHA = 23e-6


def fit(temp=20,offset=1,yaw=.05,bay=2,gradient=1,force=100,opening=.98):
    """Temperature rise K, lateral error mm, yaw degrees, force N."""
    width = W*(1+temp*ALPHA)
    span = width*(abs(math.cos(math.radians(yaw)))+abs(math.sin(math.radians(yaw))))
    gap = 1000*(opening-span)/2-offset
    # One simply supported 1 m beam, centre load, assumed section properties.
    flex = force/(48*70e9*2e-6)
    bow = ALPHA*gradient*W**2/(8*.04)
    rear = .46+DEPTH*(1+temp*ALPHA)+.10
    margins = dict(throat=gap,side=1000*(1.7-1.1-span/2)-offset,
                   spine=1000*(.46-SAG-.30-flex-bow),aisle=1000*(bay-rear-.85))
    return dict(margins_mm=margins,clear=min(margins.values())>0,
                beam_mm=flex*1000,bow_mm=bow*1000)


def track(t):
    if not 0<=t<=1:
        raise ValueError('stroke')
    return [1.1*max(0,2*t-1),.46*min(1,2*t)]


def decision(stage,clear,isolated,restrained,checks):
    if stage not in range(6):
        raise ValueError('stage')
    if stage in (2,3,4) and not all(v is True for v in (clear,isolated,restrained)):
        return 'hold'
    if stage==5 and (len(checks)!=5 or any(v is not True for v in checks)):
        return 'unverified'
    return 'eligible'


def study():
    cases = dict(wider=fit(temp=60,opening=.984),reference=fit(),warm=fit(temp=60),yaw=fit(yaw=.2),
                 shallow=fit(bay=1.5),load=fit(gradient=5,force=500))
    centre = G['Y']['trace'](G['Y']['EYES'][1],G['Y']['TARGET'])['source']
    # Tangents at the shell point required by the second walker.
    n = [v/R for v in centre]
    h = math.hypot(n[0],n[2])
    u = [n[2]/h,0,-n[0]/h]
    v = [n[1]*u[2],n[2]*u[0]-n[0]*u[2],-n[1]*u[0]]
    mask = []
    for r in G['rays']():
        delta = [a-b for a,b in zip(r['source'],centre)]
        mask.append(r['surface']=='shell' and math.dist(r['source'],centre)<1 and
                    max(abs(sum(a*b for a,b in zip(delta,axis))) for axis in (u,v))<=W/2)
    return dict(width=W,sag_mm=SAG*1000,inactive_percent=100*(1-W**2),
                cases=cases,track=[track(i/100) for i in range(101)],masked=mask,
                monthly=[G['backlog'](1,.001,m,10) for m in (45,60,90)],
                flow_kg_s=[q/(4000*5) for q in (100,300,600)])


if __name__=='__main__':
    OUT.write_text(json.dumps(study(),indent=2)+'\n')
