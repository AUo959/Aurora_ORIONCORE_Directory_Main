"""9M. Offline pressure boundaries over the 9C circulation graph."""
import json
import runpy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
L = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__STATION_INTEGRATION__v1.0__2026-12-18.py'))
C = L['K']['C']
OUT = ROOT/'catalog/ORION__RESULTS__PRESSURE_ARCHITECTURE__v1.0__2026-12-18.json'
VIEW = ROOT/'docs/ORION__MODEL__PRESSURE_ARCHITECTURE__v1.0__2026-12-18.html'
BASE = C['network'](access=('deck', 'bay'))
RING = C['RING']
ZONES = {s: [s] for s in RING}
ZONES.update({
    'Rotating lock': ['Rotor'],
    'Fixed transfer': ['Hub', 'Crossover'],
    'Reception': ['Reception'], 'Medical and labs': ['Medical'],
    'Command': ['Station command'], 'Lobby': ['Watch lobby'],
    'Engineering': ['Engineering'], 'Operations': ['Operations'],
    'Core gate': ['Core threshold'], 'Forward refuge': ['Refuge'],
    'Upper collar': ['Upper collar'], 'Arena': ['Observatory deck', 'Walking floor'],
    'Reserve collar': ['Reserve collar'], 'Lower collar': ['Lower collar'], 'MCP lock': ['MCP crew lock']
})
REFUGES = ['Refuge', 'Transfer 0', 'Transfer 4']


def trial(loss=(), *, split=False, bearing=True, service=True):
    """Compare candidate paths after verified isolation. Never infer travel times."""
    bad = {node for zone in loss for node in ZONES[zone]}
    graph = {n: [] for nodes in ZONES.values() for n in nodes if n not in bad}

    if not split:
        graph.pop('Reserve collar', None)

    def link(a, b):
        if a in graph and b in graph:
            for src, dst in ((a,b), (b,a)):
                graph[src].append((dst, 1, 'boundary', 0))

    for a, edges in BASE.items():
        for b, _, mode, _ in edges:
            if a >= b or (mode == 'service' and not service):
                continue
            if mode.startswith('spoke'):
                link('Rotor', b if a == 'Hub' else a)
            elif mode == 'reserve tube' and split:
                link('Refuge', 'Reserve collar')
            else:
                link(a,b)
    if bearing is True:
        link('Rotor','Hub')
    if split:
        link('Reserve collar','Observatory deck')
    # No 9C floor journey across the unbridged 9L gap.
    return graph





def assess(loss=(), aft=False, **options):
    graph = trial(loss, **options)

    targets = [r for r in REFUGES if r in graph]
    if aft:
        targets += [n for n in ('Medical', 'Engineering') if n in graph]
    isolated = [n for n in graph if not any(C['route'](graph,n,r) for r in targets)]
    return dict(unserved=isolated, edges=[[n,b] for n in graph for b,*_ in graph[n] if n<b],
                present=list(graph), shelters=targets)


def crossing(position, failed, signals=(True,)*5):
    """Snapshot after alarm. A and B are sides of a two-door lock."""
    if position not in ('A sill','Inside','B sill') or failed not in ('A','B','Lock'):
        raise ValueError('unknown state')
    if position != 'Inside':
        side = position[0]
        return ('Exposure possible' if failed in (side,'Lock') else 'Occupied sill',
                'Inhibit motion at '+side+'. Keep opposite door shut. Request assistance.')
    if failed == 'Lock':
        return ('Exposure possible','No automatic release. Request rescue.')
    if not C['X']['release'](*signals):
        return ('Hold','Keep both doors shut. Request assistance. Endurance unknown.')
    return ('Eligible toward '+('B' if failed=='A' else 'A'),
            'Local release permitted after independent checks. No movement assumed.')


def study():
    return {
        'cases': {name: [assess([name], split=s) for s in (False,True)]
                  for name in ZONES if name != 'Reserve collar'},
        'reserve_loss': assess(['Reserve collar'],split=True),
        'aft': assess(['Fixed transfer'], aft=True),
        'bearing': assess(bearing=False),
        'service': assess(service=False),
        'crossings': [[p,f,ok,*crossing(p,f,(True,True,True,ok,True))]
                      for p in ('A sill','Inside','B sill') for f in ('A','B','Lock')
                      for ok in (True,False)]
    }


