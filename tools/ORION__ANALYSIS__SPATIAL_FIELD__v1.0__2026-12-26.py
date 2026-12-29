"""10R. Fixed local exit coordinates, synthetic observers and scene revisions."""
import json
import runpy
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
P = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__DUAL_FLOOR__v1.0__2026-12-26.py'))
OUT = ROOT/'catalog/ORION__RESULTS__SPATIAL_FIELD__v1.0__2026-12-26.json'
W,H = 36,20


def rays(eyes):
    y,x = np.indices((H,W))
    x,y = (x+.5-W/2)*.05,(y+.5-H/2)*.05
    ex,ey = np.asarray(eyes).T
    u,v = (x-ex[:,None,None])/2,(y-ey[:,None,None])/2
    return np.stack([x+u,y+v,x+5*u,y+5*v,u],axis=-1)


def field(step,vertical=40):
    return rays([(i*step/1000,j*vertical/1000) for j in range(-40//vertical,40//vertical+1)
                 for i in range(-800//step,800//step+1)])


def shade(r,case='still',k=0):
    x,y,b,c,u = np.moveaxis(r,-1,0)
    center = (k-45)/90 if case=='object' else 0
    front = (x-center)**2+y*y<.29**2
    wall = np.stack([110+70*np.sin(4*b),118+65*np.cos(5*c),
                     140+65*np.sin(2*b+3*c)],axis=-1)
    glint = 165*np.exp(-90*(u-.15)**2)
    obj = np.stack([80+glint,54+.7*glint,35+.4*glint],axis=-1)
    rgb = np.where(front[...,None],obj,wall)
    if case=='light':
        dark = (abs(b-(k-45)/25)<.32)&~front
        rgb[dark] *= .45
    if case=='cut' and k>=45:
        rgb = 255-rgb
    return np.rint(rgb).astype('uint8'),front


def motion(step,vertical=40):
    f = field(step,vertical)
    rgb,front = shade(f)
    stride = 1600//step+1
    total = changed = wrong = exposed = misses = exact = 0
    # At z=1, half-bin uncertainty propagates at half the eye displacement.
    guard = abs(np.hypot(f[...,0],f[...,1])-.29)<=np.hypot(step,vertical)/4000+1e-12
    flagged = unflagged_errors = 0
    error = 0
    old = None
    for k in range(91):
        pos = np.array([-.24-.48*k/90,.24+.48*k/90])
        eyes = (pos[:,None]+np.array([-.032,.032])).ravel()
        # Two opposite vertical drifts exercise both directional axes.
        heights = np.repeat([.035*np.sin(np.pi*k/90),-.035*np.sin(np.pi*k/90)],2)
        ref,mask = shade(rays(list(zip(eyes,heights))))
        idx = np.rint(eyes*1000/step).astype(int)+stride//2
        idx += stride*(40//vertical+np.rint(heights*1000/vertical).astype(int))
        approx = rgb[idx]
        flagged += int(guard[idx].sum())
        unflagged_errors += int(((front[idx]!=mask)&~guard[idx]).sum())
        total += mask.size
        wrong += int((front[idx]!=mask).sum())
        exact += int((approx==ref).all(-1).sum())
        error += int(abs(approx.astype(int)-ref).sum())
        if old is not None:
            changed += int((old[0]!=ref).any(-1).sum())
            reveal = old[1]&~mask
            exposed += int(reveal.sum())
            misses += int((reveal & front[idx]).sum())
        old = ref,mask
    return dict(step_mm=step,vertical_mm=vertical,flagged=flagged,unflagged_errors=unflagged_errors,addresses=front.size,initial_bytes=rgb.nbytes,
                view_samples=total,view_changes=changed,wrong_surface=wrong,
                exact_rgb=exact,mae=error/(total*3),revealed=exposed,
                missed_reveals=misses,reads=total)


def replay(case,step=80):
    r = field(step).reshape(-1,5)
    n = len(r)
    cached,depth = shade(r,case)
    # Static reverse index. Mark old and new affected footprints from it.
    x,y,b = r[:,0],r[:,1],r[:,2]
    def footprint(k):
        if case=='object':
            return (abs(x-(k-45)/90)<=.29)&(abs(y)<=.29)
        if case=='light':
            return abs(b-(k-45)/25)<=.32
        return np.zeros(n,bool)
    last = footprint(0)
    writes,work,depth_writes,errors = [],[],[],[]
    for k in range(1,91):
        now = footprint(k)
        dirty = last|now
        if case=='cut' and k==45:
            dirty[:] = True
        last = now
        values,z = shade(r[dirty],case,k)
        writes.append(int((values!=cached[dirty]).any(-1).sum()))
        depth_writes.append(int((depth[dirty]!=z).sum()))
        work.append(int(dirty.sum()))
        cached[dirty],depth[dirty] = values,z
        ref,mask = shade(r,case,k)
        errors.append(int(((ref!=cached).any(-1)|(mask!=depth)).sum()))
    rate = (n+sum(writes))/(91*n)
    return dict(case=case,step_mm=step,addresses=n,full_shades=n*91,
                selective_shades=n+sum(work),rgb_changes=sum(writes),depth_changes=sum(depth_writes),
                rgb_bytes=3*(n+sum(writes)),mismatches=sum(errors),steady=sum(writes)/(90*n),
                cold=rate,peak=max(writes)/n,station_MW=P['load'](rate)['station_MW'],
                writes=writes,work=work)


def study():
    return dict(status='proposed',motion=[motion(s) for s in (160,80,40,20,10)]+[motion(10,10)],
                runs=[replay(c,s) for s in (80,40) for c in ('still','object','light','cut')])


if __name__=='__main__':
    OUT.write_text(json.dumps(study(),indent=2)+'\n')
