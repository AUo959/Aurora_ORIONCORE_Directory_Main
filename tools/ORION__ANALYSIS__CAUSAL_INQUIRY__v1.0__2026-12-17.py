"""8W. Test a recovery claim against the dated history available at renewal."""
import json
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
V = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__NEGOTIATION_MEMORY__v1.0__2026-12-17.py'))
T = V['T']
U = V['U']
OUT = ROOT/'catalog/ORION__RESULTS__CAUSAL_INQUIRY__v1.0__2026-12-17.json'
VIEW = ROOT/'docs/ORION__MODEL__CAUSAL_INQUIRY__v1.0__2026-12-17.html'


def ballot(series, statistic):
    return U['prefer_lower'](statistic(series[:3]), statistic(series[3:]))


def inquiry(old, new, votes, release, fetch_dates):
    """The chair sees aggregates and ballots. Only an on-time request opens dates."""
    if release not in ('summary', 'dated', 'delayed'):
        raise ValueError('unknown record access')
    record = dict(before=old, during=new, initial=votes, revised=votes.copy(),
                  request=False, finding='no disappearance claim')
    # Only a claimed disappearance is within the scope of this investigation.
    if old and not new:
        record['finding'] = 'association only'
        if release != 'summary':
            record.update(request=True, arrival=6 if release == 'dated' else 7)
            if record['arrival'] > 6:
                record['finding'] = 'pending at vote'
            else:
                missed = fetch_dates()
                last = max(i for i, v in enumerate(missed, 1) if v)
                record.update(last_short=last, first_clear=last+1)
                if last < 3:
                    record['finding'] = 'recovery preceded waiver'
                    # Hypothetical evidentiary rule. Abstention is not opposition.
                    for key in ('volume', 'frequency'):
                        record['revised'][key] = None
                else:
                    record['finding'] = 'timing compatible only'
    record['tally'] = U['speaker'](list(record['revised'].values()), 2)
    return record


def local_review(rows, release):
    if [r['day'] for r in rows] != list(range(1, 7)):
        raise ValueError('incomplete or unordered history')
    missed = [r['volume'] for r in rows]
    votes = dict(equipment=ballot([r['equipment'] for r in rows], lambda x: x[-1]),
                 volume=ballot(missed, sum), frequency=ballot([bool(x) for x in missed], sum))
    result = inquiry(sum(missed[:3]), sum(missed[3:]), votes, release, lambda: tuple(missed))
    # A separate nonvoting throughput brief has no shortage fields.
    result['throughput'] = throughput(rows[2]['ashore'], rows[5]['ashore'])
    return result


def throughput(first, total):
    return dict(before=first, during=total-first, investigate=total-first > first)


def observer(timing, prefix, review):
    """Researcher-only replay. No return channel into local_review."""
    def branch(policy, cutoff=None):
        run = T['simulate'](policy, timing, earliest=4, split_until=cutoff)
        rows = run['history']
        if policy == 'rules' and any(
            (h['missed'], h['aboard']['equipment'], h['ashore']) !=
            (p['volume'], p['equipment'], p['ashore']) for h,p in zip(rows[:6], prefix)
        ):
            raise ValueError('history mismatch')
        return dict(trial_missed=sum(h['missed'] for h in rows[3:6]),
                    **U['measures'](run))
    return dict(unchanged=branch('review'), renewed=branch('rules'), expired=branch('rules', 6),
                selected='renewed' if review['tally']=='advance' else 'expired')


def study():
    archive = json.loads(V['OUT'].read_text())
    result = {}
    for name, timing in T['TIMING'].items():
        trial = archive[name]['Trial']
        prefix = trial['periods'][:6]
        local = {k:local_review(prefix, k) for k in ('summary','dated','delayed')}
        if local['summary']['initial'] != trial['events'][-1]['decision']['votes']:
            raise ValueError('8V vote mismatch')
        result[name] = dict(missed=[r['volume'] for r in prefix], local=local,
                            observer=observer(timing, prefix, local['dated']))
    return result


def render(data):
    return """<!doctype html><meta charset=utf-8><title>8W · Vel-Surak inquiry</title>
<style>body{background:#102238;color:#eef6ff;font:17px system-ui;margin:5% auto;width:92%;max-width:890px}
select,th,td{padding:.6em}select,h1,th{color:#76edce}select{background:#183450}
td,th{text-align:left;border-bottom:1px solid #406080}section{overflow:auto}details{margin-top:2em}
summary{cursor:pointer;color:#ffce86}</style>
ORION / 8W · RESEARCH FIXTURE<h1>Did the waiver end shortages?</h1>
<label>Notice schedule <select id="schedule"></select></label>
<h2>Vel-Surak · renewal after period 6</h2><p id="totals"></p>
<p id="brief"></p><section><table><thead><tr><th>Access<th>Finding<th>Trade<th>Volume<th>Frequency<th>Vote</thead>
<tbody id="localRows"></tbody></table></section>
<p>Two yes votes are required. Pending motions lapse at the deadline.</p>
<details id="panel"><summary>Orion only · inspect dated evidence and alternative histories</summary>
<p id="timeline"></p><section><table><thead><tr><th>Path<th>Missed 4–6<th>Missed 1–12<th>Short periods<th>Equipment aboard<th>Ashore</thead>
<tbody id="paths"></tbody></table></section><p id="choice"></p></details>
<script>const data=""" + json.dumps(data) + """;
function row(body,values){const tr=body.insertRow();for(const x of values)tr.insertCell().textContent=x}
for(const k of Object.keys(data))schedule.add(new Option(k,k));
function draw(){panel.open=false;const r=data[schedule.value],s=r.local.summary;
totals.textContent='Unmet units before waiver: '+s.before+' · During waiver: '+s.during;
brief.textContent='People ashore per window: '+s.throughput.before+' then '+s.throughput.during+(s.throughput.investigate?' · investigate passenger throughput separately':'');
localRows.replaceChildren();paths.replaceChildren();
for(const [k,v] of Object.entries(r.local))row(localRows,[k,v.finding,...Object.values(v.revised).map(x=>x===null?'abstain':x?'yes':'no'),v.tally]);
timeline.textContent='Missed by period: '+r.missed.slice(0,3).join(', ')+' | waiver begins | '+r.missed.slice(3).join(', ');
for(const k of ['unchanged','renewed','expired']){const v=r.observer[k];row(paths,[k,v.trial_missed,v.volume,v.frequency,v.equipment,v.ashore])}
choice.textContent='Path under dated review: '+r.observer.selected}
schedule.value='late';schedule.onchange=draw;draw()</script>"""


if __name__ == '__main__':
    results = study()
    OUT.write_text(json.dumps(results, indent=2)+'\n')
    VIEW.write_text(render(results)+'\n')
