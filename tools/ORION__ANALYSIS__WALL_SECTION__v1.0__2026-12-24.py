"""L1 10L. Offline screening of a local observatory wall section."""
import json
import runpy
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
H = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__CASSETTE_BAY__v1.0__2026-12-23.py'))
K = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__OPTICAL_RECOVERY__v1.0__2026-12-24.py'))
J = K['J']
OUT = ROOT/'catalog/ORION__RESULTS__WALL_SECTION__v1.0__2026-12-24.json'


def screen(*, captured, isolated, clear, remaining_verified, science,
           contained, excluded, checks):
    # Independent decisions. No commands or station permissions.
    safe = contained is True and excluded is True
    pull = safe and H['decision'](2,clear,isolated,captured,[]) == 'eligible'
    adjacent = safe and remaining_verified is True and science is True
    release = safe and H['decision'](5,clear,isolated,captured,checks)=='eligible'
    return dict(pull_candidate=pull,adjacent_candidate=adjacent,
                return_review=release and adjacent and captured is True and clear is True)


def study():
    x,y,angle = J['pupils']()
    # Straight air gap behind exit, comparison against 14 mm lateral reach only.
    gap = []
    for depth in (0,5,8,10,20):
        shift = depth*np.tan(np.radians(angle))
        gap.append(dict(depth_mm=depth,max_mm=float(shift.max()),
                        beyond_14=int((shift>14).sum())))
    no_face = ~J['cover'](x,y,'cap',True)
    spare = ~J['cover'](x,y,'backup',True,750)
    frame = []
    for yaw in (.05,.2,.4):
        for protrusion in (0,1,2,3):
            fit = H['fit'](temp=60,yaw=yaw,opening=.984)
            margin = fit['margins_mm']['throat']-protrusion
            frame.append(dict(yaw_deg=yaw,per_side_mm=protrusion,
                              margin_mm=margin,passes=fit['clear'] and margin>0))
    loads = []
    for watts in (15,100,300,600):
        for fraction in (1,.5,0):
            flow = watts/(4000*5)*fraction
            loads.append(dict(W=watts,flow_kg_s=flow,
                              rise_K=watts/(4000*flow) if flow else None,
                              current_A=watts/48))
    cases = {}
    for name,change in dict(exchange={},jam=dict(clear=False),
            isolation_unknown=dict(isolated=None),lost_clock=dict(remaining_verified=False),
            no_science=dict(science=False),unbounded_bright=dict(contained=False),
            failed_exclusion=dict(excluded=False),leak=dict(contained=False),
            unrestrained=dict(captured=False)).items():
        args = dict(captured=True,isolated=True,clear=True,remaining_verified=True,
                    science=True,contained=True,excluded=True,checks=[])
        cases[name] = screen(**{**args,**change})
    return dict(status='proposed',paths=x.size,air_gap=gap,
                max_depth_mm=float(14/np.tan(np.radians(angle.max()))),
                missing_with_passive_face=int(no_face.sum()),
                missing_with_independent_750=int(spare.sum()),
                full_face_uncovered_mm=J['GAP']+976-750,
                fit=frame,reference=H['fit'](temp=60,opening=.984),
                loads=loads,cases=cases,
                pair_budget=J['Y']['budget'](6000,1,16,1),
                skew_arcmin_at_90deg_s={str(us):us*90*.00006 for us in (100,150,200)})


if __name__=='__main__':
    OUT.write_text(json.dumps(study(),indent=2)+'\n')
