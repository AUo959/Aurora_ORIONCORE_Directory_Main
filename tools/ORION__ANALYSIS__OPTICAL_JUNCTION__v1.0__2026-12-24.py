"""10J. Synthetic ray demand at the 10I seam and 7Y floor edge."""
import json
import runpy
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
I = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__OPTICAL_SEAMS__v1.0__2026-12-23.py'))
Y = I['Y']
OUT = ROOT/'catalog/ORION__RESULTS__OPTICAL_JUNCTION__v1.0__2026-12-24.json'
VIEW = ROOT/'docs/ORION__MODEL__OPTICAL_JUNCTION__v1.0__2026-12-24.html'
C = np.array(I['CENTRE'])
U = np.array([C[2],0,-C[0]])/np.hypot(C[0],C[2])
V = np.cross(C/60,U)
GAP = I['HALF']


def disk(radius=2,steps=4):
    return np.array([(i,j) for i in range(-steps,steps+1) for j in range(-steps,steps+1)
                     if i*i+j*j<=steps*steps])*radius/(1000*steps)


def pupils(radius=2,steps=4):
    t = np.arange(180)/90
    eyes = np.zeros((180,3,2,1,3))
    eyes[:,0,:,0,:] = np.stack([10+0*t,-50.4+0*t,3+.16*(t-1)],1)[:,None]
    eyes[:,1,:,0,:] = np.stack([8+0*t,-50.4+.09*(t-.8),4.2+0*t],1)[:,None]
    eyes[:,2,:,0,:] = np.stack([9+0*t,-50.4+.07*(t-1.1),3.6-.13*(t-1.1)],1)[:,None]
    eyes[:,:,:,:,2] += np.array([-.032,.032])[:,None]
    target = np.array(Y['TARGET'])
    normal = target-eyes
    normal /= np.linalg.norm(normal,axis=-1,keepdims=True)
    right = np.cross(normal,[0,1,0])
    right /= np.linalg.norm(right,axis=-1,keepdims=True)
    dx,dy = disk(radius,steps).T
    eyes = eyes+right*dx[:,None]+np.cross(right,normal)*dy[:,None]
    direction = target-eyes
    direction /= np.linalg.norm(direction,axis=-1,keepdims=True)
    q = (eyes*direction).sum(-1,keepdims=True)
    src = eyes+direction*(np.sqrt(q*q+3600-(eyes*eyes).sum(-1,keepdims=True))-q)
    assert src[...,1].min()>Y['FLOOR'] and np.linalg.norm(src-C,axis=-1).max()<.98
    angle = np.degrees(np.arccos((src*direction).sum(-1)/60))
    return (src-C)@U*1000,(src-C)@V*1000,angle


def cover(x,y,mode,removed=False,span=1000):
    active = np.zeros(x.shape,bool)
    for i in (-1,1):
        for j in (-1,1):
            if removed and i==j==1:
                continue
            a,b = np.maximum(0,GAP-i*x),np.maximum(0,GAP-j*y)
            if mode=='square':
                active |= np.maximum(a,b)<=14
            elif mode=='edge':
                active |= (np.minimum(a,b)==0)&(np.maximum(a,b)<=14)
            else:
                active |= np.hypot(a,b)<=14
    if mode in ('cap','backup'):
        active |= np.hypot(x,y)<=6
    if mode=='backup' and removed:
        active |= (x>=-12)&(y>=-12)&(x<=span)&(y<=span)
    return active


def assess(p,mode,removed=False,limit=90,span=1000):
    x,y,angle = p
    valid = cover(x,y,mode,removed,span)&(angle<=limit)
    pupil = valid.all(-1)
    return dict(missed=int((~valid).sum()),partial=int((valid.any(-1)&~pupil).sum()),
                lost=int((~valid.any(-1)).sum()),frames=int((~pupil.all((1,2))).sum()),
                centre_miss=int((~valid[...,valid.shape[-1]//2]).sum()))


def edge():
    # Sweep a landmark past the 7Y disk rim as viewed from the elevated rail.
    result = []
    for x in np.linspace(20.261,20.264,301):
        rays = [Y['trace']([-36.2,1.6+dy,z+dz],[float(x),-50.4,0])
                for z in (-.032,.032) for dy,dz in disk()]
        result.append([round(float(x),5),sum(r['surface']=='floor' for r in rays),
                       min(r['focus_D'] for r in rays),max(r['focus_D'] for r in rays)])
    return result


def study():
    p = pupils()
    x,y,a = p
    grid = np.meshgrid(*([np.linspace(-15,15,301)]*2))
    modes = ['edge','round','cap','square','backup']
    return dict(backup_extent={str(s):assess(p,'backup',True,span=s) for s in (100,250,500,750,1000)},samples=x.size,angles=[float(a.min()),float(a.max())],
                modes={m:dict(intact=assess(p,m),removed=assess(p,m,True),
                              holes=int((~cover(*grid,m)).sum())) for m in modes},
                sensitivity={str(r):assess(pupils(r),'round') for r in (1,3)},
                dense=assess(pupils(2,8),'round'),
                cones={str(l):assess(p,'square',limit=l) for l in (45,55,60,65)},
                floor=edge(),centres=np.stack([x[...,24],y[...,24]],-1).round(3).tolist())


if __name__=='__main__':
    data = study()
    OUT.write_text(json.dumps(data,separators=(',',':'))+'\n')
    page = VIEW.read_text()
    start,end = page.index('/*DATA*/')+8,page.index('/*END*/')
    x,y,_ = pupils()
    # Preserve full precision for classification. View shows the closest frame per eye.
    examples = []
    for i in range(3):
        for j in range(2):
            k = int(np.argmin(np.hypot(x[:,i,j,24],y[:,i,j,24])))
            examples.append(dict(frame=k,points=np.stack([x[k,i,j],y[k,i,j]],-1).tolist()))
    payload = dict(examples=examples,modes=data['modes'],floor=[r[:2] for r in data['floor']])
    VIEW.write_text(page[:start]+json.dumps(payload,separators=(',',':'))+page[end:])
