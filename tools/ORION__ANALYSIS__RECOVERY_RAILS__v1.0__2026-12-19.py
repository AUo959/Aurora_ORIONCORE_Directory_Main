"""9W. Conditional rail packaging and interrupted-motion study, SI units."""
import json
import math
import runpy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
V = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__MERIDIAN_ASSEMBLY__v1.0__2026-12-19.py'))
OUT = ROOT/'catalog/ORION__RESULTS__RECOVERY_RAILS__v1.0__2026-12-19.json'
VIEW = ROOT/'docs/ORION__MODEL__RECOVERY_RAILS__v1.0__2026-12-19.html'
P, GAP = V['P'], V['GAP']
R = V['U']['T']['RAD']
LIMIT = .008
KINDS = ('Full rail','Gap insert','Overlap')
FAULTS = ('Power lost','Drive A seized','Drive B seized','Shoe jam','Brake unproved','Support lost')


def package(kind, engagement=.30):
    if kind not in KINDS or not 0 < engagement <= GAP/2:
        raise ValueError('invalid rail')
    # 240 mm deep piece, underside of 9V shoe at 1.28 m.
    length = {'Full rail':P, 'Gap insert':GAP+2*engagement,
              'Overlap':GAP/2+2*engagement}[kind]
    bay = 2*math.sqrt(R**2-1.58**2)
    corners = [(1.90,1.0),(1.76,1.25),(1.65,1.22),(1.95,.22)]
    radius = max(math.hypot(*p) for p in corners)
    stowed = math.hypot(length/2,1.58)
    # Local storage and transient positions are distinct envelopes.
    sweep = math.hypot(V['LIP'],1.58)
    seam = GAP/2 if kind=='Gap insert' else engagement if kind=='Overlap' else P/2
    return dict(length=length,bay=bay,fit=length<=bay,old_margin=V['margins']()['envelope_margin'],
                frame_margin=R-radius,park_margin=R-max(radius,stowed),
                transient_over= max(0,sweep-R),joint_fraction=1-2*seam/P,
                seam=seam,engagement=engagement)


def response(kind, fault, stop, target, speed=.025, delay=.1, decel=.25,
             *, joints=False, brakes=False, backup=False, isolated=False, aligned=False, latch=False):
    if (fault not in FAULTS or type(stop) is not int or not 0<=stop<=100
            or target not in ('Original','Rescue') or not 0<speed<=.1
            or not 0<=delay<=1 or not 0<decel<=1):
        raise ValueError('invalid interruption')
    pos = stop/100*P
    overrun = speed*delay+speed**2/(2*decel)
    skew = 0 if fault=='Power lost' else overrun
    log = []
    def end(status,travel=None):
        return dict(status=status,travel_s=travel,overrun=overrun,skew=skew,trace=log)
    if not package(kind)['fit'] or joints is not True:
        return end('Hold on original')
    log.append('Both rails proven and original released')
    if brakes is not True or fault in ('Support lost','Brake unproved'):
        return end('Retention unverified')
    log.append('Passive arrest requested at both ends')
    if pos+overrun>P:
        return end('End stop required')
    if skew>LIMIT:
        return end('Skew limit exceeded')
    log.append('Bridge held under assumed independent brakes')
    if fault=='Shoe jam':
        return end('Physical obstruction remains')
    if backup is not True:
        return end('Await independent drive')
    if fault!='Power lost':
        if isolated is not True:
            return end('Isolate seized drive')
        if aligned is not True:
            return end('Verify realignment')
        log.append('Independent restraint during drive isolation and realignment')
    start = pos+overrun
    dest = 0 if target=='Original' else P
    distance = abs(dest-start)
    log.append('Auxiliary drive takes load before brake release')
    # Rest-to-rest triangular or trapezoidal profile, with a separate slow drive.
    v,a = .01,.05
    duration = 2*math.sqrt(distance/a) if distance<v*v/a else distance/v+v/a
    if latch is not True:
        return end('Bridge retained at destination',duration)
    log.append(target+' latches proven before unloading')
    return end('Conditional handback to '+target,duration)


def study():
    trials = []
    for kind in KINDS:
        for fault in FAULTS:
            for speed in (.025,.05):
                for target in ('Original','Rescue'):
                    for backup in (False,True):
                        trials.append(dict(kind=kind,fault=fault,speed=speed,target=target,
                                           backup=backup,**response(kind,fault,50,target,speed,
                                           joints=True,brakes=True,backup=backup,isolated=True,aligned=True,latch=True)))
    return dict(pitch=P,gap=GAP,packages={k:package(k) for k in KINDS},trials=trials,
                clocks=[V['U']['recover'](200,'Sealed capsule',
                        dict.fromkeys(V['U']['CHECKS'],True),speed=v)['finish'] for v in (.025,.05)])


