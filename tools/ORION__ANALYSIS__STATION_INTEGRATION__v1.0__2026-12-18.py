"""9L integration screen. Lengths in metres, station frame."""
import json
import math
import runpy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
K = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__MERIDIAN_NETWORK__v1.0__2026-12-18.py'))
J = K['J']
OUT = ROOT/'catalog/ORION__RESULTS__STATION_INTEGRATION__v1.0__2026-12-18.json'
VIEW = ROOT/'docs/ORION__MODEL__STATION_3D__v3.1__2026-12-18.html'
BASE = ROOT/'docs/ORION__MODEL__STATION_3D__v3.0__2026-12-15.html'
LANDINGS = {'Engineering': -22.5, 'Core threshold': 12.5}


def rail(offset, floor=52):
    join = J['JOIN']
    start = J['I']['OFFSET']
    end = math.asin(floor/60)
    for i in range(201):
        yield [start+(join-start)*i/200, -13*math.cos(offset), 13*math.sin(offset)]
    for i in range(1, 601):
        a = J['START']+(end-J['START'])*i/600
        x = 90-66*math.cos(a)
        t = max(0, (x-32)/(58-66*math.cos(end)))
        angle = offset*(1-t*t*(3-2*t))
        r = 66*math.sin(a)
        yield [x, -r*math.cos(angle), r*math.sin(angle)]


def stays():
    u = 60.35/math.sqrt(2)
    for y,z in ((1,0),(-1,0),(0,1),(0,-1)):
        knee = [24,30*y,30*z]
        yield [24,4*y,4*z], knee
        yield knee, [90-u,u*y,u*z]


def distance(p, a, b):
    v = [j-i for i,j in zip(a,b)]
    t = sum((j-i)*k for i,j,k in zip(a,p,v))/sum(k*k for k in v)
    return math.dist(p, [i+max(0,min(1,t))*k for i,k in zip(a,v)])


def screen(points):
    steps = [math.dist(a,b) for a,b in zip(points,points[1:])]
    closest = min(distance(p,a,b) for a,b in stays() for p in points)
    return dict(length=sum(steps), landing=points[-1], sample_min=closest,
                polyline_margin=closest-max(steps)/2-J['BOUND'])


def service(open_landings=()):
    graph = K['C']['network'](closed=('service',), access=('deck','floor','bay'))
    for site in open_landings:
        length = abs(LANDINGS[site])+3
        for a,b in [('Hub',site),(site,'Hub')]:
            graph.setdefault(a,[]).append((b,length+10,'trial access',length))
    return {site: (r['seconds'] if (r:=K['C']['route'](graph,'Hub',site)) else None)
            for site in LANDINGS}


def results():
    return dict(original=screen(list(rail(0,54))), revised=screen(list(rail(math.pi/6))),
                bound=J['BOUND'], service_closed=service(), conditional=service(LANDINGS))


