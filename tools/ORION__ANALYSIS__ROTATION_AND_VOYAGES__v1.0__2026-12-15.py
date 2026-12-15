"""7W geometric screens and synthetic shared-state window requests. SI units."""
from pathlib import Path
import math
import json
import runpy

ROOT = Path(__file__).resolve().parents[1]
N = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__OBSERVATORY_PHYSICS__v1.0__2026-12-14.py'))
G, R, WIDTH = N['G'], 60, N['WIDTH']
RESULT = ROOT/'catalog/ORION__RESULTS__ROTATION_AND_VOYAGES__v1.0__2026-12-15.json'
VIEW = ROOT/'docs/ORION__MODEL__ROTATION_AND_VOYAGES__v1.0__2026-12-15.html'


def latitude(deg):
    if not -90 <= deg <= 90:
        raise ValueError('latitude')
    phi = math.radians(deg)
    c = 0 if abs(deg)==90 else math.cos(phi)
    return dict(deg=deg, contact_g=.9*c*c, along_g=-.9*c*math.sin(phi),
                band_m2=4*math.pi*R**2*abs(math.sin(phi)))


def ring(radius, x, rpm):
    if radius<=N['HEIGHT'] or rpm<=0:
        raise ValueError('invalid ring')
    omega = math.tau*rpm/60
    gap = R-N['SKIN']-math.hypot(abs(x)+WIDTH/2,radius+N['BACKING'])
    speed = radius*omega
    return dict(radius=radius, x=x, rpm=rpm, skin_gap=gap,
                projected_gap=abs(x)-WIDTH/2-22, lap_m=math.tau*radius,
                area_m2=math.tau*radius*WIDTH, speed=speed, feet_g=speed**2/radius/G,
                head_g=omega**2*(radius-1.8)/G,
                with_g=(speed+1.2)**2/radius/G, against_g=(speed-1.2)**2/radius/G,
                energy_per_t_MJ=.5*1000*speed**2/1e6)


def tiles(seats, tick, available):
    # A 1-D transect. A single immutable source supplies all observers.
    wants = [{(tick, i) for i in range(s-8,s+9)} for s in seats]
    union = set().union(*wants)
    return dict(asked=sum(map(len,wants)), distinct=len(union),
                missing=len(union-available), shared=len(set.intersection(*wants)))


def trial(kind, d, tick=17):
    # Point proxies. Same 1 m station increments. Lane separation represented
    # explicitly for the parallel case. Cross-track width fits one tile strip.
    if kind=='together':
        poses = [(d-15, -2),(d-15,0),(d-15,2)]
    elif kind=='apart':
        poses = [(-1-d,0),(1+d,0)]
    elif kind=='return':
        poses = [(-1-abs(19-d),0),(1+abs(19-d),0)]
    else:
        raise ValueError('unknown fixture')
    source = {(17,i) for i in range(-80,81) if i != 12}
    span = max(math.dist(a,b) for a in poses for b in poses)
    margin = 20-max(math.hypot(*a) for a in poses)
    return dict(kind=kind, d=d, poses=list(map(list,poses)), span=span, margin=margin,
                **tiles([a[0] for a in poses],tick,source))


def curved_floor(rpm, radius=20):
    # Level surface in a frame with uniform vertical field and vertical spin axis.
    omega = math.tau*rpm/60
    radial = omega**2*radius/G
    return dict(rpm=rpm, radial_g=radial, total_g=math.hypot(.9,radial),
                rise_m=radius*radial/(2*.9), tilt_deg=math.degrees(math.atan2(radial,.9)))


def study():
    target = lambda radius: 60/math.tau*math.sqrt(.9*G/radius)
    return dict(dish=[curved_floor(n) for n in (0,2,4)], sphere_rpm=target(R), lat=[latitude(i) for i in range(91)],
                rings=[ring(48,26,rpm) for rpm in (2,3,target(48))]+
                      [ring(N['rotation'](120,4)['radius'],26,4),ring(45,26,target(45))],
                paths={k:[trial(k,d) for d in range(41)] for k in ('together','apart','return')},
                wrong_tick=trial('together',15,18))


if __name__=='__main__':
    data = study()
    RESULT.write_text(json.dumps(data,indent=2)+'\n')
    page = VIEW.read_text()
    start = page.index('const data = ')+len('const data = ')
    VIEW.write_text(page[:start]+json.dumps(data)+page[page.index(';',start):])
