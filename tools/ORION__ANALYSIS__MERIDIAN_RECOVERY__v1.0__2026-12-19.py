"""9U. Offline recovery geometry and fail-closed custody fixtures."""
import json
import math
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
T = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__SPOKE_RESCUE__v1.0__2026-12-19.py'))
F = T['Q']['G']['F']
OUT = ROOT/'catalog/ORION__RESULTS__MERIDIAN_RECOVERY__v1.0__2026-12-19.json'
VIEW = ROOT/'docs/ORION__MODEL__MERIDIAN_RECOVERY__v1.0__2026-12-19.html'
PITCH = 2*T['Z']
OMEGA = T['E']['W']
METHODS = ('Side collar','Axial cradle','Sealed capsule')
CHECKS = ('support','intact','ring','interface','seal','power','proof','release',
          'brake','travel','receiver','stow','landing','clearance','retention')


def geometry(i):
    if type(i) is not int or not 0 <= i <= 200:
        raise ValueError('unknown stop')
    a = T['point']('Parallel',i/200,-1)
    b = T['point']('Parallel',i/200,1)
    distance = math.dist(T['point']('Parallel',0,1),b)
    # Entire conservative 2.2 m radius travelling cradle sweeps across z=0.
    y = a[1]
    return dict(stop=i, radius=math.hypot(y,a[2]), distance=distance,
                rail_margin=math.hypot(y,a[2])-T['HUB']-2*T['RAD'],
                sweep_margin=y-T['HUB']-2*T['RAD'],
                bearing_margin=y-T['RAD']-10,
                radial_N_t=1000*OMEGA**2*y,
                bridge_Nm_t=1000*OMEGA**2*y*PITCH/4,
                axial_edge=abs(a[0])+T['HALF']+1.3+.2)


def recover(i, method, checks, delay=0, speed=.05):
    """Requirements trial only. Missing proof never advances a gate."""
    if method not in METHODS or delay < 0 or speed <= 0:
        raise ValueError('invalid trial')
    geo = geometry(i)
    full = method == METHODS[2]
    holder = 'Original'
    trace = []
    def event(note):
        trace.append([holder,note])
    def halt(note):
        event(note)
        return dict(trace=trace, finish=None, margin=None, resource_margin=None)
    def ok(key):
        return checks.get(key) is True
    event('Arrest assumed')
    if not ok('support') or not ok('intact'):
        return halt('Structure or vessel unverified')
    if geo['sweep_margin'] <= 0 and not ok('ring'):
        return halt('Ring conflict unresolved')
    if not ok('interface') or not ok('clearance'):
        return halt('Required hardware unverified')
    event('Rescue carrier arrested alongside')
    if full:
        if not all(ok(k) for k in ('power','brake','proof','retention')):
            return halt('Independent services, brake or load proof missing')
        holder = 'Original + bridge'
        event('Both ends captured and load verified')
        if not ok('release'):
            return halt('Original release unconfirmed')
        holder = 'Bridge'
        event('Original released')
        if not ok('travel'):
            return halt('Midspan hold on captive bridge')
        if not ok('receiver'):
            return halt('Receiver proof absent. Retain bridge')
        holder = 'Bridge + rescue'
        event('Rescue restraints proven')
        holder = 'Rescue'
        event('Bridge unloaded')
        if not ok('stow'):
            return halt('Retraction unconfirmed. No departure')
    else:
        if not T['E']['D']['C']['X']['release'](True,True,True,checks.get('seal'),True):
            return halt('Connection unverified. Doors remain closed')
        holder = 'Rescue'
        event('Hypothetical six-person transfer complete')
        if not ok('stow'):
            return halt('Connection not clear')
    if not ok('landing'):
        return halt('Rim reception unconfirmed')
    base = T['clock'](geo['distance'],delay=delay)
    # Replace only the 60 + 6*30 s transfer term. Keep capture and rim handover.
    exchange = 60+30+math.ceil(PITCH/speed)+60+60
    finish = base['finish']+(exchange-240 if full else 0)
    holder = 'Rim'
    event('Conditional handover')
    seconds = min(F['budget'](6 if full else 8,1.5).values())
    return dict(trace=trace,finish=finish,margin=base['margin']+base['finish']-finish,
                resource_margin=round(seconds-finish,1))


def study():
    stations = [geometry(i) for i in range(201)]
    gates = dict.fromkeys(CHECKS,True)
    modes = {}
    for m in METHODS:
        modes[m] = [dict(stop=g['stop'],**recover(g['stop'],m,gates)) for g in stations]
    return dict(stations=stations, pitch=PITCH, side=PITCH-2*T['SHELL'],
                modes=modes, faults={k:recover(200,METHODS[2],{**gates,k:None})
                                     for k in CHECKS if k!='seal'},
                late= recover(200,METHODS[2],gates,900),
                existing=[recover(100,m,dict(support=True,intact=True)) for m in METHODS],
                collar_fault=recover(100,METHODS[0],{**gates,'seal':None}))


