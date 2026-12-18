"""8Z. Costed exchange of aggregate research notes on the 8Y paths."""
from pathlib import Path
import json
import runpy

ROOT = Path(__file__).resolve().parents[1]
Y = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__RESEARCH_PRIORITIES__v1.0__2026-12-17.py'))
ACCESS = Y['ACCESS']
OUT = ROOT/'catalog/ORION__RESULTS__RESEARCH_COMMUNITY__v1.0__2026-12-17.json'
VIEW = ROOT/'docs/ORION__MODEL__RESEARCH_COMMUNITY__v1.0__2026-12-17.html'
CASES = {'isolated':None, 'exchange':1, 'slow exchange':3, 'one reader':1, 'protected':1, 'limited':1}


def compare(local, note, field):
    """Test whether equal local pairs always had equal reported values."""
    seen, contrasts = {}, []
    for i, value in enumerate(note['values']):
        key = tuple(local[i].values())
        if key in seen:
            day, first = seen[key]
            if first != value:
                contrasts.append(dict(days=[day,i+1], fixed=local[i], varying=field,
                                      values=[first,value]))
        else:
            seen[key] = i+1,value
    return contrasts


def transmit(role, rows, opening, day, lag):
    if lag < 1 or day <= opening['day']:
        raise ValueError('invalid note clock')
    cut = opening['day']
    ranked = Y['candidates'](rows[:cut-1],rows[cut-1])
    q = Y['propose'](ranked)
    if Y['question'](q)!=opening['question']:
        q = Y['propose'](ranked[::-1])
    return dict(test=q,author=role, sent=day, arrival=day+lag, cut=opening['day'],
                question=opening['question'],
                series={f:[r[f] for r in rows[:opening['day']]] for f in ACCESS[role]})


def read(role, history, note, day):
    if day < note['arrival'] or note['author']==role:
        raise ValueError('unavailable note')
    shared, = set(ACCESS[role]) & set(ACCESS[note['author']])
    field, = set(ACCESS[note['author']])-set(ACCESS[role])
    cut = note['cut']
    if not (0 < cut < note['sent'] < note['arrival'] <= day <= len(history)):
        raise ValueError('invalid dates')
    if note['series'][shared] != [r[shared] for r in history[:cut]]:
        raise ValueError('unmatched local series')
    values = note['series'][field]
    if len(values)!=cut:
        raise ValueError('incomplete series')
    return compare(history, dict(values=values), field)


def follow(note, local):
    """Finish a colleague's test only from dated records the reader can see."""
    q = note['test']
    if q['field'] not in local[0] or ('other' in q and q['other'] not in local[0]):
        return 'outside access'
    start = note['cut']
    for i,r in enumerate(local[start:start+3],start+1):
        if r[q['field']]==q['value']:
            match = 'other' not in q or (r[q['other']]-q['reference'])*q['direction']>0
            return ('repeat' if match else 'counterexample')+' in P'+str(i)
    return 'unresolved'


def run(rows, mode):
    lag = CASES[mode]
    logs = {role:[] for role in ACCESS}
    journals = {role:[] for role in ACCESS}
    busy = {role:set() for role in ACCESS}
    pending, notes, opened = {}, [], {}
    for day, row in enumerate(rows,1):
        for role, fields in ACCESS.items():
            local = journals[role]
            local.append({k:row[k] for k in fields})
            entry = dict(day=day)
            protect = mode=='protected' and Y['research'](local,busy=busy[role])[-1]['work']
            if protect:
                pass
            elif role in pending:
                note = transmit(role, local, pending.pop(role), day, lag)
                notes.append(note)
                entry.update(action='send', question=note['question'], arrival=note['arrival'])
            elif lag and (mode!='one reader' or role=='transport'):
                for note in notes:
                    if note['author']==role or note['arrival']>day:
                        continue
                    if any(r.get('source')==note['sent'] and r.get('author')==note['author']
                           for r in logs[role]):
                        continue
                    checks = read(role,local,note,day)
                    entry.update(action='review',author=note['author'],source=note['sent'],
                                 question=note['question'],cut=note['cut'],contrasts=checks,follow=follow(note,local))
                    break
            if 'action' in entry:
                busy[role].add(day)
            # Replay only this desk's own prefix with communication occupying its slot.
            event = Y['research'](local,busy=busy[role])[-1]
            if event['state']=='abandoned':
                entry['expired'] = event['question']
            if 'action' not in entry:
                entry.update(action=event['state'])
                if 'question' in event:
                    entry['question'] = event['question']
                if event['state'] in ('opened','reopened'):
                    q = event['question']
                    entry['duplicate'] = any(r!=role for r in opened.get(q,()))
                    opened.setdefault(q,set()).add(role)
                    if lag and (mode!='limited' or not any(n['author']==role for n in notes)):
                        pending.setdefault(role,event)
            logs[role].append(entry)
    events = sum(logs.values(),[])
    distinct = {(c['varying'],*c['days']) for e in events for c in e.get('contrasts',[])}
    def count(*states):
        return sum(e['action'] in states for e in events)
    return dict(logs=logs, totals=dict(starts=count('opened','reopened'),
                completed=count('repeat','counterexample'), sends=count('send'),
                reviews=count('review'), contrasts=len(distinct),
                duplicates=sum(e.get('duplicate',False) for e in events),
                expired=sum('expired' in e for e in events),
                rescued=len({(e['author'],e['cut']) for e in events if e.get('follow','').startswith(('repeat','counterexample'))
                             and any(x.get('expired')==e['question'] and x['day']==e['cut']+3 for x in logs[e['author']])})))


