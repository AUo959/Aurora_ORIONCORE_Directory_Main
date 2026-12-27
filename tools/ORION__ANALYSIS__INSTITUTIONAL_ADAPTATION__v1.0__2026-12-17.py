"""8T. Offline policy trials over repeated 8S arrivals, with explicit custody."""
import json
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
S = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__BERTH_ALLOCATION__v1.0__2026-12-17.py'))
R = S['R']
SOC = runpy.run_path(str(ROOT/'tools/mech_gov_001.py'))['PopulationGrievanceModel']
OUT = ROOT/'catalog/ORION__RESULTS__INSTITUTIONAL_ADAPTATION__v1.0__2026-12-17.json'
VIEW = ROOT/'docs/ORION__MODEL__INSTITUTIONAL_ADAPTATION__v1.0__2026-12-17.html'
E,U = S['E'],S['S']
WINDOW, COST, RATE = 12,S['COST'],S['RATE']
POLICIES = ('baseline','lots','reserve','parallel','bank','upgrade','adaptive','rules','review')
TIMING = {'prompt':[12]*12,'late':[13]*12,'mixed':[13,None,12,13]*3,'silent':[None]*12}
# One 8R approach per incoming manifest. Arrival begins port handling.
APPROACH = R['recover'](R['ledger'](),S['DUE'],R['pin'](R['ledger'](),S['DUE']))
LIMIT = APPROACH['energy_left']-4


