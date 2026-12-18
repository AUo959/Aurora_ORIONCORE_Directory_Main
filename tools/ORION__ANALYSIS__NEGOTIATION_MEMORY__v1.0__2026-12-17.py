"""8V. Offline bargaining with dated offers and an expiring lot-size waiver."""
import json
import runpy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
U = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__INSTITUTIONAL_AGENCY__v1.0__2026-12-17.py'))
T = U['T']
OUT = ROOT/'catalog/ORION__RESULTS__NEGOTIATION_MEMORY__v1.0__2026-12-17.json'
VIEW = ROOT/'docs/ORION__MODEL__NEGOTIATION_MEMORY__v1.0__2026-12-17.html'


def observe(rows):
    return dict(volume=sum(r['missed'] for r in rows),
                frequency=sum(bool(r['missed']) for r in rows),
                equipment=rows[-1]['aboard']['equipment'])


def negotiate(timing, *, required=2, offer=None, confirmation=None, fallback=True,
              authority=True, delay=1, term=3, growth=False):
    if min(term, delay) < 1:
        raise ValueError('positive intervals required')
    prior = json.loads(U['OUT'].read_text())['prior']
    events = []
    run = T['simulate']
    current = run('review', timing)
    petition = current['review_after']
    mandate = dict(sponsor=True, grant=True, required=required) if authority else {}

    def motion(day, kind, evidence, proposal, budget=None):
        decision = U['decide'](evidence, proposal, budget=budget, **mandate)
        events.append(dict(day=day, kind=kind, decision=decision, evidence=evidence))
        return decision['state']

    def enact(day, policy, end=None, protect=None):
        nonlocal current
        candidate = run(policy, timing, earliest=day+1, split_until=end)
        if current['history'][:protect or day] != candidate['history'][:protect or day]:
            raise ValueError('retroactive amendment')
        current = candidate

    if petition:
        first = motion(petition, 'construction', prior, 'adaptive', [4, 0])
        day = petition + delay
        if first == 'unfunded' and day <= len(timing):
            if offer is not None:
                events.append(dict(day=day, kind='conditional supply', offered=offer))
                day += 1
                if day <= len(timing):
                    backed = min(offer, confirmation) if confirmation is not None else 0
                    events.append(dict(day=day, kind='verification', confirmed=confirmation))
                    if motion(day, 'revised supply', prior, 'adaptive', [4, backed]) == 'adopted':
                        enact(day, 'adaptive')
                    day += 1
            if fallback and day <= len(timing) and events[-1]['decision']['state'] == 'unfunded':
                end = day + term
                if motion(day, 'temporary lots', prior, 'rules') == 'adopted':
                    enact(day, 'rules', end)
                    if end < len(timing) and day >= term:
                        rows = current['history']
                        observed = dict(review=observe(rows[day-term:day]), rules=observe(rows[day:end]))
                        if growth:
                            start = rows[day-term-1]['aboard']['equipment'] if day > term else 0
                            observed['rules']['equipment'] -= observed['review']['equipment']
                            observed['review']['equipment'] -= start
                        if motion(end, 'renewal', observed, 'rules') == 'adopted':
                            enact(day, 'rules', protect=end)
    return dict(growth=growth, events=events, totals=U['measures'](current),
                periods=[dict(day=r['period'], **observe([r]), ashore=r['ashore'],
                              external=r['extra'], capital=r['capital']) for r in current['history']])


def study():
    options = {'No authority':dict(authority=False), 'No amendment':dict(fallback=False),
               'Unanimity':dict(required=3), 'Trial':{}, 'Backlog growth':dict(growth=True), 'Delayed trial':dict(delay=3),
               'Unconfirmed':dict(offer=4), 'Partial':dict(offer=4, confirmation=2),
               'Secured':dict(offer=4, confirmation=4)}
    return {k:{name:negotiate(t, **kw) for name,kw in options.items()} for k,t in T['TIMING'].items()}


def render(data):
    return """<!doctype html><meta charset=utf-8><title>Vel-Surak · 8V</title>
<style>body{background:#102238;color:#e8f3ff;font:17px system-ui;margin:5% auto;width:92%;max-width:960px}
select,th,td{padding:.5em}select,h1,th{color:#76edce}select{background:#183450}
td,th{text-align:left;border-bottom:1px solid #406080}div{overflow:auto}</style>
ORION / 8V · OFFLINE L2 EXPERIMENT<h1>What happened after funding failed?</h1>
<label>Notice <select id="notice"></select></label> <label>Procedure <select id="choice"></select></label>
<p id="summary"></p><ol id="events"></ol>
<p>Votes show trade, unmet units and shortage frequency in order. Decisions take effect next period.</p>
<div><table><thead><tr><th>Period<th>Unmet<th>Equipment aboard<th>Ashore<th>Construction<th>External power</thead>
<tbody id="periods"></tbody></table></div>
<script>const data=""" + json.dumps(data,separators=(',',':')) + """;
for(const k of Object.keys(data))notice.add(new Option(k,k));
for(const k of Object.keys(data.mixed))choice.add(new Option(k,k));
notice.value='mixed';choice.value='Trial';
function draw(){
const r=data[notice.value][choice.value],t=r.totals;
summary.textContent=t.volume+' unmet units across '+t.frequency+' periods · '+t.ashore+' ashore';
events.replaceChildren();periods.replaceChildren();
for(const e of r.events){let li=document.createElement('li'),d=e.decision;
li.textContent='Period '+e.day+' · '+e.kind+' — '+(d?d.state+' ('+Object.values(d.votes).map(v=>v?'yes':'no').join(', ')+')':(e.offered??e.confirmed??'unknown'));events.append(li)}
for(const p of r.periods){let tr=periods.insertRow();
for(const k of ['day','volume','equipment','ashore','capital','external'])tr.insertCell().textContent=p[k]}}
notice.onchange=choice.onchange=draw;draw()</script>"""


if __name__ == '__main__':
    results = study()
    OUT.write_text(json.dumps(results, separators=(',', ':'))+'\n')
    VIEW.write_text(render(results)+'\n')
