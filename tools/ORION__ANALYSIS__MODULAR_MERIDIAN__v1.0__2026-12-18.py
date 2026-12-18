"""9J. One-way capsule custody and geometric exclusion study."""
import math
import json
import runpy
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
I=runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__MERIDIAN_SIDINGS__v1.0__2026-12-18.py'))
G=I['H']['G']
OUT=ROOT/'catalog/ORION__RESULTS__MODULAR_MERIDIAN__v1.0__2026-12-18.json'
VIEW=ROOT/'docs/ORION__MODEL__MODULAR_MERIDIAN__v1.0__2026-12-18.html'
R=I['H']['R']
START=math.asin(R/66)
END=math.asin(54/60)
JOIN=90-66*math.cos(START)
BOUND=math.hypot(G['RAD'],I['HALF'])
MODES={'Existing layout':dict(bypass=False),'Exterior trial':{},
       'Capture unavailable':dict(fail='ring'),'Table fault':dict(fail='table'),
       'Backbone fault':dict(fail='rail'),'Arc fault':dict(fail='arc'),
       'Reception fault':dict(fail='port'),'Seal unknown':dict(seal=None)}


def geometry():
    return dict(tube_margin=3-2*G['SHELL'],lane_margin=2-2*G['SHELL'],
                shell_margin=66-60-BOUND,table_margin=I['geometry'](I['OFFSET'])['ring_gap'],
                straight=JOIN-I['OFFSET'],arc=66*(END-START),
                join=[JOIN,-R],landing=[90-66*math.cos(END),-66*math.sin(END)])


def journey(*,bypass=True,fail=None,seal=True):
    if fail not in (None,'ring','table','rail','arc','port'):
        raise ValueError('unknown fault')
    log=[]
    holder='spoke'
    t=0
    def record(action):
        log.append(dict(seconds=t,carrier=holder,action=action))
    record('Cabin M1 sealed at wheel landing')
    if bypass is not True:
        record('No clear through route')
        return log
    for next_car,seconds in [('ring',math.ceil(G['check'](R,0)['travel'])),
                             ('table',I['RAMP']),('rail',20),
                             ('arc',math.ceil(geometry()['straight'])+2),
                             ('port',math.ceil(geometry()['arc'])+2)]:
        t+=seconds
        record('Stopped relative to '+next_car)
        t+=20
        if next_car==fail:
            record('Hold on original support')
            return log
        record('Dual capture with '+next_car)
        holder=next_car
        record('Original support released')
    t+=30
    record('Door enabled' if G['E']['D']['C']['X']['release'](True,True,True,seal,True) else 'Sealed hold')
    return log


def study():
    return dict(geometry=geometry(),cases={k:journey(**v) for k,v in MODES.items()})


def render(data):
    return """<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width">
<title>Meridian · 9J</title><style>body{background:#0a1d30;color:#e6f4ff;font:17px system-ui;max-width:900px;margin:4% auto;width:92%}
select,h1,strong{color:#72e7cd}select{padding:9px;background:#17354e}svg{width:100%}td{padding:6px;border-bottom:1px solid #385574}</style>
ORION / 9J · CONCEPT STUDY<h1>One cabin, five handoffs</h1>
<select id="trial" aria-label="Trial"></select>
<svg viewBox="-20 -20 193 110" font-size="4" fill="#edf5ff">
<circle cx="90" cy="0" r="60" fill="#183650" stroke="#637b9a"/>
<path d="M0 67V13H25.292 A66 66 0 0 0 61.23 59.4" fill="none" stroke="#72e7cd" stroke-width="1.6"/>
<path d="M0 -12V0H30" stroke="#70889c" fill="none" stroke-width="3"/>
<path d="M68 54H112" stroke="#ffc573"/><text x="65" y="12">Observatory</text>
<text x="68" y="51">Walking floor</text><text x="3" y="71">Wheel landing</text>
<text x="3" y="9">Hub</text><text x="49" y="68">Proposed reception</text>
<text x="5" y="37">Spoke</text></svg>
<p>Section at landing alignment. Ring rotation is out of plane. The proposed route ends outside the shell.</p>
<strong id="outcome"></strong><table><tbody id="rows"></tbody></table>
<script>const data="""+json.dumps(data['cases'])+""";
for(const k of Object.keys(data))trial.add(new Option(k,k));
function draw(){rows.replaceChildren();const r=data[trial.value];for(const e of r){
let tr=rows.insertRow();for(const v of [e.seconds+' s',e.carrier,e.action])tr.insertCell().textContent=v}
outcome.textContent=r.at(-1).action+' · '+r.at(-1).seconds+' seconds'}
trial.value='Exterior trial';trial.onchange=draw;draw()</script>"""


if __name__=='__main__':
    data=study()
    OUT.write_text(json.dumps(data,indent=2)+'\n')
    VIEW.write_text(render(data)+'\n')
