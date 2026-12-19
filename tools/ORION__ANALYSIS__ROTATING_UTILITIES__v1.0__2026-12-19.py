"""9Q | Rotating utility screening. kW, kWh, SI geometry. No dispatch."""
import json
import math
import runpy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
P = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__ENVIRONMENTAL_CONTINUITY__v1.0__2026-12-19.py'))
K = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__MERIDIAN_NETWORK__v1.0__2026-12-18.py'))
H = K['J']['I']['H']
G = H['G']
R = G['E']['R']
SIGMA = P['Q']['P']['SIGMA']
OUT = ROOT/'catalog/ORION__RESULTS__ROTATING_UTILITIES__v1.0__2026-12-19.json'
VIEW = ROOT/'docs/ORION__MODEL__ROTATING_UTILITIES__v1.0__2026-12-19.html'
FAULTS = {
    'Normal': (), 'A offline': ('A',), 'B offline': ('B',),
    'Half radiator lost': ('half',), 'A and half radiator': ('A','half'),
    'Both feeds lost': ('A','B'), 'Both data links lost': ('net',),
    'Bearing fault': ('bearing',), 'W0 room lost': ('room',),
    'Cooling header lost': ('header',)
}


def geometry():
    w = H['W']
    return dict(radius_m=R, period_s=math.tau/w, rim_m_s=w*R,
                face_m_s=w*9.25, radial_gap_m=H['R']-G['RAD']-10,
                table_gap_m=K['J']['I']['geometry'](K['J']['I']['OFFSET'])['ring_gap'],
                annulus_m2=math.pi*(9.8**2-8.7**2),
                rim_m2=math.tau*R*8, imbalance_N_per_t=1000*w*w*R,
                spin_MJ_per_t=.5*1000*(w*R)**2/1e6)


def case(load, fault, temp=300, efficiency=.96, absorbed=80):
    if (fault not in FAULTS or not 0 < efficiency <= 1 or load <= 0
            or temp <= 0 or absorbed < 0):
        raise ValueError('invalid trial')
    flags = FAULTS[fault]
    bearing = 'bearing' not in flags
    feeds = [k for k in 'AB' if k not in flags and bearing]
    data = len(feeds) if 'net' not in flags else 0
    # A and B each rated for 600 kW delivered. No battery credit beyond sizing.
    delivered = min(load,len(feeds)*600)
    loss = delivered*(1/efficiency-1)
    deficit = load-delivered
    flux = max(0,.9*SIGMA*temp**4-absorbed)
    fraction = 0 if 'header' in flags else .5 if 'half' in flags else 1
    area = geometry()['rim_m2']*.65*fraction
    heat = load+loss/2+60*.12
    margin = area*flux/1000-heat
    # 7Z already includes the base load. Charge transfer losses once.
    watch = P['thermal'](2,loss/1000)
    env = P['case']((60,42),'W0' if 'room' in flags else 'Normal')
    local = env['process_fit'] and env['equal_gap_L'] < 1e-7
    gate = K['C']['X']['release'](True,True,bearing,True,True)
    transfer = gate and bool(data) and not deficit and margin >= 0
    return dict(load=load,fault=fault,temp=temp,efficiency=efficiency,absorbed=absorbed,
                feeds=feeds,links=data,loss_kW=loss,missing_kW=deficit,
                storage_2h_kWh=2*deficit/(.8*.9),flux_W_m2=flux,area_m2=area,
                required_m2=1000*heat/flux if flux else None,margin_kW=margin,
                watch_margin_kW=watch['allocation_MW']*1000,
                wheel_spare=env['zones']['Wheel']['headroom'],
                transfer_eligible=transfer,
                freight=K['reserve']('Provisions',0,3600,checked=transfer)['status'],
                integrated_fit=bool(transfer and local and watch['watch_fit']))


def study():
    return dict(geometry=geometry(),
                cases=[case(p,f,t,e,q) for p in (250,500,1000) for f in FAULTS
                       for t in (280,300,320) for e in (.90,.96,.98) for q in (80,180)])


