"""8X. Separate local inquiries and a second motion at the Vel-Surak hearing."""
import json
import runpy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
W = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__CAUSAL_INQUIRY__v1.0__2026-12-17.py'))
T, U = W['T'], W['U']
OUT = ROOT/'catalog/ORION__RESULTS__INDEPENDENT_INVESTIGATION__v1.0__2026-12-17.json'
VIEW = ROOT/'docs/ORION__MODEL__INDEPENDENT_INVESTIGATION__v1.0__2026-12-17.html'
# Available work slots between close of operations and the period-six hearing.
# An investigation requires retrieval, analysis and communication in that order.
FIELDS = dict(transport='ashore', trade='equipment', volume='volume',
              frequency='volume', scrutiny='capital')
CASES = {
    'Open hearing': {},
    'Duty surge': {'busy': ('transport',)},
    'Restricted register': {'denied': ('transport',)},
    'Slow relay': {'delayed': ('transport',)},
    'Missing safeguard': {'denied': ('frequency',)},
    'No analyst': {'untrained': ('transport',)},
    'No second motion': {'reopen': False},
}


def investigate(role, series, *, duty=1, trained=True, lag=0):
    """Each desk gets one series only. Cumulative records start at zero."""
    if duty not in range(5) or lag < 0:
        raise ValueError('invalid workload or delay')
    log = dict(duty=duty, work=0)
    if series is None:
        return dict(log, status='access denied')
    if not trained:
        return dict(log, status='no expertise')
    if duty == 4:
        return dict(log, status='no time')
    log['work'] = 1
    if duty == 3:
        return dict(log, status='retrieved only')
    log['work'] += 1
    if role in ('trade', 'transport'):
        before, during = series[2], series[5]-series[2]
    else:
        before, during = sum(series[:3]), sum(series[3:])
    log.update(before=before, during=during)
    if role == 'scrutiny' and not (before or during):
        return dict(log, status='no construction charge found')
    if role == 'transport' and during <= before:
        return dict(log, status='no passenger increase')
    if duty == 2:
        return dict(log, status='unsent')
    log['work'] += 1
    return dict(log, arrival=duty+log['work']+lag, status='late' if duty+3+lag > 4 else 'received')


def hearing(inbox, reopen):
    """A passenger motion requires both supply safeguards and two of three votes."""
    if not reopen:
        return dict(state='agenda closed')
    if 'transport' not in inbox:
        return dict(state='no motion')
    ballots = {}
    for role in ('trade','volume','frequency'):
        pair = inbox.get(role)
        ballots[role] = None if pair is None else (
            pair[1] < pair[0] if role == 'trade' else pair[1] <= pair[0])
    state = U['speaker'](list(ballots.values()), 2)
    checks = [ballots['volume'], ballots['frequency']]
    if False in checks:
        state = 'safeguard failed'
    elif None in checks:
        state = 'safeguard missing'
    return dict(state=state, votes=ballots)


def local(rows, *, busy=(), denied=(), delayed=(), untrained=(), reopen=True):
    if [r['day'] for r in rows] != list(range(1,7)):
        raise ValueError('expected six consecutive completed periods')
    # Preserve the original dated vote without invoking 8W's passenger brief.
    missed = tuple(r['volume'] for r in rows)
    ballot = W['ballot']
    votes = dict(equipment=ballot([r['equipment'] for r in rows], lambda x:x[-1]),
                 volume=ballot(missed,sum), frequency=ballot(list(map(bool,missed)),sum))
    first = W['inquiry'](sum(missed[:3]),sum(missed[3:]),votes,'dated',lambda:missed)
    logs, inbox = {}, {}
    for role, field in FIELDS.items():
        series = None
        if role not in denied:
            series = tuple(bool(r[field]) if role=='frequency' else r[field] for r in rows)
        entry = investigate(role, series, duty=2 if role in busy else 1,
                            trained=role not in untrained, lag=int(role in delayed))
        logs[role] = entry
        if entry['status']=='received':
            inbox[role] = (entry['before'],entry['during'])
    second = hearing(inbox, reopen and first['tally']!='advance')
    renew = 'advance' in (first['tally'],second['state'])
    return dict(original=first, desks=logs, motion=second, path='renewed' if renew else 'expired')


def study():
    archive = json.loads(W['V']['OUT'].read_text())
    result = {}
    for schedule, timing in T['TIMING'].items():
        rows = archive[schedule]['Trial']['periods'][:6]
        cases = {k:local(rows,**options) for k,options in CASES.items()}
        # All decisions finish before any alternate path is evaluated.
        observer = W['observer'](timing, rows, cases['Open hearing']['original'])
        baseline = observer.pop('selected')
        result[schedule] = dict(cases=cases, baseline=baseline, observer=observer)
    return result


def render(data):
    return """<!doctype html><meta charset=utf-8><title>8X · The second motion</title>
<style>body{background:#102238;color:#edf4ff;font:17px system-ui;margin:5% auto;width:92%;max-width:900px}
select,td,th{padding:.6em}select,h1,th{color:#73e2cf}select{background:#183450}
section{overflow:auto}td,th{text-align:left;border-bottom:1px solid #44627e}
summary{color:#ffc780;cursor:pointer}details{margin:2em 0}</style>
ORION / 8X · OFFLINE STUDY<h1>Who got a report to the hearing?</h1>
<label>Notices <select id="schedule"></select></label> <label>Conditions <select id="scenario"></select></label>
<h2 id="verdict"></h2><p id="votes"></p>
<section><table><thead><tr><th>Desk<th>Duty + inquiry / 4<th>Periods 1–3<th>Periods 4–6<th>Record at deadline</thead><tbody id="desks"></tbody></table></section>
<p>Research view of desk activity. Only received reports reach the chair. Trade measures backlog growth. Frequency counts periods short. Scrutiny checks construction charges.</p>
<details id="panel"><summary>Orion comparison · period 12</summary><section><table><thead><tr><th>Path<th>Unmet units<th>Short periods<th>Equipment aboard<th>People ashore</thead><tbody id="paths"></tbody></table></section></details>
<script>const data=""" + json.dumps(data,separators=(',',':')) + """;
function row(body,values){const tr=body.insertRow();for(const v of values)tr.insertCell().textContent=v??'—'}
for(const k of Object.keys(data))schedule.add(new Option(k,k));
for(const k of Object.keys(data.late.cases))scenario.add(new Option(k,k));
function draw(){
panel.open=false;desks.replaceChildren();paths.replaceChildren();
const r=data[schedule.value],c=r.cases[scenario.value];
verdict.textContent='Passenger motion · '+c.motion.state+' / waiver '+c.path;
votes.textContent='Original vote: '+c.original.tally+' · '+Object.entries(c.motion.votes||{}).map(([k,v])=>k+' '+(v===null?'unknown':v?'yes':'no')).join(' · ');
for(const [k,d] of Object.entries(c.desks))row(desks,[k,d.duty+' + '+d.work,d.before,d.during,d.status]);
for(const [k,p] of Object.entries(r.observer))row(paths,[k,p.volume,p.frequency,p.equipment,p.ashore])}
schedule.value='late';schedule.onchange=scenario.onchange=draw;draw()</script>"""


if __name__ == '__main__':
    data = study()
    OUT.write_text(json.dumps(data, indent=2)+'\n')
    VIEW.write_text(render(data)+'\n')
