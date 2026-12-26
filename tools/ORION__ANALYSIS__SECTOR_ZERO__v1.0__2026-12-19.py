"""9S. Sector 0 gross envelope trials in floor arc, axial and inward metres."""
import json
import math
import runpy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
W = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__RESIDENTIAL_WHEEL__v1.0__2026-12-19.py'))
R, ARC, HALF = W['R'], W['ARC'], W['HALF']
RAD = W['Q']['G']['RAD']
OUT = ROOT/'catalog/ORION__RESULTS__SECTOR_ZERO__v1.0__2026-12-19.json'
VIEW = ROOT/'docs/ORION__MODEL__SECTOR_ZERO__v1.0__2026-12-19.html'
PITCH = 5.2
SLOT = 4.8
CENTRE = 1.2
HEIGHT = 2.5


def rooms(bay):
    delta = (bay-12)/2
    rows = W['blocks'](0)
    for r in rows:
        r['start'] -= ARC/2
        if r['name'] in ('Linen','Waste hold'):
            r['length'] -= delta
        if r['name'] in ('Shelter','W plant','Removal'):
            r['start'] += delta
        if r['name'] in ('Clean water','Removal'):
            r['length'] -= delta
        if r['name'] == 'Clean water':
            r['start'] += delta
    return rows


def section(width,bay,lock,shift=0):
    if shift not in (0,.6) or width not in (12,14) or bay not in (12,14.8) or lock not in (2,2.4):
        raise ValueError('unknown section')
    inner = (width-1)/2
    shoulder = inner-HALF
    cross = (bay-PITCH-SLOT)/2
    clear = cross*(R-HEIGHT)/R
    near = shoulder-lock-.2+shift
    far = shoulder-.2-shift
    # Minimum perpendicular distance to a sector side from a cylinder centre.
    throat = 2*(R-CENTRE)*math.sin(SLOT/(2*R))
    return dict(shift=shift,width=width,bay=bay,lock=lock,rooms=rooms(bay),inner=inner,
                cross=cross,cross_top=clear,near=near,far=far,
                routes=sum(min(clear,w)>=2-1e-8 for w in (near,far)),
                lock_depth_for_two=shoulder-.2-2+shift,
                cylinder_gap=2*(R-CENTRE)*math.sin(PITCH/(2*R))-2*RAD,
                slot_margin=throat-2*RAD,below=RAD-CENTRE,above=RAD+CENTRE-HEIGHT,
                removal_length=W['END']-1-(bay-12)/2,
                shield_t=12*4.5*.1)


def study():
    return dict(convergence_radius=RAD/math.sin(PITCH/(2*R)),
                hub_spacing=2*W['Q']['H']['R']*math.sin(PITCH/(2*R)),
                radius=R,arc=ARC,half=HALF,rad=RAD,pitch=PITCH,slot=SLOT,
                centre=CENTRE,height=HEIGHT,
                trials=[section(w,b,l,x) for w in (12,14) for b in (12,14.8) for l in (2,2.4) for x in (0,.6)])


