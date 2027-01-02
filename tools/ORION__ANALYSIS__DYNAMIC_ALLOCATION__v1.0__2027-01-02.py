"""10U. Scheduled zone growth with no observer input to the controller."""
import json
import runpy
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
T = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__OPTICAL_BUDGET__v1.0__2027-01-02.py'))
S,H = T['S'],T['H']
OUT = ROOT/'catalog/ORION__RESULTS__DYNAMIC_ALLOCATION__v1.0__2027-01-02.json'


def plan(tab,rgb,z):
    # Drop two nonadjacent interior samples on each side per row. Preserve anchors.
    score = abs(2*rgb[:,1:-1].astype(int)-rgb[:,:-2]-rgb[:,2:]).max(-1)
    score += 512*((z[:,1:-1]!=z[:,:-2])|(z[:,1:-1]!=z[:,2:]))
    proposals = []
    for sign in (-1,1):
        ids = np.arange(1,10,2) if sign<0 else np.arange(11,20,2)
        choice = ids[np.argsort(score[:,ids-1],axis=1,kind='stable')[:,:2]]
        for stage in range(2):
            row,col = np.indices((3,720))
            j = choice[:,stage]
            proposals.append((stage,sign*(900+100*stage),
                              np.ravel_multi_index((row,j,col),tab.shape).ravel()))
    return [(np.concatenate([p[2] for p in proposals if p[0]==s]),
             np.repeat([-900-100*s,900+100*s],2160)) for s in range(2)]


def run(mode,shock,start=30):
    width = 1000 if mode=='wide' else 800
    tab = T['layout']('cross','uniform',width).copy()
    rgb,z = S['shade'](tab,H,'cross',0)
    stages = plan(tab,rgb,z)
    stage = ptr = 0
    age = np.zeros_like(z,int)
    old = pending = None
    lost = reveals = error = shown = 0
    delays,log = [],[]
    for k in range(91):
        cap = 200 if shock and 42<=k<56 else 626
        # Unannounced displacement from frame 42. Continue at normal speed.
        tick = k+9 if shock and k>=42 else k
        target,depth = S['shade'](tab,H,'cross',tick)
        delta = abs(target.astype(int)-rgb).max(-1)
        age = (age+1)*((depth!=z)|(delta!=0))
        priority = 512*(depth!=z)+delta+16*age
        dirty = np.flatnonzero(age)
        budget = cap
        moving = mode in ('first','spare','reserve') and k>=start and stage<2
        if moving and mode=='first':
            budget = max(0,cap-300)
        take = dirty[np.argsort(-priority.flat[dirty],kind='stable')[:budget]]
        rgb.reshape(-1,3)[take] = target.reshape(-1,3)[take]
        z.flat[take] = depth.flat[take]
        age.flat[take] = 0
        moves = 0
        if moving:
            ids,values = stages[stage]
            left = cap-len(take)-(120 if mode=='reserve' else 0)
            moves = min(max(0,left),len(ids)-ptr)
            if moves:
                sel = ids[ptr:ptr+moves]
                tab.flat[sel] = values[ptr:ptr+moves]
                new,layer = S['shade'](tab,H,'cross',tick)
                rgb.reshape(-1,3)[sel] = new.reshape(-1,3)[sel]
                z.flat[sel] = layer.flat[sel]
                age.flat[sel] = 0
                ptr += moves
                if ptr==len(ids):
                    stage += 1
                    width += 100
                    ptr = 0
        x,y = S['positions'](k,True)
        truth,ref = S['shade'](x[:,None],y[:,None],'cross',tick)
        ix = np.rint(y/40).astype(int)+1
        lookup = (ix[:,None],abs(tab[ix]-x[:,None,None]).argmin(1),S['E'])
        out = np.broadcast_to((abs(x)>width)[:,None],ref.shape)
        missing = out|(age[lookup]>0)
        bad = (z[lookup]!=ref)&~missing
        if k:
            cancel = (pending>=0)&((ref!=old)|out)
            lost += int(cancel.sum())
            pending[cancel] = -1
            reveal = (ref>old)&~out
            reveals += int(reveal.sum())
            pending[reveal] = k
            ok = (pending>=0)&~missing&~bad
            delays.extend((k-pending[ok]).tolist())
            pending[ok] = -1
        else:
            pending = np.full(ref.shape,-1)
        old = ref
        error += int(abs(rgb[lookup].astype(int)-truth)[~missing].sum())
        shown += int((~missing).sum())
        log.append([cap,len(take),moves,width,int((age>0).sum()),int(out.sum()),
                    int(missing.sum()),int(bad.sum())])
    sums = np.sum(log,axis=0).tolist()
    load = S['P']['load']((tab.size+sums[1]+sums[2])/(91*tab.size))
    return dict(mode=mode,shock=shock,start=start,addresses=tab.size,
                writes=sums[1]+sums[2],moves=sums[2],outside=sums[5],missing=sums[6],
                wrong=sums[7],mae=round(error/(3*shown),4),reveals=reveals,
                immediate=delays.count(0),delayed=len(delays)-delays.count(0),
                unresolved=lost+int((pending>=0).sum()),max_delay=max(delays,default=0),
                wide=next((k for k,r in enumerate(log) if r[3]==1000),None),
                clear=next((k for k in range(56,91) if not any(r[4] for r in log[k:])),None),
                mw=load['station_MW'],cold=load['cold_MW'],log=log)


def study():
    return dict(status='proposed',runs=[run(m,s) for s in (False,True)
                for m in ('narrow','wide','first','spare','reserve')]+[run('spare',True,55)])


if __name__=='__main__':
    OUT.write_text(json.dumps(study(),separators=(',',':'))+'\n')
