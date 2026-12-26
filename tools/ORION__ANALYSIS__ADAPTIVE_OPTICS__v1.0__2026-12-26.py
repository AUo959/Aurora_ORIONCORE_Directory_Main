"""10O. Local first-order optical screens and synthetic visibility replay."""
import json
import math
import runpy
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
N = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__FIELD_RESOLUTION__v1.0__2026-12-26.py'))
Y = N['Y']
OUT = ROOT/'catalog/ORION__RESULTS__ADAPTIVE_OPTICS__v1.0__2026-12-26.json'


def patch(distance, pitch, zones, group, pixel=5, step=2, wavelength=656.3):
    # Lengths in mm except distance (m), pixel (um) and wavelength (nm).
    available = math.floor(pitch*1000/pixel)**2
    required = sum(math.ceil(w/step)*math.ceil(h/step) for w,h in zones)
    aperture = 1.22*wavelength*1e-6/math.sin(math.atan(step/(distance*1000)))
    return dict(distance_m=distance,pitch_mm=pitch,group_axis=group,pixel_um=pixel,
                step_mm=step,required=required,available=available,
                spatial_arcmin=math.atan(pitch/(1000*distance))/N['THETA'],
                aperture_mm=aperture,aperture_ok=group*pitch>=aperture,
                source_ok=available>=required,update_fraction=required/available,
                spatial_ok=pitch<=1000*distance*math.tan(N['THETA']))


def motion():
    # Opposing straight paths, 49 pupil samples in local transverse planes.
    t = np.arange(181)/90
    z = (2.5+t/2)[:,None]*np.array([-1,1])
    eyes = np.zeros((len(t),2,2,1,1,3))
    eyes[...,0],eyes[...,1] = Y['EYES'][0][:2]
    eyes[...,2] = z[:,:,None,None,None]+np.array([-.032,.032])[:,None,None]
    targets = np.array([Y['TARGET'],Y['TARGET']])+np.array([[0,0,0],[0,0,1]])
    targets = targets[:,None,:]
    unit = targets-eyes
    unit /= np.linalg.norm(unit,axis=-1,keepdims=True)
    right = np.cross(unit,[0,1,0])
    right /= np.linalg.norm(right,axis=-1,keepdims=True)
    dx,dy = N['M']['J']['disk']().T
    p = eyes+right*dx[:,None]+np.cross(right,unit)*dy[:,None]
    centre = np.array(Y['BLOCK'])+np.stack([t*0,t*0,4*t-3],axis=1)
    delta = targets-p
    u = ((centre[:,None,None,None,None,:]-p)*delta).sum(-1)/(delta**2).sum(-1)
    dist = np.linalg.norm(p+delta*np.clip(u,0,1)[...,None]-centre[:,None,None,None,None,:],axis=-1)
    visible = dist>.45
    stale = {}
    for period in (1,2,5,10,30):
        held = visible[np.arange(len(t))//period*period]
        stale[str(period)] = dict(wrong=int((held!=visible).sum()),
                                  false_clear=int((held & ~visible).sum()))
    # Zone A unavailable for 30 ticks. Invalid outputs stay masked.
    valid = np.ones_like(visible)
    valid[60:90,0] = False
    gated = visible & valid
    return dict(samples=visible.size,partial=int((visible.any(-1)&~visible.all(-1)).sum()),
                different=int((visible[:,0]!=visible[:,1]).any((1,2,3)).sum()),
                stale=stale,masked=int((~valid).sum()),other_changed=int((gated[:,1]!=visible[:,1]).sum()),
                changes=int((visible[1:]!=visible[:-1]).sum()),
                clear_counts=visible.sum((2,4)).tolist())


def study():
    distances = [1.6]+[math.dist(e,Y['trace'](e,Y['TARGET'])['source']) for e in Y['EYES'][1:]]
    zones = dict(square=[(1200,1200)],pair=[(1200,1200)]*2,
                 lanes=[(1200,300)]*2,small=[(300,300)])
    patches = {name:[patch(d,p,z,g) for d,p in zip(distances,[.45,6,18],strict=True)
                     for g in (1,2)] for name,z in zones.items()}
    heat = []
    for name,rows in patches.items():
        for r in rows[1::2]:
            rate = 90*r['required']*1e6/r['pitch_mm']**2
            heat.append(dict(mode=name,pitch_mm=r['pitch_mm'],Tbps_m2=rate*24e-12,
                             W_m2_at_1nJ=rate*1e-9,W_m2_at_10pJ=rate*1e-11))
    # Near fraction covers walking disk only. Other surfaces are a sensitivity split.
    disk = math.pi*22**2
    budget = []
    for name in zones:
        rates = [h['W_m2_at_1nJ']*1e9 for h in heat if h['mode']==name]
        for share in (0,.5,1):
            rate = disk*rates[0]+(Y['AREA']-disk)*(share*rates[1]+(1-share)*rates[2])
            for nj in (.01,1):
                b = Y['budget'](rate/(90*Y['N']['optics'](60,1)['samples']),1,15,nj)
                budget.append(dict(mode=name,medium_share=share,**b))
    hybrid = []
    for pitch in (.45,1.5,2.25,3):
        for pixel in (2,5):
            floor = patch(1.6,pitch,zones['lanes'],1,pixel)
            w = 90*floor['required']*1e6/pitch**2*1e-11
            for share in (0,.5,1):
                total = disk*w+(Y['AREA']-disk)*(.5+4*share)
                b = Y['budget'](total*1e11/(90*Y['N']['optics'](60,1)['samples']),1,15,.01)
                hybrid.append(dict(floor=floor,medium_share=share,floor_W_m2=w,**b))
    return dict(hybrid=hybrid,status='proposed',patches=patches,heat=heat,budget=budget,
                sensitivity=[patch(d,.45,zones['lanes'],2,p,s)
                             for d in [1.6] for p in (1,2,5) for s in (1,2,4)],
                motion=motion())


if __name__=='__main__':
    OUT.write_text(json.dumps(study(),indent=2)+'\n')
