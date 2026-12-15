"""7T offline chamber geometry. All lengths in metres after scene mapping."""
import json
import math
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
RESULT = ROOT / 'catalog/ORION__RESULTS__IMMERSIVE_VOLUME__v1.0__2026-12-15.json'
gallery = runpy.run_path(str(ROOT / 'tools/ORION__ANALYSIS__INHABITED_OBSERVATORY__v1.0__2026-12-14.py'))
field = runpy.run_path(str(ROOT / 'tools/ORION__ANALYSIS__BOUND_FIELD__v1.0__2026-12-14.py'))
CENTER = (90, 0, 0)


def locate(point, anchor, scale):
    """One common translation and scale, axes aligned for this trial."""
    if not math.isfinite(scale) or scale <= 0:
        raise ValueError('invalid scale')
    p = tuple(c + scale*(x-a) for c, x, a in zip(CENTER, point, anchor, strict=True))
    if not all(map(math.isfinite, p)):
        raise ValueError('invalid position')
    return p if math.dist(p, CENTER) <= 60 else None


def hit(eye, ray, box):
    lo, hi = 0., math.inf
    for x, v, c, width in zip(eye, ray, *box, strict=True):
        if v == 0:
            if abs(x-c) > width/2:
                return False
            continue
        mid, radius = (c-x)/v, width/(2*abs(v))
        lo, hi = max(lo, mid-radius), min(hi, mid+radius)
        if lo > hi:
            return False
    return True


def survey(n=20000):
    # All tested boxes are inside the sphere. Count union, even at overlaps.
    fixed = gallery['FIXED']
    output = {}
    for name, eye in gallery['POSTS'].items():
        counts = [0, 0]
        for i in range(n):
            y = (2*i+1)/n-1
            rho = math.sqrt(1-y*y)
            phi = math.pi*(3-math.sqrt(5))*i
            ray = rho*math.cos(phi), y, rho*math.sin(phi)
            other = any(hit(eye, ray, box) for box in (fixed[0], *fixed[2:]))
            counts[0] += other or hit(eye, ray, fixed[1])
            counts[1] += other
        output[name] = [round(100*c/n, 4) for c in counts]
    return output


def load(radius, speed):
    # Upper tube centreline, speed held constant by external support.
    values = [field['sample'](-i/100, 3, radius) for i in range(6000, 499, -1)]
    return dict(radius=radius, seconds=55/speed,
                peak_axial_N=75*max(abs(x) for _, x, _ in values),
                peak_vertical_N=75*max(abs(z) for _, _, z in values),
                peak_vector_rate_m_s3=max(math.dist(a[1:], b[1:])*speed/.01
                                          for a, b in zip(values, values[1:])),
                transport_work_J=75*(values[-1][0]-values[0][0]))


def study():
    # Two fixed fiducials separated by 1 km. No time evolution or L2 actions.
    return dict(rays_per_post=20000, blocked_percent_fixed_then_stowed=survey(),
                upper_tube=[load(b, 1) for b in (50, 60)],
                registration=[dict(scale=s, separation_m=1000*s,
                                   positions=[locate((0, 0, z), (0, 0, 0), s)
                                              for z in (-500, 500)])
                              for s in (.01, .1, .12, .13)])


if __name__ == '__main__':
    RESULT.write_text(json.dumps(study(), indent=2)+'\n')
