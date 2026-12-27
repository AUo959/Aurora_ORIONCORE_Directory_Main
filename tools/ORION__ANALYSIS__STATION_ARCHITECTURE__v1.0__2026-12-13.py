"""Phase 7C analytical section. All lengths in metres."""
import json
from math import pi, sqrt
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read(name):
    return json.loads((ROOT / 'catalog' / (name + '__v1.0__2026-12-13.json')).read_text())


def section():
    station = read('ORION__REFERENCE__INTEGRATED_STATION')
    sweep = read('ORION__RESULTS__STATION_INTERVAL')['receipt_hour_sweep']
    geo = station['geometry']
    budget = geo['habitable_m3']
    radius = geo['radius_m']
    # Two opposing radial passages end at the inner ceiling of the ring.
    fixed = dict(spokes=2*pi*(radius-3-10), gallery=pi*8**2*10,
                 tunnel=pi*1.5**2*(85-30), axial_rooms_and_routes=5200)
    rings = {}
    for name, g, rpm in [('readout', geo['floor_g'], geo['rpm']),
                         ('wide', .9, 2), ('fast', .9, 2*sqrt(3))]:
        floor = g*9.80665/(rpm*pi/30)**2
        volumes = dict(fixed, spokes=2*pi*(floor-13),
                       ring=pi*(floor**2-(floor-3)**2)*8)
        rings[name] = dict(radius_m=floor, rpm=rpm, volumes_m3=volumes,
                           remaining_m3=budget-sum(volumes.values()),
                           max_walk_m=[pi*floor/2, pi*floor])
    sphere = 4*pi*60**3/3
    area = station['operations']['emitting_area_m2_by_K']
    return dict(rings=rings, sphere_m3=sphere, sphere_multiple=sphere/budget,
                ring_to_sphere_m=90-60-4,
                gallery_corner_margin_m=60-sqrt(5**2+8**2),
                hours={k: dict(clear=v.count(0), total=sum(v), worst=max(v))
                       for k,v in sweep.items()},
                emitter_m2=area,
                ideal_MW={k:[18*n*2*150*90/value for n in (2,1)]
                          for k,value in area.items()})


if __name__ == '__main__':
    print(json.dumps(section(), indent=2))
