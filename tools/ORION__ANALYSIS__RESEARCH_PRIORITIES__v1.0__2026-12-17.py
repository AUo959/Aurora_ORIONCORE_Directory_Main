"""8Y. Online research queues over the physical paths selected in 8X."""
import json
import runpy
from pathlib import Path
from statistics import median

ROOT = Path(__file__).resolve().parents[1]
X = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__INDEPENDENT_INVESTIGATION__v1.0__2026-12-17.py'))
OUT = ROOT/'catalog/ORION__RESULTS__RESEARCH_PRIORITIES__v1.0__2026-12-17.json'
VIEW = ROOT/'docs/ORION__MODEL__RESEARCH_PRIORITIES__v1.0__2026-12-17.html'
ACCESS = {'transport': ('arrivals','backlog'), 'trade': ('backlog','unmet'),
          'volume': ('unmet','arrivals')}
CASES = ('paired', 'single', 'duty surge', 'no archive')


def ledger(name):
    prior = json.loads(X['OUT'].read_text())[name]
    path = prior['cases']['Open hearing']['path']
    model = X['T']
    run = model['simulate']('rules', model['TIMING'][name], earliest=4,
                            split_until=6 if path == 'expired' else None)
    expected = prior['observer'][path]
    if X['U']['measures'](run) != {k:v for k,v in expected.items() if k!='trial_missed'}:
        raise ValueError('8X path mismatch')
    aboard = ashore = 0
    for row in run['history']:
        equipment = row['aboard']['equipment']
        yield dict(arrivals=row['ashore']-ashore, backlog=equipment-aboard, unmet=row['missed'])
        aboard, ashore = equipment, row['ashore']


def candidates(history, current):
    # Scale against recent magnitude. Zero baselines use a one-unit floor.
    ranked = []
    for key, value in current.items():
        prior = [r[key] for r in history[-3:]]
        base = median(prior)
        if value != base:
            score = abs(value-base)/max(1, max(map(abs, prior)))
            ranked.append((score,key,value,base))
    return sorted(ranked, key=lambda item:-item[0])


def propose(ranked):
    _, field, value, base = ranked[0]
    if len(ranked)==1:
        return dict(field=field,value=value,base=base)
    _, other, second, reference = ranked[1]
    return dict(field=field,value=value,base=base,other=other,reference=reference,
                direction=1 if second>reference else -1)


def question(q):
    lead = f"{q['field']} = {q['value']}"
    if 'other' not in q:
        return f"Will {lead} recur within three periods?"
    sign = 'above' if q['direction']==1 else 'below'
    return f"Next time {lead}, will {q['other']} be {sign} {q['reference']}?"


def research(stream, busy=(), archive=True):
    history, log, past = [], [], {}
    active = None
    for day, current in enumerate(stream,1):
        if history and current.keys()!=history[0].keys():
            raise ValueError('changing access requires a fresh history')
        free = day not in busy
        event = dict(day=day,work=0,observed=current.copy())
        if active:
            start, q = active
            event.update(question=question(q), origin=start)
            if free and current[q['field']]==q['value']:
                matches = 'other' not in q or (current[q['other']]-q['reference'])*q['direction']>0
                event.update(state='repeat' if matches else 'counterexample',work=1)
                active = None
            elif day-start>=3:
                event['state'] = 'abandoned'
                active = None
            else:
                event['state'] = 'waiting' if free else 'on duty'
            if active is None and archive:
                past[question(q)] = dict(day=day,result=event['state'])
        elif not free:
            event['state'] = 'on duty'
        elif len(history)<3:
            event['state'] = 'baseline'
        elif ranked := candidates(history,current):
            q = propose(ranked)
            if len(ranked)>1 and past.get(question(q),{}).get('result')=='counterexample':
                event['deferred'] = question(q)
                q = propose(ranked[::-1])
            active = day,q
            event.update(question=question(q),state='opened',work=1,baseline=q['base'])
            if question(q) in past:
                event.update(state='reopened',previous=past[question(q)])
        else:
            event['state'] = 'quiet'
        history.append(current.copy())
        log.append(event)
    return log


def study():
    result = {}
    for name in X['T']['TIMING']:
        rows = list(ledger(name))
        result[name] = {}
        for case in CASES:
            runs = {}
            for role, fields in ACCESS.items():
                allowed = fields[:1] if case=='single' else fields
                stream = ({k:r[k] for k in allowed} for r in rows)
                runs[role] = research(stream, busy=(5,6) if case=='duty surge' else (),
                                      archive=case!='no archive')
            result[name][case] = runs
    return result


def render(data):
    return """<!doctype html><meta charset=utf-8><title>8Y · Vel-Surak</title>
<style>body{background:#102238;color:#edf4ff;font:17px system-ui;margin:5% auto;width:92%;max-width:980px}
select,td,th{padding:.6em}select,h1,th{color:#73e2cf}select{background:#183450}
section{overflow:auto}td,th{text-align:left;border-bottom:1px solid #44627e}label{display:inline-block}
strong{color:#ffc780}</style>
ORION / 8Y · OFFLINE RESEARCH LOG<h1>Which question got pursued?</h1>
<label>Notice <select id="schedule"></select></label>
<label>Conditions <select id="scenario"></select></label>
<label>Desk <select id="desk"></select></label>
<p>Arrivals count people newly ashore. Backlog measures the change in equipment aboard. Unmet counts missing supply units.</p>
<strong id="summary"></strong><section><table><thead><tr><th>Period<th>Desk records<th>Decision<th>Question<th>Earlier result</thead><tbody id="events"></tbody></table></section>
<p>One open question per desk. Follow-up lasts at most three periods. A repeat is one observation. An abandoned question remains unresolved.</p>
<script>const data=""" + json.dumps(data,separators=(',',':')) + """;
for(const [s,r] of [[schedule,data],[scenario,data.late],[desk,data.late.paired]])
 for(const k of Object.keys(r))s.add(new Option(k,k));
function draw(){
events.replaceChildren();const rows=data[schedule.value][scenario.value][desk.value];
summary.textContent=rows.reduce((n,r)=>n+r.work,0)+' research slots spent';
for(const r of rows){const tr=events.insertRow();
for(const v of [r.day,Object.entries(r.observed).map(([k,v])=>k+' '+v).join(' · '),r.state,r.question,r.previous?'P'+r.previous.day+' · '+r.previous.result:null])tr.insertCell().textContent=v??'—'}}
schedule.value='mixed';schedule.onchange=scenario.onchange=desk.onchange=draw;draw()</script>"""


if __name__ == '__main__':
    data = study()
    OUT.write_text(json.dumps(data, indent=2)+'\n')
    VIEW.write_text(render(data)+'\n')
