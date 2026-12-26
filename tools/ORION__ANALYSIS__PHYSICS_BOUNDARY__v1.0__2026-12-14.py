"""7R. Compare idealized L1 observables. No engine writes or new gravity authority."""
from pathlib import Path
import json
import math
import runpy

ROOT=Path(__file__).resolve().parents[1]
MODEL=ROOT/'docs/ORION__MODEL__STATION_3D__v2.1__2026-12-14.html'
RESULT=ROOT/'catalog/ORION__RESULTS__PHYSICS_BOUNDARY__v1.0__2026-12-14.json'
N=runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__OBSERVATORY_PHYSICS__v1.0__2026-12-14.py'))
Q=runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__ENERGY_DEMAND__v1.0__2026-12-14.py'))
A=N['TARGET']
C=299792458
G=6.67430e-11


def flight(rpm,height,speed):
    ring=N['rotation'](120,rpm)
    r=ring['radius']
    if not 0<height<r:
        raise ValueError('release outside radius')
    omega=math.tau*rpm/60
    start=r-height
    v=start*omega+speed
    flat=math.sqrt(2*height/A)
    if v==0:
        return dict(time=None,arc=None,flat=flat,flat_x=speed*flat)
    time=math.sqrt(height*(2*r-height))/abs(v)
    angle=math.atan2(v*time,start)-omega*time
    return dict(time=time,arc=r*angle,flat=flat,flat_x=speed*flat)


def dipole(radius,n=10000):
    # Each midpoint samples an equal-solid-angle strip at u = cos(theta).
    # Surface density proportional to 1+u. Verify center and on-axis field.
    mass=3*A*radius**2/G
    def field(z):
        return G*mass/n*sum((1+u)*(radius*u-z)/
               (radius**2+z*z-2*radius*z*u)**1.5
               for u in (2*(i+.5)/n-1 for i in range(n)))
    return dict(radius=radius,mass_kg=mass,axis_m_s2=[field(z*radius) for z in (-.5,0,.5)])


def study():
    ring=N['rotation'](120,4)
    pulse=Q['profile'](1200-Q['LOAD'],1/60)
    return dict(target=A,ring=ring,drops=[dict(rpm=r,height=h,speed=v,**flight(r,h,v))
               for r in (2,3,3.5,4,4.5,5) for h in (.5,1,2) for v in (-1,0,1)],
               shell=dipole(60),mass_lower_kg=A*60**2/G,
               photon_N=2*1.2e9/C,photon_required_W=75*A*C/2,
               light_crossing_s=120/C,translate_60m_s=math.sqrt(120/A),
               lift_75kg_1m_J=75*A,ring_1000t_MJ=.5*ring['speed']**2,
               pulse=pulse,limits=Q['envelope']())


if __name__=='__main__':
    RESULT.write_text(json.dumps(study(),indent=2)+'\n')
