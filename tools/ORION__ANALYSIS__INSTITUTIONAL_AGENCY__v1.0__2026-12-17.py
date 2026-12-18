"""8U. Conditional institutional experiments over the 8T port trials."""
import json
import runpy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
T = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__INSTITUTIONAL_ADAPTATION__v1.0__2026-12-17.py'))
OUT = ROOT/'catalog/ORION__RESULTS__INSTITUTIONAL_AGENCY__v1.0__2026-12-17.json'
VIEW = ROOT/'docs/ORION__MODEL__INSTITUTIONAL_AGENCY__v1.0__2026-12-17.html'


def measures(run):
    rows = run['history']
    return dict(volume=run['missed'], frequency=sum(bool(h['missed']) for h in rows),
                equipment=rows[-1]['aboard']['equipment'], ashore=rows[-1]['ashore'],
                capital=run['capital'], external=run['extra'])


# Each evaluator receives only its own comparison, never the execution trace.
def prefer_lower(before, after):
    return None if None in (before, after) else after < before


def speaker(ballots, required):
    if required not in (2, 3):
        raise ValueError('unsupported threshold')
    if ballots.count(True) >= required:
        return 'advance'
    if ballots.count(False) > len(ballots)-required:
        return 'blocked'
    return 'pending'


def decide(evidence, proposal, *, sponsor=None, required=None, grant=None,
           budget=None, missing=(), withdraw=False, rescind=None):
    if proposal not in ('rules', 'adaptive'):
        raise ValueError('unknown motion')
    old, new = evidence['review'], evidence[proposal]
    votes = {k: prefer_lower(old[k], None if k in missing else new[k])
             for k in ('equipment', 'volume', 'frequency')}
    record = dict(proposal=proposal, votes=votes, sponsor=sponsor, required=required,
                  grant=grant, budget=budget, withdraw=withdraw, rescind=rescind)
    if sponsor is not True:
        state = 'no sponsor' if sponsor is False else 'proposal authority unknown'
    elif required is None:
        state = 'procedure unknown'
    elif (vote := speaker(list(votes.values()), required)) != 'advance':
        state = vote
    elif grant is not True:
        state = 'assent withheld' if grant is False else 'authorization unknown'
    elif proposal == 'adaptive' and budget is None:
        state = 'funding unknown'
    elif proposal == 'adaptive' and (budget[0] < new['capital'] or budget[1] < 4):
        state = 'unfunded'
    elif withdraw and rescind is True:
        state = 'rescinded before commencement'
    else:
        state = 'adopted'
    return dict(record, state=state)


def execute(timing, decision, arrivals=None):
    run = T['simulate']
    control = run('review', timing, arrivals=arrivals)
    day = control['review_after']
    actual = control
    if day is not None and decision['state'] == 'adopted':
        actual = run(decision['proposal'], timing, arrivals=arrivals)
        if actual['history'][:day] != control['history'][:day]:
            raise ValueError('changed past')
    return dict(review=day, effective=actual['change_from'] if day and day < len(timing) else None,
                state=decision['state'] if day else 'no review', **measures(actual))


def study():
    prior = json.loads(T['OUT'].read_text())['runs']['mixed']
    evidence = {k: measures(prior[k]) for k in ('review', 'rules', 'adaptive')}
    mandate = dict(sponsor=True, required=2, grant=True)
    cases = {'Records only': ('rules', dict()),
             'Consensus': ('rules', dict(mandate, required=3)),
             'Two votes': ('rules', mandate),
             'Delayed volume report': ('rules', dict(mandate, missing=('volume',))),
             'Executive hold': ('rules', dict(mandate, grant=False)),
             'Capital only': ('adaptive', dict(mandate, budget=[4, 0])),
             'Funded': ('adaptive', dict(mandate, budget=[4, 4])),
             'Withdrawal requested': ('rules', dict(mandate, withdraw=True)),
             'Withdrawal authorized': ('rules', dict(mandate, withdraw=True, rescind=True))}
    results = {}
    for name, (proposal, params) in cases.items():
        decision = decide(evidence, proposal, **params)
        results[name] = dict(decision=decision, runs={k: execute(t, decision)
                                                    for k, t in T['TIMING'].items()})
    return dict(prior=evidence, cases=results)


def render(data):
    return """<!doctype html><meta charset=utf-8><title>8U · Vel-Surak</title>
<style>body{background:#102237;color:#eef5ff;font:17px system-ui;margin:6% auto;width:92%;max-width:1070px}
select,td,th{padding:.6em}th,td{text-align:left;border-bottom:1px solid #44627e}
h1,select,th{color:#68e6cb}select{background:#143148}div{overflow:auto}</style>
ORION / 8U · L2 RESEARCH FIXTURE<h1>Who can change the berth rules?</h1>
<p>Same arrivals across rows. All votes use a separate mixed trial. Institutional powers are hypothetical.</p>
<label>Notice timing <select id="mode"><option>mixed<option>late<option>prompt<option>silent</select></label>
<div><table><thead><tr><th>Procedure<th>Motion<th>Views<th>Decision<th>Starts<th>Missed units<th>Short periods<th>Equipment aboard<th>Ashore</thead>
<tbody id="rows"></tbody></table></div>
<p>Views in order — trade backlog, total unmet need, shortage frequency. + favors change, − opposes, ? lacks evidence.
Adaptive adds construction and external supply. Records only leaves legal authority unresolved.</p>
<script>const cases=""" + json.dumps(data['cases']) + """;
function draw(){rows.replaceChildren();for(const [name,c] of Object.entries(cases)){
let r=c.runs[mode.value],tr=rows.insertRow();
for(const v of [name,c.decision.proposal,Object.values(c.decision.votes).map(x=>x===null?'?':x?'+':'−').join(' '),
r.state,r.effective??'—',r.volume,r.frequency,r.equipment,r.ashore])tr.insertCell().textContent=v}}
mode.onchange=draw;draw()</script>"""


if __name__ == '__main__':
    data = study()
    OUT.write_text(json.dumps(data, indent=2)+'\n')
    VIEW.write_text(render(data)+'\n')
