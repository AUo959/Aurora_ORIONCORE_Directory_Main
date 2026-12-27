"""9N. Offline inventory, flow and metabolic sensitivity study. SI units."""
import json
import math
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
M = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__PRESSURE_ARCHITECTURE__v1.0__2026-12-18.py'))
V = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__CHAMBER_HABITABILITY__v1.0__2026-12-15.py'))
OUT = ROOT/'catalog/ORION__RESULTS__ATMOSPHERE_BUDGET__v1.0__2026-12-18.json'
VIEW = ROOT/'docs/ORION__MODEL__ATMOSPHERE_BUDGET__v1.0__2026-12-18.html'
P, R = V['P'], V['GAS']
T = 295.15
O2, CO2 = .82, 1.04
PARTIAL = 16512.37  # 7Z outside program. Not a net free gas measurement.
N2_SHARE = .78*28.014/28.965
O2_SHARE = .21*31.998/28.965


def inventory(free=1, rh=.45):
    if not 0 < free <= 1 or not 0 <= rh <= 1:
        raise ValueError('volume or humidity fraction')
    volume = V['V']*free
    # Magnus approximation at 22 C. Uniform vapour partial pressure.
    pv = rh*611.2*math.exp(17.62*22/(243.12+22))
    dry = V['air']()['tonnes']*1000*free - pv*volume/(R*T)
    water = pv*volume/(461.5*T)
    omega = 2*math.pi*2/60
    return dict(volume_m3=volume, dry_kg=dry, vapour_kg=water,
                nitrogen_kg=dry*N2_SHARE, oxygen_kg=dry*O2_SHARE,
                annual_dry_kg_at_001=dry*.001, outside_proxy_kg=PARTIAL*P/(R*T),
                floor_Pa=P*math.exp(52*V['A']/(R*T)),
                wheel_rise_Pa=P*math.expm1(omega**2*(67.07**2-64.07**2)/(2*R*T)),
                dew_C=(243.12*math.log(pv/611.2)/(17.62-math.log(pv/611.2))
                       if pv else None))


def demand(people, basis=78):
    if min(people,basis) <= 0:
        raise ValueError('positive occupancy required')
    need = people*O2
    return dict(legacy_oxygen_kg_day=people*.84, legacy_capture_kg_day=people,
                legacy_margin_48_kg_day=(1.4*48-people)*.84,
                margin_48_kg_day=(1.4*48-people)*O2,
                oxygen_kg_day=need, capture_kg_day=people*CO2,
                margin_kg_day=1.4*basis*O2-need,
                per_train_kg_day=people*CO2/2, electrolysis_water_kg_day=need*36/32,
                hydrogen_kg_day=need*4/32)


def breach(volume, diameter_mm, ratio=.9, cd=.7):
    """Dry uniform reservoir discharging to vacuum, two heat exchange limits."""
    if min(volume,diameter_mm) <= 0 or not 0 < ratio < 1 or not 0 < cd <= 1:
        raise ValueError('invalid discharge case')
    g = 1.4
    area = math.pi*(diameter_mm/2000)**2
    initial = cd*area*P*math.sqrt(g/(R*T))*(2/(g+1))**((g+1)/(2*(g-1)))
    mass = volume*P/(R*T)
    tau = mass/initial
    return dict(initial_kg_s=initial, isothermal_s=-tau*math.log(ratio),
                adiabatic_s=2*tau/(g-1)*(ratio**(-(g-1)/(2*g))-1),
                refill_warm_kg=mass*(1-ratio),
                refill_after_reheat_kg=mass*(1-ratio**(1/g)))


def shelter(people, hours, volume=120):
    if min(people,hours,volume) <= 0:
        raise ValueError('positive shelter inputs required')
    days = people*hours/24
    # 100 Pa starting CO2 partial pressure, 400 Pa comparison point.
    return dict(oxygen_kg=days*O2, capture_kg=days*CO2,
                condensate_kg=days*2, heat_kWh=people*hours*.12,
                unfiltered_to_400Pa_min=300*volume/(188.9*T)/(people*CO2)*1440)


def reserve(recovery=.95, cycles=100, days=90):
    """Trial external lock cycles and one full isolated sector refill."""
    if not 0 <= recovery <= 1 or min(cycles,days) < 0:
        raise ValueError('invalid recovery budget')
    air = inventory()
    rho = air['dry_kg']/air['volume_m3']
    lock = rho*18*cycles*(1-recovery)
    leak = air['annual_dry_kg_at_001']*days/365
    sector = rho*1000
    total = lock+leak+sector
    return dict(lock_kg=lock, leak_kg=leak, sector_kg=sector, dry_kg=total,
                nitrogen_kg=N2_SHARE*total, oxygen_kg=O2_SHARE*total)


def study():
    # Keep route endpoints distinct from the independent 120 m3 fixtures.
    return dict(reserves={str(r):reserve(r/100) for r in (0,95,99)},
                sites=M['REFUGES']+['Medical','Engineering'],
                unresolved=M['assess']()['unserved'],
                inventory={str(r): inventory(r/100) for r in (80,90,100)},
                humidity={str(h): inventory(1,h/100) for h in (35,45,55)},
                loads={str(n): demand(n) for n in (48,78,102,112,150)},
                losses={name:{str(d):breach(v,d) for d in (10,50,100,300)}
                        for name,v in [('Lock · 18 m³',18),('Refuge · 120 m³',120),
                                       ('Sector trial · 1,000 m³',1000),
                                       ('Observatory · gross',V['V'])]},
                refuge={str(n):{str(h):shelter(n,h) for h in (6,24,72)}
                        for n in (6,12,24)})


