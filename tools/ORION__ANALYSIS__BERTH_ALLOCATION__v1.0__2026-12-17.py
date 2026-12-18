"""8S. Offline Vel-Surak allocation sensitivity, using 8R transit receipts."""
from dataclasses import dataclass
from pathlib import Path
import json
import runpy

ROOT = Path(__file__).resolve().parents[1]
R = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__BOUNDARY_TRANSIT__v1.0__2026-12-17.py'))
OUT = ROOT/'catalog/ORION__RESULTS__BERTH_ALLOCATION__v1.0__2026-12-17.json'
VIEW = ROOT/'docs/ORION__MODEL__BERTH_ALLOCATION__v1.0__2026-12-17.html'
E, S = 'equipment', 'supplies'
LOAD, DUE, LAST = R['LOAD'], R['DUE'], R['LAST']
RATE, COST = 6, 2
RESERVE = COST*(LOAD//RATE)


@dataclass(frozen=True)
class Message:
    ship: str
    kind: str
    received: int


def messages(urgent=12, tied=False):
    rows = [Message(E,'request',R['NOTICE']), Message(S,'request',R['NOTICE']+(not tied))]
    if urgent is not None:
        rows.append(Message(S,'verified',urgent))
    return tuple(rows)


def received(wire,t):
    known = {}
    for msg in wire:
        if type(msg.received)!=int or msg.received<0 or msg.ship not in (E,S) or msg.kind not in ('request','verified'):
            raise ValueError('invalid message')
        if msg.received>t:
            continue
        key = msg.ship,msg.kind
        if key in known and known[key]!=msg.received:
            raise ValueError('conflicting receipt')
        known[key] = msg.received
    return known


def choose(waiting,known,policy):
    candidates = {k for k in waiting if (k,'request') in known}
    if not candidates:
        return None,'no eligible request'
    if policy in ('verified','grace'):
        candidates = {k for k in candidates if (k,'verified') in known} or candidates
    first = min(known[k,'request'] for k in candidates)
    winners = {k for k in candidates if known[k,'request']==first}
    if len(winners)!=1:
        return None,'precedence unresolved'
    return winners.pop(),'admitted'


def simulate(wire,policy='verified',power=16,delays=(0,0)):
    if policy not in ('verified','queue','grace') or type(power)!=int or power<0:
        raise ValueError('invalid policy or energy')
    wire = tuple(wire)
    # Two independent 8R approaches. In this branch delivery means reaching
    # the holding point. Only local unloading credits the destination.
    ships = (E,S)
    if len(delays)!=2:
        raise ValueError('two transits required')
    books = {k:R['ledger'](lag) for k,lag in zip(ships,delays)}
    left = {k:LOAD for k in ships}
    wait = dict.fromkeys(ships,0)
    done = {}
    stock = R['STOCK']
    missed = used = spent = idle = 0
    active = None
    frames = []
    for t in range(1,LAST+1):
        known = received(wire,t)
        here = set()
        energy = {}
        for k,book in books.items():
            approach = R['recover'](book,t,R['pin'](book,t))
            if approach['destination']['received']:
                here.add(k)
            energy[k] = approach['energy_left']
        waiting = {k for k in here if left[k]}
        reason = 'in service' if active else 'idle'
        if active is None and waiting:
            if power-spent<RESERVE:
                reason = 'insufficient reserve'
            elif policy=='grace' and t==DUE and len(waiting)==2 and not any((k,'verified') in known for k in waiting):
                reason = 'one tick review'
            else:
                active,reason = choose(waiting,known,policy)
        for k in waiting-{active}:
            wait[k] += 1
        served = active
        if active:
            left[active] -= RATE
            spent += COST
            if active==S:
                stock += RATE
            if left[active]==0:
                done[active] = t
                active = None
        taken = min(stock,R['DEMAND'])
        used += taken
        stock -= taken
        missed += R['DEMAND']-taken
        if t>=DUE and E not in done:
            idle += 1
        # Anonymous passengers remain with their vessel until completion.
        riders = len(done)*R['PEOPLE']
        remaining = {k:energy[k]-wait[k] for k in ships}
        if (spent>power or min(remaining.values())<0 or min(left.values())<0 or
                stock+used+left[S]!=R['STOCK']+LOAD or used+missed!=t*R['DEMAND'] or
                spent*RATE!=COST*(2*LOAD-sum(left.values()))):
            raise ValueError('balance failure')
        frames.append(dict(t=t,berth=served,reason=reason,verified=(S,'verified') in known,
                           alongside_or_waiting=sorted(waiting),port_left=power-spent,
                           ship_energy=remaining,aboard=dict(left),disembarked=riders,
                           stock=stock,used=used,missed=missed,idle_ticks=idle))
    return dict(power=power,policy=policy,done=done,wait=wait,frames=frames)


def study():
    cases = {}
    for power in (7,8,12,16):
        for at in (12,13,None):
            for policy in ('queue','verified','grace'):
                cases[f'{power}-{at}-{policy}'] = simulate(messages(at),policy,power)
    frames = {}
    for run in cases.values():
        refs = []
        for row in run['frames']:
            key = R['Q']['digest'](row)[:16]
            if frames.setdefault(key,row)!=row:
                raise ValueError('frame collision')
            refs.append(key)
        run['frames'] = refs
    return dict(frames=frames,scope='synthetic single berth',endpoints=R['endpoints'](),cases=cases,
                tie=simulate(messages(None,True)),late_ship=simulate(messages(),delays=(0,1)))


def review(data):
    # Use recorded outputs only. No policy or physics duplicated in the browser.
    return r"""<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Orion 8S · One berth, two freighters</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#091921;color:#f3f5ec;font:16px/1.5 system-ui}
main{width:min(1040px,94%);margin:32px auto}header,.line{display:flex;justify-content:space-between;flex-wrap:wrap;gap:8px}
header,small,label{color:#b1cccf;font:13px/1.6 monospace}header{border-bottom:1px solid #456270;padding-bottom:12px}
h1{font:normal clamp(32px,5vw,54px) Georgia;margin:24px 0 12px}p{color:#bfd1d5;margin:8px 0 20px}
section{background:#102b37;border:1px solid #28505e;border-radius:12px;padding:18px;margin:14px 0}
label{flex:1;min-width:150px}select{width:100%;display:block;background:#0a1e28;color:white;padding:10px;border:1px solid #426674;border-radius:6px;font:16px system-ui}
input{width:100%;accent-color:#8ee0ca}h2{font-size:18px;margin:8px 0}strong{color:#8ee0ca}em{font-style:normal;color:#ffbc82}
.track{display:grid;grid-template-columns:repeat(13,1fr);gap:3px;margin:8px 0 16px}
i{font:14px/42px monospace;text-align:center;background:#203c49;color:white;border-radius:3px}
.equipment{background:#ffbc82;color:#10232b}.supplies{background:#8ee0ca;color:#10232b}.here{outline:2px solid white;outline-offset:1px}
table{border-collapse:collapse;width:100%;font-variant-numeric:tabular-nums}th,td{padding:10px 4px;text-align:right;border-bottom:1px solid #32515e}th{color:#b1cccf;font-size:13px}td:first-child,th:first-child{text-align:left}.active{color:#8ee0ca}
@media(max-width:640px){section{padding:10px}i{font-size:11px}table{font-size:13px}th{font-size:11px}.track{gap:2px}}
</style><main>
<header><span>ORION / 8S · VEL‑SURAK</span><span>OFFLINE EXPERIMENT · SYNTHETIC UNITS</span></header>
<h1>One berth, two freighters</h1>
<p>Both ships arrive at tick 12. Equipment requested the berth first. When does the port learn the other cargo is urgent?</p>
<section><div class="line"><label>Handling energy<select id="power"><option>7</option><option>8</option><option>12</option><option selected>16</option></select></label>
<label>Urgency verified<select id="at"><option value="12">At arrival</option><option selected value="13">One tick later</option><option value="None">Never</option></select></label>
<label>Proposed rule<select id="policy"><option value="queue">Request order</option><option selected value="verified">Verified priority</option><option value="grace">One-tick review</option></select></label></div>
<p>Each load takes four ticks and eight energy units. Work already started continues to completion.</p>
<div class="line"><small>BERTH USE · FULL RUN</small><small><em>■ Equipment</em> &nbsp; <strong>■ Supplies</strong> &nbsp; ▪ Idle</small></div>
<div class="track" id="track"></div>
<label for="tick" id="now"></label><input id="tick" type="range" min="12" max="24" value="13">
<div id="status" aria-live="polite"></div></section>
<h2>Outcomes at tick 24</h2><table><thead><tr><th>Rule</th><th>Missed demand</th><th>Equipment wait¹</th><th>Passengers ashore</th></tr></thead><tbody id="rows"></tbody></table>
<p>¹ Ticks without a complete equipment load, starting at tick 12. Missed demand counts units of supplies. These costs have different units and no assigned exchange rate.</p>
<small>Vel‑Surak is a mapped endpoint. This test establishes no local law, actual shipment or berth capacity.</small></main>
<script>
const [frames,runs]=CASES_HERE,$=id=>document.getElementById(id);
function draw(){
const lookup=p=>runs[$('power').value+'-'+$('at').value+'-'+p].map(id=>frames[id]),k=$('policy').value,t=+$('tick').value,arr=lookup(k),r=arr[t-1];
$('track').innerHTML=arr.slice(11).map(x=>'<i class="'+x.berth+(x.t===t?' here':'')+'" title="'+(x.berth||x.reason)+'">'+x.t+'</i>').join('');
$('now').textContent='TICK '+t+' · '+(r.verified?'URGENCY VERIFIED':'URGENCY UNCONFIRMED');
$('status').innerHTML='<h2>'+(r.berth||'Idle')+' · '+r.reason+'</h2>'+r.port_left+' energy left · '+r.missed+' demand missed · '+r.disembarked+' passengers ashore<br>Still aboard: '+r.aboard.equipment+' equipment units and '+r.aboard.supplies+' supply units.';
$('rows').innerHTML=[...$('policy').options].map(o=>{let x=lookup(o.value).at(-1);return '<tr class="'+(o.value===k?'active':'')+'"><td>'+o.text+'</td><td>'+x.missed+'</td><td>'+x.idle_ticks+'</td><td>'+x.disembarked+'</td></tr>'}).join('')
}
document.querySelectorAll('select,input').forEach(el=>el.oninput=draw);draw()
</script></html>
""".replace('CASES_HERE',json.dumps([data['frames'],{k:v['frames'] for k,v in data['cases'].items()}],separators=(',',':')))


if __name__=='__main__':
    data = study()
    OUT.write_text(json.dumps(data,indent=2)+'\n')
    VIEW.write_text(review(data))