def render(data):
    return """<!doctype html><html lang=en><meta charset=utf-8>
<meta name=viewport content="width=device-width,initial-scale=1">
<title>Orion | The rotating interface</title>
<style>
body{background:#081927;color:#e4eff3;font:16px/1.5 system-ui;max-width:980px;margin:auto;padding:3vw}
small,h2{color:#8ce1ca}h1,h2{line-height:1.2}section{background:#122d40;border:1px solid #345568;padding:1rem;border-radius:16px;margin:14px 0}
label{display:inline-block;margin:5px 12px 5px 0;max-width:100%}select{background:#13374b;color:white;display:block;padding:.4rem;max-width:100%;font:inherit;border:1px solid #638897;border-radius:5px}
p{color:#c0d7e3}strong{color:#ffcb83}svg{width:100%;font:bold 17px system-ui;fill:#eef7fb}output{display:block;margin:12px 0}
</style><small>ORION L1　 /　 9Q　 •　 INTERFACE STUDY</small>
<h1>Keeping the wheel supplied</h1><p>60 on the wheel · 42 fixed · 2 rpm · two proposed 600 kW paths</p>
<section>
<label>Wheel kW<select id=load></select></label><label>Condition<select id=fault></select></label>
<label>Panel K<select id=temp></select></label><label>Efficiency<select id=efficiency></select></label>
<label>Absorbed W/m²<select id=absorbed></select></label>
<svg viewBox="0 0 680 210" role=img aria-label="Topology of fixed trunk, end couplers and wheel cooling">
<rect x="84" y="10" width="512" height="46" rx="10" id="rim"/>
<text x="340" y="40" text-anchor="middle">Wheel · local heat rejection</text>
<path d="M170 56V155M510 56V155" stroke="#72899a" stroke-width="5"/>
<rect id="A" x="89" y="78" width="162" height="54" rx="9"/><rect id="B" x="429" y="78" width="162" height="54" rx="9"/>
<text x="170" y="111" text-anchor="middle">A · aft</text><text x="510" y="111" text-anchor="middle">B · forward</text>
<rect x="15" y="155" width="650" height="45" fill="#365671" rx="9"/><text x="340" y="184" text-anchor="middle">Fixed backbone</text></svg>
<small>Schematic only · green indicates available power or adequate cooling · red indicates a shortfall</small>
<output id=status aria-live=polite></output></section>
<section><h2>Thermal balance</h2><output id=heat></output>
<p>65% of the outer band available before faults. The required area uses the full selected demand even during power loss. Higher panel temperature requires an independently checked heat source or heat pump.</p></section>
<section><h2>Continuity and Meridian</h2><output id=ops></output>
<p>Storage is a two-hour sizing requirement without installed capacity credit. Transfer eligibility assumes all other checks pass. A trial slot is not a journey. No actual crew movements or watch decisions.</p></section>
<script>
const rows=DATA, el=id=>document.getElementById(id),num=x=>x.toLocaleString('en-US',{maximumFractionDigits:1});
const keys=['load','fault','temp','efficiency','absorbed'];
for(const k of keys){for(const x of new Set(rows.map(r=>r[k])))el(k).add(new Option(k==='efficiency'?num(100*x)+'%':x,x));el(k).value=({load:500,fault:'Normal',temp:300,efficiency:.96,absorbed:80})[k]}
function update(){
 const a=rows.find(r=>keys.every(k=>String(r[k])===el(k).value));
 for(const k of ['A','B','rim'])el(k).setAttribute('fill',(k==='rim'?a.margin_kW>=0:a.feeds.includes(k))?'#197560':'#953e46');
 el('status').innerHTML='<strong>'+(a.integrated_fit?'Conditional fit':'Unresolved shortfall or hold')+'</strong><br>'+num(a.loss_kW)+' kW transfer loss · '+num(a.missing_kW)+' kW unmet · '+num(a.watch_margin_kW)+' kW watch allocation margin';
 el('heat').textContent=num(a.margin_kW)+' kW margin · '+num(a.required_m2)+' m² required · '+num(a.area_m2)+' m² available';
 el('ops').textContent=a.links+' data links · '+num(a.storage_2h_kWh)+' kWh storage needed · '+a.wheel_spare+' spare processing places before utility faults · provisions trial '+a.freight;
}
document.onchange=update;update()</script></html>""".replace('DATA',json.dumps(data['cases']))


if __name__ == '__main__':
    data = study()
    OUT.write_text(json.dumps(data,indent=2)+'\n')
    VIEW.write_text(render(data))