def render(data):
    return """<!doctype html><html lang=en><meta charset=utf-8>
<meta name=viewport content="width=device-width,initial-scale=1">
<title>Orion | Atmosphere ledger</title>
<style>
*{box-sizing:border-box}body{background:#091a28;color:#e5f3f4;max-width:1080px;margin:auto;padding:3vw;font:16px/1.55 system-ui}
main{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(380px,100%),1fr));gap:1rem}
section{border:1px solid #315163;background:#102737;border-radius:15px;padding:1.2rem}
small,h2{color:#83e0ce}h1,h2{line-height:1.17;margin:.6em 0}p{color:#b4cad6}label{display:inline-block;margin:0 10px 8px 0}
select{font:inherit;background:#203e50;color:white;padding:.4em;border:1px solid #567484;border-radius:6px}
b{color:#ffce90;font-size:1.3em}div{border-top:1px solid #315163;margin-top:1em;padding-top:.7em}
</style><small>ORION　 /　 L1　 •　 ENGINEERING STUDY 9N</small>
<h1>How Orion breathes</h1><p>Four independent sizing trials · 101.3 kPa · 22 °C · no installed capacity implied</p>
<main>
<section><h2>01　First fill</h2><label>Free volume % <select id=f></select></label>
<div id=air></div><p>Observatory only, 45% RH. The outside room program is incomplete. Uniform displacement is a sensitivity test.</p></section>
<section><h2>02　Daily processing</h2><label>People <select id=n></select></label>
<label>Rating basis <select id=basis><option>48</option><option selected>78</option></select></label><div id=load></div><p>Compare against 140% of the selected population baseline. No crop credit. A negative margin means a shortfall.</p></section>
<section><h2>03　Loss to vacuum</h2><label>Volume <select id=v></select></label><label>Hole Ø mm <select id=d></select></label>
<div id=leak></div><p>Times to 90% of starting pressure under two thermal assumptions. No isolation, crack growth or local jet model. Never use as evacuation time.</p></section>
<section><h2>04　Isolated shelter</h2><label>People <select id=s></select></label><label>Hours <select id=h></select></label>
<div id=hold></div><p>120 m³ test cell. The unfiltered comparison assumes perfect mixing. Stored gas alone cannot guarantee endurance.</p></section>
</main><p id=sites></p>
<script>
const data=DATA, el=id=>document.getElementById(id), val=id=>el(id).value;
function menu(id,obj,start){for(const k of Object.keys(obj))el(id).add(new Option(k,k));el(id).value=start}
menu('f',data.inventory,100);menu('n',data.loads,78);menu('v',data.losses,Object.keys(data.losses)[1]);
menu('d',Object.values(data.losses)[0],100);menu('s',data.refuge,12);menu('h',data.refuge[12],24);
const num=x=>x.toLocaleString('en-US',{maximumFractionDigits:2});
function time(x){return x>86400?num(x/86400)+' days':x>3600?num(x/3600)+' h':x>60?num(x/60)+' min':num(x)+' s'}
function show(){
 const a=data.inventory[val('f')],b=data.loads[val('n')],c=data.losses[val('v')][val('d')],r=data.refuge[val('s')][val('h')];
 el('air').innerHTML='<b>'+num(a.dry_kg/1000)+' t dry gas</b><br>'+num(a.nitrogen_kg/1000)+' t nitrogen · '+num(a.oxygen_kg/1000)+' t oxygen<br>'+num(a.vapour_kg/1000)+' t water vapour';
 el('load').innerHTML='<b>'+num(b.oxygen_kg_day)+' kg O₂/day</b><br>'+num(b.capture_kg_day)+' kg CO₂/day to remove<br>'+num(val('basis')==='48'?b.margin_48_kg_day:b.margin_kg_day)+' kg/day oxygen margin';
 el('leak').innerHTML='<b>'+time(c.adiabatic_s)+' adiabatic</b><br>'+time(c.isothermal_s)+' isothermal · '+num(c.initial_kg_s)+' kg/s initially<br>'+num(c.refill_warm_kg)+' kg warm-case makeup';
 el('hold').innerHTML='<b>'+num(r.oxygen_kg)+' kg O₂</b><br>'+num(r.capture_kg)+' kg CO₂ capture · '+num(r.heat_kWh)+' kWh heat<br>'+num(r.unfiltered_to_400Pa_min)+' min from 100 to 400 Pa CO₂ without removal';
 el('sites').textContent='9M candidate sites · '+data.sites.join(' / ')+'. Unresolved access · '+data.unresolved.join(' / ')+'.';
}
document.onchange=show;show()</script></html>""".replace('DATA',json.dumps(data))


if __name__ == '__main__':
    data = study()
    OUT.write_text(json.dumps(data,indent=2)+'\n')
    VIEW.write_text(render(data))
