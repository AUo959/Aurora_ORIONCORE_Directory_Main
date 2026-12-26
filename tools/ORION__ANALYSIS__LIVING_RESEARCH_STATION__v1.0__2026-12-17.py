"""9A. One offline 02:00–02:00 station day, with a protected observation."""
from collections import Counter
from functools import lru_cache
from hashlib import sha256
import json
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
O = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__RESEARCH_WEEK__v1.0__2026-12-17.py'))
N, F = O['N'], O['F']
B, C, D = N['B'], N['C'], F['D']
OUT = ROOT/'catalog/ORION__RESULTS__LIVING_RESEARCH_STATION__v1.0__2026-12-17.json'
VIEW = ROOT/'docs/ORION__MODEL__LIVING_RESEARCH_STATION__v1.0__2026-12-17.html'
ROUND = O['SOURCE'].with_name('integration_roundtable.md')
CASES = {
    'Protected': {}, 'Unverified relief': dict(qualified=False), 'Interruptions': dict(policy='interrupt'),
    'No review': dict(policy='none'), 'Conflicting briefing': dict(meeting=480),
    'Cancelled briefing': dict(meeting=None), 'Stale handoff': dict(checked=False),
    'Live explanation': dict(checked=False,method='fallback'),
    'No acknowledgment': dict(accept=None), 'Collar closed': dict(collar=False),
    'Missing receipt': dict(missing=(0,)), 'Floor crossing': dict(path='cross'),
    'Late arrival': dict(delay=25), 'Screen fixture': dict(screen=True),
    'No screen acknowledgment': dict(screen=True,acknowledge=False),
    'Lounge cancellation': dict(cancel=(20,)), 'No clearance': dict(authorized=False),
}


@lru_cache(None)
def inputs():
    if 'Long-horizon conflict drift' not in ROUND.read_text():
        raise ValueError('review inherited question')
    roster = D['proposal'](C['XO'],D['FREE'])
    shifts = {p['name']:dict(roster['slots'])[p['entity_id']] for p in B['CREW']}
    life = B['LIFE']['simulate'](shifts,B['CREW'],B['CLOCK'],2,24)
    trials = O['archive']()
    booking = O['week'](trials,{})['agenda'][0]
    if booking['status']!='examined' or booking['metric']!='active_civil_wars':
        raise ValueError('agenda changed')
    return roster,life,booking,trials[booking['seed']]


