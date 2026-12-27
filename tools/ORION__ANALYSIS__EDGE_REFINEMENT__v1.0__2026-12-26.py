"""10S. Equal address trials at a local boundary of the proposed chamber."""
import json
import runpy
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
P = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__DUAL_FLOOR__v1.0__2026-12-26.py'))
OUT = ROOT/'catalog/ORION__RESULTS__EDGE_REFINEMENT__v1.0__2026-12-26.json'
Y,X = np.indices((20,36))
X,Y = (X.ravel()-17.5)*.05,(Y.ravel()-9.5)*.05
E = np.arange(len(X))
GRID = np.arange(-800,801,10)


def disks(case,k):
    if case=='single':
        return [(1,0,0,.29)]
    shift = (k-45)/90 if case=='cross' else 0
    return [(1,shift,0,.29),(2.5,.16-shift,.06,.44)]


def shade(eye,height,case,k):
    # eye and height are viewing-plane coordinates in mm
    u,v = np.broadcast_arrays((X-eye*.001)/2,(Y-height*.001)/2)
    b,c = X+5*u,Y+5*v
    rgb = np.stack([110+70*np.sin(4*b),118+65*np.cos(5*c),140+65*np.sin(2*b+3*c)],-1)
    surface = np.full(b.shape,5.)
    for z,cx,cy,r in reversed(disks(case,k)):
        mask = (X+z*u-cx)**2+(Y+z*v-cy)**2<r*r
        glint = 165*np.exp(-90*(u-.15)**2)
        color = np.stack([80+glint,54+.7*glint,35+.4*glint],-1)
        rgb = np.where(mask[...,None],color if z==1 else color[...,::-1],rgb)
        surface[mask] = z
    if case=='light':
        rgb[(abs(b-(k-45)/25)<.32)&(surface==5)] *= .45
    return np.rint(rgb).astype('uint8'),surface


def table(case,k,step,adaptive,swept=False):
    # One-dimensional refinement independently at each exit and height.
    rows = []
    for h in (-40,0,40):
        grid = np.broadcast_to(GRID[:,None],(len(GRID),len(X)))
        regular = grid[::step//10]
        if not adaptive:
            rows.append(regular)
            continue
        risk = np.full(grid.shape,np.inf)
        for z,cx,cy,r in (disk for tick in (range(0,91,5) if swept else [k]) for disk in disks(case,tick)):
            a = X+(X-grid*.001)*z/2-cx
            b = Y+(Y-h*.001)*z/2-cy
            risk = np.minimum(risk,abs(np.hypot(a,b)-r)*2000/z)
        # Keep every second uniform sample. Prefer rim candidates within
        # one uniform pitch, then the omitted uniform samples.
        # Quantize sub-nanometre ranking noise before the stable coordinate tie-break.
        risk = np.round(risk,6)
        risk = np.where(risk<=step,risk,step+1.)
        risk[::step//10] = np.minimum(risk[::step//10],step+.5)
        risk[::2*step//10] = -1
        ids = np.argsort(risk,axis=0,kind="stable")[:len(regular)]
        rows.append(np.sort(GRID[ids],axis=0))
    return np.stack(rows)


def positions(k,extended=False):
    sign = np.array([-1,-1,1,1])
    return sign*(240+(720 if extended else 480)*k/90)+np.tile([-32,32],2),sign*35*np.sin(np.pi*k/90)


def lookup(tab,x,y):
    if abs(x)>800 or abs(y)>40:
        return None
    h = round(y/40)
    row = tab[h+1]
    return row[abs(row-x).argmin(axis=0),E],h*40


def keep_slots(old,new):
    # Keep common directions in place. Assign sorted newcomers to vacated slots.
    out = old.copy()
    for j in range(3):
        used = np.zeros((len(GRID),len(E)),bool)
        a,b = (old[j]+800)//10,(new[j]+800)//10
        used[b,E] = True
        empty = ~used[a,E]
        used.fill(False)
        used[a,E] = True
        fresh = ~used[b,E]
        out[j].T[empty.T] = new[j].T[fresh.T]
    return out


def trial(case,step,adaptive,policy='sorted'):
    wrong = missed = reveals = error = count = retarget = rgb_updates = 0
    previous = None
    timeline = []
    for k in range(91):
        if k==0 or (case=='cross' and policy!='swept'):
            ordered = table(case,k,step,adaptive,policy=='swept')
            tab = keep_slots(old_tab,ordered) if k and policy=='retain' else ordered
            if policy=='retain':
                assert np.array_equal(np.sort(tab,axis=1),ordered)
        writes = 0
        if k==0 or case in ('cross','light'):
            rgb,_ = shade(tab,np.array([-40,0,40])[:,None,None],case,k)
            if k:
                changed = (rgb!=old_rgb).any(-1)
                switched = tab!=old_tab
                retarget += int(switched.sum())
                rgb_updates += int(changed.sum())
                writes = int((changed|switched).sum())
            old_tab,old_rgb = tab,rgb
        x,y = positions(k)
        true,depth = shade(x[:,None],y[:,None],case,k)
        samples = [lookup(ordered,a,b) for a,b in zip(x,y)]
        approx,seen = shade(np.stack([p[0] for p in samples]),
                            np.array([p[1] for p in samples])[:,None],case,k)
        bad = int((seen!=depth).sum())
        wrong += bad
        error += int(abs(approx.astype(int)-true).sum())
        count += depth.size
        if previous is not None:
            reveal = depth>previous
            reveals += int(reveal.sum())
            missed += int((reveal&(seen!=depth)).sum())
        previous = depth
        timeline.append([bad,writes])
    changes = sum(row[1] for row in timeline)
    rate = (tab.size+changes)/(91*tab.size)
    return dict(policy=policy,scene=case,step=step,adaptive=adaptive,addresses=tab.size,samples=count,
                wrong=wrong,reveals=reveals,missed=missed,mae=error/(3*count),
                retarget=retarget,rgb_changes=rgb_updates,writes=changes,initial_inclusive=rate,
                peak=max(row[1] for row in timeline)/tab.size,station_MW=P['load'](rate)['station_MW'],
                timeline=timeline)


def study():
    outside = [sum(abs(x)>800 or abs(y)>40 for x,y in zip(*positions(k,True))) for k in range(91)]
    return dict(status='proposed',outside_eye_frames=int(sum(outside)),
                first_outside=next(k for k,n in enumerate(outside) if n),
                runs=[trial(case,step,flag) for case in ('single','overlap','cross','light')
                      for step in (80,40) for flag in (False,True)]
                +[trial('cross',80,True,p) for p in ('retain','swept')])


if __name__=='__main__':
    OUT.write_text(json.dumps(study(),separators=(",",":"))+'\n')
