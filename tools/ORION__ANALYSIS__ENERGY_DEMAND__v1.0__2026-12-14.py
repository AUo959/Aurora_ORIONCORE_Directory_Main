"""7Q electrical ledger. Power in MW, time in hours, energy in MWh."""
import json
import math
from pathlib import Path
import runpy

ROOT=Path(__file__).resolve().parents[1]
P=runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__HELIOS_9__v1.0__2026-12-14.py'))
RESULT=ROOT/'catalog/ORION__RESULTS__ENERGY_DEMAND__v1.0__2026-12-14.json'
MODEL=ROOT/'docs/ORION__MODEL__STATION_3D__v2.0__2026-12-14.html'
BASE={'life_support':3.2,'manufacturing':2.4,'communications':1.9,
      'maneuvering':.8,'labs':2.8,'station_ops':2.8}
COMPUTE={'Core':1.5,'Core services':.35,'pending journal':.002,
         'vaults':.4,'other AI':1.,'rendering':.6,'gallery':.24,'standby':.002}
SHUTTLES={'Helios':.720,'Liora':1.2,'Archimedes':.960,'Pioneer':1.44,'Lacewing':1.12}
LOAD=sum(BASE.values())+sum(COMPUTE.values())
DAY=22.1
BATTERY=12.8
TRIP=P['interruption']()['bridge_MWh']
RATIO=(4*math.pi/math.radians(1/60)**2)/(12*2048**2)


def envelope(n=2,eta=.4,low=.1,width=135,temp=600,load=LOAD):
    c=P['cooling'](width,temp,n)
    loss=1/eta-1
    a,b=loss*low,loss*(1-low)
    cold=c['cold_MW']-(1+a)*load
    hot=c['hot_MW']-b*load
    def additional(local):
        limits=[cold/(local+a)] if local+a else ([] if cold>=0 else [0])
        if b:
            limits.append(hot/b)
        elif hot<0:
            limits.append(0)
        return max(0,min(limits+[1200-load]))
    return dict(cold_margin=cold,hot_margin=hot,headroom=additional(1),
                charge_input=additional(.10),ideal_export=additional(0),
                base_pass=min(cold,hot)>=0)


def bridge():
    start=.98*BATTERY
    withdrawn=TRIP/.9
    available=(.98-.20)*BATTERY*.9
    return dict(start=start,available=available,trip_bus=TRIP,withdrawn=withdrawn,
                remaining_fraction=(start-withdrawn)/BATTERY,
                refill_bus=withdrawn/.9,peak=P['interruption']()['peak_MW'],
                ideal_gap_seconds=available/(1200-LOAD)*3600)


def profile(extra,duration,n=2,stored=0,eta=.4,low=.1):
    # Full requested dispatch. Buffer figures are required capacities, never installed credit.
    if not (0<=duration<=DAY and extra>=0 and 0<=stored<=1):
        raise ValueError('invalid profile')
    limits=envelope(n,eta,low)
    dt=DAY/240
    heat=[0.,0.]
    peak=[0.,0.]
    base=[limits['cold_margin'],limits['hot_margin']]
    inc=[extra*(1-stored+low*(1/eta-1)),extra*(1-low)*(1/eta-1)]
    extra_energy=0
    for i in range(240):
        active=max(0,min(dt,duration-i*dt))
        extra_energy+=active*extra
        for k in (0,1):
            heat[k]=max(0,heat[k]+active*(inc[k]-base[k]))
            peak[k]=max(peak[k],heat[k])
            heat[k]=max(0,heat[k]-(dt-active)*base[k])
            peak[k]=max(peak[k],heat[k])
    return dict(peak_MW=LOAD+extra,extra_MWh=extra_energy,day_MWh=DAY*LOAD+extra_energy,
                peak_cold_MWh=peak[0],peak_hot_MWh=peak[1],end_MWh=heat,
                thermal_pass=max(peak)<1e-9,stored_MWh=extra_energy*stored)


def overlapping(n):
    # First two hours overlap. The following six hours retain the three local tasks.
    local=.84*(RATIO-1)+.5+2.4
    fleet=sum(SHUTTLES.values())/.9/2
    peak=profile(local+fleet,2,n,.9*fleet/(local+fleet))
    rest=profile(local,6,n)
    return dict(peak_MW=peak['peak_MW'],day_MWh=DAY*LOAD+peak['extra_MWh']+rest['extra_MWh'],
                thermal_pass=peak['thermal_pass'] and rest['thermal_pass'],
                peak_cold_MWh=peak['peak_cold_MWh']+rest['peak_cold_MWh'],
                peak_hot_MWh=peak['peak_hot_MWh']+rest['peak_hot_MWh'])


def study():
    cases={'reference':(0,DAY,0),'full_shell_proxy':(.84*(RATIO-1),8,0),
           'sixteen_compute':(.5,8,0),'double_industry':(2.4,8,0),
           'fleet_recharge':(sum(SHUTTLES.values())/.9/2,2,.9),
           'legacy_peak':(24-LOAD,1,0),'rating_one_minute':(1200-LOAD,1/60,0),
           'rating_export':(1200-LOAD,DAY,1)}
    return dict(combined={str(n):overlapping(n) for n in (2,3)},station=BASE,computing=COMPUTE,shuttles=SHUTTLES,load=LOAD,
                shell_ratio=RATIO,bridge=bridge(),limits={str(n):envelope(n) for n in (1,2,3)},
                cases={name:{str(n):profile(extra,duration,n,stored) for n in (2,3)}
                       for name,(extra,duration,stored) in cases.items()},
                comparison=[dict(n=n,eta=e,low=l,width=w,temp=t,result=envelope(n,e,l,w,t))
                            for n in (1,2,3) for e in (.4,.6,.9,1) for l in (.1,.2)
                            for w in (105,135) for t in (400,600,800)])


if __name__=='__main__':
    data=study()
    data.pop('comparison')
    RESULT.write_text(json.dumps(data,indent=2)+'\n')