def render(data):
    html = BASE.read_text()
    def edit(old,new):
        nonlocal html
        assert old in html, old
        html = html.replace(old,new,1)
    edit('Integrated layout / 7Z','Integrated layout / 9L')
    edit('Layout / 3.0','Layout / 3.1')
    edit('<aside>', '''<aside><section><h2>9L / Meridian fit study</h2>
    <p id="fit"></p><p>Junction compares the red 9J collision with a cyan 30° offset. Drag to orbit. Select a component to inspect it.</p>
    <p>Access shows passenger paths in green and freight in amber. Violet crossings require independent protection. Boxes indicate proposed isolation points.</p>
    <p>Lines show routes only. Earlier mass and clearance readouts exclude these additions.</p></section>''')
    edit('const layers=[',"const layers=['Meridian','Original','Passengers','Freight','Escape','Isolation',")
    edit('const views={','const views={Junction:[26,-15,0,46,.46,.3],Transit:[25,0,0,170,.38,.24],Access:[-6,0,0,95,.3,.62],')
    edit("['Overview','Arena','Bridge'", "['Overview','Transit','Junction','Access','Arena','Bridge'")
    edit('const isolate={',"""const isolate={Junction:['Frame','Meridian','Original'],
    Transit:['Habitat','Meridian','Frame','Optics'],
    Access:['Passengers','Freight','Escape','Isolation','Decks'],""")
    edit('!isolate[name]||',"(!isolate[name]&&k!=='Original')||!!isolate[name]&&")
    edit("whole||view==='Arena'", "whole||['Arena','Transit','Junction'].includes(view)")
    edit("view==='Wheel'||cut","['Wheel','Transit'].includes(view)||cut")
    edit('box(0,sign*37,0,2,54,2);',"""if(reference()&&visible.Meridian){
      box(0,sign*39.6,0,4.6,48.8,4.4);
    }else box(0,sign*37,0,2,54,2);""")
    edit('frame();coreView();archiveView();','frame();coreView();archiveView();integration();')
    edit('function build(){', """
function reference(){return params.every(([k,v])=>state[k]===v)&&$('layout').value==='Reference'}
function integration(){
 $('fit').textContent=reference()?'Trial stay margin ≥ MARGIN m before steel thickness. Floor at −52 m.':'9L hidden. Reset to reference dimensions and dock order.';
 if(!reference())return;
 const cyan='#46e8ff',purple='#da9eff';
 function path(name,points,c,note){
   group(name,2,note,null,c);
   for(let i=1;i<points.length;i++)strut(points[i-1],points[i],c,4);
 }
 if(visible.Original)path('9J conflict',OLD,'#ff515c','Crosses the lower stay at x = 24 m. Superseded floor datum.');
 if(visible.Meridian){
   path('Offset rail',NEW,cyan,'External approach only. Transfer and shell penetration unresolved.');
   group('Capture ring',2,'13 m centre radius. Independent fixed and rotating interfaces require redesign.',null,cyan,.45);
   tube(-2.3,2.3,15.2,10.8,48);
   group('Index table',2,'Fixed offset stop. Handoff gap and bearing clearance unverified.',[5.2,-11.258,6.5],cyan);
   box(5.2,-13,0,4.6,4.4,4.4,-pi/6);
   rotor=true;
   group('Spoke cars',2,'Envelope examples inside widened passages. No motion schedule.',null,'#fff4bc');
   for(let s of [-1,1])box(0,s*35,0,4,5,3.6);
   rotor=false;
 }
 if(visible.Passengers)path('Crew lane',[[-45,1.5,4],[30,1.5,4]],'#8fffc2','Walk to Medical, command and forward lobby. Administration unallocated.');
 if(visible.Freight)path('Service lane',[[-45,-1.5,4],[30,-1.5,4]],'#ffbb55','Cargo and tools. Close this lane for the failure trial.');
 if(visible.Escape){
   path('Refuge bypass',[[0,-1.5,-6],[20,-1.5,-6]],purple,'Local bypass only.');
   for(let x of [-22.5,12.5])path(x<0?'Engineering access':'Core gate',[[x,1.5,4],[x,-1.5,4],[x,-1.5,3]],purple,'Requires protected landing segregated from the service lane. No automatic entry.');
 }
 if(visible.Isolation){
   group('Isolation study',2,'Indicative gates only. Compartment pressure boundaries unverified.',null,'#ff7484',.55);
   for(let x of [-30,0,20])box(x,0,4,.25,6,2);
 }
}
function build(){""".replace('MARGIN',str(math.floor(data['revised']['polyline_margin']*100)/100))
         .replace('OLD',json.dumps(list(rail(0,54))))
         .replace('NEW',json.dumps(list(rail(math.pi/6)))))
    return html


if __name__ == '__main__':
    data = results()
    OUT.write_text(json.dumps(data, indent=2)+'\n')
    VIEW.write_text(render(data))