def render(data):
    return """<!doctype html><html lang=en><meta charset=utf-8>
<meta name=viewport content="width=device-width, initial-scale=1">
<title>Orion • Sector 0</title>
<style>
*{box-sizing:border-box}body{margin:auto;background:#071724;color:#e0edf1;font:15px/1.5 system-ui;max-width:1260px;padding:2vw}
small,h2{color:#8ce3cc}h1,h2{line-height:1.2}p{color:#bcd0db}section{border:1px solid #325368;background:#0e2637;border-radius:14px;padding:14px;margin:12px 0}
button,select{background:#1c425a;color:white;border:1px solid #658da2;padding:.46em;border-radius:7px;font:inherit;cursor:pointer}
label,button{display:inline-block;margin:4px}canvas{display:block;width:100%;height:clamp(310px,49vh,590px);touch-action:none;cursor:grab;background:radial-gradient(ellipse,#163247,#081927);border-radius:10px}
strong{color:#ffcc8a}main{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(300px,100%),1fr));gap:12px}output{display:block;margin:8px 0}i{display:inline-block;width:11px;height:11px;border-radius:3px;margin:0 5px 0 12px}
</style><small>ORION　 /　 L1　 •　 PHASE 9S</small><h1>Sector 0 · Meridian landing</h1>
<label>Rim <select id=w><option>14</option><option>12</option></select> m</label>
<label>Bay arc <select id=b><option>14.8</option><option>12</option></select> m</label>
<label>Lock depth <select id=l><option>2.4</option><option>2</option></select> m</label>
<label><input type=checkbox id=offset checked> Shift landings 0.6 m</label><section><div id=views></div>
<canvas id=c aria-label="Rotatable curved sector with two carriage envelopes, vestibules and service rooms"></canvas>
<p id=legend></p>
<label><input id=frame type=checkbox> Frame and shell zones</label>
<label><input id=shield type=checkbox> Shelter shield trial</label>
<label><input id=cars type=checkbox checked> Carriages</label>
<label><input id=paths type=checkbox checked> Routes</label>
<p>Drag to orbit · scroll to zoom · select a volume to inspect. Dimensions are gross reservations.</p>
<output id=inspect></output></section>
<main><section><h2>Passage screen</h2><output id=fit></output></section>
<section><h2>Radial section</h2><output id=height></output></section></main>
<p>Two metres is a design target. The route count tests straight clear strips only. No swept turn, pressure seal, door operation or rescue qualification is implied.</p>
<script>
const d=DATA,$=id=>document.getElementById(id),c=$('c'),g=c.getContext('2d');
const colors={Passenger:'#408ce2',Rescue:'#c68553',Lock:'#a888dd',Route:'#4cbba2',Water:'#458696',Plant:'#bb9664',Shelter:'#78945a',Rooms:'#506b88',Frame:'#758d9d'};
$('legend').innerHTML=Object.entries(colors).map(([k,v])=>'<i style="background:'+v+'"></i>'+k).join('');
let yaw=-.43,tilt=.86,zoom=1,focus=0,span=60,faces=[],pointer=null,moved=false;
const views={'Whole sector':[0,60,-.43,.86],'Landing':[0,22,-.48,.92],'Plan':[0,19,0,Math.PI/2],'End section':[2.6,18,Math.PI/2,.04],'Plant':[15,23,-.45,.94],'Hygiene':[-15,24,.25,1.05]};
for(const [name,args] of Object.entries(views)){let btn=document.createElement('button');btn.textContent=name;btn.onclick=()=>{[focus,span,yaw,tilt]=args;zoom=1;draw()};$('views').append(btn)}
const sin=Math.sin,cos=Math.cos,fmt=x=>x.toFixed(2);
function draw(){
 const t=d.trials.find(x=>x.shift===($('offset').checked?.6:0)&&x.width===+$('w').value&&x.bay===+$('b').value&&x.lock===+$('l').value);
 const W=c.clientWidth,H=c.clientHeight,D=devicePixelRatio;c.width=W*D;c.height=H*D;g.scale(D,D);faces=[];
 const k=zoom*Math.min(W/span,H/Math.min(span,32))*.94;
 function project([s,x,h]){
 let a=(s-focus)/d.radius,u=(d.radius-h)*sin(a),v=d.radius-(d.radius-h)*cos(a),z=u*sin(yaw)+x*cos(yaw);
 return [W/2+k*(u*cos(yaw)-x*sin(yaw)),H/2+k*(z*sin(tilt)-(v-1.6)*cos(tilt)),z*cos(tilt)+v*sin(tilt)]}
 function face(n,col,pts,alpha=1){
 const p=pts.map(project);faces.push({n,col,p,alpha,z:p.reduce((a,v)=>a+v[2],0)/p.length})}
 function box(n,col,s,x,h,len,w,r,alpha=1){
 let count=Math.ceil(len/1.4);
 for(let j=0;j<count;j++){
 let p=Array.from({length:8},(_,i)=>[s+(j+(i&1))*len/count,x+(i&2?w:0),h+(i&4?r:0)]);
 for(let a of [[0,1,3,2],[4,5,7,6],[0,1,5,4],[2,3,7,6],[0,2,6,4],[1,3,7,5]])face(n,colors[col],a.map(i=>p[i]),alpha)}}
 const a=d.arc/2,m=t.bay/2,e=t.inner;
 box('Curved deck · 67.07 m walking radius','Frame',-a,-e,-.16,a-m,2*e,.16);
 box('Curved deck','Frame',m,-e,-.16,a-m,2*e,.16);
 for(const r of t.rooms){
 const s=r.start,x=r.side==='A'?-5.5:1,L=r.length,n=r.name;
 if(n==='Private wash / WC'){
 for(let i=0;i<6;i++)box('Private wash / WC '+(i+1)+' · 2 × 4.5 m','Rooms',s+2*i,x,0,1.98,4.5,2.3)}
 else if(n==='W plant'){
 for(let i=0;i<3;i++)box(['Treatment','Gas processing','Product quarantine'][i]+' · trial rack bank','Plant',s+.25+4*i,x+1.2,0,3.5,2.8,2.1);
 box('Equipment access strip · 1.2 m','Route',s,x,0,L,1.2,.05)}
 else if(n==='Clean water'||n==='Waste hold'){
 for(let i=0;i<2;i++)box(n+' · '+(n==='Clean water'?'8.45':'3.28')+' m³ nominal cell','Water',s+.4+i*2.8,x+.6,0,2.5,2,n==='Clean water'?1.69:.656)}
 else box(n+' · '+fmt(L)+' × 4.5 m',n==='Shelter'?'Shelter':n==='Removal'?'Plant':'Rooms',s,x,0,L,4.5,n==='Removal'?.18:2.3);
 if(n==='Shelter'&&$('shield').checked)box('100 mm water-equivalent mass trial','Water',s,x,-.32,L,4.5,.1);
 }
 if($('frame').checked){
 for(let x of [-e-.5,e])box('End wall allowance','Frame',-a,x,-.3,2*a,.5,3.3,.45);
 for(let s of [-a,-m,m,a-.15])for(let x of [-e,1])box('Frame plane · openings unresolved','Frame',s,x,0,.15,e-1,3,.4)}
 if($('paths').checked){
 for(let s of [-a,m])box('Central passage','Route',s,-1,.01,a-m,2,.04);
 for(let s of [-m,5])box('Cross passage · '+fmt(t.cross_top)+' m overhead','Route',s,-e,.01,t.cross,2*e,.04);
 for(let [x,w] of [[-e,t.far],[e-t.near,t.near]])box('Bypass · '+fmt(w)+' m','Route',-5,x,.01,10,w,.04)}
 for(let sign of [-1,1]){
 let center=sign*d.pitch/2,n=sign<0?'Passenger':'Rescue';
 box(n+' vestibule · '+t.lock+' m axial','Lock',center-1.6,d.half-t.shift,0,3.2,t.lock,2.5,.85);
 if(!$('cars').checked)continue;
 function point(i,x){
 let angle=i*Math.PI/16, tangent=d.rad*cos(angle),r=d.radius-d.centre-d.rad*sin(angle);
 return [center+d.radius*Math.atan2(tangent,r),x-t.shift,d.radius-Math.hypot(r,tangent)]}
 for(let i=0;i<32;i++)face(n+' capture envelope · Ø 4.4 × 4.6 m',colors[n],[point(i,-d.half),point(i+1,-d.half),point(i+1,d.half),point(i,d.half)]);
 for(let x of [-d.half,d.half])face(n+' axial end',colors[n],Array.from({length:32},(_,i)=>point(i,x)))}
 faces.sort((a,b)=>a.z-b.z);
 for(let f of faces){let p=new Path2D();f.p.forEach(([x,y],i)=>i?p.lineTo(x,y):p.moveTo(x,y));p.closePath();f.path=p;g.globalAlpha=f.alpha;g.fillStyle=f.col;g.fill(p);g.strokeStyle='#07172488';g.lineWidth=.7;g.stroke(p)}
 g.globalAlpha=1;g.fillStyle='#fff';g.font='13px system-ui';g.fillRect(16,H-18,2*k,2);g.fillText('2 m',16,H-24);
 $('fit').innerHTML='<strong>'+t.routes+' of 2 strips meet 2 m</strong><br>Lock side '+fmt(t.near)+' m · opposite '+fmt(t.far)+' m<br>Cross passage at ceiling '+fmt(t.cross_top)+' m<br>Removal bay '+fmt(t.removal_length)+' × 4.5 m';
 $('height').innerHTML='Carriage envelope extends '+fmt(t.below)+' m below deck and '+fmt(t.above)+' m above ceiling.<br>Gap between envelopes '+fmt(t.cylinder_gap)+' m. Both tracks require a dedicated landing structure.';
}
c.onpointerdown=e=>{pointer=[e.clientX,e.clientY];moved=false;c.setPointerCapture(e.pointerId)};
c.onpointermove=e=>{if(!pointer)return;let dx=e.clientX-pointer[0],dy=e.clientY-pointer[1];if(!dx&&!dy)return;moved=true;yaw+=dx*.008;tilt=Math.max(-1.55,Math.min(Math.PI/2,tilt+dy*.008));pointer=[e.clientX,e.clientY];draw()};
c.onpointerup=e=>{pointer=null;if(moved)return;let f=faces.slice().reverse().find(f=>g.isPointInPath(f.path,e.offsetX*devicePixelRatio,e.offsetY*devicePixelRatio));$('inspect').textContent=f?f.n:''};
c.onpointercancel=()=>pointer=null;c.onwheel=e=>{e.preventDefault();zoom=Math.min(4,Math.max(.5,zoom*Math.exp(-e.deltaY*.001)));draw()};document.onchange=()=>{$('inspect').textContent='';draw()};window.onresize=draw;draw()
</script></html>""".replace('DATA',json.dumps(data))


if __name__ == '__main__':
    data = study()
    OUT.write_text(json.dumps(data,indent=2)+'\n')
    VIEW.write_text(render(data))
