"""7E supplement. Offline envelope comparisons in metres, no flight assignments."""
import json
import os
import runpy
from math import prod, tan, radians
from pathlib import Path

HERE = Path(__file__).resolve().parent
E = runpy.run_path(str(HERE/'ORION__ANALYSIS__PHYSICAL_STATION__v1.0__2026-12-13.py'))
BASE = E['plan']()


def ships(clearance=2):
    if clearance < 0:
        raise ValueError(clearance)
    fleet = Path(os.environ.get('CLOUDBANK','../aurora-cloudbank-symbolic'))/'simulation/fleet'
    result = {}
    for code, row in BASE['fleet'].items():
        if not code.startswith('ORS-'):
            continue
        path, = fleet.glob(code+'_*.json')
        dim = json.loads(path.read_text())['specifications']['dimensions']
        hull = [dim[k] for k in ('length_m','beam_m','height_m')]
        assert hull[:2] == [row['length_m'],row['beam_m']]
        box = [round(n+2*clearance,3) for n in hull]
        result[code] = dict(name=row['name'],hull=hull,collar=dim['docking_collar_type'],
                            box=box,volume_m3=round(prod(box),3))
    return result


def sector_margin(height, clearance, radius=22, spacing=45):
    # Inboard corner of a symmetrically expanded end-on hull.
    return (radius-clearance)*tan(radians(spacing/2))-height/2-clearance


def parking(primary_lost=0, visitors=1, cradles=2):
    # No automatic compatibility or occupancy credit for auxiliary ports.
    if min(primary_lost,visitors,cradles)<0 or primary_lost+visitors>4:
        raise ValueError('invalid primary allocation')
    return max(0,5-(4-primary_lost-visitors+cradles))


def study():
    rows = ships()
    largest = [max(col) for col in zip(*(s['box'] for s in rows.values()))]
    rooms = dict(intake=5*5*3, workshop=6*5*3, vestibules=2*3*2*3)
    return dict(shuttles=rows,common_box=largest,common_m3=round(prod(largest),3),
                separate_m3=round(sum(s['volume_m3'] for s in rows.values()),3),
                all_box_m3_by_margin={str(c):round(sum(s['volume_m3'] for s in ships(c).values()),3)
                                      for c in (1,2,3)},
                corner_margin_m={str(c):round(sector_margin(largest[2]-4,c),3) for c in (1,2,3)},
                wheel_gap_m=36-largest[1]/2, bank_gap_m=55-largest[1]/2,
                unplaced={str(n):[parking(lost,1,n) for lost in (0,1)] for n in (0,1,2,3)},
                inhabited_m3=rooms, remaining_m3=round(BASE['free_m3']-sum(rooms.values()),3),
                external_drone_cell_m3=6*5*3,
                scenarios=[dict(active_kw=k, hours=h, energy_kwh=k*h,
                                work_person_hours=h*staff, extra_MW=k/1000)
                           for k,h,staff in [(5,24,1),(30,4,3),(100,2,4)]])


if __name__ == '__main__':
    print(json.dumps(study(),indent=2))
