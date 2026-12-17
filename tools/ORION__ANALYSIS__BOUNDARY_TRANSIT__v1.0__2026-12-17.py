"""8R. Offline cross-boundary custody experiment with read-only L2 endpoints."""
from dataclasses import dataclass, asdict
from hashlib import sha256
import json
from pathlib import Path
import runpy
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
Q = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__LOCAL_REALITY__v1.0__2026-12-17.py'))
P = Q['P']
OUT = ROOT/'catalog/ORION__RESULTS__BOUNDARY_TRANSIT__v1.0__2026-12-17.json'
VIEW = ROOT/'docs/ORION__MODEL__BOUNDARY_TRANSIT__v1.0__2026-12-17.html'
START, END = 'loc_gu_log_01', 'loc_vel_surak'
DEPART, NOTICE, CHANGE, UPDATE, DUE, LAST = 2, 5, 7, 10, 12, 24
LOAD, PEOPLE, ENERGY = 24, 6, 40
SUPPLY, STOCK, DEMAND = 48, 12, 2
RULE = '8R-fixture-v1'


def endpoints():
    """Use the 8P candidate table alone. Do not replace the replay manifest."""
    driver = runpy.run_path(str(ROOT/'tools/observatory_240_cycle.py'))
    base = driver['GUMASAdvancedEngine'](seed=42)
    base.init_scenario()
    import l2_state
    key = 'location_authority_table'
    record = json.loads(P['OUT'].read_text())['reference_trial']['sources'][key]
    payload = (P['CANON']/record['path']).read_bytes()
    if sha256(payload).hexdigest()!=record['sha256']:
        raise ValueError('location table drift')
    manifest = Path(l2_state.__file__).with_name('l2_source_manifest.json')
    rel, = [Path(x['path']) for x in json.loads(manifest.read_text())['sources']
            if x['source_id']==key]
    if rel.is_absolute() or '..' in rel.parts:
        raise ValueError('unsafe manifest path')
    with TemporaryDirectory() as tmp:
        path = Path(tmp)/rel
        path.parent.mkdir(parents=True,exist_ok=True)
        path.write_bytes(payload)
        bundle = l2_state.build_l2_state_bundle(workspace_root=Path(tmp),base_state=base.get_state())
    nodes = {}
    for location in (START,END):
        node, = [n for n in bundle.logistics_nodes.values() if n['location_id']==location]
        nodes[location] = {k:node[k] for k in ('node_id','name','certainty','logistics_role')}
    return dict(nodes=nodes,table=record,canon_revision=P['PIN'],route=None)


@dataclass(frozen=True)
class Receipt:
    tick: int
    action: str
    units: int
    riders: int
    eta: int | None


def ledger(delay=0, send=True):
    """Comparison inputs. No crew names, ship registration or canonical lane."""
    if type(delay) is not int or not 0<=delay<=10 or type(send) is not bool:
        raise ValueError('unsupported transit')
    if not send:
        return ()
    rows = [Receipt(DEPART,'dispatch',LOAD,PEOPLE,DUE),
            Receipt(NOTICE,'notice',0,0,DUE)]
    if delay:
        rows.extend([Receipt(CHANGE,'hold',0,0,DUE+delay),
                     Receipt(UPDATE,'revision',0,0,DUE+delay)])
    rows.append(Receipt(DUE+delay,'delivery',LOAD,PEOPLE,None))
    return tuple(rows)


def pin(book,cut):
    # Trusted prefix known independently of the reader. No future events in key.
    return Q['digest']([RULE,START,END,[asdict(r) for r in book if r.tick<=cut],cut])


def inbox(rows,cut):
    """Only received communications and physical intake can enter the local journal."""
    return tuple(r for r in rows if r.tick<=cut and r.action in ('notice','revision','delivery'))


def local_view(rows,cut,receipt):
    if type(cut) is not int or not 0<=cut<=LAST:
        raise ValueError('unsupported cut')
    received = sorted(set(inbox(rows,cut)),key=lambda r:r.tick)
    if receipt is None or pin(received,cut)!=receipt:
        return None
    # Independent destination-only reader. No itinerary, source state or ship clock.
    stock,missed,arrived,eta = STOCK,0,0,None
    for tick in range(1,cut+1):
        for r in received:
            if r.tick==tick:
                stock += r.units
                arrived += r.riders
                eta = r.eta
        missed += max(0,DEMAND-stock)
        stock = max(0,stock-DEMAND)
    return dict(stock=stock,used=cut*DEMAND-missed,unserved=missed,arrived=arrived,
                eta=eta,received=bool(arrived))


def account(t,source,aboard,stock,used,missed,riders,spent,eta,delivered):
    if (min(source,aboard,stock,used,missed,*riders,spent,ENERGY-spent)<0 or
            source+aboard+stock+used!=SUPPLY+STOCK+t or sum(riders)!=PEOPLE or
            used+missed!=DEMAND*t):
        raise ValueError('unbalanced custody')
    destination = dict(stock=stock,used=used,unserved=missed,arrived=riders[2],
                       eta=eta,received=delivered)
    return dict(tick=t,source=source,aboard=aboard,people=riders,energy_left=ENERGY-spent,
                spent=spent,destination=destination)


