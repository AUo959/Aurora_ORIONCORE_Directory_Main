"""9G. Cylindrical exclusion envelopes, metres. Station axis x."""
import json
import math
from pathlib import Path
import runpy

ROOT=Path(__file__).resolve().parents[1]
F=runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__MERIDIAN_CAPSULE__v1.0__2026-12-17.py'))
E=F['E']
OUT=ROOT/'catalog/ORION__RESULTS__MERIDIAN_HUB__v1.0__2026-12-17.json'
VIEW=ROOT/'docs/ORION__MODEL__MERIDIAN_HUB__v1.0__2026-12-17.html'
SHELL=2-F['study']()['axial_gap']
RAD=SHELL+.6
HALF=3.6/2+.5
CASES={'Original':(2,0),'Outside bearing':(13,0),'Split planes':(13,2.8),'Narrow split':(13,2)}


def check(r,x):
    # At any relative angle the minimum lateral distance is zero at conjunction.
    # Equal parallel cylinders separate if either axial or radial gap is positive.
    if not 2<=r<E['R'] or x<0:
        raise ValueError('invalid geometry')
    margins=dict(bearing=r-RAD-10,refuge=8.5-math.hypot(7,3)-.5,
                 axial=2*x-2*HALF,wheel=4-x-HALF,
                 rescue=5-2*RAD,landing=6-x-HALF)
    conflicts=sum(2*r*abs(math.sin(math.radians(i)/2))<2*RAD and margins['axial']<0
                  for i in range(360))
    return dict(radius=r,offset=x,margins={k:round(v,3) for k,v in margins.items()},
                angular_hits=conflicts,span=2*(x+HALF),speed=round(E['W']*r,3),
                braking=round(E['W']*r/15,3),travel=round(E['R']-r+2,2))


def study():
    return {k:check(*v) for k,v in CASES.items()}


def render(data):
    return """<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width">
<title>Meridian · hub fit</title><style>body{background:#08192a;color:#e7f4ff;font:16px system-ui;max-width:1050px;margin:3% auto;width:94%}
select,h1,strong{color:#75e8ce}select,button{background:#12354e;color:white;padding:9px}canvas{width:100%;touch-action:none;background:#0c2338}input{width:100%}td{padding:6px;border-bottom:1px solid #365873}small{color:#b0c8de}</style>
ORION / 9G · COORDINATE STUDY<h1>Meridian transfer hub</h1>
<select id="mode" aria-label="Layout"></select> <button id="end">End view</button> <button id="side">Side view</button> <button id="wide">Full spokes</button>
<p>Drag to orbit · mint capsules · gold cradles · purple rescue reservations · white fixed pressure landings</p>
<canvas id="canvas" width="1100" height="600"></canvas>
<label>Relative cradle angle <span id="angle"></span><input id="phase" type="range" min="0" max="360" value="0"></label>
<strong id="status"></strong><table id="rows"></table>
<p>Negative values mark interference or missing space. Angle sweeps are independent envelope tests, not an operating sequence. End faces show proposed pressure boundaries. Lines have no structural thickness.</p>
<script>const cases="""+json.dumps(data)+""",g=canvas.getContext('2d');
for(let k in cases)mode.add(new Option(k,k));mode.value='Split planes';
let yaw=.65,pitch=.36,full=false;
function point(x,y,z){let s=full?4:15,v=z*Math.cos(yaw)-x*Math.sin(yaw);
return [550+s*(x*Math.cos(yaw)+z*Math.sin(yaw)),300-s*(y*Math.cos(pitch)+v*Math.sin(pitch))]}
function line(a,b,c,w=1){g.beginPath();g.strokeStyle=c;g.lineWidth=w;g.moveTo(...point(...a));g.lineTo(...point(...b));g.stroke()}
function tube(x,y,z,h,r,c){
for(let i=0;i<64;i++){let p=(d,j)=>[x+d,y+r*Math.cos(j*Math.PI/32),z+r*Math.sin(j*Math.PI/32)];
for(let d of [-h,h])line(p(d,i),p(d,i+1),c,2);if(i%8===0)line(p(-h,i),p(h,i),c)}}
function draw(){
let t=cases[mode.value],r=t.radius,x=t.offset,a=phase.value*Math.PI/180;
g.clearRect(0,0,1100,600);tube(0,0,0,12,5.84,'#406987');tube(0,0,0,4,8.5,'#5691b5');tube(0,0,0,4,10,'#92b9d5');
for(let sign of [-1,1]){
let b=sign<0?0:a,y=r*Math.cos(b),z=r*Math.sin(b),u=sign*x;
for(let d of [-1,1])line([u,y-d*Math.sin(b),z+d*Math.cos(b)],[u,67.07*Math.cos(b)-d*Math.sin(b),67.07*Math.sin(b)+d*Math.cos(b)],'#70b6e1',2);
tube(u,y,z,2.3,2.2,'#ffc568');tube(u,y,z,1.8,1.6,'#6bf3ce');
tube(u,y-5*Math.sin(b),z+5*Math.cos(b),2.3,2.2,'#d799f5');
tube(sign*7,sign*r,0,1,1.4,'#f0f7ff');
line([sign*7,sign*r,0],[sign*7,sign*5,0],'#f0f7ff',5);
line([sign*9,0,0],[sign*4,0,10],'#6896ae',3)}
if(full)tube(0,0,0,4,67.07,'#5691b5');
angle.textContent=phase.value+'°';
document.getElementById('status').textContent=(2*r*Math.abs(Math.sin(a/2))<4.4&&t.margins.axial<0?'Cradle overlap':'Cradles separated')+' · '+t.angular_hits+' of 360 angles overlap · '+t.speed+' m/s';
rows.replaceChildren();for(let [k,v] of Object.entries(t.margins)){let tr=rows.insertRow();tr.insertCell().textContent=k;let cell=tr.insertCell();cell.textContent=v+' m';cell.style.color=v<0?'#ff9988':'#75e8ce'}}
document.getElementById('end').onclick=()=>{yaw=Math.PI/2;pitch=0;draw()};
side.onclick=()=>{yaw=0;pitch=0;draw()};wide.onclick=()=>{full=!full;draw()};
canvas.onpointerdown=e=>canvas.setPointerCapture(e.pointerId);
canvas.onpointermove=e=>{if(canvas.hasPointerCapture(e.pointerId)){yaw+=e.movementX*.01;pitch+=e.movementY*.01;draw()}};
mode.onchange=phase.oninput=draw;draw()</script>"""


if __name__=='__main__':
    data=study()
    OUT.write_text(json.dumps(data,indent=2)+'\n')
    VIEW.write_text(render(data)+'\n')
