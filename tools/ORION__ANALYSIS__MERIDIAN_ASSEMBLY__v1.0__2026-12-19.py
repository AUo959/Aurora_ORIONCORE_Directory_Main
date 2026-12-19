"""9V. Kinematic proof obligations for the 9U sealed recovery concept."""
import json
import math
import runpy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
U = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__MERIDIAN_RECOVERY__v1.0__2026-12-19.py'))
OUT = ROOT/'catalog/ORION__RESULTS__MERIDIAN_ASSEMBLY__v1.0__2026-12-19.json'
VIEW = ROOT/'docs/ORION__MODEL__MERIDIAN_ASSEMBLY__v1.0__2026-12-19.html'
P = U['PITCH']
Z = P/2
LIP = 1.65
HALF = 1.90
RAIL = 2.06
GAP = P-2*LIP
FAULTS = ('Complete','Closed frame','One rail unlocked','No load proof','Latch stuck',
          'Midspan jam','Receiver uncertain','Retraction blocked','Common support lost')


def margins():
    # Radial corners of the proposed hard parts, measured from guide centre.
    outer = max(math.hypot(1.90,1.25),math.hypot(LIP,1.22))
    return dict(stroke=P, extension=GAP/2, shell_to_rail=RAIL-.10-HALF,
                axial_spare=U['T']['HALF']-(RAIL+.16),
                hatch_to_shoe=.80-.65, side_post=1.74-U['T']['SHELL'],
                outer_radius=outer, envelope_margin=U['T']['RAD']-outer,
                slot_margin=U['T']['S']['section'](14,14.8,2.4,.6)['slot_margin']+4.4-2*outer)


def path(s):
    """Distance fraction to rail reactions for a simply supported equivalent bridge."""
    if not 0 <= s <= 1:
        raise ValueError('outside guide')
    return dict(position=(s-.5)*P,left=1-s,right=s,
                closed_gap=LIP-.04-U['T']['SHELL']-s*P,
                open_gap=LIP+.09-U['T']['SHELL']+min(s,1-s)*P)


def sequence(fault='Complete'):
    if fault not in FAULTS:
        raise ValueError('unknown fault')
    # Both end shoes stay on their home beams during deployment and retraction.
    frames = []
    def add(label,ext,s,holder,source,receiver,blocked=False):
        frames.append(dict(label=label,extension=ext,holder=holder,
                           source=source,receiver=receiver,blocked=blocked,**path(s)))
    add('Arrest and align',0,0,'Original',1,0)
    if fault in ('Closed frame','Common support lost'):
        add(fault,0,0,'Unverified' if fault=='Common support lost' else 'Original',1,0,True)
        return frames
    for i in range(1,21):
        add('Extend both rails',i/20,0,'Original',1,0)
    for check in ('One rail unlocked','No load proof'):
        if fault==check:
            add(check,1,0,'Original',1,0,True)
            return frames
    add('Proof at both ends',1,0,'Original + bridge',1,0)
    if fault=='Latch stuck':
        add(fault,1,0,'Original + bridge',1,0,True)
        return frames
    add('Release original',1,0,'Bridge',0,0)
    for i in range(1,105):
        add('Traverse',1,i/104,'Bridge',0,0)
        if fault=='Midspan jam' and i==52:
            add('Jam · arrest both shoes',1,.5,'Bridge',0,0,True)
            return frames
    if fault=='Receiver uncertain':
        add(fault,1,1,'Bridge',0,0,True)
        return frames
    add('Receiver proof',1,1,'Bridge + rescue',0,1)
    if fault=='Retraction blocked':
        add(fault,1,1,'Rescue',0,1,True)
        return frames
    for i in range(19,-1,-1):
        add('Retract to carriers' if i else 'Ready for rim return',i/20,1,'Rescue',0,1)
    return frames


def check(frame):
    # Geometric continuity at both identical end rails, not a strength calculation.
    p = frame['position']
    if frame['holder'] == 'Unverified':
        return False
    length = LIP+frame['extension']*GAP/2
    joins = 2*length >= P-1e-9
    on_home = abs(p)+length >= Z+.23
    if not (joins or on_home):
        return False
    if abs(p) < Z-1e-9 and (frame['source'] or frame['receiver'] or not joins):
        return False
    if frame['source'] and abs(p+Z)>1e-9:
        return False
    if frame['receiver'] and abs(p-Z)>1e-9:
        return False
    return frame['open_gap'] > 0


def study():
    m = margins()
    stations = []
    for i in range(201):
        g = U['geometry'](i)
        stations.append(dict(radius=g['radius'],y=g['sweep_margin']+17.4,
                             ring=g['sweep_margin']+m['envelope_margin'],
                             moment=g['bridge_Nm_t'],force=g['radial_N_t']))
    return dict(dim=m,stations=stations,scenes={k:sequence(k) for k in FAULTS},
                prior=U['recover'](100,'Sealed capsule',
                                   {**dict.fromkeys(U['CHECKS'],True),'travel':False}))


