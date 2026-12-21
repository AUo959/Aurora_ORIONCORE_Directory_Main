"""9Y screening study. Run with Python and NumPy."""
import json
import re
import runpy
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
X = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__INTEGRATED_ORION__v1.0__2026-12-19.py'))
B = X['study']()
R = B['radius']
A = B['thermal'][0]['area']
Q = X['Q']['case'](500, 'Normal')
EMIT = Q['flux_W_m2'] + Q['absorbed']
LOAD = Q['required_m2'] * Q['flux_W_m2']/1000
ships = json.loads(re.search(r'const ships=(.*?);', X['VIEW'].read_text())[1])
ports = [(*s, angle) for s, angle in zip(ships, [0,45,90,180,225])]
ports.append(('MCP',56.6,22.4,15.2,270))
boxes = [(ang, [-40-w/2,22 if name!='MCP' else 20,-h/2],
          [-40+w/2,22+l if name!='MCP' else 76.6,h/2],290)
         for name,l,w,h,ang in ports]
boxes += [(0,[-82.25,-35,z],[-81.75,35,z+100],330) for z in (-118,18)]
boxes += [(ang,[-245,20,-.35],[-95,155,.35],300) for ang in (0,120,240)]
theta = np.deg2rad(np.arange(360))
N = np.stack([theta*0,np.cos(theta),np.sin(theta)],axis=-1)
P = N*(R+.36)
mask = np.abs(np.sin(theta)) >= np.sin(B['terminal_arc']/2/R)
weights = np.array([np.roll(mask,i) for i in range(360)],float)/mask.sum()


def local(v,ang):
    c,s = np.cos(np.deg2rad(ang)),np.sin(np.deg2rad(ang))
    x,y,z = np.moveaxis(v,-1,0)
    return np.stack([x,c*y+s*z,c*z-s*y],axis=-1)


def hit(p,d,objects=boxes):
    """Nearest opaque box, temperature zero denotes open background."""
    best = np.inf
    temp = 0
    for angle,lo,hi,t in objects:
        o,v = local(p,angle),local(d,angle)
        v = np.where(abs(v)<1e-12,1e-12,v)
        a,b = (lo-o)/v,(hi-o)/v
        enter = np.maximum(0,np.minimum(a,b).max(axis=-1))
        ok = (enter < best) & (enter < np.maximum(a,b).min(axis=-1))
        best,temp = np.where(ok,enter,best),np.where(ok,t,temp)
    return temp


def shadow(p,d):
    delta = [90,0,0]-p
    u = delta@d
    return (u>0) & ((delta*delta).sum(axis=-1)-u*u < 60**2)


def infrared(count):
    i = np.arange(count)
    u = (i+.5)/count
    phi = np.pi*(3-np.sqrt(5))*i
    tangent = np.cross([1,0,0],N)
    rays = (N[:,None]*np.sqrt(1-u)[:,None] +
            tangent[:,None]*(np.sqrt(u)*np.sin(phi))[:,None] +
            np.outer(np.sqrt(u)*np.cos(phi),[1,0,0]))
    t = hit(P[:,None],rays)
    return (t==0).mean(1), .81*X['Q']['SIGMA']*(t.astype(float)**4).mean(1)


def access(pad):
    # Sweep in each berth's radial direction. Check SAT in transverse plane.
    gaps = {}
    for i,(name,l,w,h,ang) in enumerate(ports[:-1]):
        margin = min(40-w/2-pad-7,41.75-w/2-pad)
        for j,(a,lo,hi,_) in enumerate(boxes[:6]):
            if i==j:
                continue
            sep = []
            for axis in (a,ang):
                def extent(angle,r0,r1,z):
                    corners = np.array([[0,y,v] for y in (r0,r1) for v in (-z,z)])
                    pts = local(corners,axis-angle)[:,1:]
                    return pts.min(0),pts.max(0)
                x,y = extent(ang,22-pad,122+l+pad,h/2+pad)
                u,v = extent(a,lo[1],hi[1],hi[2])
                sep.extend(np.maximum(x-v,u-y))
            margin = min(margin,max(sep))
        gaps[name] = round(float(margin),3)
    return gaps


def study():
    sky,ir = infrared(1024)
    _,coarse = infrared(512)
    aft = hit(65.8*N+[-6,0,0],np.array([-1,0,0]))>0
    rows = []
    for deg in range(0,181,15):
        x = np.deg2rad(deg)
        sun = np.array([np.cos(x),0,np.sin(x)])
        direct = 1361*np.maximum(N@sun,0)*(hit(P,sun)==0)
        side = shadow(65.8*N+[6,0,0],sun)
        tiles = np.array([[-81.74,y,s*z] for y in range(-30,31,10)
                          for z in range(23,114,10) for s in (-1,1)])
        clear = ~shadow(tiles,sun) & (hit(tiles,sun,boxes[:6])==0)
        margins = {}
        for alpha in (.12,.25,.4):
            flux = direct*alpha+ir
            m = (EMIT-weights@flux)*A/1000-LOAD
            margins[str(alpha)] = [round(float(k),2) for k in (m.min(),m.mean(),m.max(),flux.max())]
        rows.append(dict(angle=deg,solar=direct.round(2).tolist(),side=side.astype(int).tolist(),
                         array=round(float(max(0,sun[0])*clear.mean()),4),margins=margins))
    return dict(rows=rows,ir=ir.round(3).tolist(),sky=sky.round(4).tolist(),
                convergence=float(abs(weights@(ir-coarse)).max()),
                mask=mask.astype(int).tolist(),aft=aft.astype(int).tolist(),
                lounge=round(90+np.rad2deg((9-B['arc']/2)/R)),area=A,load=LOAD,emit=EMIT,
                access={str(p):access(p) for p in (2,6,10)},lift_limit=B['watch']*.96*5)


