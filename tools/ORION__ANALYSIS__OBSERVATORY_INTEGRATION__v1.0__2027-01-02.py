"""10V offline section, shared floor sightlines and power sensitivity."""
import json
import math
import runpy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
P = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__DUAL_FLOOR__v1.0__2026-12-26.py'))
Y = P['Y']
OUT = ROOT/'catalog/ORION__RESULTS__OBSERVATORY_INTEGRATION__v1.0__2027-01-02.json'
# 10U draft #483, blob 404f7cc59c8e5409591bb3e2d6bd5e2500e94866
# Existing-view priority, frame 30 start, ordinary then compound disruption.
WRITES = [[0,250,248,240,255,253,232,227,239,246,240,253,244,235,246,224,230,220,239,245,226,232,229,233,213,221,219,208,225,226,626,626,626,626,626,626,626,626,626,626,345,626,626,626,626,626,626,626,626,626,626,313,209,200,195,221,206,196,200,201,187,190,200,211,209,221,222,190,230,201,221,207,209,224,207,223,215,243,191,220,217,222,231,227,225,233,258,217,230,241,253],[0,250,248,240,255,253,232,227,239,246,240,253,244,235,246,224,230,220,239,245,226,232,229,233,213,221,219,208,225,226,626,626,626,626,626,626,626,626,626,626,345,626,200,200,200,200,200,200,200,200,200,200,200,200,200,200,626,626,626,626,626,626,626,626,626,626,626,626,626,232,220,217,222,231,227,225,233,258,217,230,241,253,228,233,232,223,264,230,254,210,249]]
EYE = Y['EYES'][2]
F = Y['FLOOR']
SRC = Y['trace'](EYE,Y['TARGET'])['source']


def ray_x(y):
    return SRC[0]+(EYE[0]-SRC[0])*(y-F)/(EYE[1]-F)


def clearance(x,height,radius=.25):
    # Opaque vertical cylinder on centreline. Positive means unobstructed.
    return max(ray_x(F+height)-x,x-SRC[0])-radius


def event(k,case):
    hit = 42<=k<56
    shared = hit and case in ('tray','clock','blackout')
    near = not shared and not (hit and case=='near')
    bridge = not shared and not (hit and case in ('far','obstruction'))
    route = not (hit and case=='blackout')
    return near,bridge,route


def power(writes,extra):
    costs = [P['load'](w/45360,extra)['station_MW'] for w in writes[1:]]
    mean = P['load']((45360+sum(writes))/(91*45360),extra)
    return dict(extra=extra,writes=sum(writes),peak=max(costs),
                over=sum(v>18 for v in costs),**{k:mean[k] for k in ('station_MW','cold_MW','hot_MW')})


def study():
    near = [SRC[0],F+1.6,0]
    down = Y['trace'](near,[SRC[0],F+.8,0])
    offset = Y["trace"]([SRC[0]+.6,F+1.6,0],[SRC[0]+.3,F+.8,0])
    cases = {}
    for name in ('ordinary','near','far','obstruction','tray','clock','blackout'):
        flags = [event(k,name) for k in range(91)]
        cases[name] = [sum(not f[i] for f in flags) for i in range(3)]
    return dict(status='proposed',bridge=SRC,offset=offset["source"],down=down['source'],deck=EYE,
                skin=math.sqrt(60**2-F**2),walkway=math.sqrt(60**2-F**2)-21,
                under=[math.sqrt(60**2-x*x)+F for x in (0,20,22)],
                rail=[h-(h-F)*.2/(SRC[0]-EYE[0])-1.1 for h in (1.2,1.6)],
                shadows=[dict(height=h,low=ray_x(F+h)-.25,high=SRC[0]+.25)
                         for h in (1.2,1.8,2.0)],
                failures=cases,loads=[[power(w,e) for e in (0,2,5,10)] for w in WRITES],
                max_extra=[(18-power(w,0)['station_MW'])*1e6/P['DISK'] for w in WRITES],
                peak_extra=[(18-power(w,0)['peak'])*1e6/P['DISK'] for w in WRITES],
                preload_MW=P["load"](1)["station_MW"],payload_bytes=45360*3*2)


if __name__=='__main__':
    OUT.write_text(json.dumps(study(),indent=2)+'\n')
