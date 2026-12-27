"""10Q. Deterministic directional scene probes. No live scene or crew inputs."""
import json
import runpy
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
P = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__DUAL_FLOOR__v1.0__2026-12-26.py'))
OUT = ROOT/'catalog/ORION__RESULTS__SCENE_PERSISTENCE__v1.0__2026-12-26.json'
CASES = ('landscape','walk','room','shadow','water','stars','ship','weather','cut','pair')


def grid(w):
    y,x = np.indices((2*w//3,w))
    return (x+.5-w/2)*1.6/w,(y+.5-w/3)*1.6/w


def render(name,k,side,g):
    """Pinhole rays (u,v,1), positive y down. Depth is axial in metres."""
    x,y = g
    t = k/90
    eye = side*(.45 if name=='pair' else .032)
    if name=='pair':
        eye += side*.8*t
    if name=='walk':
        eye += t
    if name=='cut' and k>=45:
        eye += 5
    u = x+side*.18 if name=='pair' else x
    z = 1.6/np.maximum(y,.001)
    hit = (y>.055).astype(int)
    z = np.where(hit,z,60.)
    a = eye+u*z
    base = np.where(hit,.48+.16*np.sin(a*3)*np.cos(z*2),.66+y*.25)
    light = np.ones_like(x)
    colour = np.where(hit[...,None],[205,159,103],[98,166,232])
    if name in ('stars','ship'):
        star = (np.sin(np.floor(x*120)*17+np.floor(y*120)*23)**2>.999)
        base = np.where(star,.95,.015)
        colour = np.array([225,240,255])
        hit,z = star.astype(int),np.full_like(x,1000.)
    if name=='room':
        wall = z>8
        hit = np.where(wall,2,hit)
        z = np.minimum(z,8)
        colour = np.where(wall[...,None],[137,157,170],colour)
        base = np.where(wall,.73,base)
    if name=='shadow':
        light = np.where((hit==1)&(np.abs(a-(t-.5)*5)<.6),.28,1.)
    if name=='water':
        slope = .06*np.sin(4*a+6*t)+.035*np.cos(z*3-t*4)
        reflection = .55+.38*np.sin(10*(y+slope)+u*5)
        base = np.where(hit,reflection,base)
        colour = np.where(hit[...,None],[79,168,211],colour)
    if name=='weather':
        light = .75+.2*np.sin(6*u-2*t)*np.cos(5*y+t)
    if name=='room':
        # Separate head and body ellipses at distinct depths.
        objects = [(i,c,h,d,rx,ry) for i,c,d in
                   [(3,-1.5+2.1*t,4),(4,1.4-1.7*t,6),(5,.45*np.sin(t*5),5)]
                   for h,rx,ry in [(0,.15,.16),(.84,.29,.76)]]
    elif name=='ship':
        objects = [(3,-4+8*t,-.3,8,1.1,.35),(4,-4+8*t,-.3,8.1,.28,.7)]
    elif name=='stars':
        objects = []
    else:
        objects = [(3,-1.3,.25,6,1.2,1.35),(4,1.1,.4,5,.8,1.2)]
    for ident,c,h,d,rx,ry in objects:
        r = ((eye+u*d-c)/rx)**2+((y*d-h)/ry)**2
        mask = (r<1)&(d<z)
        z = np.where(mask,d,z)
        hit = np.where(mask,ident,hit)
        base = np.where(mask,.9-.45*r,base)
        colour = np.where(mask[...,None],[200,92,62] if ident==3 else [105,182,158],colour)
    rgb = np.rint(np.clip(colour*(base*light)[...,None],0,255)).astype('uint8')
    return rgb,np.rint(z*1000).astype(int),np.rint(light*255).astype(int),hit


def metrics(name,w):
    g = grid(w)
    n = 2*g[0].size
    history = []
    old = None
    for k in range(91):
        cur = [np.stack(p) for p in zip(*(render(name,k,s,g) for s in (-1,1)))]
        if old is not None:
            rgb = (cur[0]!=old[0]).any(-1)
            depth,illum,vis = [p!=q for p,q in zip(cur[1:],old[1:])]
            coarse = ((cur[0]>>3)!=(old[0]>>3)).any(-1)
            history.append([int(m.sum()) for m in (rgb,depth,illum,vis,rgb&~vis,
                            rgb|depth,coarse,rgb.any(0),rgb.reshape(2,-1,4,w//4,4).any((2,4)))])
        old = cur
    arr = np.array(history)
    changed = int(arr[:,0].sum())
    # One complete frame on startup. Independent lanes, no index overhead.
    fraction = (n+changed)/(91*n)
    power = P['load'](fraction)
    return dict(case=name,width=w,frame_samples=n,full_evaluations=n*91,
                rgb_changes=changed,depth_changes=int(arr[:,1].sum()),
                light_changes=int(arr[:,2].sum()),surface_changes=int(arr[:,3].sum()),
                rgb_same_surface=int(arr[:,4].sum()),rgb_or_depth=int(arr[:,5].sum()),
                coarse_changes=int(arr[:,6].sum()),direction_union=int(arr[:,7].sum()),
                tile_fraction=float(arr[:,8].sum()*16/(90*n)),
                steady=changed/(90*n),cold=fraction,bytes_rgb=3*(n+changed),
                peak=float(arr[:,0].max()/n),station_MW=power['station_MW'],
                cold_margin_MW=power['cold_MW'],fits=power['fits'],
                timeline=arr[:,0].tolist() if w==48 else [])


def study():
    base = P['load'](0)['station_MW']
    limit = (18-base)/(P['load'](1)['station_MW']-base)
    return dict(status='proposed',limit=limit,rows=[metrics(n,w) for w in (48,96) for n in CASES])


if __name__=='__main__':
    OUT.write_text(json.dumps(study(),indent=2)+'\n')
