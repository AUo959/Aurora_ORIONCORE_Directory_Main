"""10T. Fixed directional budget, exact synthetic validation."""
import json
import runpy
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
S = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__EDGE_REFINEMENT__v1.0__2026-12-26.py'))
OUT = ROOT/'catalog/ORION__RESULTS__OPTICAL_BUDGET__v1.0__2027-01-02.json'
H = np.array([-40,0,40])[:,None,None]


def layout(case,mode,width):
    grid = np.linspace(-width,width,81,dtype=int)
    x = np.broadcast_to(grid[None,:,None],(3,81,720))
    if mode=='uniform':
        return x[:,::4]
    rgb,z = S['shade'](x,H,case,0)
    delta = abs(np.diff(rgb.astype(int),axis=1)).max(-1)
    score = delta+512*(np.diff(z,axis=1)!=0)
    # Preserve eleven anchors. Split high-variation intervals first.
    bands = score.reshape(3,10,8,720)
    totals = bands.sum(2)
    # Allocate ten midpoint or quarter-point insertions across ten bands.
    rank = np.stack([totals,totals//2,totals//2],2).reshape(3,30,720)
    ids = np.argsort(-rank,axis=1,kind='stable')[:,:10]
    index = (ids//3)*8+np.array([4,2,6])[ids%3]
    return np.sort(np.concatenate([x[:,::8],grid[index]],axis=1),axis=1)


def run(case,mode,cap,width=800,extended=False):
    tab = layout(case,mode,width)
    rgb,z = S['shade'](tab,H,case,0)
    age = np.zeros_like(z,dtype=int)
    old = pending = None
    delays = []
    lost = reveals = wrong = unavailable = outside = error = shown = 0
    timeline = []
    for k in range(91):
        target,depth = S['shade'](tab,H,case,k)
        delta = abs(target.astype(int)-rgb).max(-1)
        dirty = (delta>0)|(depth!=z)
        age = (age+1)*dirty
        priority = 512*(depth!=z)+delta+age*16
        ids = np.flatnonzero(dirty)
        take = ids[np.argsort(-priority.flat[ids],kind='stable')[:cap]]
        rgb.reshape(-1,3)[take] = target.reshape(-1,3)[take]
        z.flat[take] = depth.flat[take]
        age.flat[take] = 0
        x,y = S['positions'](k,extended)
        truth,ref = S['shade'](x[:,None],y[:,None],case,k)
        ix = np.rint(y/40).astype(int)+1
        lookup = (ix[:,None],abs(tab[ix]-x[:,None,None]).argmin(1),S['E'])
        out = np.broadcast_to((abs(x)>width)[:,None],ref.shape)
        missing = out|(age[lookup]>0)
        bad = (z[lookup]!=ref)&~missing
        if k:
            reveal = (ref>old)&~out
            reveals += int(reveal.sum())
            cancel = (pending>=0)&((ref!=old)|out)
            lost += int(cancel.sum())
            pending[cancel] = -1
            pending[reveal] = k
            ok = (pending>=0)&~missing&~bad
            delays.extend((k-pending[ok]).tolist())
            pending[ok] = -1
        else:
            pending = np.full(ref.shape,-1)
        old = ref
        error += int(abs(rgb[lookup].astype(int)-truth)[~missing].sum())
        shown += int((~missing).sum())
        outside += int(out.sum())
        unavailable += int(missing.sum())
        wrong += int(bad.sum())
        timeline.append([len(take),int((age>0).sum()),int(missing.sum()),int(bad.sum())])
    lost += int((pending>=0).sum())
    writes = sum(t[0] for t in timeline)
    rate = (tab.size+writes)/(91*tab.size)
    return dict(case=case,mode=mode,cap=cap,width=width,extended=extended,addresses=tab.size,
                writes=writes,wrong=wrong,missing=unavailable,outside=outside,shown=shown,
                mae=round(error/(shown*3),5),reveals=reveals,immediate=delays.count(0),
                delayed=len(delays)-delays.count(0),max_delay=max(delays,default=0),
                unresolved=lost,station_MW=S['P']['load'](rate)['station_MW'],timeline=timeline)


def study():
    return dict(status='proposed',runs=[run(c,m,b) for c in ('cross','light','overlap')
                for b in (200,626) for m in ('uniform','balanced')]+
                [run('cross',m,626,w,True) for w in (800,1000) for m in ('uniform','balanced')])


if __name__=='__main__':
    OUT.write_text(json.dumps(study(),separators=(',',':'))+'\n')
