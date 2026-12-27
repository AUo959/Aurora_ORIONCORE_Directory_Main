"""7E volume reconciliation. All space entries are geometric planning volumes."""
import json
import math
import runpy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SHUTTLE = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__SHUTTLE_COMPLEX__v1.0__2026-12-13.py'))
BASE = SHUTTLE['BASE']
BAY = SHUTTLE['study']()


def budget(reference=18500, aux=0):
    if aux not in (0,4,8):
        raise ValueError(aux)
    prior = {**BASE['volumes_m3'], **BAY['inhabited_m3']}
    extra = dict(refuge_passage=20*2*3, isolation_lobbies=2*3*3*3,
                 assembly=12*10*3, indoor_drone_shop=BAY['external_drone_cell_m3'],
                 auxiliary_links=aux*17*math.pi*.9**2)
    total = sum(prior.values())+sum(extra.values())
    return dict(prior=prior, additions=extra, program_m3=total,
                over_early_m3=total-reference)


def growth(people):
    if people < 1:
        raise ValueError(people)
    bands = math.ceil(people/BASE['cabins'])
    width = 8*bands
    return dict(bands=bands, width_m=width, places=bands*BASE['cabins'],
                program_m3=budget()['program_m3']+(bands-1)*BASE['volumes_m3']['ring'],
                sphere_gap_m=30-width/2, shuttle_gap_m=40-width/2-BAY['common_box'][1]/2)


def study():
    v = budget()
    # Two 1.5 m radius tubes offset 3 m. Bound the entry sliver at the rear pole.
    sphere = 4*math.pi*60**3/3
    sliver = 2*math.pi*1.5**2*(60-math.sqrt(60**2-4.5**2))
    lower = v['program_m3']+sphere-v['prior']['gallery']-v['prior']['tunnel']
    return dict(base=v, auxiliary_sweep={str(i):budget(aux=i)['program_m3'] for i in (0,4,8)},
                occupancy={str(n):growth(n) for n in (48,56,78,86,150)},
                without_indoor_drone_m3=v['program_m3']-v['additions']['indoor_drone_shop'],
                sphere_m3=sphere, arena_union_bounds_m3=[lower,lower+sliver],
                cycling_cell_m3=BAY['common_m3'],
                gross_sensitivity_m3={str(k):v['program_m3']/(1-k/100) for k in (10,20,30)})


if __name__ == '__main__':
    print(json.dumps(study(),indent=2))