def continuous(book):
    """Forward reference. Produce, burn for prior interval, transfer, then consume."""
    source, aboard, stock, used, missed, spent = SUPPLY,0,STOCK,0,0,0
    people = [PEOPLE,0,0]
    eta, delivered = None,False
    for t in range(LAST+1):
        if t:
            source += 1
            if aboard:
                spent += 2
        for r in book:
            if r.tick!=t:
                continue
            if r.action=='dispatch':
                source -= r.units
                aboard += r.units
                people = [0,r.riders,0]
            if r.action in ('notice','revision'):
                eta = r.eta
            if r.action=='delivery':
                stock += r.units
                aboard -= r.units
                people = [0,0,r.riders]
                delivered,eta = True,None
        if t:
            take = min(DEMAND,stock)
            stock -= take
            used += take
            missed += DEMAND-take
        yield account(t,source,aboard,stock,used,missed,people,spent,eta,delivered)


def recover(rows,cut,expected):
    """Rebuild one time cut by interval arithmetic. Unknown history stays unknown."""
    if type(cut) is not int or not 0<=cut<=LAST:
        raise ValueError('unsupported cut')
    unique = {}
    for r in rows:
        if r.tick>cut:
            continue
        if r.action in unique and unique[r.action]!=r:
            raise ValueError('conflicting receipt')
        unique[r.action] = r
    ordered = sorted(unique.values(),key=lambda r:r.tick)
    if pin(ordered,cut)!=expected:
        raise ValueError('unverified history')
    depart = unique.get('dispatch')
    arrival = unique.get('delivery')
    note = unique.get('revision',unique.get('notice'))
    elapsed = (arrival.tick if arrival else cut)-depart.tick if depart else 0
    withdrawn = depart.units if depart else 0
    handed = arrival.units if arrival else 0
    boarded = depart.riders if depart else 0
    landed = arrival.riders if arrival else 0
    before = arrival.tick-1 if arrival else cut
    early = min(STOCK,before*DEMAND)
    available = STOCK-early+handed
    late = min(available,(cut-before)*DEMAND)
    return account(cut,SUPPLY+cut-withdrawn,withdrawn-handed,available-late,
                   early+late,cut*DEMAND-early-late,[PEOPLE-boarded,boarded-landed,landed],
                   2*elapsed,note.eta if note and not arrival else None,arrival is not None)


def trial(book):
    reference = list(continuous(book))
    # Two separate read orders. The second also sees retransmissions.
    signatures = [pin(book,t) for t in range(LAST+1)]
    a = [recover(book,t,signatures[t]) for t in range(LAST+1)]
    wire = tuple(reversed(book))*2
    b = {t:recover(wire,t,signatures[t]) for t in reversed(range(LAST+1))}
    if any(a[t]!=row or b[t]!=row for t,row in enumerate(reference)):
        raise ValueError('divergent expedition')
    for t,row in enumerate(reference):
        local = inbox(book,t)
        if local_view(tuple(reversed(local))*2,t,pin(local,t))!=row['destination']:
            raise ValueError('destination learned upstream state')
    return dict(records=[asdict(r) for r in book],states=a,hash=Q['digest'](a))


def study():
    return dict(rule=RULE,scope='synthetic transit only',references=endpoints(),
                cases=dict(scheduled=trial(ledger()),delayed=trial(ledger(5)),
                           cancelled=trial(ledger(send=False))),
                sweep=[dict(delay=n,**trial(ledger(n))['states'][-1]['destination'])
                       for n in range(11)])