def render(data):
    return """<!doctype html><html lang=en><meta charset=utf-8>
<meta name=viewport content="width=device-width,initial-scale=1"><title>Orion | Recovery rails</title>
<style>
*{box-sizing:border-box}body{background:#081a28;color:#e4f0f4;max-width:1020px;margin:auto;padding:3vw;font:16px/1.5 system-ui}
section{background:#112d40;border:1px solid #33566b;border-radius:15px;margin:14px 0;padding:1em}small,h2{color:#8adfcc}strong{color:#ffcd81}
label{display:inline-block;margin:6px 10px 6px 0;max-width:100%}select{display:block;background:#193e56;border:1px solid #567b91;color:white;padding:.45em;border-radius:7px;font:inherit;max-width:100%}
p{color:#c1d6e2}svg{width:100%;display:block}text{fill:#d6ebf3;font:16px system-ui}h1,h2{line-height:1.2}
</style><small>ORION　 /　 MERIDIAN　 •　 9W</small><h1>Holding the capsule halfway across</h1>
<section><label>Rail design<select id=kind></select></label>
<svg id=rail viewBox="0 0 760 216" aria-label="Deployed rail with midpoint bending diagram and storage comparison"></svg>
<div id=fit></div><p>Gold indicates moving rail material. The curve shows relative bending at each possible load position. Storage assumes one straight cassette per end plane.</p></section>
<section><h2>Interruption at half stroke</h2>
<label>Fault<select id=fault></select></label><label>Speed (m/s)<select id=speed></select></label>
<label>Destination<select id=target></select></label><label><input id=backup type=checkbox> Independent drive proven</label>
<p id=status aria-live=polite></p><ol id=trace></ol>
<p>Bench assumptions include matched brakes on power loss and joint proof for packaged designs. Recovery after a seized drive also assumes successful isolation, alignment and latch proof. Auxiliary time excludes those steps. No actual rescue is credited.</p></section>
<script>
const d=DATA,el=id=>document.getElementById(id),fmt=n=>n.toFixed(2);
for(const k of ['kind','fault','speed','target'])for(const v of new Set(d.trials.map(t=>t[k])))el(k).add(new Option(v,v));
el('kind').value='Gap insert';el('fault').value='Drive A seized';
function draw(){
 const t=d.trials.find(t=>['kind','fault','speed','target','backup'].every(k=>k==='backup'?t[k]===el(k).checked:String(t[k])===el(k).value)),p=d.packages[t.kind];
 const x=a=>380+126*a,rect=(a,b,y,h,c)=>'<rect x="'+x(a)+'" y="'+y+'" width="'+126*(b-a)+'" height="'+h+'" fill="'+c+'"/>';
 let h='<path d="M58 103 Q380 -57 702 103" fill="none" stroke="#78d8c6" stroke-width="3"/><text x="14" y="23">Bending envelope</text>';
 h+=rect(-d.pitch/2,-d.gap/2,110,22,'#508dbb')+rect(d.gap/2,d.pitch/2,110,22,'#508dbb');
 if(t.kind==='Overlap')h+=rect(-d.gap/2-.3,.3,110,10,'#ffcd81')+rect(-.3,d.gap/2+.3,122,10,'#df9e49');
 else h+=rect(-p.length/2,p.length/2,114,14,'#ffcd81');
 h+=rect(-p.bay/2,p.bay/2,172,27,'#497284')+rect(-p.length/2,p.length/2,180,11,p.fit?'#ffcd81':'#ef7e77')+'<text x="15" y="164">Stowed piece</text>';
 el('rail').innerHTML=h;
 el('fit').innerHTML='<strong>'+fmt(p.length)+' m piece / '+fmt(p.bay)+' m gross bay</strong> · '+(p.fit?'fits length screen':'too long')+'<br>Parked envelope margin '+fmt(1000*p.park_margin)+' mm';
 el('status').innerHTML='<strong>'+t.status+'</strong>'+(t.trace.length&&t.fault!=='Brake unproved'&&t.fault!=='Support lost'?' · '+fmt(t.overrun*1000)+' mm run-on · '+fmt(t.skew*1000)+' mm skew':'')+(t.travel_s!==null?'<br>Auxiliary travel '+fmt(t.travel_s)+' seconds':'');
 el('trace').innerHTML=t.trace.map(s=>'<li>'+s+'</li>').join('');
}
document.oninput=draw;draw()</script></html>""".replace('DATA',json.dumps(data))


if __name__ == '__main__':
    data = study()
    OUT.write_text(json.dumps(data,indent=2)+'\n')
    VIEW.write_text(render(data))