def schedule(cycle, morning, policy, meeting):
    if policy not in ('bounded','interrupt','none') or meeting not in (None,480,540,600):
        raise ValueError('unknown trial')
    roster,life,booking,rows = inputs()
    start = booking['hour']*60
    end = start+120
    # Fixed archive booking. One proposer, one task per minute. No automatic overtime.
    slots = {}
    if meeting is not None:
        slots.update({t:'briefing' for t in range(meeting,meeting+30)})
    staffed = all(booking['proposer'] in B['LIFE']['on_shift_awake'](life,h-2)
                  for h in range(start//60,end//60))
    ready = (cycle.get('review_complete') is True and morning['uncovered']==0
             and staffed and cycle['review']['ready_for_review'])
    # Three ordinary research notes, one obsolete. Costs and arrivals are sensitivity inputs.
    queue, stale, read = [], 0, 0
    for t in range(start,690):
        if t in (490,525,570):
            queue.append(t!=525)
        if t in slots:
            continue
        if (ready and queue and policy!='none' and (policy=='interrupt' or t>=end)
                and (policy!='bounded' or read<2) and t+10<=690
                and all(i not in slots for i in range(t,t+10))
                and booking['proposer'] in B['LIFE']['on_shift_awake'](life,t//60-2)):
            stale += int(not queue.pop(0))
            read += 1
            slots.update({i:'note review' for i in range(t,t+10)})
        elif t<end:
            slots[t] = 'observation' if ready else 'held'
    minutes = Counter(slots[t] for t in range(start,end))
    result = dict(proposer=booking['proposer'],program=booking['program'],start=start,
                  briefing=meeting,minutes=dict(minutes),observed=minutes['observation'],
                  reviewed=read,stale=stale,unread=len(queue),valid=read-stale,
                  blocks=[],question='Does conflict continue to drift beyond turn 240?',
                  disposition='carry forward')
    for t,activity in sorted(slots.items()):
        blocks = result['blocks']
        if blocks and blocks[-1][1]==t and blocks[-1][2]==activity:
            blocks[-1][1] += 1
        else:
            blocks.append([t,t+1,activity])
    if minutes['observation']==120:
        values = [int(float(r[booking['metric']])) for r in rows]
        result.update(seed=booking['seed'],turns=len(values),active_wars=[min(values),max(values)],
                      disposition='240 turns reviewed · longer horizon open')
    return result


def day(seed=8, *, policy='bounded',meeting=600,screen=False,acknowledge=True,cancel=(),
        accept=True,collar=True,**options):
    roster,life,_,_ = inputs()
    morning = C['morning']((roster,),seed,connected=collar,confirmations=(accept,True,True))
    # 8C aggregates three posts. 8N independently checks the specific observation.
    # Both must pass. Do not impute any of the three aggregate times to a named observer.
    # Bound the shared briefing by the last of the three queue completions.
    # In 8B, arrival 344 plus one minute of slack and the 15-minute brief meet 360.
    baseline = N['example'](floor=False)
    latest = max(morning['transfers'],default=B['DUE'])
    queue = max(0,latest-B['BRIEF']-baseline['arrival'])
    delay = options.pop('delay',0)
    cycle = N['example'](accept=accept,collar=collar,dissent=True,delay=queue+delay,**options)
    if cycle['owner']!=roster['owner']:
        raise ValueError('roster mismatch')
    research = schedule(cycle,morning,policy,meeting)
    if screen and D['PORT'] is None:
        raise ValueError('pinned LIORA_PORT required for screen trial')
    shared = D['evening'](seed,D['PORT'],screen=screen,acknowledge=acknowledge,cancel=cancel)
    return dict(morning={k:morning[k] for k in ('transfers','uncovered','breakfast_portions',
                'shared_pauses','late_local','briefing','peak_wait')},
                observation={k:v for k,v in cycle.items() if k!='options'},research=research,
                shared=shared)


def study():
    roster,life,_,_ = inputs()
    sweep = {}
    for method,checked in [('note',True),('fallback',False)]:
        runs = [day(i,method=method,checked=checked) for i in range(32)]
        sweep[method] = dict(complete=sum(r['research']['observed']==120 for r in runs),
                            late=sum(r['morning']['late_local']>0 for r in runs),
                            shared_pauses=sum(r['morning']['shared_pauses'] for r in runs))
    return dict(sweep=sweep,clock='02:00 to 02:00 · 24 station hours',fixture_count=life['crew_count'],
                owner=roster['owner'],consumables=life['consumables'],
                occupancy=[life['occupancy'][i] for i in range(24)],
                sources={p.name:sha256(p.read_bytes()).hexdigest() for p in (ROUND,O['SOURCE'])},
                cases={name:day(**params) for name,params in CASES.items()})


def render(data):
    return """<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1">
<title>9A · Orion research day</title><style>
body{background:#0b1e30;color:#e7eff6;font:17px system-ui;margin:4% auto;width:93%;max-width:980px}
select,td,th{padding:.55em}select,h1,th{color:#7ce5ce}select{background:#183450}
section{overflow:auto}td,th{text-align:left;border-bottom:1px solid #405365}small{color:#b4c8df}
strong{color:#ffca81}article{display:flex;gap:2px;height:65px;margin-top:1em}article div{flex:1;background:#455875}
</style>ORION / 9A · L1 RESEARCH FIXTURE<h1>A day at the Observatory</h1>
<label>Trial <select id="scenario"></select></label>
<p id="status"></p><strong id="result"></strong>
<article id="strip"></article><small>08:00–10:00 · five minutes per block · teal observation, gold notes, blue briefing, gray hold</small>
<h2>Watch and research log</h2><section><table><tbody id="log"></tbody></table></section>
<p id="carry"></p><h2>Shared off-watch events</h2><p id="life"></p>
<details><summary>24-hour station load · provisional assignments</summary><p id="load"></p>
<section><table><thead><tr><th>Hour<th>Duty<th>Sleep<th>Meals<th>Hygiene<th>Recreation<th>Personal</thead>
<tbody id="hours"></tbody></table></section></details>
<p><small>Aggregate life model and minute-level trials use different resolutions. No individual off-watch records. The floor sample is a separate access check. The optional screen is a test fixture.</small></p>
<script>const data="""+json.dumps(data,separators=(',',':'))+""";
const time=m=>m==null?'unresolved':String(Math.floor(m/60)%24).padStart(2,'0')+':'+String(m%60).padStart(2,'0');
function add(body,...values){const row=body.insertRow();for(const v of values)row.insertCell().textContent=v}
for(const k of Object.keys(data.cases))scenario.add(new Option(k,k));
data.occupancy.forEach((r,i)=>add(hours,time(120+i*60),...['on_shift','asleep','meal','hygiene','recreation','personal'].map(k=>r[k]||0)));
document.getElementById('load').textContent=data.fixture_count+' assignments · '+data.consumables.galley_portions+' meal portions · '+data.consumables.water_drawn_l+' L water drawn';
function draw(){
const r=data.cases[scenario.value],o=r.observation,p=r.research;
document.getElementById('status').textContent='Relief '+time(o.transfer)+' · floor '+(o.floor||'not cleared')+' · '+p.proposer+' / '+p.program;
result.textContent=p.observed+' of 120 minutes observed · '+p.valid+' current notes · '+p.stale+' stale · '+p.unread+' unread';
strip.replaceChildren();log.replaceChildren();
add(log,'05:00–07:00','Elevated deck',o.minutes?JSON.stringify(o.minutes):'Not admitted');
add(log,'Morning','Three posts',r.morning.transfers.map(time).join(' / ')+' · '+r.morning.uncovered+' unresolved');
for(const [s,e,k] of p.blocks)add(log,time(s)+'–'+time(e),k,'');
for(let t=480;t<600;t+=5){const k=p.blocks.find(([s,e])=>s<=t&&t<e)[2],bar=document.createElement('div');
bar.title=time(t)+' '+k;bar.style.background=({observation:'#64d5bd',briefing:'#70a7ef','note review':'#ffca81'})[k]||'#455875';strip.append(bar)}
carry.textContent=p.question+' '+p.disposition;
life.textContent=r.shared.map(x=>time(x.hour*60)+' '+x.activity+' · '+x.room).join(' / ')||'No shared event recorded'}
scenario.onchange=draw;draw()</script>"""


if __name__ == '__main__':
    data = study()
    OUT.write_text(json.dumps(data,indent=2)+'\n')
    VIEW.write_text(render(data)+'\n')
