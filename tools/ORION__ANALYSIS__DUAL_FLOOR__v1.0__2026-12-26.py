"""10P offline floor patch and bounded visibility reuse."""
import json
import math
import runpy
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
O = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__ADAPTIVE_OPTICS__v1.0__2026-12-26.py'))
Y = O['Y']
OUT = ROOT/'catalog/ORION__RESULTS__DUAL_FLOOR__v1.0__2026-12-26.json'
DISK = math.pi*22**2
SHELL = Y['AREA']-DISK
NEAR = 90*180000*1e6/.45**2
FAR = 90*360000*1e6/18**2


def rays():
    # Same geometry as 10O. Each tuple has two targets and 49 points per eye.
    t = np.arange(181)/90
    eyes = np.zeros((181,2,2,1,1,3))
    eyes[...,0],eyes[...,1] = Y['EYES'][0][:2]
    eyes[...,2] = (2.5+t/2)[:,None,None,None,None]*np.array([-1,1])[:,None,None,None]+np.array([-.032,.032])[:,None,None]
    targets = np.array(Y['TARGET'])+np.array([[0,0,0],[0,0,1]])[:,None,:]
    unit = targets-eyes
    unit /= np.linalg.norm(unit,axis=-1,keepdims=True)
    right = np.cross(unit,[0,1,0])
    right /= np.linalg.norm(right,axis=-1,keepdims=True)
    dx,dy = O['N']['M']['J']['disk']().T
    p = eyes+right*dx[:,None]+np.cross(right,unit)*dy[:,None]
    centres = np.array(Y['BLOCK'])+np.stack([0*t,0*t,4*t-3],axis=1)
    return p.reshape(181,-1,3),np.broadcast_to(targets,p.shape).reshape(181,-1,3),centres


def replay(data,speed,reset=0):
    p,q,c = data
    margin = np.zeros(p.shape[1])
    rows,checks = [],[]
    for i in range(len(p)):
        margin = np.sign(margin)*np.maximum(0,abs(margin)-speed/90)
        idx = np.ones_like(margin,bool) if reset and i%reset==0 else margin==0
        v = q[i,idx]-p[i,idx]
        w = c[i]-p[i,idx]
        u = np.clip((w*v).sum(-1)/(v*v).sum(-1),0,1)
        margin[idx] = np.linalg.norm(w-v*u[:,None],axis=-1)-.45
        rows.append(margin>0)
        checks.append(int(idx.sum()))
    return np.array(rows),checks


def load(fraction,control=0,write_pj=10):
    local = (NEAR*fraction+FAR)*write_pj*1e-12+control
    watts = DISK*local+SHELL*2.5
    b = Y['budget'](watts*1e9/(90*Y['N']['optics'](60,1)['samples']),1,15,1)
    return dict(fraction=fraction,control_W_m2=control,write_pJ=write_pj,
                floor_W_m2=local+15,station_MW=b['station_MW'],
                cold_MW=b['cold_margin_MW'],hot_MW=b['hot_margin_MW'],
                fits=b['allocation'] and b['thermal'])


def service(capture,isolated,excluded,route,deck):
    if route is not True or deck is not True:
        return 'close_area'
    return 'exchange_review' if all(x is True for x in (capture,isolated,excluded)) else 'hold'


def study():
    data = rays()
    ref,_ = replay(data,0,1)
    assert ref.reshape(181,2,2,2,49).sum((2,4)).tolist()==O['motion']()['clear_counts']
    runs = []
    for speed,reset in [(4.51,0),(4.51,9),(9,0),(2,0),(0,0)]:
        visible,checks = replay(data,speed,reset)
        runs.append(dict(speed=speed,reset=reset,tests=sum(checks),fraction=sum(checks)/ref.size,
                         wrong=int((visible!=ref).sum()),false_clear=int((visible & ~ref).sum()),
                         checks=checks))
    changes = int((ref[1:]!=ref[:-1]).sum())
    ideal = (ref.shape[1]+changes)/ref.size
    path = Y['trace'](Y['EYES'][2],Y['TARGET'])
    angle = math.acos((Y['EYES'][2][1]-Y['FLOOR'])/math.dist(path['source'],Y['EYES'][2]))
    limits = []
    for control in (0,5,15,25):
        base = load(0,control)['station_MW']
        limits.append(dict(control=control,max_fraction=(18-base)/(load(1,control)['station_MW']-base)))
    # Shadow pricing only. Visibility changes are not RGB measurements.
    test_rate = NEAR*runs[0]['fraction']
    combined = []
    for overhead in (0,5):
        for test_pj in (.1,.5,1,5):
            row = load(ideal,overhead+test_rate*test_pj*1e-12)
            combined.append(dict(fixed_W_m2=overhead,test_pJ=test_pj,**row))
    return dict(combined=combined,status='proposed',bridge=path,incidence_deg=math.degrees(angle),
                plates=[dict(mm=h,offset_mm=h*math.tan(math.asin(math.sin(angle)/1.52)),
                             kg_m2=h*2.5,tonnes=h*2.5*DISK/1000) for h in (10,20,30,40)],
                underside_m={str(r):math.sqrt(60**2-r**2)-52 for r in (0,20,22)},
                samples=ref.size,changes=changes,ideal=ideal,runs=runs,limits=limits,
                loads=[load(f,h) for h in (0,5,15,25) for f in (0,ideal,.02,runs[0]['fraction'],.1,1)],
                interference=[dict(leak=l,relative_error=l*r,brightness_ratio=r)
                              for l in (.0001,.001,.01) for r in (1,10,100)],
                transmission=[dict(t=t,source_multiplier=1/t) for t in (.95,.85,.7)],
                zones=[O['patch'](1.6,.45,[(1200,300)]*2,2,p) for p in (5,1)],
                far=O['patch'](math.dist(path['source'],Y['EYES'][2]),18,[(1200,1200)],2))


if __name__=='__main__':
    OUT.write_text(json.dumps(study(),indent=2)+'\n')
