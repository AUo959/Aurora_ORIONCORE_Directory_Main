"""9Z. Eight radiator sectors sharing a finite thermal buffer."""
import json
import runpy
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
Y = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__EXTERIOR_ENVIRONMENT__v1.0__2026-12-19.py'))
D = json.loads((ROOT/'catalog/ORION__RESULTS__EXTERIOR_ENVIRONMENT__v1.0__2026-12-19.json').read_text())
OUT = ROOT/'catalog/ORION__RESULTS__WHEEL_ENDURANCE__v1.0__2026-12-20.json'
WATCH = Y['B']['watch']
LOAD = D['load']


def forcing(alpha):
    flux = np.array(D['rows'][6]['solar'])*alpha + D['ir']
    sector = ((np.arange(360)+22)//45)%8
    area = np.array([D['area']/sum(D['mask'])*m for m in D['mask']])
    groups = np.eye(8)[sector]*area[:,None]
    return groups.sum(0).tolist(), (np.array([np.roll(flux,-i) for i in range(360)])@groups/1000).tolist()


def run(alpha=.25, cold=.25, capacity=30000, fault='none', dt=1, cop=5, hours=2, duration=600):
    area, sun = forcing(alpha)
    lift = LOAD*cold/cop
    header = 300.
    panels = [295.]*8
    peak = header
    first = recovery = None
    trace = []
    imbalance = 0.
    coeff = [a*D['emit']/1000/300**4 for a in area]
    for step in range(round(hours*3600/dt)):
        t = step*dt
        clock = t%3600 if fault == 'repeat' else t
        failed = 1800 <= clock < 1800+duration
        scale = 1.
        if failed:
            if fault in ('trip','repeat'):
                scale = 0.
            elif fault == 'half':
                scale = .5
        aux = lift+6*scale
        heat = LOAD+aux*(1+(1/.96-1)/2)
        absorbed = sun[round(t*12)%360]
        transfer = 0.
        imbalance += heat*dt
        for i in range(8):
            q = scale*min(85.,max(0.,12*(header-panels[i])))
            if failed and fault=='isolate' and i==2:
                q = 0.
            net = absorbed[i]-coeff[i]*panels[i]**4
            panels[i] += dt*(q+net)/(area[i]*12)
            imbalance += net*dt
            transfer += q
        header += dt*(heat-transfer)/capacity
        peak = max(peak,header)
        end = t+dt
        if header>305 and first is None:
            first = end
        if end==1800:
            baseline = header
        if fault not in ('none','repeat') and end>=1800+duration and header<=baseline+.5 and recovery is None:
            recovery = end-1800-duration
        if end%30==0:
            trace.append(round(header,5))
    residual = imbalance-capacity*(header-300)-sum(12*a*(p-295) for a,p in zip(area,panels))
    return dict(bus_kW=round(WATCH-(lift+6)/.96,3),peak_K=round(peak,4),
                first_over_305_s=first,return_s=recovery,drift_last_turn_K=round(trace[-1]-trace[-2],5),
                residual_kJ=round(residual,6),turn_K=trace)


CASES = dict(day=dict(hours=24),standby=dict(fault='trip',duration=30),
             repeated=dict(fault='repeat',duration=30,hours=24),normal={},low_absorption=dict(alpha=.12),aged=dict(alpha=.4),
             half_pump=dict(fault='half'),trip=dict(fault='trip'),
             isolated=dict(fault='isolate'),small_buffer=dict(fault='trip',capacity=15000),
             large_buffer=dict(fault='trip',capacity=60000),cold40=dict(cold=.4),
             lower_cop=dict(cop=3),fine=dict(dt=.5,fault='trip'))


def study():
    return {name:run(**params) for name,params in CASES.items()}


if __name__ == '__main__':
    results = study()
    OUT.write_text(json.dumps(results)+'\n')
    for name,r in results.items():
        v = r['turn_K']
        print(name,*list(r.values())[:-1],v[59],v[79],v[-1])
