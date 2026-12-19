"""9T. Co-rotating Meridian centre paths and recovery constraints. SI units."""
import json
import math
import runpy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
S = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__SECTOR_ZERO__v1.0__2026-12-19.py'))
Q = S['W']['Q']
E = Q['G']['E']
OUT = ROOT/'catalog/ORION__RESULTS__SPOKE_RESCUE__v1.0__2026-12-19.json'
VIEW = ROOT/'docs/ORION__MODEL__SPOKE_RESCUE__v1.0__2026-12-19.html'
RIM = S['R']-S['CENTRE']
HUB = Q['H']['R']
RAD, HALF = S['RAD'], S['HALF']
SHELL = Q['G']['SHELL']
Z = RIM*math.sin(S['PITCH']/(2*S['R']))
Y = math.sqrt(RIM**2-Z**2)
MODES = ('Parallel','Diverging','Axial split','Service passage','Radial control')


def point(mode, u, sign):
    """u increases from rim to hub. Coordinates x axial, y inward-axis radius, z transverse."""
    if mode not in MODES or not 0 <= u <= 1 or sign not in (-1,1):
        raise ValueError('invalid guide coordinate')
    end = {'Diverging':3.1,'Axial split':0,'Radial control':HUB*Z/RIM}.get(mode,Z)
    y = Y+u*(math.sqrt(HUB**2-end**2)-Y)
    x = -.6*(1-u)
    if mode == 'Axial split':
        x += sign*2.8*u
    return [x,y,sign*(Z+u*(end-Z))]


def gap(a,b):
    # Signed distance in the two independent separating directions.
    return max(abs(a[0]-b[0])-2*HALF, math.dist(a[1:],b[1:])-2*RAD)


def sweep(mode,count=200):
    if type(count) is not int or count < 2:
        raise ValueError('sample count')
    left,right = [[point(mode,i/count,s) for i in range(count+1)] for s in (-1,1)]
    lengths = [math.dist(p[0],p[-1]) for p in (left,right)]
    # Each axis margin is 1-Lipschitz per vehicle, as is their maximum.
    bound = sum(lengths)/(2*count)
    best = min(gap(a,b) for a in left for b in right)
    approach = []
    for i,a in enumerate(left):
        b = right[i]
        approach.append(dict(u=i/count,r=math.hypot(*a[1:]),passenger=a,rescue=b,
                             approach=min(gap(a,v) for v in right[:i+1]),
                             gap=gap(a,b),shell_span=abs(a[2]-b[2])-2*SHELL,
                             ring=math.hypot(*b[1:])-HUB-2*RAD))
    return dict(lengths=lengths,minimum=best,lower_bound=best-bound,
                end_width=2*abs(right[-1][0])+2*HALF,
                # 1.2 m outer service aisle plus two 0.2 m barriers.
                span=2*max(Z,abs(right[-1][2]))+2*RAD+(1.6 if mode=='Service passage' else 0),
                stations=approach)


def clock(distance,**flags):
    if not 0 <= distance <= E['R']-2:
        raise ValueError('outside 9E distance range')
    # Only carry duration and conditional reserve across from 9E, never its old radius.
    t = E['trial'](fraction=distance/(E['R']-2),jam=True,**flags)
    return {k:t[k] for k in ('people','finish','remaining','margin')}


def study():
    cases = {m:sweep(m) for m in MODES}
    length = cases['Parallel']['lengths'][1]
    return dict(side_gap=2*(Z-SHELL), skew_deg=math.degrees(math.asin(Z/HUB)),
                maintenance_cross=(14.8-2*Z-2*RAD-1.6)/2,
                cases=cases,rim=RIM,hub=HUB,rad=RAD,half=HALF,
                pitch=2*Z,ring_limit=HUB+2*RAD,
                timing={k:clock(length,**v) for k,v in {
                    'nominal':{},'retry':dict(retry=True),'late':dict(delay=900),
                    'seal':dict(seal=None),'common':dict(structure=False)}.items()},
                spin_N_t=1000*RIM*E['W']**2,
                lateral_N_t_at_half_m_s=2*1000*E['W']*.5)


