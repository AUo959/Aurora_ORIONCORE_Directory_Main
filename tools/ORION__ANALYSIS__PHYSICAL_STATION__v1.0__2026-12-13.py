"""7E proposed spatial budget, planar berth check and compartment cuts."""
import json
import os
import runpy
from math import pi
from pathlib import Path

HERE = Path(__file__).resolve().parent
D = runpy.run_path(str(HERE / 'ORION__ANALYSIS__STATION_SURVIVABILITY__v1.0__2026-12-13.py'))
RING = D['C']['rings']['readout']
# Each deck includes a continuous two metre lane beside eight metres of rooms.
DECKS = {
    'crew': [('reception',15), ('medical',10), ('research',10),
             ('transfer',15), ('bridge',10), ('watch lobby',15)],
    'service': [('handling',15), ('engineering',15), ('operations',10),
                ('service crossing',10), ('Core',15), ('refuge',10)]}


def fleet():
    base = Path(os.environ.get('CLOUDBANK','../aurora-cloudbank-symbolic'))/'simulation/fleet'
    result = {}
    for code, row in D['B']['STATE']['fleet'].items():
        ship = dict(name=row['name'], clearance='unverified')
        if code.startswith(('ORF-', 'ORS-', 'ORP-')):
            path, = base.glob(code+'_*.json')
            dim = json.loads(path.read_text())['specifications']['dimensions']
            ship['length_m'] = dim['length_m']
            if 'beam_m' in dim:
                half = dim['beam_m']/2
                # Radial axis at x=-40. Beam projected axially, no appendages.
                ship.update(beam_m=2*half, wheel_gap_m=36-half,
                            bank_gap_m=55-half, tip_radius_m=22+dim['length_m'])
        result[code] = ship
    return result


def wheel(blocked):
    # Four shelter bays in alternate sectors. Cut both edges of a lost sector.
    reachable = set(range(8))-set(blocked)
    groups = []
    while reachable:
        queue = [reachable.pop()]
        for sector in queue:
            for other in ((sector-1)%8, (sector+1)%8):
                if other in reachable:
                    reachable.remove(other)
                    queue.append(other)
        groups.append(dict(sectors=sorted(queue), places=19*sum(i%2 == 0 for i in queue)))
    return groups


def relief(lobby_closed, lower_closed):
    # A blocked crossover prevents entry from the bearing. The gallery
    # can still reach refuge from inside, so do not close the refuge itself.
    closed = ['watch_lobby'] if lobby_closed else []
    layout = 'current' if lower_closed else 'separate'
    return D['access'](layout, closed)['relief']


def plan():
    v = RING['volumes_m3'].copy()
    allocation = v.pop('axial_rooms_and_routes')
    v['tunnel'] *= 2
    v['decks'] = sum(n*10*3 for deck in DECKS.values() for _,n in deck)
    v['port_links'] = 4*pi*1.3**2*17
    v['locks_and_connections'] = allocation-v['decks']-v['port_links']
    arc = 2*pi*RING['radius_m']/8
    return dict(relief_routes={name:relief(lobby, lower) for name,lobby,lower in
                               [('clear',False,False), ('lobby',True,False),
                                ('lower',False,True), ('both',True,True)]},
                volumes_m3=v, free_m3=18500-sum(v.values()), decks=DECKS,
                arc_m=arc, spare_housing_arc_m=arc-14*3, cabins=14*4,
                wheel_cuts={str(i):wheel([i]) for i in range(8)},
                double_cut=wheel([0,2]), fleet=fleet(),
                relief=D['access']('separate',['watch_lobby']),
                bearing_loss=D['access']('separate',['transfer']),
                length_m=150+275, radiator_area_m2=3*2*150*105)


if __name__ == '__main__':
    print(json.dumps(plan(), indent=2))
