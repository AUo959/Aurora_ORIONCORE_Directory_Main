"""9I. Exclusive axial withdrawal with an explicit ring release."""
import json
import math
from pathlib import Path
import runpy

ROOT=Path(__file__).resolve().parents[1]
H=runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__ANNULAR_TRANSFER__v1.0__2026-12-17.py'))
OUT=ROOT/'catalog/ORION__RESULTS__MERIDIAN_SIDINGS__v1.0__2026-12-18.json'
VIEW=ROOT/'docs/ORION__MODEL__MERIDIAN_SIDINGS__v1.0__2026-12-18.html'
HALF=H['G']['HALF']
OFFSET=5.2
RAMP=15
CASES={'Ordinary':(30,30,{}),'One second late':(46,30,{}),
       'Long boarding':(120,30,{}),'Medical hold':(None,30,{}),
       'Maintenance hold B':(30,None,{}),'Switch jam':(120,30,dict(jam=True)),
       'No exit confirmation':(120,30,dict(exit_ok=False)),
       'Busy return':(80,30,dict(clear=35))}


def geometry(offset):
    return dict(ring_gap=round(offset-2*HALF,3),old_lobby=round(6-offset-HALF,3),
                new_lobby=round(8.4-offset-HALF,3),outer=offset+HALF,
                radial_gap=H['R']-H['G']['RAD']-10)


def slot(earliest):
    return RAMP+H['P']*math.ceil((earliest-RAMP)/H['P'])


def simulate(a,b,*,move=20,clear=10,jam=False,exit_ok=True):
    if min(move,clear)<=0 or any(v is not None and v<0 for v in (a,b)):
        raise ValueError('invalid interval')
    paired=H['exchange'](a,b)['ends']
    fixed=H['exchange'](a,b,policy='split')['ends']
    # Keep the earlier car in its original docking position. Equal slots need no switch.
    if fixed[0]==fixed[1]:
        return dict(paired=paired,split=fixed,ends=paired,state='paired',pocket=None)
    slow=0 if a is None or (b is not None and a>b) else 1
    fast=1-slow
    end=fixed[fast]
    # Fast car remains stationary until the siding clears and retracts.
    end=slot(max(end,2*RAMP+move))
    result=dict(paired=paired,split=fixed,ends=[None,None],pocket=slow,
                parked=RAMP+move,state='switch blocked')
    if jam is not False:
        result['parked']=None
        return result
    result['ends'][fast]=end
    if exit_ok is not True:
        return dict(result,state='exit unverified')
    release=end+clear
    result.update(release=release,state='parked')
    dwell=(a,b)[slow]
    if dwell is not None:
        start=max(release,RAMP+move+dwell)
        result.update(return_start=start,state='independent')
        result['ends'][slow]=slot(start+move+RAMP)
    return result


def study():
    return dict(geometry=geometry(OFFSET),cases={k:simulate(a,b,**opts)
                for k,(a,b,opts) in CASES.items()},
                sweep=[simulate(t,30)['ends'] for t in range(181)])


def render(data):
    return """<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width">
<title>Meridian · 9I</title><style>body{background:#0b1d30;color:#e7f4ff;font:17px system-ui;margin:5% auto;width:92%;max-width:880px}
h1,strong{color:#6de6ce}select{padding:10px;background:#18344b;color:white}
td,th{padding:.7em;border-bottom:1px solid #375676;text-align:left}svg{width:100%}p{line-height:1.5}</style>
ORION / 9I · TRANSFER STUDY<h1>Can the other car leave?</h1>
<select id="trial" aria-label="Boarding case"></select>
<svg viewBox="0 0 820 245" fill="#dceeff" font-size="15">
<text x="15" y="25">Axial section · either landing, mirrored on the opposite side</text>
<rect x="55" y="75" width="230" height="105" rx="12" fill="#195064"/>
<rect x="315" y="75" width="230" height="105" rx="12" fill="#26537a"/>
<rect x="590" y="75" width="214" height="105" fill="#305764"/>
<path d="M470 45V202" stroke="#ff977c" stroke-width="3" stroke-dasharray="6 4"/>
<text x="94" y="130">Ring · x = 0</text><text x="330" y="130">Pocket · 5.2 m</text>
<text x="611" y="130">New lobby · 8.4 m</text>
<text x="300" y="226" fill="#ff977c">Old lobby face · 6 m · interference</text></svg>
<strong id="state"></strong><table><thead><tr><th>Arrangement<th>A rejoins<th>B rejoins</thead><tbody id="rows"></tbody></table>
<p id="details"></p><small>Seconds from capture. A dash means no credited return. The shared track releases the second car only after verified clearance. Geometry is proposed.</small>
<script>const data="""+json.dumps(data['cases'])+""";
for(const k in data)trial.add(new Option(k,k));
function draw(){const r=data[trial.value];state.textContent=r.state;rows.replaceChildren();
for(const [name,k] of [['Paired','paired'],['Split planes','split'],['Selective siding','ends']]){
const tr=rows.insertRow();for(const v of [name,...r[k]])tr.insertCell().textContent=v??'—'}
details.textContent=r.pocket==null?'No withdrawal needed.':'Car '+('AB'[r.pocket])+' · parked '+(r.parked??'—')+' · ring released '+(r.release??'—')+' · reinsertion starts '+(r.return_start??'—')}
trial.value='Long boarding';trial.onchange=draw;draw()</script>"""


if __name__=='__main__':
    data=study()
    OUT.write_text(json.dumps(data,indent=2)+'\n')
    VIEW.write_text(render(data)+'\n')
