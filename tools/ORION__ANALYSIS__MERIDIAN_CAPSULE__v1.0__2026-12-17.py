"""9F. Meridian dimensional and resource screens, no hardware qualification."""
import json
import math
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
E = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__MERIDIAN_RESCUE__v1.0__2026-12-17.py'))
CONS = json.loads((ROOT/'catalog/crew_life_model.json').read_text())['consumables']
OUT = ROOT/'catalog/ORION__RESULTS__MERIDIAN_CAPSULE__v1.0__2026-12-17.json'
VIEW = ROOT/'docs/ORION__MODEL__MERIDIAN_CAPSULE__v1.0__2026-12-17.html'
MODES = {'Passenger':6,'Medical':3,'Rescue':8}


def budget(n, factor=1):
    # Independently usable capacities after isolation, hypothetical.
    rates = dict(oxygen=.42/(n*factor*CONS['o2_kg_per_awake_hour']),
                 scrubber=.48/(n*factor*CONS['co2_kg_per_awake_hour']),
                 battery=1.2/.6,thermal=2/(.6+.12*n*factor))
    return {k:round(3600*v,1) for k,v in rates.items()}


def study():
    worst = E['trial'](paired=True,jam=True,retry=True,fraction=1)['finish']
    modes = {}
    for mode,n in MODES.items():
        modes[mode] = {}
        for label,factor in [('Nominal',1),('Elevated',1.5)]:
            rates = budget(n,factor)
            modes[mode][label] = dict(seconds=rates,limiting=min(rates,key=rates.get),
                                      margin=round(min(rates.values())-worst,1))
    return dict(modes=modes,reference=worst,
                width=2*math.sqrt(1.5**2-1**2),aisle=2.2-2*.6,
                diagonal=math.hypot(.8,1),axial_gap=2-1.6,
                drive_N_per_tonne=1000*(E['W']**2*E['R']+.5),
                brake_kwh_per_tonne=500*E['W']**2*(E['R']**2-4)/3600000)


def render(data):
    return """<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width">
<title>Meridian • cabin study</title><style>body{background:#0c2032;color:#eaf5ff;font:17px system-ui;max-width:900px;margin:4% auto;width:92%}
h1,select,strong{color:#7ce6cd}select{padding:9px;background:#17354d}svg{width:100%}small{color:#b6d0e1}td{padding:7px}</style>
ORION / MERIDIAN · CONCEPT 9F<h1>Cabin arrangement</h1>
<select id="mode" aria-label="Cabin"></select> <select id="loadCase" aria-label="Loads"><option>Nominal<option>Elevated</select>
<svg viewBox="0 0 820 390" fill="none" stroke="#7ce6cd" stroke-width="2">
<rect x="34" y="60" width="380" height="320" rx="36"/><rect x="44" y="110" width="360" height="220" stroke-dasharray="5 6"/>
<path d="M34 155V285M414 155V285" stroke="#ffc369" stroke-width="10"/>
<circle cx="632" cy="220" r="160"/><circle cx="632" cy="220" r="150"/>
<path d="M521 320H743"/><rect x="567" y="155" width="130" height="130" stroke="#ffc369"/>
<rect x="592" y="170" width="80" height="100" stroke-dasharray="5 4"/>
<g stroke="none" fill="white" font-size="17"><text x="35" y="32">Plan · 3.6 m clear length</text><text x="495" y="32">End view · 3.2 m outside</text></g>
<g id="seats"/></svg>
<p id="description"></p><strong id="summary"></strong><table id="limits"></table>
<small>Gold marks proposed transfer openings. The dashed box in the end view is the occupied stretcher envelope. Recovery reference 31 m 44 s. Invented usable capacities for comparison only. No leak, fire or loss of containment modeled.</small>
<script>const data="""+json.dumps(data)+""";
for(const k of Object.keys(data.modes))mode.add(new Option(k,k));
function draw(){
let m=mode.value,r=data.modes[m][loadCase.value],n=m==='Passenger'?3:m==='Medical'?1:4;
seats.replaceChildren();
function box(x,y,w,h,color){let a=document.createElementNS('http://www.w3.org/2000/svg','rect');
for(let [k,v] of Object.entries({x,y,width:w,height:h,rx:8,fill:color}))a.setAttribute(k,v);seats.append(a)}
for(let i=0;i<n;i++)for(let y of [110,270])box(44+(i+.5)*360/n-30,y,60,60,'#23556d');
if(n===1)box(119,180,210,80,'#ba823b');
description.textContent=['','One stretcher and two attendants. Straight transfer only.','','Six restrained places.','Six survivors and two responders. Separate rescue vehicle.'][n];
summary.textContent='First limit: '+r.limiting+' · '+(r.margin/60).toFixed(1)+' min beyond reference';
limits.replaceChildren();for(const [k,v] of Object.entries(r.seconds)){let row=limits.insertRow();row.insertCell().textContent=k;row.insertCell().textContent=(v/60).toFixed(1)+' min'}}
mode.onchange=loadCase.onchange=draw;draw()</script>"""


if __name__=='__main__':
    data=study()
    OUT.write_text(json.dumps(data,indent=2)+'\n')
    VIEW.write_text(render(data)+'\n')
