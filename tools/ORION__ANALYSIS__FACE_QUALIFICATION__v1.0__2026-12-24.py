"""10M. Synthetic four-face screening, no hardware qualification."""
import json
import math
import runpy
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
L = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__WALL_SECTION__v1.0__2026-12-24.py'))
J,H = L['J'],L['H']
OUT = ROOT/'catalog/ORION__RESULTS__FACE_QUALIFICATION__v1.0__2026-12-24.json'


def walk(degrees, index, depth=20):
    return depth*np.tan(np.arcsin(np.sin(np.radians(degrees))/index))


def misses(x,y,offsets,centre=True,radius=6):
    ok = np.hypot(x,y)<=radius if centre else np.zeros_like(x,dtype=bool)
    for (i,j),offset in zip([(1,1),(-1,1),(-1,-1),(1,-1)],offsets,strict=True):
        ok |= np.hypot(np.maximum(0,J['GAP']+offset-i*x),
                       np.maximum(0,J['GAP']+offset-j*y))<=14
    return int((~ok).sum())


def cutoff(primary, upstream, dark_verified):
    return (primary is True or upstream is True) and dark_verified is True


def study():
    x,y,a = J['pupils']()
    grid = np.meshgrid(*([np.linspace(-20,20,401)]*2))
    paths = {}
    for name,n in [('air',1),('red',1.51432),('blue',1.52238)]:
        z = walk(a,n)
        paths[name] = dict(min_mm=float(z.min()),max_mm=float(z.max()),
                           beyond14=int((z>14).sum()),limit_mm=float(280/z.max()))
    rows = []
    for drop in (0,20,60):
        drift = H['W']*500*H['ALPHA']*drop
        for face,errors in [('fixed',[0]),('removable',[0,.25,.5,1,2])]:
            for error in errors:
                offsets = [drift+error]+[drift]*3
                rows.append(dict(face=face,cooling_K=drop,reseat_mm=error,
                                 drift_mm=drift,missing=misses(x,y,offsets),
                                 grid=misses(*grid,offsets)))
    cycles = []
    for k in range(1,21):
        for wear in (0,.025,.05):
            # Adverse diagonal displacement per axis, no stochastic interpretation.
            error = .25+wear*(k-1)
            drift = H['W']*500*H['ALPHA']*20
            offsets = [drift+error]+[drift]*3
            cycles.append(dict(exchange=k,wear_mm=wear,error_mm=error,
                               grid=misses(*grid,offsets),missing=misses(x,y,offsets)))
    theta = math.radians(1/60)
    return dict(status='proposed',paths=x.size,plate=paths,
                max_colour_split_um=float(1000*np.max(walk(a,1.51432)-walk(a,1.52238))),
                ideal_aperture_mm={str(w):1.22*w*1e-6/math.sin(theta) for w in (486.1,550,656.3)},
                cap_sweep=[dict(radius_mm=r,grid=misses(*grid,[.67344]*4,radius=r),missing=misses(x,y,[.67344]*4,radius=r)) for r in (6,7,8,9)],
                grid_points=grid[0].size,without_centre=misses(x,y,[0]*4,False),
                registration=rows,exchanges=cycles,
                shared_exit_loss=int((~J['cover'](x,y,'cap',True)).sum()),
                focus_probe_D=[1/z for z in (.5,1,2,5,10)],
                contrast_ceiling=[dict(leak=f,ratio=1/f) for f in (.001,.01,.05)],
                cutoff=[dict(local=p,upstream=u,verified=v,confirmed=cutoff(p,u,v))
                        for p in (False,True) for u in (False,True) for v in (False,True)],
                four_face_first_pass=[dict(yield_per_face=q,all_four=q**4) for q in (.9,.95,.99)])


if __name__=='__main__':
    OUT.write_text(json.dumps(study(),indent=2)+'\n')
