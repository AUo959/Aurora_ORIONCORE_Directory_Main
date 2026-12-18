"""9D. Event trials on the 9C spoke network. Seconds from first call."""
import json
import runpy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
C = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__STATION_CIRCULATION__v1.0__2026-12-17.py'))
OUT = ROOT/'catalog/ORION__RESULTS__MERIDIAN_TRAFFIC__v1.0__2026-12-17.json'
VIEW = ROOT/'docs/ORION__MODEL__MERIDIAN_TRAFFIC__v1.0__2026-12-17.html'
R = C['B']['R']
BASE = C['dispatch'](1)[0]['hub']
RUSH = [(0,0,16,'watch')]
BOTH = RUSH+[(0,1,12,'relief')]
CASES = {
    'Morning rush': (RUSH,{}),
    'Watch exchange': (BOTH,{}),
    'Medical priority': (BOTH+[(70,0,1,'medical')],{}),
    'Shuttle arrival': (RUSH+[(90,1,22,'passengers')],{}),
    'Maintenance': (BOTH,dict(lanes=1)),
    'Power loss': (BOTH,dict(fault='power')),
    'Tow recovery': (BOTH,dict(fault='tow')),
    'No recovery': (BOTH,dict(fault='hold')),
    'Unscheduled': ([(0,0,1,'local'),(40,1,2,'local'),(305,0,1,'local'),(600,1,3,'local')],{}),
}


def simulate(calls, paired, lanes=2, fault=None, extra=30):
    if lanes not in (1,2) or extra<0 or fault not in (None,'power','tow','hold'):
        raise ValueError('unsupported configuration')
    pending = sorted((kind!='medical',t,i,side,kind)
                     for t,side,n,kind in calls for i in range(n))
    duration = BASE + (extra if paired else 0)
    cars = [[0,1] if paired else [0] for _ in range(lanes)]
    ready = [0]*lanes
    trips, arrived, held = [], [], 0
    while pending and min(ready)<float('inf'):
        lane = ready.index(min(ready))
        now = max(ready[lane],min(p[1] for p in pending))
        finish = now+duration
        failure = fault if (lane==0 or fault=='power') and now==0 else None
        if failure=='power':
            finish += 180
        if failure=='tow':
            finish += 900
        if failure=='hold':
            finish = None
        for car,side in enumerate(cars[lane]):
            eligible = [p for p in pending if p[1]<=now and p[3]==side]
            load = eligible[:1 if eligible and not eligible[0][0] else 6]
            for p in load:
                pending.remove(p)
                if finish is None:
                    held += 1
                else:
                    arrived.append((p[4],finish-p[1]))
            trips.append(dict(lane=lane,car=car,side=side,start=now,end=finish,
                              fault=failure,load=len(load),medical=bool(load and not load[0][0])))
            cars[lane][car] = 1-side
        ready[lane] = finish if finish is not None else float('inf')
    return dict(trips=trips,delivered=len(arrived),held=held,waiting=len(pending),
                last=max((t['end'] for t in trips if t['end'] and t['load']),default=None),
                medical=next((v for k,v in arrived if k=='medical'),None),
                worst=max((v for _,v in arrived),default=None))


def study():
    return {name:{k:simulate(calls,p,**opts) for k,p in [('Dedicated',False),('Passing loop',True)]}
            for name,(calls,opts) in CASES.items()}


