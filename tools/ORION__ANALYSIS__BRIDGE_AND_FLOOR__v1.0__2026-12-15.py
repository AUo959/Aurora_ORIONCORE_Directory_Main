"""7U. Local section coordinates in metres. x forward, y up, z across."""
from pathlib import Path
import json
import math
import runpy

ROOT = Path(__file__).resolve().parents[1]
RESULT = ROOT / 'catalog/ORION__RESULTS__BRIDGE_AND_FLOOR__v1.0__2026-12-15.json'
MODEL = ROOT / 'docs/ORION__MODEL__OBSERVATORY_SECTION__v1.0__2026-12-15.html'
field = runpy.run_path(str(ROOT / 'tools/ORION__ANALYSIS__BOUND_FIELD__v1.0__2026-12-14.py'))
R = 60


def gravity(x, y):
    _, ax, ay = field['sample'](x, y)
    return [ax/9.80665, ay/9.80665]


def case(x, y, rise):
    # Deck 12 by 16, underside 1 m below and 4 m overhead clearance.
    floor = rise-R
    front = x+6
    back = x-6
    corner = math.hypot(abs(back), max(abs(y-1), abs(y+4)), 8)
    under = math.hypot(floor-1, 22)
    # Lengths to skin at centreline and tread only. Port collars still required.
    upper = math.sqrt(R**2-y**2)+back
    lower = math.sqrt(R**2-floor**2)-21
    # 1 m overlap into the 22 m disk. Width 4 m.
    return dict(x=x, y=y, floor=floor, bridge_margin=R-corner,
                floor_margin=R-under, upper_run=upper, lower_run=lower,
                bridge_g=gravity(x, y), floor_g=gravity(0, floor),
                floor_edge_g=gravity(22, floor),
                overhead_angle=math.degrees(math.atan2(y-1-floor-1.6, -front)),
                fits=corner<=R and under<=R and lower>=0)


def sight(q, eye, target):
    # Vertical section, opaque 1.1 m edge strip and unobstructed deck beyond.
    front = q['x']+6
    if not eye[0] < front < target[0]:
        raise ValueError('ray must cross the forward edge')
    u = (front-eye[0])/(target[0]-eye[0])
    return eye[1]+u*(target[1]-eye[1])-q['y']-1.1


def study():
    out = []
    for x, y in [(-42, 0), (-42, 12), (-42, 20), (0, 0)]:
        for rise in (4, 6, 8):
            q = case(x, y, rise)
            # For core option the near and central targets are under the deck.
            q['rays'] = []
            for offset in (-22, 0, 22):
                if offset <= x+6:
                    continue
                target = (offset, q['floor']+1.6)
                q['rays'].append(dict(target=offset, command=sight(q, (x, y+1.6), target),
                                      edge=sight(q, (x+5.8, y+1.6), target)))
            out.append(q)
    return out


if __name__ == '__main__':
    RESULT.write_text(json.dumps(study(), indent=2)+'\n')
    html = MODEL.read_text()
    start = html.index('const cases = ')+len('const cases = ')
    stop = html.index(';', start)
    MODEL.write_text(html[:start]+json.dumps(study())+html[stop:])
