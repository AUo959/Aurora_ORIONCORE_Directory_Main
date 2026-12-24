"""10I: ray footprints at one proposed seam. No observer telemetry."""
import json
import math
import runpy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'catalog/ORION__RESULTS__OPTICAL_SEAMS__v1.0__2026-12-23.json'
VIEW = ROOT/'docs/ORION__MODEL__OPTICAL_SEAMS__v1.0__2026-12-23.html'
H = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__CASSETTE_BAY__v1.0__2026-12-23.py'))
Y = H['G']['Y']
CENTRE = Y['trace'](Y['EYES'][1],Y['TARGET'])['source']
HALF = round(500*(1-H['W']),6)
LIMITS = {'preview':[10,5,.1,11.12,5], 'research':[2,1,.02,1,1]}


def paths():
    x,_,z = CENTRE
    for i in range(180):
        t = i/90
        frame = []
        for px,pz in [(10,3+.16*(t-1)),(8,4.2-.18*(t-.8))]:
            for eye in (-.032,.032):
                r = Y['trace']([px,-50.4,pz+eye],Y['TARGET'])
                a,_,b = r['source']
                if r['surface']!='shell' or math.dist(CENTRE,r['source'])>.975:
                    raise ValueError('outside pair')
                frame.append(round(1000*(z*a-x*b)/math.hypot(x,z),4))
        yield frame


def sources(x,design,failed=False,shift=0):
    # Output footprints in mm. Relay must physically re-emit at required x.
    reach = {'bare':0,'short':10,'relay':14,'strip':0}[design]
    return (x<=-HALF+reach,not failed and x>=HALF-reach+shift,
            design=='strip' and abs(x)<=15)


def coverage(frames,design,**kw):
    states = [[any(sources(x,design,**kw)) for x in frame] for frame in frames]
    return dict(missing=sum(row.count(False) for row in states),
                incomplete=sum(not all(row) for row in states),
                monocular=sum(row[j]!=row[j+1] for row in states for j in (0,2)),
                grid_misses=sum(not any(sources(i/10,design,**kw)) for i in range(-300,301)))


def residual(minutes,correct=True,stale=False,skew=2):
    # Synthetic step response. One side warms while the reference stays fixed.
    rise = 40*(1-math.exp(-minutes/30))
    bow = H['fit'](gradient=rise/10)['bow_mm']
    drift = 1000*H['W']/2*H['ALPHA']*rise+bow
    raw = [rise*.2,rise*.1,rise*.002,skew,drift]
    caps = [6,3,.06,1,.5]
    errors = [max(0,v-c) if correct and not stale else v for v,c in zip(raw,caps)]
    # Illustrative 1 m/s feature at 5 m. Co-directed residuals.
    angle = math.degrees(math.atan((errors[4]+errors[3])/5000))*60
    values = errors[:4]+[angle]
    return dict(minutes=minutes,rise_K=rise,raw=raw,errors=values,
                passes={k:not stale and all(a<=b for a,b in zip(values,limits))
                        for k,limits in LIMITS.items()})


def blend(weight, error, coherent=False):
    """Incoherent intensity blend only. Unknown phase cannot be certified."""
    if coherent or not 0<=weight<=1:
        return None
    return dict(brightness_pct=error[0]*weight,centroid_arcmin=error[4]*weight,
                separation_arcmin=error[4] if 0<weight<1 else 0)


def study():
    frames = list(paths())
    return dict(midpoint=blend(.5,residual(120)['errors']),paths=frames,coverage={name:{case:coverage(frames,name,**kw)
                for case,kw in [('aligned',{}),('offset',dict(shift=5)),('failed',dict(failed=True))]}
                for name in ('bare','short','relay','strip')},
                thermal={name:[residual(m,**kw) for m in range(121)]
                         for name,kw in [('raw',dict(correct=False)),('trimmed',{}),
                                         ('stale',dict(stale=True)),('late',dict(skew=11.11))]})


if __name__=='__main__':
    data = study()
    OUT.write_text(json.dumps(data,separators=(',',':'))+'\n')
    page = VIEW.read_text()
    start = page.index('/*DATA*/')+8
    end = page.index('/*END*/',start)
    compact = dict(data,thermal={k:[dict(minutes=t['minutes'],rise_K=round(t['rise_K'],3),
                   errors=[round(v,5) for v in t['errors']],passes=t['passes']) for t in rows]
                   for k,rows in data['thermal'].items()})
    VIEW.write_text(page[:start]+json.dumps(compact,separators=(',',':'))+page[end:])
