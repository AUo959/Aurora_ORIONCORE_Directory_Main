"""7V offline design checks. SI unless labeled."""
import json
import math
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
OLD = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__BRIDGE_AND_FLOOR__v1.0__2026-12-15.py'))
MODEL = ROOT/'docs/ORION__MODEL__OBSERVATORY_SECTION__v1.1__2026-12-15.html'
RESULT = ROOT/'catalog/ORION__RESULTS__CHAMBER_HABITABILITY__v1.0__2026-12-15.json'
R = OLD['R']
A = 0.9*9.80665
P = 101300
GAS = 287.05
V = 4*math.pi*R**3/3


def air(temp=22, layers=2000):
    # Midpoint pressure times exact slice volume. Reference pressure at equator.
    scale = GAS*(temp+273.15)/A
    dy = 2*R/layers
    kg = 0
    for i in range(layers):
        y = -R+(i+.5)*dy
        dv = math.pi*dy*(R*R-y*y-dy*dy/12)
        kg += dv*P*math.exp(-y/scale)/(GAS*(temp+273.15))
    return dict(temp_C=temp, tonnes=kg/1000, floor_Pa=P*math.exp(54/scale),
                bottom_Pa=P*math.exp(R/scale), annual_01pct_t=kg/1e6,
                lots45=math.ceil(kg/45000), pioneer12=math.ceil(kg/12000),
                load_MN=kg*A/1e6)


def skin(stress_MPa):
    p = air()['bottom_Pa']
    thickness = p*R/(2*stress_MPa*1e6)
    return dict(stress_MPa=stress_MPa, mm=1000*thickness,
                tonnes=4*math.pi*R**2*thickness*2700/1000)


def taper(r, b):
    # Potential = A*y*f(r). Harmonic vacuum gap between two ideal source sheets.
    if b <= R:
        raise ValueError('outer radius')
    if r < R:
        return 1, 0
    if r >= b:
        return 0, 0
    den = (b/R)**3-1
    return ((b/r)**3-1)/den, -3*(b/r)**3/(r*den)


def shell(b):
    f, d = taper(R, b)
    # Single source with exterior f=(R/r)^3, sampled on aft equatorial axis.
    return dict(outer_m=b, inner_pole_up_g=-.9*(f+R*d),
                trunk_overlap_m=max(0, b-66), lone_sheet_down_g=.9*(R/66)**3)


def routes(rise, closed=()):
    # Dedicated clear aisle centre lines. Branch at the launch point.
    q = OLD['case'](-42, 0, rise)
    if not q['fits']:
        raise ValueError('floor collision')
    ends = {'bridge': {'port': 3.5+math.sqrt(R**2-3.5**2)-42,
                       'starboard': 3.5+math.sqrt(R**2-3.5**2)-42},
            'floor': {'aft': math.sqrt(R**2-q['floor']**2),
                      'forward': math.sqrt(R**2-q['floor']**2)}}
    return {k:min((v for key,v in paths.items() if key not in closed), default=None)
            for k,paths in ends.items()}


def walk(speed, delay, accel, reserve=2):
    if min(speed, delay, reserve)<0 or accel<=0:
        raise ValueError('invalid motion')
    distance = speed*delay+speed**2/(2*accel)
    return dict(speed=speed, delay=delay, accel=accel, travel_m=distance,
                margin_m=reserve-distance)


def study():
    return dict(air=[air(t) for t in (20,22,24)], skins=[skin(s) for s in (100,200,300)],
                field=[shell(b) for b in (66,72,90)],
                layouts=[dict(rise=h, margin=OLD['case'](-42,0,h)['floor_margin'],
                              normal=routes(h), one_each=routes(h, ('aft','port')),
                              both_bridge=routes(h, ('port','starboard')),
                              both_floor=routes(h, ('aft','forward'))) for h in (6,8)],
                motion=[walk(v,d,a) for v in (1.2,2) for d in (.25,1) for a in (.5,1,2)])


if __name__=='__main__':
    data = study()
    RESULT.write_text(json.dumps(data,indent=2)+'\n')
    html = MODEL.read_text()
    start = html.index('const checks = ')+len('const checks = ')
    MODEL.write_text(html[:start]+json.dumps(data)+html[html.index(';',start):])
