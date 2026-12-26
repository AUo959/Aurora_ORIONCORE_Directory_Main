"""9K. Station stop screening and bounded freight reservations."""
import json
import runpy
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
J=runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__MODULAR_MERIDIAN__v1.0__2026-12-18.py'))
D=J['G']['E']['D']
C=D['C']
OUT=ROOT/'catalog/ORION__RESULTS__MERIDIAN_NETWORK__v1.0__2026-12-18.json'
VIEW=ROOT/'docs/ORION__MODEL__MERIDIAN_NETWORK__v1.0__2026-12-18.html'
STOPS={'Station command':'Walk','Operations':'Walk','Medical':'Reserve accessible berth',
       'Research labs':'Walk','Engineering':'Tool delivery study','Core threshold':'Walk to controlled gate',
       'MCP crew lock':'Study reception interchange','Observatory deck':'Keep pedestrian access',
       'Walking floor':'Study exterior reception'}
LOADS={'Instrument':60,'Tools':90,'Provisions':120}


def links(closed=(), access=()):
    graph=C['network'](closed=closed,access=access)
    # 7-series crew strip midpoint at x = −15 m. Add a midpoint destination.
    if 'walk' not in closed and 'Hub' not in closed and 'Research labs' not in closed:
        graph['Research labs']=[('Hub',15,'walk',15)]
        graph['Hub'].append(('Research labs',15,'walk',15))
    return {k:(path['seconds'] if (path:=C['route'](graph,'Hub',k)) else None)
            for k in STOPS}


def reserve(load,start,deadline,*,checked=False,lanes=2,reset=60,unexpected=None):
    if any(type(x)!=int or x<0 for x in (start,deadline,reset)) or deadline<start:
        raise ValueError('invalid interval')
    if load not in LOADS or checked is not True or lanes!=2:
        return dict(status='ineligible')
    end=start+2*D['BASE']+LOADS[load]+reset
    if end>deadline:
        return dict(status='defer',short=end-deadline)
    result=dict(status='booked',start=start,end=end,slack=deadline-end)
    if unexpected is not None:
        if type(unexpected)!=int or unexpected<start:
            raise ValueError('call before reservation')
        # Sixteen inward passengers at the wheel. The second car returns there after reset.
        free=[unexpected,max(end,unexpected)]
        arrivals=[]
        for _ in range(3):
            i=free.index(min(free))
            arrivals.append(free[i]+D['BASE'])
            free[i]+=2*D['BASE']
        baseline=C['dispatch'](16,2)[-1]['hub']
        result.update(last_delay=max(arrivals)-unexpected-baseline,
                      second_delay=arrivals[1]-unexpected-D['BASE'])
    return result


def study():
    grants=('deck','floor','bay')
    return dict(stops=STOPS,restricted=links(),trial=links(access=grants),
                cargo=links(('service',),grants),backup=links(('crew tube',),grants),
                spokes={n:C['route'](C['network'](),n,'Hub')['seconds'] for n in C['RING']},
                floor_reception=J['journey']()[-1]['seconds'],
                freight={k:{str(gap):reserve(k,0,gap,checked=True,unexpected=30)
                         for gap in (480,600,630,660,900)} for k in LOADS})


def render(data):
    return """<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width">
<title>9K · Meridian</title><style>body{background:#0c2135;color:#e5eff8;font:17px system-ui;margin:4% auto;width:94%;max-width:950px}
h1,h2,strong{color:#77e4ce}td,th{padding:.6em;text-align:left;border-bottom:1px solid #41586a}select{background:#193953;color:white;padding:.6em}section{overflow:auto}</style>
ORION / 9K · CONDITIONAL ROUTES<h1>Where should Meridian stop?</h1>
<label>Access <select id="mode"><option value="trial">Design trial<option value="restricted">Restricted<option value="cargo">Cargo isolation<option value="backup">Crew tube closed</select></label>
<section><table><thead><tr><th>From fixed hub<th>Existing study route<th>Recommendation</thead><tbody id="rows"></tbody></table></section>
<p>Seconds include modeled gates and any lift travel. Proposed stations remain unbuilt.</p>
<h2>One freight cycle</h2><select id="loadType" aria-label="Load"></select>
<select id="gap" aria-label="Window in seconds"></select><p id="answer"></p>
<small>Assumes two available cars and released cargo. Delay test adds a surprise 16-person watch call 30 seconds after dispatch.</small>
<script>const data="""+json.dumps(data)+""";
for(const k in data.freight)loadType.add(new Option(k,k));
for(const k in data.freight.Tools)gap.add(new Option(k+' seconds',k));
function draw(){rows.replaceChildren();for(const [k,v] of Object.entries(data.stops)){
const tr=rows.insertRow(),s=data[mode.value][k];for(const x of [k,s==null?'Unavailable':s+' s',v])tr.insertCell().textContent=x}
const r=data.freight[loadType.value][gap.value];
answer.textContent=r.status==='defer'?'Defer · short by '+r.short+' s':'Booked · '+r.slack+' s spare. Surprise call delays second batch by '+r.second_delay+' s and final batch by '+r.last_delay+' s.'}
gap.value='630';mode.onchange=loadType.onchange=gap.onchange=draw;draw()</script>"""


if __name__=='__main__':
    data=study()
    OUT.write_text(json.dumps(data,indent=2)+'\n')
    VIEW.write_text(render(data)+'\n')