def render(data):
    return """<!doctype html><html lang=en><meta charset=utf-8>
<meta name=viewport content="width=device-width,initial-scale=1"><title>Orion | Meridian recovery</title>
<style>
*{box-sizing:border-box}body{background:#071a28;color:#e4f1f4;font:16px/1.5 system-ui;max-width:1020px;margin:auto;padding:3vw}
small,h2{color:#88dfce}h1,h2{line-height:1.2}section{background:#112c3e;border:1px solid #30566a;padding:1rem;margin:1em 0;border-radius:14px}
select{max-width:100%;font:inherit;background:#193d54;color:white;border:1px solid #618395;padding:.45em;border-radius:8px}input{width:100%;accent-color:#8bdcc6}
p{color:#bdd2dc}strong{color:#ffce86}svg{width:100%;max-height:350px}text{fill:#e5f0f4;font:15px system-ui;text-anchor:middle}
main{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(300px,100%),1fr));gap:1rem}
</style><small>ORION　 /　 9U　 •　 ENGINEERING REVIEW</small><h1>Recovering a stopped Meridian car</h1>
<p>Concept comparison · intact vessel · two independently arrested vehicles. No recovery hardware is qualified.</p>
<label>Method <select id=method></select></label>
<section><svg viewBox="0 0 640 315" id=diagram aria-label="Axial plan of passenger and recovery positions"></svg>
<label>Stop · <strong id=where></strong><input type=range min=0 max=200 value=100 id=stop></label>
<p id=gap></p></section>
<main><section><h2>Conditional timing</h2><output id=time></output>
<p>Assumes successful hardware, controls and ring isolation. Both person-transfer cases use the same 9E clock.</p></section>
<section><h2>Load path</h2><output id=load></output><p>Static comparison per moving tonne. No structural rating implied.</p></section></main>
<section><h2>Sealed capsule · hub fault trials</h2>
<label>Withhold confirmation <select id=fault></select></label><ol id=trace></ol>
<p>Standalone full-distance test. A hold identifies required support. It does not establish safe waiting time or recovery.</p></section>
<script>
const d=DATA,el=id=>document.getElementById(id),fmt=x=>x.toFixed(2);
for(const m in d.modes)el('method').add(new Option(m,m));el('method').value='Sealed capsule';
for(const k in d.faults)el('fault').add(new Option(k,k));el('fault').value='travel';
function draw(){
 const m=el('method').value,i=+el('stop').value,g=d.stations[i],a=d.modes[m][i],full=m==='Sealed capsule';
 let h='';
 for(const x of [192,448])h+='<rect x="'+(x-110)+'" y="34" width="220" height="230" rx="8" fill="#183849" stroke="#7592a1" stroke-dasharray="6 4"/>';
 const box=(x,y,w,r,c)=>'<rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+r+'" rx="6" fill="'+c+'"/>';
 if(full){h+=box(180,46,280,12,'#e9ae60')+box(180,239,280,12,'#e9ae60')+box(368,59,160,180,'#225753')}
 else h+=box(368,59,160,180,'#198579');
 h+=box(112,59,160,180,'#336ea5');
 if(m==='Side collar')h+=box(272,117,96,65,'#d0984b');
 if(m==='Axial cradle')h+=box(159,4,322,55,'#a57842');
 el('diagram').innerHTML=h+'<text x="192" y="154">Passenger</text><text x="448" y="154">'+(full?'Empty saddle':'Rescue cabin')+'</text><text x="320" y="295"></text>';
 el('diagram').lastElementChild.textContent='Top view · '+(full?'paired transfer rails':m)+' · schematic';
 el('where').textContent=fmt(g.radius)+' m radius';
 el('gap').textContent=(g.sweep_margin<=0?'Hold for ring isolation. ':'Outside the ring screen. ')+(full?fmt(d.pitch)+' m lateral stroke.':m==='Side collar'?fmt(d.side)+' m between shells.':fmt(g.axial_edge)+' m from spoke midplane to outer trial edge.');
 el('time').innerHTML='<strong>'+a.finish+' s to rim</strong><br>'+a.margin+' s against 30 minutes<br>'+a.resource_margin+' s against elevated 9F budget';
 el('load').textContent=full?fmt(g.radial_N_t/1000)+' kN on bridge · '+fmt(g.bridge_Nm_t/1000)+' kN·m equivalent peak bending.':'Passengers must cross a proven pressure connection. Original capsule remains on the failed carrier.';
 el('trace').innerHTML=d.faults[el('fault').value].trace.map(([k,v])=>'<li><strong>'+k+'</strong> · '+v+'</li>').join('');
}
document.oninput=draw;draw()</script></html>""".replace('DATA',json.dumps(data,separators=(',',':')))


if __name__ == '__main__':
    data = study()
    OUT.write_text(json.dumps(data,separators=(',',':'))+'\n')
    VIEW.write_text(render(data))
