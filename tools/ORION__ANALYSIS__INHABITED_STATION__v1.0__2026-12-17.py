"""9B. Read-only watch and shared-space history on the protected 9A day."""
import json
import runpy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
A = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__LIVING_RESEARCH_STATION__v1.0__2026-12-17.py'))
B, C = A['B'], A['C']
OUT = ROOT/'catalog/ORION__RESULTS__INHABITED_STATION__v1.0__2026-12-17.json'
VIEW = ROOT/'docs/ORION__MODEL__INHABITED_STATION__v1.0__2026-12-17.html'
TRIP = C['CROSS'] + C['APPROACH']
BRIEF = B['BRIEF']
CASES = {'Advance departure':{}, 'At shift change':dict(lead=0),
         'Queue 17 min':dict(delay=17), 'Queue 21 min':dict(delay=21),
         'No acceptance':dict(accept=None), 'No release':dict(release=None),
         'No qualification':dict(qualified=False), 'Closed route':dict(open_route=False)}


def relief(due, incoming, *, lead=22, delay=0, accept=True, release=True,
           qualified=True, open_route=True):
    if any(type(x)!=int or x<0 for x in (lead,delay)) or lead>22:
        raise ValueError('outside trial')
    depart = due-lead
    arrival = depart+delay+TRIP if open_route is True else None
    end = max(due,arrival+BRIEF) if arrival is not None else None
    reason = 'confirmed'
    if arrival is None:
        reason = 'route unavailable'
    elif qualified is not True:
        reason = 'qualification missing'
    elif end>due+A['inputs']()[0]['cover']:
        reason = 'overlap exhausted'
    elif accept is not True or release is not True:
        reason = 'bilateral confirmation missing'
    return dict(due=due,incoming=incoming,depart=depart if arrival else None,
                arrive=arrival,transfer=end if reason=='confirmed' else None,reason=reason)


def build(day, **change):
    first = day['observation']
    handoffs = [dict(due=360,incoming='Alpha',transfer=first['transfer'],
                     arrive=first['arrival'],reason=first['relief'])]
    for due,shift in ((840,'Bravo'),(1320,'Charlie'),(1560,'Delta')):
        handoffs.append(relief(due,shift,**(change if due==840 else {})))
    duty = 'Delta'
    cover = A['inputs']()[0]['cover']
    spans = []
    start = 120
    for h in handoffs:
        if duty is None:
            h.update(transfer=None,reason='no confirmed incumbent')
            continue
        stop = h['transfer'] or h['due']+cover
        spans.append([start,min(stop,1560),duty])
        start = stop
        if h['transfer'] is None:
            duty = None
        else:
            h['return_to_transfer'] = stop+TRIP
            duty = h['incoming']
    if start<1560:
        spans.append([start,1560,None])
    return dict(handoffs=handoffs,spans=spans,
                unknown=sum(b-a for a,b,s in spans if s is None))


def observe(book, minute):
    if type(minute)!=int or not 120<=minute<1560:
        raise ValueError('outside station day')
    watch = next(s for a,b,s in book['spans'] if a<=minute<b)
    movement = []
    for h in book['handoffs']:
        if h.get('depart') is not None and h['depart']<=minute<h['arrive']:
            movement.append(h['incoming']+' approaching')
        if h['transfer'] is not None and h['transfer']<=minute<h['return_to_transfer']:
            movement.append('outgoing returning')
    return dict(movement=movement,post=watch,shared=[x['activity'] for x in book['shared'] if x['hour']==minute//60],
                research=next((k for a,b,k in book['blocks'] if a<=minute<b),None))


def study():
    day = A['day']()
    _,life,_,_ = A['inputs']()
    # Only aggregate potential windows. Never export individual off-watch choices.
    free = [sum(p['hours'][i]['activity'] in ('personal','recreation')
                for p in life['state'].values()) for i in range(24)]
    # Reserve 15 minutes each way around a full exercise hour.
    windows = {}
    for h in range(3,25):
        eligible = sum(all(p['hours'][i]['activity'] in ('personal','recreation')
                           for i in range(h-3,h)) for p in life['state'].values())
        if eligible:
            windows[str(h)] = min(4,eligible)
    return dict(exercise=windows,cases={k:build(day,**v) for k,v in CASES.items()},free=free,
                shared=day['shared'],blocks=day['research']['blocks'],trip=TRIP,brief=BRIEF)


def render(data):
    return """<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width">
<title>9B · Orion watch</title><style>body{background:#102337;color:#eef6ff;font:18px system-ui;margin:6% auto;width:92%;max-width:920px}
h1,select,strong{color:#73e2cf}select{background:#183450;padding:.5em}input{width:100%}td,th{padding:.6em;border-bottom:1px solid #456;text-align:left}section{overflow:auto}</style>
ORION / 9B · OFFLINE COVERAGE TRIAL<h1>Who holds the Observatory watch?</h1>
<label>14:00 relief <select id="mode"></select></label><p id="total"></p>
<label>Station minute <input type=range id="clock" min=120 max=1559 value=857></label>
<h2 id="post"></h2><p id="activity"></p>
<section><table><thead><tr><th>Due<th>Incoming<th>Arrival<th>Relief<th>Reason</thead><tbody id="rows"></tbody></table></section>
<p>Retrospective fixture. The slider reads a completed record. Unknown means coverage cannot be verified. Personal whereabouts are withheld. The final row is the next day boundary.</p>
<script>const data="""+json.dumps(data)+""";
const time=m=>m==null?'—':String(Math.floor(m/60)%24).padStart(2,'0')+':'+String(m%60).padStart(2,'0');
for(const k of Object.keys(data.cases))mode.add(new Option(k,k));
function draw(){const c=data.cases[mode.value],m=+clock.value,h=Math.floor(m/60);
post.textContent=time(m)+' · '+(c.spans.find(([a,b])=>a<=m&&m<b)[2]??'Unverified');
total.textContent=c.unknown+' minutes without verified coverage';
activity.textContent=[...c.handoffs.filter(x=>x.depart!=null&&x.depart<=m&&m<x.arrive).map(x=>x.incoming+' approaching'),...c.handoffs.filter(x=>x.transfer!=null&&x.transfer<=m&&m<x.return_to_transfer).map(x=>'outgoing returning'),data.blocks.find(([a,b])=>a<=m&&m<b)?.[2],...data.shared.filter(x=>x.hour===h).map(x=>x.room+' · '+x.activity)].filter(Boolean).join(' / ')||'No additional shared entry';
rows.replaceChildren();for(const x of c.handoffs){const tr=rows.insertRow();for(const v of [time(x.due),x.incoming,time(x.arrive),time(x.transfer),x.reason])tr.insertCell().textContent=v}}
mode.onchange=clock.oninput=draw;draw()</script>"""


if __name__=='__main__':
    data=study()
    OUT.write_text(json.dumps(data,indent=2)+'\n')
    VIEW.write_text(render(data)+'\n')