PAGE = """<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>Orion • Rim exposure</title>
<style>
body{background:#091927;color:#ecf4fc;font:16px/1.5 system-ui;margin:5vw auto;padding:0 5%;max-width:960px}
header,small{color:#84ded7;letter-spacing:.13em}main{display:grid;grid-template-columns:1.2fr 1fr;gap:4%}
canvas{width:100%}section{background:#112939;padding:20px;border-radius:16px}input{width:98%;accent-color:#74dad5}
select,button{background:#b8f4ed;border:0;padding:8px;border-radius:6px;font-size:16px}
b{font-size:2em;display:block}footer{color:#b4c8d8;margin-top:2em}
@media(max-width:680px){main{display:block}}
</style><header>ORION &nbsp; / &nbsp; L1 &nbsp; • &nbsp; 09Y &nbsp; / &nbsp; DESIGN TRIAL</header>
<h1>One turn of the residential wheel</h1>
<main><div><canvas width="640" height="640" id="map" aria-label="Rim flux and forward shadow"></canvas>
Cool teal to orange shows absorbed rim flux from 0 to 565 W/m². Dark gaps mark terminals. Violet marks Observatory shadow on the forward side. White marks the aft lounge.</div>
<section><label>Sun from forward axis &nbsp; <strong id="angle"></strong><input id="sun" type="range" min="0" max="12" value="4"></label>
<p><label>Solar absorption &nbsp; <select id="coat"><option>0.12</option><option>0.25</option><option selected>0.4</option></select></label></p>
<label>Wheel phase &nbsp; <strong id="clock"></strong><input type="range" id="phase" min="0" max="359" value="90"></label>
<button id="play">Play turn</button><hr><small>NET COOLING MARGIN</small><b id="net"></b><div id="stats"></div></section></main>
<footer>Fixed +X array • selected obstructions only. A clear axial ray does not guarantee a clear panorama.
Values assume a uniform 300 K radiator with no heat pump. Negative margin means heat accumulates at that instant. No live telemetry.</footer>
<script>
const data=PAYLOAD, el=id=>document.getElementById(id),ctx=el('map').getContext('2d');
function arc(i,r,w,color){
 let a=-i*Math.PI/180;
 ctx.beginPath();ctx.arc(320,320,r,a-.009,a+.009);ctx.strokeStyle=color;ctx.lineWidth=w;ctx.stroke()
}
function draw(){
 const p=+el('phase').value,row=data.rows[el('sun').value],k=el('coat').value,m=row.margins[k];
 ctx.clearRect(0,0,640,640);let q=0,n=0;
 for(let i=0;i<360;i++){
  let f=row.solar[i]*k+data.ir[i],u=f/565,active=data.mask[(i+360-p)%360];
  if(active){q+=f;n++}
  arc(i,254,55,active?'rgb('+(62+193*u)+','+(194-80*u)+','+(195-151*u)+')':'#344558');
  if(row.side[i])arc(i,211,9,'#b69aff')
 }
 let l=(data.lounge+p)%360;
 arc(l,294,26,'white');ctx.fillStyle='white';ctx.textAlign='center';ctx.font='24px system-ui';
 ctx.fillText('↑   +Z',320,47);ctx.fillText('AFT LOUNGE',320,299);
 ctx.font='bold 30px system-ui';ctx.fillText(data.aft[l]?'Ray blocked':'Ray clear',320,345);
 let margin=(data.emit-q/n)*data.area/1000-data.load;
 el('net').textContent=margin.toFixed(1)+' kW';el('net').style.color=margin<0?'#ffae80':'#84ded7';
 el('angle').textContent=row.angle+'°';el('clock').textContent=(p/12).toFixed(2)+' s';
 el('stats').innerHTML='Turn range '+m[0]+' to '+m[2]+' kW<br>Mean '+m[1]+' kW<br>Peak absorbed '+m[3]+' W/m²<br>Array illumination index '+(100*row.array).toFixed(1)+'%'
}
let timer;
el('play').onclick=()=>{if(timer){clearInterval(timer);timer=null}else{
 let start=performance.now(),p=+el('phase').value;
 timer=setInterval(()=>{el('phase').value=(p+Math.floor((performance.now()-start)*.012))%360;draw()},60)}
 el('play').textContent=timer?'Pause':'Play turn'};
document.oninput=draw;draw()
</script>"""


if __name__ == '__main__':
    data = json.dumps(study(),separators=(',',':'))
    (ROOT/'catalog/ORION__RESULTS__EXTERIOR_ENVIRONMENT__v1.0__2026-12-19.json').write_text(data+'\n')
    (ROOT/'docs/ORION__MODEL__EXTERIOR_ENVIRONMENT__v1.0__2026-12-19.html').write_text(PAGE.replace('PAYLOAD',data))