def render(data):
    return """<!doctype html><html lang=en><meta charset=utf-8>
<meta name=viewport content="width=device-width, initial-scale=1">
<title>Orion • 9M | Pressure boundaries</title>
<style>
body{background:#071723;color:#deebef;font:16px/1.55 system-ui;margin:auto;max-width:980px;padding:3vw}
h1,h2{line-height:1.15}small,h2{color:#85ded7}section{padding:1.3em;border:1px solid #355365;border-radius:14px;margin:1em 0;background:#102632}
select{font:inherit;color:white;background:#183d51;padding:.45em;border:1px solid #58869c;border-radius:6px;margin:5px}
label{display:inline-block;margin-right:12px}strong{color:#ffc888}#nodes{display:flex;flex-wrap:wrap;gap:7px;margin-top:1em}
span{padding:.3em .6em;border-radius:5px;background:#225054}span.bad{background:#663c32}span.out{text-decoration:line-through;background:#493345}
</style><small>ORION STATION　 /　 L1　 •　 PHASE 9M</small>
<h1>Where can the crew still go?</h1>
<p>Design trial after successful isolation. A connected route says nothing about remaining air, accessibility or time to reach shelter.</p>
<section><h2>01　Compartment loss</h2>
<label>Isolated volume <select id="zone"></select></label>
<label><input type=checkbox id=split> Independent reserve collar</label>
<p id=result aria-live=polite></p><div id=nodes></div>
<p>× isolated　 ·　 ! no modeled path　 ·　 ◆ candidate refuge</p>
<details><summary>Remaining connections</summary><ul id=edges></ul></details>
<p>The lower approach is unresolved. The deck and floor share air. No internal evacuation path between them is credited.</p></section>
<section><h2>02　Someone is crossing</h2>
<label>Position <select id=pos><option>Inside</option><option>A sill</option><option>B sill</option></select></label>
<label>Loss <select id=loss><option>A</option><option>B</option><option>Lock</option></select></label>
<label><input type=checkbox id=ok> Healthy side pressure verified</label>
<p id=answer aria-live=polite></p>Other transfer checks assumed true. An obstructed door invalidates isolation credit above. These are separate trials.</section>
<script>
const data=DATA, zones=ZONES, el=id=>document.getElementById(id);
for(const z of Object.keys(zones))el('zone').add(new Option(z,z));
el('zone').value='Upper collar';
function update(){
 const s=+el('split').checked,z=el('zone').value;
 el('zone').querySelector('[value="Reserve collar"]').disabled=!s;
 if(!s&&z==='Reserve collar'){el('zone').value='Upper collar';return update()}
 const r=z==='Reserve collar'?data.reserve_loss:data.cases[z][s];
 el('result').innerHTML='<strong>'+r.unserved.length+' locations without a refuge path</strong> among '+r.present.length+' remaining locations.';
 el('nodes').replaceChildren();
 for(const n of [...zones[z],...r.present]){
 const b=document.createElement('span'),out=!r.present.includes(n),bad=r.unserved.includes(n);
 b.className=out?'out':bad?'bad':'';
 b.textContent=(out?'× ':bad?'! ':r.shelters.includes(n)?'◆ ':'')+n;el('nodes').append(b)}
 el('edges').innerHTML=r.edges.map(x=>'<li>'+x.join(' ↔ ')+'</li>').join('');
 const row=data.crossings.find(([p,f,k])=>p===el('pos').value&&f===el('loss').value&&k===el('ok').checked);
 el('answer').innerHTML='<strong>'+row[3]+'</strong> — '+row[4];
}
document.onchange=update;update()</script></html>""".replace('DATA',json.dumps(data)).replace('ZONES',json.dumps(ZONES))


if __name__ == '__main__':
    data = study()
    OUT.write_text(json.dumps(data, separators=(',',':'))+'\n')
    VIEW.write_text(render(data))