def simulate(policy, timing, power=12, threshold=2, arrivals=None, *, earliest=1, split_until=None):
    """Every period has its own local 8S clock. No future message is read."""
    if policy not in POLICIES or type(power)!=int or power<0 or type(threshold)!=int or threshold<1:
        raise ValueError('invalid experiment')
    if arrivals is None:
        arrivals = [(E,U)]*len(timing)
    if len(arrivals)!=len(timing):
        raise ValueError('missing schedule')
    ships, history = {}, []
    memory = SOC(seed=42)
    stock = max(0,R['STOCK']-(S['DUE']-1)*R['DEMAND'])
    streak = 0
    reform = 1 if policy=='upgrade' else None
    petition = None
    bank = 0
    for period,(notice,loads) in enumerate(zip(timing,arrivals),1):
        if len(loads)!=len(set(loads)) or not set(loads)<={E,U}:
            raise ValueError('ambiguous manifest')
        building = policy!='rules' and reform is not None and 0<=period-reform<2
        commissioned = policy!='rules' and reform is not None and period-reform>=2
        extra = 4 if commissioned else 0
        capital = 2 if building else 0
        budget = power+bank+extra-capital
        if budget<0:
            raise ValueError('unfunded construction')
        energy = budget
        split = policy in ('lots','reserve','parallel') or (
            policy in ('adaptive','rules') and reform is not None and period>=reform)
        if policy == 'rules' and split_until is not None and period > split_until:
            split = False
        # Staged request receipts by consignment. Old requests remain eligible.
        for cargo in loads:
            ships[period,cargo] = dict(left=R['LOAD'],wait=0,urgent=False,status='waiting',
                                      wire=S['messages'](notice),spent=0)
        missed = 0
        unload = {E:0,U:0}
        active = {}
        schedule = []
        for step in range(WINDOW):
            clock = S['DUE']+step
            waiting = {}
            for key,ship in ships.items():
                if ship['status']!='waiting':
                    continue
                birth,cargo = key
                seen = S['received'](ship['wire'],clock+(period-birth)*WINDOW)
                if (cargo,'request') in seen:
                    ship['urgent'] = (cargo,'verified') in seen
                    waiting[key] = (not ship['urgent'],birth,seen[cargo,'request'])
            hold = (policy=='reserve' and step==0 and (period,U) in waiting and
                    not ships[period,U]['urgent'] and (period,E) in waiting)
            # Reserve energy before starting a lot. No commitments beyond this period.
            while waiting and not hold and len(active)<(2 if policy=='parallel' else 1):
                rank = min(waiting.values())
                eligible = [k for k,v in waiting.items() if v==rank]
                if len(eligible)!=1:
                    break
                k = eligible[0]
                need = ships[k]['left']//RATE
                available = min(WINDOW-step,energy//COST)
                length = need if need<=available else (2 if split and available>=2 else 0)
                if not length:
                    break
                energy -= length*COST
                active[k] = length
                ships[k]['status'] = 'working'
                del waiting[k]
            schedule.append([f'{i}-{c}' for i,c in active])
            for k in list(active):
                ship = ships[k]
                ship['left'] -= RATE
                ship['spent'] += COST
                unload[k[1]] += RATE
                if k[1]==U:
                    stock += RATE
                active[k] -= 1
                if not active[k]:
                    del active[k]
                    ship['status'] = 'waiting' if ship['left'] else 'complete'
            for k in waiting:
                ship = ships[k]
                ship['wait'] += 1
                if ship['wait']==LIMIT:
                    ship['status'] = 'withdrawn'
            take = min(stock,R['DEMAND'])
            stock -= take
            missed += R['DEMAND']-take
        if active or energy<0:
            raise ValueError('overcommitment')
        bank = min(4,energy) if policy=='bank' else 0
        unmet = {c:sum(s['left'] for k,s in ships.items() if k[1]==c) for c in (E,U)}
        ashore = sum(s['status']=='complete' for s in ships.values())*R['PEOPLE']
        withdrawn = sum(s['status']=='withdrawn' for s in ships.values())
        if any(s['left']+s['spent']//COST*RATE!=R['LOAD'] for s in ships.values()):
            raise ValueError('custody mismatch')
        memory.tick()
        if missed:
            memory.record('fixture','hardship',importance=max(1,5*missed/(WINDOW*R['DEMAND'])))
        elif history and history[-1]['missed']:
            memory.record('fixture','relief',importance=2.5)
        # A review can be requested only after completed periods. The adaptive
        # comparison has explicit prior approval to act from the following period.
        bad = missed>0 or sum(unmet.values())>sum(history[-1]['aboard'].values() if history else ())
        streak = streak+1 if bad else 0
        if petition is None and streak>=threshold:
            petition = period
            if policy in ('adaptive','rules'):
                reform = max(period+1, earliest)
        history.append(dict(period=period,missed=missed,stock=stock,delivered=unload,
                            aboard=unmet,withdrawn=withdrawn,ashore=ashore,handling=budget-energy,
                            capital=capital,extra=extra,stored=bank,unused=energy-bank,
                            pressure=round(memory.grievance_pressure('fixture'),5),
                            stressed=bad,slots=schedule))
    def total(field):
        return sum(row[field] for row in history)
    return dict(history=history,review_after=petition,change_from=reform,
                missed=total('missed'),capital=total('capital'),extra=total('extra'),
                handling=total('handling'),unused=total('unused'),
                manifests={f'{i}-{c}':dict(status=s['status'],aboard=s['left'],
                            riders=0 if s['status']=='complete' else R['PEOPLE'],
                            remaining_energy=APPROACH['energy_left']-s['wait'])
                           for (i,c),s in ships.items()})


def study():
    runs = {name:{p:simulate(p,sequence) for p in POLICIES} for name,sequence in TIMING.items()}
    return dict(scope='synthetic comparison',endpoints=R['endpoints'](),runs=runs,
                thresholds={str(i):simulate('adaptive',TIMING['mixed'],threshold=i)
                            for i in range(1,7)})


def review(data):
    def compact(run):
        return dict(change=run['change_from'],review=run['review_after'],
                    rows=[{k:v for k,v in row.items() if k!='slots'} for row in run['history']])
    payload = {key:{k:compact(v) for k,v in group.items()} for key,group in data['runs'].items()}
    payload['threshold'] = {k:compact(v) for k,v in data['thresholds'].items()}
    return r"""<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Orion 8T · The cost of waiting</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#081722;color:#ebf4f5;font:16px/1.5 system-ui}
main{max-width:1090px;margin:auto;padding:3vw}header,.line{display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap}
header,small,label{font:13px/1.55 monospace;color:#b3cbd5}header{border-bottom:1px solid #304857;padding-bottom:14px}
h1{font:normal clamp(32px,5vw,54px) Georgia;margin:24px 0 10px}p{color:#b6cbd6;margin:10px 0 20px}
section{background:#10293a;border:1px solid #264457;padding:18px;border-radius:14px;margin:16px 0}
select{display:block;background:#0d202f;color:white;border:1px solid #567589;border-radius:6px;width:100%;font:16px system-ui;padding:9px}label{flex:1;min-width:165px}
h2{font-size:18px;margin:14px 0 6px}b{color:#84ead4}em{color:#ffbd85;font-style:normal}
#chart{display:grid;grid-template-columns:repeat(12,1fr);gap:5px;margin:22px 0 4px}
.bucket{display:flex;align-items:end;justify-content:center;gap:3px;height:115px;border-bottom:1px solid #93a7ac}
i{width:34%;background:#ffbd85}i+i{background:#84ead4}button{border:0;background:none;color:#bed9e2;font-size:14px;padding:0;cursor:pointer}
button[aria-pressed=true]{background:#255369;border-radius:5px;color:white}
table{border-collapse:collapse;width:100%;text-align:right;font-variant-numeric:tabular-nums}th,td{border-bottom:1px solid #284657;padding:9px 6px}th{color:#adccd7;font-size:13px}td:first-child,th:first-child{text-align:left}.chosen{color:#84ead4}
@media(max-width:650px){section{padding:11px}#chart{gap:2px}table{font-size:13px}th,td{padding:7px 2px}th{font-size:11px}.bucket{gap:1px}header{margin-top:9px}}
</style><main><header><span>ORION / 8T · VEL‑SURAK</span><span>12 ARRIVAL PERIODS · OFFLINE STUDY</span></header>
<h1>The cost of waiting</h1>
<p>Two loads arrive every period. Each takes eight energy units to unload. The port receives twelve. Which changes actually help?</p>
<section><div class="line"><label>Urgency messages<select id="timing"><option value="mixed">Mixed delays</option><option value="prompt">All on time</option><option value="late">All one tick late</option><option value="silent">None received</option><option value="threshold">Review threshold · mixed</option></select></label>
<label>Policy or trigger<select id="policy"></select></label></div>
<p id="note"></p><div class="line"><strong>Missed supply demand</strong><small><em>■ Full loads</em> &nbsp; <b>■ Selected</b></small></div>
<div id="chart"></div><small>Choose a period to inspect it. Each bar spans 0–24 units.</small>
<div id="detail" aria-live="polite"></div></section>
<h2>After twelve periods</h2>
<table><thead><tr><th>Policy</th><th>Missed units / periods affected</th><th>Units aboard</th><th>Ships withdrawn</th><th>People ashore</th></tr></thead><tbody id="summary"></tbody></table>
<p>Withdrawn ships leave this queue with their remaining cargo and passengers. No onward journey is assumed. Added energy is external. Counts use hypothetical units and service rules.</p>
<small>Mixed delays repeat late, absent, prompt, late. The review threshold counts consecutive periods with unmet supply demand or an increase in total cargo still aboard.</small>
</main><script>
const data=DATA_HERE,$=id=>document.getElementById(id);
const names={baseline:'Full loads',review:'Review only',lots:'Half loads',reserve:'Urgency hold',parallel:'Two berths',bank:'Store energy',upgrade:'Invest now',adaptive:'Adapt + invest',rules:'Adapt rules'};
const notes={baseline:'Reserve the full cost before unloading.',review:'Record a review request. Continue the original rule.',lots:'Allow a half load when the full load cannot be handled.',reserve:'Use half loads and wait one tick for verification when the new pair competes.',parallel:'Two berths share the same energy. Half loads are permitted.',bank:'Keep up to four unused energy units for the next period.',upgrade:'Spend two units in each of the first two periods. Receive four extra per period thereafter.',adaptive:'After review, allow half loads and fund a two-period upgrade.',rules:'After review, allow half loads without adding power.'};
let period=2;
function reset(){const choice=$('policy');choice.replaceChildren();for(const k in data[$('timing').value])choice.add(new Option(names[k]||k+' stressed periods',k));choice.value=$('timing').value==='threshold'?'2':'adaptive';draw()}
function draw(){
 const mode=$('timing').value,k=$('policy').value,g=data[mode],run=g[k],base=data[mode==='threshold'?'mixed':mode].baseline;
 $('note').textContent=(notes[k]||notes.adaptive)+' Review: '+(run.review?'after period '+run.review:'not triggered')+'. Change: '+(run.change?'period '+run.change:'none')+'.';
 $('chart').replaceChildren();
 run.rows.forEach((r,i)=>{const button=document.createElement('button');button.innerHTML='<div class="bucket"><i style="height:'+4*base.rows[i].missed+'px"></i><i style="height:'+4*r.missed+'px"></i></div>'+(i+1);
 button.setAttribute('aria-pressed',period===i);button.setAttribute('aria-label','Period '+(i+1)+', missed '+r.missed+' versus '+base.rows[i].missed);button.onclick=()=>{period=i;draw();$('chart').children[i].focus()};$('chart').append(button)});
 const r=run.rows[period];
 $('detail').innerHTML='<h2>Period '+r.period+' · <b>'+r.missed+' missed</b> vs '+base.rows[period].missed+'</h2>Unloaded '+r.delivered.equipment+' equipment and '+r.delivered.supplies+' supplies. Energy: '+r.handling+' handling, '+r.capital+' investment, '+r.extra+' additional supply.<br>Remembered pressure: '+r.pressure+' (illustrative).';
 $('summary').innerHTML=Object.entries(g).map(([id,x])=>{const last=x.rows.at(-1);return '<tr class="'+(id===k?'chosen':'')+'"><td>'+(names[id]||id+' periods')+'</td><td>'+x.rows.reduce((s,y)=>s+y.missed,0)+' / '+x.rows.filter(y=>y.missed>0).length+'</td><td>'+(last.aboard.equipment+last.aboard.supplies)+'</td><td>'+last.withdrawn+'</td><td>'+last.ashore+'</td></tr>'}).join('')
}
$('timing').onchange=reset;$('policy').onchange=draw;reset()
</script></html>
""".replace('DATA_HERE',json.dumps(payload,separators=(',',':')))


if __name__=='__main__':
    data = study()
    OUT.write_text(json.dumps(data,ensure_ascii=False,separators=(',',':'))+'\n')
    VIEW.write_text(review(data))
