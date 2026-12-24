"""10K • normalized optical delivery, held frames and power sensitivities."""
import json
import runpy
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
J = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__OPTICAL_JUNCTION__v1.0__2026-12-24.py'))
T = 1000/90
OUT = ROOT/'catalog/ORION__RESULTS__OPTICAL_RECOVERY__v1.0__2026-12-24.json'


def metrics(light):
    eye = light.mean(-1)
    return dict(min_eye=float(eye.min()), max_pair_gap=float(abs(eye[...,0]-eye[...,1]).max()),
                dim_eye_frames=int((eye < .95-1e-10).sum()))


def study():
    x,y,a = J['pupils']()
    cap = np.hypot(x,y)<=6
    distances = np.stack([np.hypot(np.maximum(0,12-i*x),np.maximum(0,12-j*y))
                          for i,j in [(1,1),(-1,1),(1,-1),(-1,-1)]])
    assert (cap | (distances.min(0)<=14)).all()
    # Nearest available relay, independent centre takes priority.
    edge = (distances.min(0)>0)&~cap
    optics = []
    for exponent in (0,1,2):
        for relay in (.6,.8,.95):
            throughput = np.cos(np.radians(a))**exponent*np.where(cap,.9,np.where(edge,relay,1))
            for gain in (1,2,3):
                light = np.minimum(1,gain*throughput)
                optics.append(dict(exponent=exponent,relay=relay,gain=gain,
                                   full_gain=float(1/throughput.min()),**metrics(light)))
    failures = []
    for count in (1,2):
        lost = ~cap & (distances[count:].min(0)>14)
        for backups in range(count+1):
            rescued = np.zeros_like(cap)
            for sign in (1,-1)[:backups]:
                rescued |= (sign*x>=-12)&(sign*x<=750)&(y>=-12)&(y<=750)
            missing = lost & ~rescued
            failures.append(dict(failed=count,backups=backups,missing=int(missing.sum()),
                                 **metrics((~missing).astype(float))))
    # Sweep onset through the replay. Integrate dark time in each held frame.
    affected = (~J['cover'](x,y,'cap',True)).mean(-1)
    timing = []
    for detect,start in ((0,0),(.2,.3),(1,2),(4,8),(12,18)):
        for share in (0,.5):
            for phase in (0,.25,.5,.75):
                peak = gap = 0.
                worst = 0
                for f in range(177):
                    overlap = np.clip(np.minimum(np.arange(1,5),phase+(detect+start)/T)
                                      -np.maximum(np.arange(4),phase),0,1)
                    deficit = affected[f:f+4]*overlap[:,None,None]*(1-share)
                    if deficit.max()>peak:
                        peak,worst = float(deficit.max()),f
                    gap = max(gap,float(abs(deficit[:,:,0]-deficit[:,:,1]).max()))
                timing.append(dict(detect_ms=detect,start_ms=start,share=share,phase=phase,
                                   peak_loss=peak,pair_gap=gap,example_onset=worst))
    return dict(status='proposed',paths=x.size,edge=int(edge.sum()),cap=int(cap.sum()),
                optics=optics,failures=failures,timing=timing,
                skew=[dict(ms=s,speed_deg_s=v,arcmin=s*v*.06)
                      for s in (.1,.5,1,T) for v in (10,30,90)],
                power=[J['Y']['budget'](6000,1,w,1) for w in (15,16,16.5,20,21,30)])


if __name__=='__main__':
    OUT.write_text(json.dumps(study(),indent=2)+'\n')