def render(data):
    return """<!doctype html><html lang=en><meta charset=utf-8>
<meta name=viewport content="width=device-width,initial-scale=1">
<title>Orion • Meridian transfer rig</title>
<style>
*{box-sizing:border-box}body{background:#071724;color:#e6f0f3;font:15px/1.52 system-ui;margin:auto;max-width:1190px;padding:2vw}
h1,h2{line-height:1.16}small,h2{color:#85ddce}strong{color:#ffd48e}section{background:#102839;border:1px solid #315064;padding:15px;border-radius:16px;margin:12px 0}
button,select{font:inherit;border-radius:8px;padding:.45em .7em;border:1px solid #668895;background:#183e56;color:white;max-width:100%;margin:3px}
button{cursor:pointer}button:first-child{background:#12695e}canvas{display:block;width:100%;height:clamp(320px,48vh,570px);touch-action:none;cursor:grab;background:radial-gradient(ellipse,#1d4052,#071521);border-radius:10px;margin:10px 0}
input[type=range]{width:100%;accent-color:#79ded1}p{color:#bfd3df}main{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(295px,100%),1fr));gap:12px}label{margin-right:8px}
</style><small>ORION　 /　 MERIDIAN　 •　 9V ENGINEERING REVIEW</small>
<h1>Moving a sealed capsule</h1>
<label>Bench trial <select id=fault></select></label><label><input type=checkbox id=shell checked>Vessel</label>
<label><input type=checkbox id=frame checked>Guide structure</label>
<section><div id=views></div><canvas id=c aria-label="Orbitable two-carriage kinematic model with end rails and capsule"></canvas>
<small>Blue original · teal receiver · gold rails · violet shoes · red interference or restricted sweep</small>
<p>Drag to orbit, scroll to zoom. Views show gross envelopes. Playback is accelerated and independent of operating permission.</p>
<div><button id=play>Play</button><button id=reset>Reset</button><button id=final>Last step</button><strong id=phase></strong></div>
<input aria-label="Assembly step" id=step type=range min=0 value=0><div id=hold></div></section>
<main><section><h2>Support path</h2><div id=load></div><p>Equivalent end reactions for the moving load only. Static model per tonne, no latch or brake rating.</p></section>
<section><h2>Spoke position</h2><label>Rim to hub <input id=stop type=range min=0 max=200 value=100></label><div id=ring></div></section></main>
<section><strong>Integration hold</strong> · The support corners exceed the prior 2.2 m moving radius. The open-side transfer is a bench configuration. The carriage cannot be released for service on these checks.</section>
<script>
const d=DATA,$=id=>document.getElementById(id),c=$('c'),g=c.getContext('2d'),P=d.dim.stroke,Z=P/2;
for(const name in d.scenes)$('fault').add(new Option(name,name));
let yaw=-.47,tilt=.34,zoom=1,span=13,wide=false,drag=null,timer=null;
const views={'Assembly':[-.47,.34,13,false],'End face':[0,0,12,false],'Overhead':[0,1.56,13,false],'Side':[1.55,.16,10,false],'Spoke and ring':[0,.1,81,true]};
for(const [label,v] of Object.entries(views)){let b=document.createElement('button');b.textContent=label;b.onclick=()=>{[yaw,tilt,span,wide]=v;zoom=1;draw()};$('views').append(b)}
const cos=Math.cos,sin=Math.sin,num=x=>x.toFixed(2);
function draw(){
 const scene=d.scenes[$('fault').value];$('step').max=scene.length-1;
 const a=scene[+$('step').value],r=d.stations[+$('stop').value],W=c.clientWidth,H=c.clientHeight,D=devicePixelRatio;
 c.width=W*D;c.height=H*D;g.scale(D,D);
 const scale=zoom*Math.min(W/span,H/(wide?81:span*.58)),faces=[];
 function proj([x,y,z]){
 y+=wide?39-r.y:0;
 let u=x*cos(yaw)-z*sin(yaw),v=x*sin(yaw)+z*cos(yaw);
 return [W/2+u*scale,H/2-(y*cos(tilt)-v*sin(tilt))*scale,v*cos(tilt)+y*sin(tilt)]}
 function face(points,color,alpha=1){
 const p=points.map(proj);faces.push({p,color,alpha,depth:p.reduce((s,v)=>s+v[2],0)/p.length})}
 function box(x,y,z,w,h,l,color,alpha=1){
 const p=Array.from({length:8},(_,i)=>[x+(i&1?w:-w)/2,y+(i&2?h:-h)/2,z+(i&4?l:-l)/2]);
 for(const ids of [[0,1,3,2],[4,5,7,6],[0,1,5,4],[2,3,7,6],[0,2,6,4],[1,3,7,5]])face(ids.map(i=>p[i]),color,alpha)}
 function tube(x,y,z,rad,len,color){
 const point=(i,s)=>[x+rad*cos(i*Math.PI/24),y+rad*sin(i*Math.PI/24),z+s*len/2];
 for(let i=0;i<48;i++)face([point(i,-1),point(i+1,-1),point(i+1,1),point(i,1)],color);
 for(const s of [-1,1])face(Array.from({length:48},(_,i)=>point(i,s)),color)}
 if(wide){
 for(let j=0;j<120;j++){
 let p=(k,q)=>[q*sin(k*Math.PI/60),r.y-q*cos(k*Math.PI/60),0];
 face([p(j,10.8),p(j,15.2),p(j+1,15.2),p(j+1,10.8)],'#bf5550',.7)}
 tube(0,r.y,0,10,2,'#375063')}
 for(const side of [-1,1]){
 const x=side*Z,col=side<0?'#428ece':'#23a69a',latched=side<0?a.source:a.receiver;
 for(const s of [-1,1]){
 let z=s*2.06;
 if($('frame').checked){
 let low=wide?r.y-65.82:-4,high=wide?r.y-12.75:4;
 box(x+side*2.03,(low+high)/2,z,.16,high-low,.27,'#596e82');
 box(x+side*2.23,(low+high)/2,z,.20,high-low,.35,'#334d63')}
 box(x+side*1.82,0,z,.16,2.5,.2,col);box(x+side*1.925,0,z,.05,.44,.2,col);
 box(x+side*.085,-1.1,z,3.47,.24,.2,col);
 box(x+side*.91,1.12,z,1.82,.2,.2,col);
 box(x,latched?.95:1.12,z,.28,latched?.14:.16,.2,latched?'#ffd77a':col);
 const ext=d.dim.extension*a.extension;
 if(ext>0)box(side*(Z-1.65-ext/2),-1.1,z,ext,.24,.2,'#ffbc55');
 if($('fault').value==='Closed frame')box(x-side*1.65,0,s*1.35,.08,2.6,.18,'#e55d52');
 }
 box(x+side*1.82,0,0,.16,.34,4.12,col);
 }
 if($('shell').checked)tube(a.position,0,0,1.6,3.8,'#c0d4d8');
 for(const s of [-1,1]){
 if($('shell').checked)box(a.position,0,s*1.91,1.3,1.3,.018,'#365971');
 for(const sign of [-1,1])box(a.position,sign*.84,s*1.98,.4,.08,.16,'#a390db');
 box(a.position,-.93,s*2.06,.46,.10,.2,'#ae95ec');
 box(a.position,-1.10,s*2.19,.46,.36,.06,'#ae95ec');
 box(a.position,-1.25,s*2.06,.46,.06,.2,'#ae95ec');
 }
 faces.sort((a,b)=>a.depth-b.depth);
 for(const f of faces){g.beginPath();f.p.forEach(([x,y],i)=>i?g.lineTo(x,y):g.moveTo(x,y));g.closePath();g.globalAlpha=f.alpha;g.fillStyle=f.color;g.fill();g.strokeStyle='#071a2b80';g.lineWidth=.6;g.stroke()}
 g.globalAlpha=1;g.fillStyle='#fff';g.font='13px system-ui';g.fillText(wide?'Hub above · rim below':'Original left · recovery right',14,22);
 $('phase').textContent=a.label;$('hold').textContent='Required support · '+a.holder+(a.blocked?' — HOLD':'');
 $('load').textContent='Stroke '+num(a.position+Z)+' / '+num(P)+' m. Original '+num(a.left*r.force/1000)+' kN · rescue '+num(a.right*r.force/1000)+' kN. Peak equivalent bending '+num(r.moment/1000)+' kN·m.';
 $('ring').textContent=num(r.radius)+' m radius · '+num(r.ring)+' m conservative ring margin. '+(r.ring<=0?'Ring hold required.':'Outside swept band only.');
}
function pause(){clearInterval(timer);timer=null;$('play').textContent='Play'}
$('play').onclick=()=>{if(timer){pause();return}if(+$('step').value===+$('step').max)$('step').value=0;
 $('play').textContent='Pause';timer=setInterval(()=>{$('step').value=+$('step').value+1;draw();if(+$('step').value>=+$('step').max)pause()},60)};
$('reset').onclick=()=>{pause();$('step').value=0;draw()};$('final').onclick=()=>{pause();$('step').value=$('step').max;draw()};
document.oninput=e=>{pause();if(e.target.id==='fault')$('step').value=0;draw()};
c.onpointerdown=e=>{drag=[e.clientX,e.clientY];c.setPointerCapture(e.pointerId)};
c.onpointermove=e=>{if(drag){yaw+=(e.clientX-drag[0])*.008;tilt=Math.max(-1.56,Math.min(1.56,tilt+(e.clientY-drag[1])*.008));drag=[e.clientX,e.clientY];draw()}};
c.onpointerup=c.onpointercancel=()=>drag=null;c.onwheel=e=>{e.preventDefault();zoom=Math.max(.5,Math.min(4,zoom*Math.exp(-e.deltaY*.001)));draw()};window.onresize=draw;draw()
</script></html>""".replace('DATA',json.dumps(data,separators=(',',':')))


if __name__ == '__main__':
    data = study()
    OUT.write_text(json.dumps(data,separators=(',',':'))+'\n')
    VIEW.write_text(render(data))