def render(data):
    # Compact display table. Full precision is retained in the results ledger.
    rows = {m:[[round(v,5) for v in [t['r'],*t['passenger'],*t['rescue'],
                                    t['approach'],t['gap'],t['shell_span'],t['ring']]]
               for t in c['stations']] for m,c in data['cases'].items()}
    return """<!doctype html><html lang=en><meta charset=utf-8>
<meta name=viewport content="width=device-width,initial-scale=1"><title>Orion | Spoke recovery</title>
<style>
*{box-sizing:border-box}body{max-width:1080px;margin:auto;padding:3vw;background:#081926;color:#e2edf3;font:16px/1.55 system-ui}
section{background:#102b3b;border:1px solid #325568;border-radius:16px;padding:1em;margin:14px 0}
select,button{font:inherit;background:#153e54;color:white;padding:.45rem;border:1px solid #598395;border-radius:7px;margin:4px}
small,h2{color:#88e1cf}strong{color:#ffc584}h1,h2{line-height:1.2}p{color:#bdd3de}input{width:100%;accent-color:#81daca}svg{width:100%;display:block}text{font:15px system-ui;fill:#ddeaf4}
main{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(250px,100%),1fr));gap:10px}
</style><small>ORION　 /　 9T　 •　 ROTATING FRAME</small><h1>Can the rescue car reach the stop?</h1>
<label>Guide <select id=mode></select></label><button id=mid>Midpoint</button><button id=end>Hub</button>
<section><svg viewBox="0 0 840 360" id=plot aria-label="Plan and axial projections of two guides"></svg>
<label>Stopped passenger car · <strong id=r></strong><input id=pos type=range min=0 max=200 value=100></label>
<small>Rim at left · hub at right · blue passenger · gold rescue · red band requires ring control</small></section>
<main><section><h2>Approach</h2><div id=fit></div></section><section><h2>Transfer</h2><div id=port></div></section></main>
<section><h2>Full parallel trip · conditional timing</h2><label>9E fixture <select id=event></select></label><output id=clock></output><p>Hub-end distance only, independent of the slider. Assumes a clear ring and a working side connection. No installed endurance inferred.</p></section>
<p>Both projections show simultaneous arrival at the selected station. A projection can overlap while the other separates. The control band assumes an independently moving ring. No rescue or sealing capability is credited.</p>
<script>
const timing=TIMING,rows=ROWS,$=id=>document.getElementById(id);
for(const k in timing)$('event').add(new Option(k,k));
for(const k in rows)$('mode').add(new Option(k,k));
function show(){
 const h9=timing[$('event').value];
 $('clock').textContent=h9.finish===null?'No handover credited.':h9.finish+' s to rim · '+h9.margin+' s against 1,800 s trial reserve';
 const mode=$('mode').value,a=rows[mode],i=+$('pos').value,t=a[i],x=y=>50+(66-y)*13;
 let h='';
 for(const [y,p,q,title] of [[92,3,6,'Wheel plane'],[271,1,4,'Axial projection']]){
 h+='<rect x="'+x(17.4)+'" y="'+(y-74)+'" width="90" height="148" fill="#572f38"/><text x="16" y="'+(y-68)+'">'+title+'</text>';
 if(mode==='Service passage'&&p===3)h+='<rect x="50" y="'+(y+62)+'" width="694" height="20" fill="#428877"/>';
 for(const [k,col] of [[p,'#60b6ff'],[q,'#ffbb67']]){
 const cx=x(t[k===p?2:5]),cy=y+13*t[k];
 h+='<path d="M'+a.map(v=>x(v[k===p?2:5])+','+(y+13*v[k])).join(' L')+'" stroke="'+col+'" stroke-width="3" fill="none"/>';
 h+=(p===3?'<circle cx="'+cx+'" cy="'+cy+'" r="28.6"':'<rect x="'+(cx-28.6)+'" y="'+(cy-29.9)+'" width="57.2" height="59.8"')+' stroke="'+col+'" fill="'+col+'" fill-opacity=".38"/>'}}
 $('plot').innerHTML=h;$('r').textContent=t[0].toFixed(2)+' m radius';
 $('fit').innerHTML='<strong>'+ (t[7]<=0?'Collision on approach':t[10]<=0?'Ring control required':'Sampled approach clear')+'</strong><br>Minimum sampled margin '+t[7].toFixed(2)+' m<br>At stop '+t[8].toFixed(2)+' m';
 $('port').textContent=mode==='Axial split'?'Only some stops are reachable. Intermediate stops have overlapping envelopes.':t[8]<=0?'Envelopes overlap.':('Side shell gap '+t[9].toFixed(2)+' m. '+(mode==='Service passage'?'Maintenance aisle needs a wider mouth. ':'')+'No compatible side port established.');
}
$('mid').onclick=()=>{$('pos').value=100;show()};$('end').onclick=()=>{$('pos').value=200;show()};document.oninput=show;show()</script></html>""".replace('ROWS',json.dumps(rows)).replace('TIMING',json.dumps(data['timing']))


if __name__ == '__main__':
    data = study()
    OUT.write_text(json.dumps(data,separators=(',',':'))+'\n')
    VIEW.write_text(render(data))
