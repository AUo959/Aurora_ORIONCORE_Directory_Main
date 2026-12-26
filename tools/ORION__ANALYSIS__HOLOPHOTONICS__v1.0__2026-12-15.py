"""7Y offline geometric optics and electrical sensitivity. Local x,y,z in metres."""
import json
import math
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
RESULT = ROOT/'catalog/ORION__RESULTS__HOLOPHOTONICS__v1.0__2026-12-15.json'
VIEW = ROOT/'docs/ORION__MODEL__HOLOPHOTONICS__v1.0__2026-12-15.html'
X = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__GROUP_TRAVEL_AND_TRANSFER__v1.0__2026-12-15.py'))
N = X['W']['N']
Q = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__ENERGY_DEMAND__v1.0__2026-12-14.py'))
FLOOR = X['Q']['floor']
TARGET = [15,FLOOR+1.6,0]
BLOCK = [12.5,FLOOR+1.6,-1.5]
EYES = [[10,FLOOR+1.6,-3],[10,FLOOR+1.6,3],[-36.2,1.6,0]]
AREA = 4*math.pi*60**2+math.pi*22**2


def line(a,b,t):
    return [x+t*(y-x) for x,y in zip(a,b,strict=True)]


def blocked(a,b):
    # Synthetic opaque sphere of radius 0.45 m.
    delta=[y-x for x,y in zip(a,b)]
    u=sum((c-x)*d for c,x,d in zip(BLOCK,a,delta))/sum(d*d for d in delta)
    return math.dist(line(a,b,max(0,min(1,u))),BLOCK)<=.45


def trace(eye,target):
    if max(math.hypot(*eye),math.hypot(*target))>=60 or eye[1]<=FLOOR:
        raise ValueError('outside trial')
    length=math.dist(eye,target)
    if length==0:
        raise ValueError('undefined direction')
    direction=[(y-x)/length for x,y in zip(eye,target)]
    dot=sum(x*d for x,d in zip(eye,direction))
    dist=-dot+math.sqrt(dot**2+3600-sum(x*x for x in eye))
    surface='shell'
    if direction[1]<0:
        t=(FLOOR-eye[1])/direction[1]
        p=line(eye,target,t/length)
        if t<dist and math.hypot(p[0],p[2])<=22:
            surface,dist='floor',t
    return dict(eye=eye,target=target,source=line(eye,target,dist/length),
                surface=surface,metres=length,focus_D=1/length,
                bearing=math.degrees(math.atan2(direction[2],direction[0])),
                elevation=math.degrees(math.asin(direction[1])),
                occluded=blocked(eye,target))


def mirror(eye):
    # Reflect target in virtual z=6 plane, intersect its line to the viewer.
    p=line(eye,[15,TARGET[1],12],(6-eye[2])/(12-eye[2]))
    return dict(point=p, length=math.dist(eye,p)+math.dist(p,TARGET),
                occluded=blocked(eye,p) or blocked(p,TARGET))


def render(ray,floor_online=True,obstacle=True,valid=True):
    if not valid:
        return 'unknown'
    if obstacle and ray['occluded']:
        return 'occluded'
    if ray['surface']=='floor' and not floor_online:
        return 'unavailable'
    return 'visible'


def budget(views,arcmin,watts,nj):
    if min(views,arcmin,watts,nj)<=0:
        raise ValueError('positive inputs required')
    rate=N['optics'](60,arcmin)['samples']*90*views
    compute=rate*nj*1e-15
    boundary=AREA*watts/1e6
    old=Q['COMPUTE']['rendering']+Q['COMPUTE']['gallery']
    total=Q['LOAD']-old+compute+boundary
    env=Q['envelope'](load=total)
    return dict(views=views,arcmin=arcmin,W_m2=watts,nJ=nj,raw_Tbps=rate*24/1e12,
                synthesis_MW=compute,surface_MW=boundary,station_MW=total,
                cold_margin_MW=env['cold_margin'],hot_margin_MW=env['hot_margin'],
                thermal=env['base_pass'],allocation=total<=18)


def study():
    rays=[trace(e,TARGET) for e in EYES]
    stereo=[[trace([x,y,z+d],TARGET) for d in (-.032,.032)] for x,y,z in EYES]
    poses=[trace([x,TARGET[1],z],TARGET) for i in range(31) for x,z in X['poses']('split',i)]
    return dict(rays=rays,stereo=stereo,mirror=[mirror(e) for e in EYES],
                shadow=[blocked([12.5,FLOOR+6,-1.5],[x,FLOOR,-1.5]) for x in (12.5,15)],
                split=dict(count=len(poses),floor=sum(p['surface']=='floor' for p in poses),
                           blocked=sum(p['occluded'] for p in poses)),
                below=trace(EYES[1],[10,-55,3]),area=AREA,
                endpoints=[dict(online=online,obstacle=obs,
                                outputs=[render(x,online,obs) for x in rays])
                           for online in (True,False) for obs in (True,False)],
                scenarios=[budget(v,d,w,e) for v in (6,6000,6000000) for d in (1,2,4)
                           for w in (5,15,25) for e in (1,10)])


if __name__=='__main__':
    data=study()
    RESULT.write_text(json.dumps(data,indent=2)+'\n')
    page=VIEW.read_text()
    start=page.index('const data = ')+len('const data = ')
    VIEW.write_text(page[:start]+json.dumps(data)+page[page.index(';',start):])
