"""7N dimensional screens. SI units unless labelled. No live inputs."""
import json
import math
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
MODEL=ROOT/'docs/ORION__MODEL__STATION_3D__v1.7__2026-12-14.html'
RESULT=ROOT/'catalog/ORION__RESULTS__OBSERVATORY_PHYSICS__v1.0__2026-12-14.json'
G=9.80665
TARGET=.9*G
WIDTH=6
HEIGHT=3
BACKING=2
SKIN=2


def rotation(diameter,rpm):
    if rpm<=0 or diameter<=2*SKIN+WIDTH:
        raise ValueError('invalid trial')
    omega=math.tau*rpm/60
    r=TARGET/omega**2
    need=2*(SKIN+math.hypot(r+BACKING,WIDTH/2))
    clear=math.sqrt((diameter/2-SKIN)**2-(WIDTH/2)**2)-BACKING-r
    inner=r-HEIGHT-8
    return dict(diameter=diameter,rpm=rpm,radius=r,minimum_diameter=need,
                outer_gap=clear,inner_gap=inner,fits=min(clear,inner)>=0,
                blocked_fraction=(WIDTH/2)/math.hypot(WIDTH/2,r-HEIGHT),speed=omega*r,head_g=(r-1.8)*omega**2/G,
                coriolis_g=2*omega/G,
                ring_m3=math.pi*WIDTH*(r*r-(r-HEIGHT)**2) if r>HEIGHT else None)


def optics(r,arcmin=1):
    if min(r,arcmin)<=0:
        raise ValueError('positive dimensions required')
    angle=math.radians(arcmin/60)
    samples=4*math.pi/angle**2
    return dict(radius=r,pitch_mm=1000*r*angle,samples=samples,
                gbps=samples*24*60/1e9,focus_D=1/r,
                off_axis_deg=math.degrees(math.atan2(2.2,r)))


def study():
    volume=math.pi*120**3/6
    return dict(volume=volume,gallery=math.pi*8**2*10,
                atmosphere_t=volume*1.2/1000,
                rotations=[rotation(d,rpm) for d in range(80,181,2)
                           for rpm in (2,3,3.5,4,4.5,5)],
                optics=[optics(r) for r in (8,40,50,60,70,90)],
                feed_gbps=12*2048**2*24*60/1e9,
                fixed_dais_g=0,stationary_floor_force_N=75*TARGET)


if __name__=='__main__':
    data=study()
    # Store representative cases only. The viewer recomputes the full sweep.
    data['rotations']=[v for v in data['rotations'] if v['diameter'] in (80,100,120,140)]
    RESULT.write_text(json.dumps(data,indent=2)+'\n')
