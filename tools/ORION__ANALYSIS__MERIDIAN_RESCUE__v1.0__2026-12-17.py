"""9E. Offline recovery budgets from confirmed arrest, in seconds."""
import json
import math
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
D = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__MERIDIAN_TRAFFIC__v1.0__2026-12-17.py'))
R = D['R']
W = math.tau*D['C']['B']['G']['rpm']/60
OUT = ROOT/'catalog/ORION__RESULTS__MERIDIAN_RESCUE__v1.0__2026-12-17.json'
VIEW = ROOT/'docs/ORION__MODEL__MERIDIAN_RESCUE__v1.0__2026-12-17.html'
CASES = {
    'No credited hardware': dict(haul=False, bypass=False),
    'Wheel retrieval': {},
    'Failed pull': dict(jam=True),
    'Failed first capture': dict(jam=True, retry=True),
    'Two loaded capsules': dict(jam=True, paired=True),
    'No standby crew': dict(jam=True, team=False),
    'No common power': dict(haul=False),
    'Structural closure': dict(structure=False),
    'Seal unverified': dict(jam=True, seal=None),
    'Delayed team': dict(jam=True, delay=900),
    'Short reserve': dict(jam=True, reserve=720),
}


def trial(*, paired=False, haul=True, bypass=True, jam=False, retry=False,
          team=True, seal=True, structure=True, delay=0, reserve=1800, fraction=.5):
    if not 0<=fraction<=1 or min(delay,reserve)<0:
        raise ValueError('invalid trial')
    distance = (R-2)*fraction
    radius = R-distance
    stranded = [t['load'] for t in D['simulate'](D['BOTH'],paired,fault='hold')['trips']
                if t['end'] is None and t['load']]
    events = []
    def add(t,what):
        events.append([t,what])
    add(0,'Arrest assumed · cabin sealed')
    add(30,'Watch alerted · spoke isolated')
    add(120,'Assessment checkpoint')
    t = 120
    recovered = 0
    if structure is True:
        if haul is True and not paired:
            t += 120
            add(t,'Pull unavailable' if jam else 'Retrieval attached')
            if jam is False:
                t += math.ceil(distance/.25)+90
                if seal is True:
                    add(t,'Cabin received at rim')
                    recovered = sum(stranded)
                else:
                    add(t,'Landing seal unverified')
        if not recovered and bypass is True and team is True:
            # Separate rescue vehicle prepares in parallel with the primary check.
            t = max(t,300+delay)
            for i,load in enumerate(stranded,1):
                add(t,f'Rescue departure {i}')
                t += math.ceil(distance/.5)+120
                if retry and i==1:
                    add(t,'Capture rejected')
                    t += 180
                if not D['C']['X']['release'](True,True,True,seal,True):
                    add(t,'Transfer inhibited')
                    break
                add(t,'Docking checks passed')
                t += 60+load*30
                add(t,'Passengers transferred')
                t += math.ceil(distance/.5)+90
                recovered += load
                add(t,f'Rim handover · {recovered} total')
    events.sort(key=lambda x:x[0])
    remaining = sum(stranded)-recovered
    if remaining:
        add(t,'Unresolved · no further credited path')
    return dict(events=events,people=sum(stranded),remaining=remaining,
                finish=None if remaining else t,margin=None if remaining else reserve-t,
                reserve=reserve,radius=round(radius,3),acceleration=round(radius*W**2,3))


def study():
    return dict(cases={k:trial(**v) for k,v in CASES.items()},
                sweep=[dict(fraction=i/20, single=trial(jam=True,fraction=i/20)['finish'],
                            paired=trial(jam=True,paired=True,fraction=i/20)['finish'])
                       for i in range(21)])


def render(data):
    return """<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width">
<title>Meridian · 9E</title><style>body{background:#0a1c30;color:#eff6ff;font:17px system-ui;max-width:830px;margin:5% auto;width:92%}
h1,select{color:#65ead0}select{background:#12334b;padding:10px;max-width:100%}li{padding:9px;border-bottom:1px solid #425974}input{width:100%}strong{color:#ffcc80}</style>
ORION / 9E · CONCEPT TEST<h1>Recovery while the wheel turns</h1>
<label>Failure trial <select id="mode"></select></label>
<p id="people"></p><strong id="outcome"></strong><ol id="events"></ol>
<h2>Distance sensitivity</h2><label>Arrest position from rim toward hub<input type=range min=0 max=20 value=10 id="distance"></label>
<p id="estimate"></p><small>Separate sweep assumes a staffed bypass, no successful pull and no capture retries. Elapsed time starts after arrest. Reserve values are hypothetical.</small>
<script>const data="""+json.dumps(data)+""";
for(const k of Object.keys(data.cases))mode.add(new Option(k,k));
function clock(t){return Math.floor(t/60)+'m '+t%60+'s'}
function draw(){const c=data.cases[mode.value];events.replaceChildren();
people.textContent=c.people+' aboard · '+c.radius+' m radius · '+c.acceleration+' m/s² outward · '+clock(c.reserve)+' trial reserve';
outcome.textContent=c.finish===null?c.remaining+' unresolved':clock(c.finish)+' to rim · '+c.margin+' s reserve margin';
for(const [t,s] of c.events){const li=document.createElement('li');li.textContent=clock(t)+' · '+s;events.append(li)}
const r=data.sweep[distance.value];estimate.textContent=Math.round(r.fraction*100)+'% inward · single '+clock(r.single)+' · paired '+clock(r.paired)}
mode.value='Failed pull';mode.onchange=distance.oninput=draw;draw()</script>"""


if __name__=='__main__':
    data=study()
    OUT.write_text(json.dumps(data,indent=2)+'\n')
    VIEW.write_text(render(data)+'\n')
