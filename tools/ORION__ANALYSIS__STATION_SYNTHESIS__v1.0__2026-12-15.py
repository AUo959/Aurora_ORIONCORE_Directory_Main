"""7Z. Rebuild the selected physical case from 7U–Y and earlier ledgers."""
import json
import math
from pathlib import Path
import runpy

ROOT=Path(__file__).resolve().parents[1]
RESULT=ROOT/'catalog/ORION__RESULTS__STATION_SYNTHESIS__v1.0__2026-12-15.json'
MODEL=ROOT/'docs/ORION__MODEL__STATION_3D__v3.0__2026-12-15.html'
V=runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__CHAMBER_HABITABILITY__v1.0__2026-12-15.py'))
Y=runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__HOLOPHOTONICS__v1.0__2026-12-15.py'))
B=json.loads((ROOT/'catalog/ORION__RESULTS__INDUSTRIAL_ECOSYSTEM__v1.0__2026-12-13.json').read_text())['basis']
pi=math.pi


def mass():
    # Rebuild v2.2 proxies after deleting the old gallery, two tubes and optical panels.
    mean=67.0694435-1.5
    ring=2*pi*mean*(16+6)
    pressure=ring+2*(750+450+60)+2*pi*(2*(67.0694435-13)+4*1.3*17)
    lattice=4*199+80*math.hypot(199/20,8)+32*21
    l,b,h=56.6,22.4,15.2
    parts={'Pressure packages':pressure*.120,'Archive enclosures':388*.120,
           'Aft lattice':lattice*.055,'Radiator banks':(450*135+4200)*.022,
           'Solar wings':14000*.008,'Shield disk':pi*17**2*.5,
           'Vacuum hangar':2*(l*b+l*h+b*h)*.045,'Wheel services':2*pi*mean*8*.25,
           'Compute, storage and distribution':16*1.8+10*1.4+2*3,
           'Arena skin and ribs allowance':4*pi*60**2*.065,
           'Chamber dry air':V['air']()['tonnes']}
    skin=V['skin'](200)['tonnes']
    total=sum(parts.values())
    return dict(parts=parts,subtotal_t=total,skin_t=skin,
                unverified_balance_t=parts['Arena skin and ribs allowance']-skin,
                gap_to_early_t=B['mass']-total)


def power(views,w,pairs):
    trial=Y['budget'](views,1,w,1)
    total=trial['station_MW']
    env=Y['Q']['envelope'](n=pairs,load=total)
    return dict(fuel340=Y['Q']['P']['burn'](total/.4,340),views=views,surface_W_m2=w,pairs=pairs,bus_MW=total,
                thermal_input_MW=total/.4,cold_MW=total*1.15,hot_MW=total*1.35,
                cold_margin_MW=env['cold_margin'],hot_margin_MW=env['hot_margin'],
                allocation_margin_MW=18-total,passes=total<=18 and env['base_pass'])


def supply(rate,loss):
    air=V['air']()['tonnes']
    gas=air*loss
    recurring=2*(B['routine']+B['fleet'])+gas
    capacity=2*B['lot']
    return dict(rate=rate,loss=loss,gas_t=gas,recurring_t=recurring,
                station_spares_t=B['mass']*rate,capacity_t=capacity,
                gap_t=recurring+B['mass']*rate-capacity,
                break_even_rate=(capacity-recurring)/B['mass'])


def study():
    old=pi*(8**2*10+2*1.5**2*55)
    air=V['air']()
    return dict(mass=mass(),air=air,rooms_m3=19300.530953046054-old,
                retired_m3=old,arena_m3=V['V'],deck=V['OLD']['case'](-42,0,8),
                routes=V['routes'](8),floor_source=Y['trace'](Y['EYES'][2],Y['TARGET'])['source'],
                fleet_spares_per_window_t=B['fleet'],receipt=B['calendar'],
                power=[power(v,w,n) for v,w in ((6000,15),(6000,25),(6000000,15)) for n in (1,2,3)],
                supply=[supply(r,l) for r in (.005,.0004) for l in (0,.001,.01)])


if __name__=='__main__':
    data=study()
    RESULT.write_text(json.dumps(data,indent=2)+'\n')
    page=MODEL.read_text()
    start=page.index('const integrated = ')+len('const integrated = ')
    MODEL.write_text(page[:start]+json.dumps(data)+page[page.index(';',start):])