def review(data):
    return r"""<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Orion 8R · Before the freighter arrives</title>
<style>
*{box-sizing:border-box}body{background:#0b1922;color:#edf4ed;font:16px/1.5 system-ui;margin:0}
main{max-width:1080px;margin:auto;padding:3vw}header,nav,.line{display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap}
header{border-bottom:1px solid #38515c;padding-bottom:15px}header,small,label,output{font:13px/1.45 monospace;letter-spacing:.05em;color:#b9ced3}
h1{font:normal clamp(33px,5vw,58px)/1.1 Georgia;margin:28px 0 10px}p{color:#b6ccd2;margin:10px 0 20px}
button{cursor:pointer;font:inherit;border:1px solid #506972;padding:8px 12px;border-radius:7px;background:#102531;color:white}
button[aria-pressed=true],button:hover{background:#88e2cc;color:#051723}
section{padding:18px;background:#102834;border:1px solid #2c4853;border-radius:14px;margin:16px 0}
input{width:100%;accent-color:#8ce8cf;margin:18px 0}
.cols{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}article{border-top:2px solid #5fbba5;padding:12px 0}
h2{font-size:19px;margin:5px 0}strong,output{font-size:23px;font-weight:500;color:#86e6ce}
table{width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums}td,th{text-align:right;padding:9px 5px;border-bottom:1px solid #34535e}
td:first-child,th:first-child{text-align:left}th{font-size:13px;color:#bcdae3}tr.active{color:#89edd1}
#local{color:#ffcb87}#bars{display:flex;align-items:flex-end;gap:3px;height:96px;margin:12px 0 5px;border-bottom:1px solid #71909f}
#bars i{background:#7bdec8;flex:1}#bars i.current{background:#ffc578}
@media(max-width:670px){.cols{grid-template-columns:1fr;gap:2px}article{padding:6px 0}button{font-size:14px;padding:6px}section{padding:11px}table{font-size:13px}th{font-size:11px}header{margin-top:10px}}
</style><main><header><span>ORION · OBSERVATORY / 8R</span><span>OFFLINE TRANSIT TEST · SYNTHETIC UNITS</span></header>
<h1>Before the freighter arrives</h1>
<p>GU-LOG-01 → Vel‑Surak. Adjacent systems in the map. The shipment, schedule and travel times are hypothetical.</p>
<nav id="cases"></nav>
<section><div class="line"><label for="seek">Simulation tick</label><output id="tick"></output></div>
<input id="seek" type="range" min="0" max="24" value="8">
<nav id="marks"></nav></section>
<div class="cols" id="ledger"></div>
<section><small>VEL‑SURAK · LOCAL KNOWLEDGE</small><h2 id="local" aria-live="polite"></h2>
<div id="description"></div><div id="bars" aria-hidden="true"></div><div class="line"><small>0</small><small>STOCK THROUGH SELECTED TICK</small><small>24</small></div></section>
<h2>Compare the same instant</h2>
<table><thead><tr><th>Case</th><th>Stock</th><th>Used</th><th>Unserved</th><th>Energy spent</th></tr></thead><tbody id="matrix"></tbody></table>
<p>The destination starts with 12 units and requests two per tick. Past shortages remain in the record. Try the delay at ticks 7 and 10 to compare a shipboard change with the later message.</p>
<small>One timeline per case · Forward, reverse and destination-only checks agree. No live ship positions or passenger identities.</small></main>
<script>
const cases=BODY_HERE, el=id=>document.getElementById(id), names={scheduled:'On schedule',delayed:'Five ticks late',cancelled:'No dispatch'};
let selected='delayed';
function button(place,name,fn){let b=document.createElement('button');b.textContent=name;b.onclick=fn;el(place).append(b);return b}
for(let k in cases)button('cases',names[k],()=>{selected=k;draw()}).dataset.k=k;
for(let [t,l] of [[2,'Dispatch'],[5,'Notice'],[7,'Hold'],[10,'Update'],[12,'Due'],[17,'Late arrival'],[24,'Close']])
button('marks',t+' · '+l,()=>{el('seek').value=t;draw()});
function draw(){
const t=+el('seek').value,r=cases[selected].states[t],d=r.destination;
el('tick').textContent=t+' / 24';
for(let b of el('cases').children)b.setAttribute('aria-pressed',b.dataset.k===selected);
el('marks').children[2].hidden=el('marks').children[3].hidden=el('marks').children[5].hidden=selected!=='delayed';
el('marks').hidden=selected==='cancelled';
el('ledger').innerHTML=[['GU-LOG-01',r.source,'Origin inventory'],['In transit',r.aboard,r.energy_left+' energy left'],['Vel‑Surak',d.stock,'Available inventory']].map(([place,v,n],i)=>'<article><small>'+place+'</small><h2><strong>'+v+'</strong> units · '+r.people[i]+' passengers</h2>'+n+'</article>').join('');
el('local').textContent=d.received?'Delivery confirmed':d.eta===null?'No notice received':'Last reported arrival · tick '+d.eta;
el('description').textContent=d.used+' units consumed · '+d.unserved+' units of demand missed · '+d.arrived+' passengers received';
el('bars').innerHTML=cases[selected].states.map((v,i)=>'<i class="'+(i===t?'current':'')+'" style="height:'+(i<=t?Math.max(2,v.destination.stock*4):0)+'px"></i>').join('');
el('matrix').innerHTML=Object.keys(cases).map(k=>{let a=cases[k].states[t],x=a.destination;return '<tr class="'+(k===selected?'active':'')+'"><td>'+names[k]+'</td><td>'+x.stock+'</td><td>'+x.used+'</td><td>'+x.unserved+'</td><td>'+a.spent+'</td></tr>'}).join('')
}
el('seek').oninput=draw;draw()
</script></html>
""".replace('BODY_HERE',json.dumps(data['cases'],separators=(',',':')))


if __name__=='__main__':
    data = study()
    OUT.write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n')
    VIEW.write_text(review(data))