def render(data):
    return """<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width">
<title>Meridian • 9D</title><style>body{margin:3% auto;width:94%;max-width:1050px;background:#071728;color:#dbeafb;font:16px system-ui}
h1,select,strong{color:#72e9d3}select,button{background:#15324a;padding:10px;border:1px solid #40718d;color:white}
canvas{width:100%;background:radial-gradient(#12354b,#061322);touch-action:none}input{width:100%}p{line-height:1.6}small{color:#a3bfd8}</style>
ORION / MERIDIAN · 9D ENGINEERING STUDY<h1>Two directions, one spoke</h1>
<select id="scenario" aria-label="Traffic"></select> <select id="design" aria-label="Architecture"></select>
<button id="play">Play ×5</button> <button id="zoom">Wheel detail</button>
<p id="summary"></p><canvas width=1200 height=620 id="view"></canvas>
<input id="time" aria-label="Elapsed seconds" type=range min=0 max=1200 value=130>
<strong id="stamp"></strong> · Drag to orbit · amber occupied · white empty · red held
<p id="compare"></p><small>Orthographic concept. Capsule size and siding separation exaggerated. Motion illustrates the timetable, not drive dynamics. Fixed deck and lower landing shown inside the Observatory.</small>
<script>const data="""+json.dumps(data)+""",ctx=view.getContext('2d'),R="""+str(R)+""";
for(let k in data)scenario.add(new Option(k,k));for(let k in data[scenario.value])design.add(new Option(k,k));
scenario.value='Watch exchange';design.selectedIndex=1;
let yaw=.48,pitch=.27,detail=false,playing=false;
function point([x,y,z]){
 x-=detail?0:42;let s=detail?4.2:3.7,u=x*Math.cos(yaw)+z*Math.sin(yaw),v=z*Math.cos(yaw)-x*Math.sin(yaw);
 return [600+s*u,310-s*(y*Math.cos(pitch)+v*Math.sin(pitch))]}
function line(points,color,width=2){ctx.strokeStyle=color;ctx.lineWidth=width;ctx.beginPath();points.forEach(p=>ctx.lineTo(...point(p)));ctx.stroke()}
function ring(fn,color,w){line(Array.from({length:121},(_,i)=>fn(i*Math.PI/60)),color,w)}
function label(p,text){ctx.fillStyle='#e1f1ff';ctx.font='18px system-ui';ctx.fillText(text,...point(p))}
function draw(){
let t=+time.value,r=data[scenario.value][design.value],angle=t*Math.PI/15;
ctx.clearRect(0,0,1200,620);
for(let j=-5;j<=5;j++){
 let x=j*10,q=Math.sqrt(3600-x*x);ring(a=>[90+x,q*Math.cos(a),q*Math.sin(a)],'#315572')}
for(let j=0;j<8;j++)ring(a=>[90+60*Math.cos(a),60*Math.sin(a)*Math.cos(j*.393),60*Math.sin(a)*Math.sin(j*.393)],'#315572');
line([[-42,0,0],[42,0,0]],'#7194b5',13);line([[42,0,0],[54,0,0]],'#71ffdc',8);
line([[68,-54,0],[112,-54,0]],'#71ffdc',6);
line(Array.from({length:51},(_,i)=>[90-66*Math.cos(i*.022395),-66*Math.sin(i*.022395),0]),'#db99fe',4);
for(let x of [-4,4])ring(a=>[x,R*Math.cos(a),R*Math.sin(a)],'#53bdb9',5);
for(let i=0;i<32;i++){let a=angle+i*Math.PI/16;line([[-4,R*Math.cos(a),R*Math.sin(a)],[4,R*Math.cos(a),R*Math.sin(a)]],'#77eadb')}
for(let i=0;i<2;i++){
 let a=angle+i*Math.PI,xyz=(d,w)=>[0,d*Math.cos(a)-w*Math.sin(a),d*Math.sin(a)+w*Math.cos(a)];
 for(let dir of design.selectedIndex?[1,-1]:[0])line([[2,0],[20,0],[29,dir*5],[39,dir*5],[48,0],[R,0]].map(p=>xyz(...p)),i===1&&scenario.value=='Maintenance'?'#465363':'#73bbff',4);
 for(let j=0;j<=design.selectedIndex;j++){
 let z=r.trips.filter(v=>v.lane===i&&v.car===j&&v.start<=t).pop();if(!z)continue;
 let held=z.fault&&t>=90&&(z.end==null||t<90+(z.fault=='power'?180:900));
 let dt=t-z.start-(z.fault?Math.max(0,Math.min(t-90,z.end==null?Infinity:z.fault=='power'?180:900)):0);
 let f=Math.max(0,Math.min(1,(dt-60)/(design.selectedIndex?150:120)));
 let d=2+(R-2)*(z.side?f:1-f),w=design.selectedIndex?(z.side?-5:5)*Math.max(0,Math.min(1,(d-20)/9,(48-d)/9)):0;
 let [x,y]=point(xyz(d,w));ctx.fillStyle=held?'#ff5858':z.load&&(!z.end||t<z.end)?'#ffc35a':'white';ctx.beginPath();ctx.arc(x,y,9,0,7);ctx.fill()
 }}
label([0,6,0],'Hub');label([43,6,0],'Deck');label([77,-50,0],'Floor');label([80,66,0],'Observatory');
let delivered=r.trips.reduce((n,z)=>n+(z.end&&z.end<=t?z.load:0),0);
stamp.textContent=t+' seconds · '+delivered+' delivered';
summary.textContent='End of trial · '+r.delivered+' delivered · '+r.held+' held · '+r.waiting+' waiting';
compare.textContent=Object.entries(data[scenario.value]).map(([k,v])=>k+' · last completed delivery '+v.last+' s · held '+v.held).join('   /   ')}
function reset(){time.max=Math.max(1200,...data[scenario.value][design.value].trips.map(x=>x.end||0));draw()}
scenario.onchange=design.onchange=reset;time.oninput=draw;zoom.onclick=()=>{detail=!detail;draw()};
view.onpointerdown=e=>view.setPointerCapture(e.pointerId);
view.onpointermove=e=>{if(view.hasPointerCapture(e.pointerId)){yaw+=e.movementX*.01;pitch+=e.movementY*.01;draw()}};
play.onclick=()=>{playing=!playing;play.textContent=playing?'Pause':'Play ×5'};
setInterval(()=>{if(playing){time.value=(+time.value+1)%(+time.max+1);draw()}},200);reset()</script>"""


if __name__=='__main__':
    data=study()
    OUT.write_text(json.dumps(data,indent=2)+'\n')
    VIEW.write_text(render(data)+'\n')
