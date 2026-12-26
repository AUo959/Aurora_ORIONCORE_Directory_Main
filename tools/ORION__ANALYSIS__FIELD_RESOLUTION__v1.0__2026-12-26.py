"""10N. Offline finite-source and synthetic edge-cache screens."""
import json
import math
import runpy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
M = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__FACE_QUALIFICATION__v1.0__2026-12-24.py'))
Y = M['J']['Y']
OUT = ROOT/'catalog/ORION__RESULTS__FIELD_RESOLUTION__v1.0__2026-12-26.json'
THETA = math.radians(1/60)


def source(cell, pixel, distance, span=120):
    # mm cell, micrometre RGB pixel, metres to pupil. One pixel per angular bin.
    bins = math.floor(cell*1000/pixel)
    step = math.radians(span)/bins
    return dict(cell_mm=cell,pixel_um=pixel,distance_m=distance,span_deg=span,
                bins_axis=bins,channels=bins**2,
                spatial_arcmin=math.atan(cell*.001/distance)/THETA,
                pupil_step_mm=1000*distance*math.tan(step),
                emitter_um_for_2mm=cell*1000/math.ceil(math.radians(span)/math.atan(.002/distance)),
                red_rayleigh_arcmin=math.asin(1.22*.0006563/cell)/THETA)


def capacity(pixel, active, nj, overhead=15):
    rate = Y['AREA']*1e12/pixel**2*90*active
    views = rate/(Y['N']['optics'](60,1)['samples']*90)
    budget = Y['budget'](views,1,overhead,nj)
    return dict(pixel_um=pixel,active=active,updates_s=rate,
                per_m2_Tbps=rate*24/1e12/Y['AREA'],**budget)


def tiles(x,z,r):
    # Half-open squares, conservative closed disk intersection.
    s = .25
    n = math.ceil(r/s)+1
    return {(i,j) for i in range(math.floor(x/s)-n,math.floor(x/s)+n+1)
            for j in range(math.floor(z/s)-n,math.floor(z/s)+n+1)
            if max(0,abs((i+.5)*s-x)-s/2)**2+max(0,abs((j+.5)*s-z)-s/2)**2<=r*r}


def replay(mode,guard):
    old = set()
    rows = []
    for k in range(121):
        t = k/10
        u = min(t,12-t)
        points = [(u,z) for z in (-1,0,1)] if mode=='together' else [
            (.6+u,0),(-.3-u/2,(.6+u)*math.sqrt(3)/2),(-.3-u/2,-(.6+u)*math.sqrt(3)/2)]
        groups = [tiles(*p,2+guard) for p in points]
        now = set.union(*groups)
        need = set.union(*(tiles(*p,2) for p in points))
        rows.append(dict(t=t,points=list(map(list,points)),separate=sum(map(len,groups)),resident=len(now),
                         fetch=len(now-old),late=len(need-old) if k else 0))
        old = now
    total = sum(r['resident'] for r in rows)
    return dict(mode=mode,guard_m=guard,peak=max(r['resident'] for r in rows),
                union_saving=1-total/sum(r['separate'] for r in rows),
                edge_saving=1-sum(r['fetch'] for r in rows)/total,
                late_steps=sum(r['late']>0 for r in rows),
                refresh_saving=[dict(change=f,saved=(1-f)*(1-sum(r['fetch'] for r in rows)/total))
                                for f in (0,.1,.5,1)],
                snapshots=[rows[i] for i in (0,30,60,90,120)])


def study():
    lines = []
    for eye in Y['EYES']:
        ray = Y['trace'](eye,Y['TARGET'])
        d = math.dist(eye,ray['source'])
        lines.append(dict(eye=eye,surface=ray['surface'],blocked=ray['occluded'],
                          target_m=ray['metres'],surface_m=d,focus_D=ray['focus_D'],
                          step_arcmin=math.atan(.002/d)/THETA,
                          aperture_red_mm=1.22*.0006563/math.sin(math.atan(.002/d))))
    base = capacity(5,1,1)
    extra = 18-base['station_MW']+base['synthesis_MW']
    return dict(status='proposed',sightlines=lines,
                cells=[source(c,p,d,s) for c in (1,3,6) for p in (2,5,10)
                       for d in (1.6,10,25,75) for s in (120,5)],
                capacity=[capacity(p,f,n,w) for p in (2,5,10) for f in (1,.01,.0001)
                          for n in (.01,1) for w in (15,16)],
                synthesis_headroom_MW=extra,max_fraction_5um_1nJ=extra/base['synthesis_MW'],
                sparse=[Y['budget'](people*2*pupil,1,15,1)
                        for people in (1,3,12) for pupil in (1,4,49)],
                transport=[dict(ratio=r,Tbps=base['raw_Tbps']/r) for r in (1,10,100,1000)],
                cache=[replay(m,g) for m in ('together','split') for g in (0,.11,.25)])


if __name__=='__main__':
    OUT.write_text(json.dumps(study(),indent=2)+'\n')
