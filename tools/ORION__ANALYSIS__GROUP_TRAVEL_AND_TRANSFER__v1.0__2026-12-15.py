"""7X. Synthetic floor poses, read-only tile requests and rotating interface screens."""
import json
import math
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
RESULT = ROOT/'catalog/ORION__RESULTS__GROUP_TRAVEL_AND_TRANSFER__v1.0__2026-12-15.json'
VIEW = ROOT/'docs/ORION__MODEL__GROUP_TRAVEL_AND_TRANSFER__v1.0__2026-12-15.html'
U = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__BRIDGE_AND_FLOOR__v1.0__2026-12-15.py'))
W = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__ROTATION_AND_VOYAGES__v1.0__2026-12-15.py'))
Q = U['case'](-42,0,8)
BODY = .5
DETAIL = 8
REV = ('terrain-A',17)
LANDMARK = (15,0)
HOLE = (0,12)


def poses(kind, i):
    if kind == 'split':
        return [[i-15, sign*(1+.8*min(i,30-i))] for sign in (-1,1)]
    if kind == 'apart':
        return [[sign*(1+i),0] for sign in (-1,1)]
    if kind == 'loop':
        return [[round(15*math.cos(math.tau*(i%60/60+k/3)),9),round(15*math.sin(math.tau*(i%60/60+k/3)),9)]
                for k in range(3)]
    if kind == 'cross':
        return [[-3+2*i,0],[3-2*i,0]]
    raise ValueError('unknown path')


def swept(a,b):
    # Exact minimum centre separation over simultaneous straight segments.
    gaps=[]
    for i,p in enumerate(a):
        for j in range(i):
            d=[p[k]-a[j][k] for k in (0,1)]
            v=[b[i][k]-b[j][k]-d[k] for k in (0,1)]
            vv=sum(x*x for x in v)
            t=max(0,min(1,-sum(x*y for x,y in zip(d,v))/vv)) if vv else 0
            gaps.append(math.hypot(*(x+t*y for x,y in zip(d,v)))-2*BODY)
    return min(gaps)


def window(p):
    x,z=p
    return {(u,v) for u in range(math.ceil(x-DETAIL),math.floor(x+DETAIL)+1)
            for v in range(math.ceil(z-DETAIL),math.floor(z+DETAIL)+1)
            if (x-u)**2+(z-v)**2<=DETAIL**2+1e-9}


def read(key,point):
    if key!=REV or point==HOLE:
        return None
    return (key,point,'arch' if point==LANDMARK else 'ground')


def visible(x):
    return U['sight'](Q,(-36.2,1.6),(x,-50.4))>=0


def path(kind,n):
    frames=[]
    previous=set()
    stopped=False
    for i in range(n+1):
        ps=poses(kind,i)
        gap=swept(poses(kind,max(i-1,0)),ps)
        margin=20-BODY-max(math.hypot(*p) for p in ps)
        stopped=stopped or gap<0 or margin<0
        asks=[window(p) for p in ps]
        union=set.union(*asks)
        keys={(REV,tile) for tile in union}
        frames.append(dict(p=ps, gap=gap, margin=margin, stop=stopped,
                           raw=sum(map(len,asks)), unique=len(keys), new=len(keys-previous),
                           missing=sum(read(*k) is None for k in keys),
                           bridge=[visible(x) for x,z in ps],
                           arch=sum(LANDMARK in s for s in asks)))
        previous=keys
    return frames


def rescale(ps, scale):
    if scale<=0:
        raise ValueError('invalid scale')
    mapped=[[scale*x,scale*z] for x,z in ps]
    return dict(scale=scale,edge=20-BODY-max(math.hypot(*p) for p in mapped),
                clearance=swept(mapped,mapped))


def transfer(radius,rpm,match=15,travel=1,stop=120):
    if min(match,travel,stop,rpm)<=0 or radius<=2:
        raise ValueError('invalid transfer')
    omega=math.tau*rpm/60
    # Trial thin hoop or uniform thin sphere normalized to one tonne.
    v=omega*radius
    inertia=1000*radius**2*(2/3 if radius==60 else 1)
    # Symmetric linear acceleration in angular velocity. Radial car goes from
    # rest to cruise in 2 s and returns to rest in 2 s.
    if radius-2<2*travel:
        raise ValueError('insufficient distance')
    arc=radius*math.acos(2/radius)
    return dict(arc_m=arc,arc_s=match+arc/travel+2,
                radius=radius,rpm=rpm,period=60/rpm,rim=v,port=2*omega,
                match_accel=2*omega/match,match_s=match,
                radial_s=(radius-2)/travel+2,side=2*omega*travel,
                ideal_s=match+(radius-2)/travel+2,
                energy_MJ=.5*inertia*omega**2/1e6,torque_Nm=inertia*omega/stop,
                stop_accel=v/stop)


def route(primary=True,secondary=False,drive=True,common=True):
    if common and drive and (primary or secondary):
        return 'matched'
    return 'no demonstrated transfer'


def release(clamped,aligned,synced,pressure,other_closed):
    return all(x is True for x in (clamped,aligned,synced,pressure,other_closed))


def study():
    return dict(compression=[rescale(poses('apart',24),s) for s in (1,.8,.78,.75)],
                paths={k:path(k,n) for k,n in [('split',30),('apart',24),('loop',60),('cross',3)]},
                transfer=[transfer(r,rpm,travel=v) for r,rpm in
                          [(60,W['study']()['sphere_rpm']),(45,W['study']()['rings'][-1]['rpm'])]
                          for v in (.5,1,2)],
                failures=[route(),route(False),route(False,True),route(True,True,False),
                          route(True,True,True,False)])


if __name__=='__main__':
    data=study()
    RESULT.write_text(json.dumps(data,indent=2)+'\n')
    page=VIEW.read_text()
    start=page.index('const data = ')+len('const data = ')
    VIEW.write_text(page[:start]+json.dumps(data)+page[page.index(';',start):])
