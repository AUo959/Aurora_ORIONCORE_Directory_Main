"""9H. One paired exchange, seconds from simultaneous capture."""
import json
import math
from pathlib import Path
import runpy

ROOT=Path(__file__).resolve().parents[1]
G=runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__MERIDIAN_HUB__v1.0__2026-12-17.py'))
OUT=ROOT/'catalog/ORION__RESULTS__ANNULAR_TRANSFER__v1.0__2026-12-17.json'
VIEW=ROOT/'docs/ORION__MODEL__ANNULAR_TRANSFER__v1.0__2026-12-17.html'
R=G['CASES']['Split planes'][0]
W=G['E']['W']
P=math.tau/W
V=W*R


def motion(t, ramp, finish):
    """Angle from capture, angular speed. Door dwell includes verification."""
    if finish is not None and t>=finish:
        return W*(ramp+t-finish),W
    if t<ramp:
        return W*(t+ramp/math.pi*math.sin(math.pi*t/ramp))/2,W*(1+math.cos(math.pi*t/ramp))/2
    if finish is None or t<=finish-ramp:
        return W*ramp/2,0
    u=t-finish+ramp
    return W*(ramp+u-ramp/math.pi*math.sin(math.pi*u/ramp))/2,W*(1-math.cos(math.pi*u/ramp))/2


def exchange(a,b,ramp=15,policy='paired'):
    if policy not in ('paired','split','independent') or not 0<ramp<=P:
        raise ValueError('invalid trial')
    def slot(d):
        if d is None:
            return None
        if d<0:
            raise ValueError('negative dwell')
        return ramp+P*math.ceil((d+ramp)/P-1e-10)
    ends=[slot(a),slot(b)]
    if policy=='paired':
        ends=[None if None in ends else max(ends)]*2
    # One unmatched return laps the stationary peer. At first conjunction
    # the peer is still parked for the tested 10–30 second ramps.
    conflict=policy=='independent' and ends[0]!=ends[1]
    hit=None
    if conflict:
        early=min(x for x in ends if x is not None)
        hit=early+(P-ramp)/2
    return dict(policy=policy,ramp=ramp,ends=ends,collision=hit,
                peak=round(math.pi*V/(2*ramp),4),phase=round(math.degrees(W*ramp/2),3))


def study():
    cases={'Normal':[30,30],'At limit':[45,30],'One second late':[46,30],
           'Hold at A':[None,30],'Long service':[80,30]}
    return dict(period=P,radius=R,diameter=2*G['RAD'],axial=G['check'](R,2.8)['margins']['axial'],
                kinetic_kj_per_tonne=V**2/2,
                cases={name:[exchange(*d,ramp=t,policy=k) for t in (10,15,20,30)
                             for k in ('paired','split','independent')] for name,d in cases.items()})


def render(data):
    return """<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width">
<title>Meridian · indexing</title><style>body{background:#0c2033;color:#edf6ff;font:17px system-ui;margin:4% auto;width:92%;max-width:890px}
h1,select,strong{color:#74e7cf}select,button{background:#173750;padding:9px;color:white}canvas{width:100%}input{width:100%}p{line-height:1.5}</style>
ORION / 9H · END VIEW<h1>Returning to a moving spoke</h1>
<select id="trial" aria-label="Delay"></select><select id="policy" aria-label="Layout"><option>paired<option>split<option>independent</select>
<select id="ramp" aria-label="Ramp seconds"><option>10<option selected>15<option>20<option>30</select> s ramps
<canvas id="view" width="900" height="460"></canvas>
<button id="play">Play</button> <strong id="stamp"></strong>
<input id="clock" type=range min=0 max=180 step=.1 value=60 aria-label="Time">
<p id="statusLine"></p><small>Paired holds both cars until both can return. Split cars run in different axial planes. Independent is a rejected same-track command. Overlap stops the display. Dashed spokes show phase only. Rejoined cars stay drawn at the handoff radius.</small>
<script>const data="""+json.dumps(data)+""",g=view.getContext('2d'),pi=Math.PI,w=2*pi/data.period;
for(let k in data.cases)trial.add(new Option(k,k));trial.value='One second late';
function draw(){
let r=data.cases[trial.value].find(v=>v.policy===policy.value&&v.ramp===+ramp.value),d=r.ramp;
let t=+clock.value;
function theta(f,s){if(s<d)return w*(s+d/pi*Math.sin(pi*s/d))/2;
if(f===null||s<=f-d)return w*d/2;if(s>=f)return w*(d+s-f);
let u=s-f+d;return w*(d+u-d/pi*Math.sin(pi*u/d))/2}
let blocked=false;
if(r.collision!==null){let lo=0,hi=r.collision;
for(let i=0;i<40;i++){let m=(lo+hi)/2;if(2*data.radius*Math.cos((theta(r.ends[0],m)-theta(r.ends[1],m))/2)>data.diameter)lo=m;else hi=m}
blocked=t>=hi;t=Math.min(t,hi)}
g.clearRect(0,0,900,460);
function dot(x,y,rad,color){g.beginPath();g.arc(x,y,rad,0,2*pi);g.fillStyle=color;g.fill()}
dot(235,230,182,'#38566e');dot(235,230,177,'#0c2033');dot(235,230,138,'#21415a');
g.font='18px system-ui';g.fillStyle='white';g.fillText('Fixed hub',192,235);
r.ends.forEach((f,i)=>{let a=theta(f,t)+i*pi,b=w*t+i*pi,c=i?'#ffbd6a':'#74e7cf';
g.strokeStyle=c;g.setLineDash([5,5]);g.beginPath();g.moveTo(235+138*Math.cos(b),230+138*Math.sin(b));g.lineTo(235+225*Math.cos(b),230+225*Math.sin(b));g.stroke();
dot(235+180*Math.cos(a),230+180*Math.sin(a),180*data.diameter/(2*data.radius),blocked?'#fa6557':c);
g.fillStyle=c;g.fillText((i?'B':'A')+' · '+(f===null?'held':'rejoin at '+f+' s'),490,155+40*i)});
g.fillStyle='white';g.fillText('Peak tangential '+r.peak+' m/s²',490,260);g.fillText('Landing offset '+r.phase+'°',490,300);
stamp.textContent=t.toFixed(1)+' seconds';
statusLine.textContent=blocked?'Interference · movement rejected':r.collision!==null?'Unsafe return commanded':r.policy==='split'?'Axial separation required · 10.2 m envelope':'Paired phase lock · both share delay'}
let active=false;play.onclick=()=>{active=!active;play.textContent=active?'Pause':'Play'};
setInterval(()=>{if(active){clock.value=(+clock.value+.1)%180;draw()}},40);
for(let s of [trial,policy,ramp,clock])s.oninput=draw;draw()</script>"""


if __name__=='__main__':
    data=study()
    OUT.write_text(json.dumps(data,indent=2)+'\n')
    VIEW.write_text(render(data)+'\n')