def study():
    return {s:{m:run(rows,m) for m in CASES} for s in Y['X']['T']['TIMING']
            for rows in [list(Y['ledger'](s))]}


def render(data):
    return """<!doctype html><meta charset=utf-8><title>8Z · Research exchange</title>
<style>body{background:#102238;color:#edf4ff;font:17px system-ui;margin:5% auto;width:94%;max-width:1040px}
select,td,th{padding:.6em}select,h1,th{color:#73e2cf}select{background:#183450}
section{overflow:auto}td,th{text-align:left;border-bottom:1px solid #44627e;vertical-align:top}label{display:inline-block}
strong{color:#ffc780}small{display:block;color:#aad7e6}</style>
ORION / 8Z · OFFLINE RESEARCH EXCHANGE<h1>What did the other desk see?</h1>
<label>Notices <select id="schedule"></select></label>
<label>Policy <select id="scenario"></select></label>
<label>Desk <select id="desk"></select></label>
<p id="policy"></p><strong id="summary"></strong><section><table><thead><tr><th>Period<th>Slot<th>Question or note<th>Evidence available at review</thead><tbody id="events"></tbody></table></section>
<p>Totals cover all desks. Backlog measures change in equipment aboard. Arrivals count people newly ashore. Unmet counts missing units. Repeated delivery of the same contrast counts once.</p>
<script>const data=""" + json.dumps(data,separators=(',',':')) + """;
for(const [s,r] of [[schedule,data],[scenario,data.late],[desk,data.late.exchange.logs]])
 for(const k of Object.keys(r))s.add(new Option(k,k));
function draw(){
events.replaceChildren();const r=data[schedule.value][scenario.value],t=r.totals;
policy.textContent=({isolated:'No notes.',exchange:'Send first, then review, then pursue local work.',
protected:'Local work first. Keep only the oldest unsent question.',limited:'One outgoing note per desk.',
'one reader':'Only transport can read notes.','slow exchange':'Delivery takes three periods.'})[scenario.value];
summary.textContent=t.completed+' local completions · '+t.rescued+' peer recoveries · '+t.contrasts+' distinct contrasts · '+(t.sends+t.reviews)+' communication slots';
for(const e of r.logs[desk.value]){const tr=events.insertRow();
for(const v of [e.day,e.action,e.question,e.follow])tr.insertCell().textContent=v??'—';
function add(i,v){const s=document.createElement('small');s.textContent=v;tr.cells[i].append(s)}
if(e.author)add(2,e.author+' · data through P'+e.cut+' · sent P'+e.source);
if(e.arrival)add(2,'Available P'+e.arrival);
if(e.expired)add(1,'Expired: '+e.expired);
for(const c of e.contrasts||[])add(3,'P'+c.days.join(' / P')+' · '+Object.entries(c.fixed).map(([k,v])=>k+' '+v).join(', ')+' · '+c.varying+' '+c.values.join(' vs '))}}
schedule.value='late';scenario.value='exchange';schedule.onchange=scenario.onchange=desk.onchange=draw;draw()</script>"""


if __name__ == '__main__':
    result = study()
    OUT.write_text(json.dumps(result,separators=(',',':'))+'\n')
    VIEW.write_text(render(result)+'\n')
