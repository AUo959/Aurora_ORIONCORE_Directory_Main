"""9X. Integrate L1 station design reservations into the 9L viewer."""
import json
import math
import runpy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
L = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__STATION_INTEGRATION__v1.0__2026-12-18.py'))
W = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__RECOVERY_RAILS__v1.0__2026-12-19.py'))
U = W['V']['U']
T = U['T']
S = T['S']
R = S['W']
Q = T['Q']
OUT = ROOT/'catalog/ORION__RESULTS__INTEGRATED_ORION__v1.0__2026-12-19.json'
VIEW = ROOT/'docs/ORION__MODEL__STATION_3D__v3.2__2026-12-19.html'


def thermal(incident, fraction):
    q = Q['case'](500,'Normal',absorbed=incident)
    area = q['area_m2']*(1-2*14.8/(math.tau*S['R']))*fraction
    return dict(incident=incident, fraction=fraction, area=area,
                margin=(area-q['required_m2'])*q['flux_W_m2']/1000)


def study():
    r = R['study']()
    t = S['section'](14,14.8,2.4,.6)
    for sector in (0,4):
        r['rows'][sector] = [dict(room,start=room['start']+S['ARC']/2) for room in t['rooms']]
    rail = L['results']()['revised']
    x,y,z = rail['landing']
    shell = [90+(x-90)*60/66,y*60/66,z]
    # Inner support still crosses the old capture sweep during recovery.
    shape = W['package']('Gap insert')
    stops = [U['geometry'](i) for i in range(201)]
    return dict(rows=r['rows'],arc=S['ARC'],radius=S['R'],section=R['section'](14),
                entry_length=90-shell[0]-21,entry_span=90-shell[0]-22, shell=shell, rail=rail,
                partial=r['partial_m3'], occupied_width=12, terminal_width=14,
                terminal_arc=14.8, terminal=t, pitch=W['P'], inner_y=T['point']('Parallel',1,1)[1],
                outer_y=T['point']('Parallel',0,1)[1], stops=stops, insert=shape,
                ring_holds=sum(s['sweep_margin']<=0 for s in stops),
                thermal=[thermal(q,f) for q in (80,180) for f in (1,.5)],
                closures={str(i):R['reach']([i]) for i in range(8)},
                both=R['reach']([0,4]), blocked=R['reach']([0,2]),
                services=L['service'](), outside=R['reach'](),
                # Design trial independent of the older 7Z instrument selection.
                watch=Q['case'](500,'Normal')['watch_margin_kW'],
                wheel_loads=[Q['P']['case'](n,'W0',rating=60) for n in ((60,42),(72,30))])


def render(data):
    html = L['VIEW'].read_text()
    def edit(old,new):
        nonlocal html
        assert html.count(old)==1,old
        html=html.replace(old,new)
    edit('Integrated layout / 9L','Integrated Orion / 9X')
    edit('7Z / REVIEW','9X / REVIEW')
    edit('Opposed portals. No demonstrated continuation to refuge.','Two 8.93 m proposed entries overlap the disk by 1 m. No verified continuation to refuge.')
    edit('15 Dec 2026','19 Dec 2026')
    edit('Layout / 3.1','Layout / 3.2')
    edit('Earlier mass and clearance readouts exclude these additions.', 'Earlier mass excludes the new rim. Fixed-side plant rooms and administration still need footprints.')
    edit('05 / Design basis','05 / Reference dimensions')
    edit('No negative screen margins.', 'No negative static gaps in this list. See 9X holds.')
    edit('04 / Structure','04 / Earlier 7Z mass basis')
    edit("row('Cabin pitches','56')+row('Room program',Math.round(d.rooms_m3)", "row('Private cabins','112')+row('9R partial rooms',Math.round(ix.partial)")
    edit("const half=s.bands*4","const half=7")
    edit('<aside>',"""<aside><section><h2>9X / Station integration</h2>
<p>Start with Wheel, Terminal and Crossing. Select a volume to inspect it. Rim openings leave two 14.8 m arcs clear of cooling panels.</p>
<label>Absorbed flux <select id="flux"><option>80</option><option>180</option></select> W/m²</label>
<label>Half panel bank lost <input type="checkbox" id="halfBank"></label>
<label>Isolate sector <select id="outage"><option>None</option><option>0</option><option>1</option><option>2</option><option>3</option><option>4</option><option>5</option><option>6</option><option>7</option><option>0 + 4</option><option>0 + 2</option></select></label>
<label>Car position · rim to hub <input type="range" min="0" max="200" value="100" id="car"></label>
<label>W0 offline · wheel / fixed <select id="people"><option>60 / 42</option><option>72 / 30</option></select></label>
<div id="live9"></div><p>500 kW wheel · 300 K panels · 96% transfer. Independent reference trials. Heat uses 60 on the wheel. W0 failure uses 9P ratings. The 7Z budget below excludes this transfer loss. Closure affects walking routes only.</p></section>""")
    edit('const layers=[',"const ix="+json.dumps(data,separators=(',',':'))+";\nconst layers=['Homes','Services','Panels','Spokes','Couplers','Holds',")
    edit('[-62,0,0,570,.52,.28]','[-86,0,0,560,.52,.28]')
    edit('const views={',"""const views={Terminal:[0,65,0,65,.18,-1.32],Homes:[0,46.5,46.5,62,3.04,-.78],
    Crossing:[0,3,0,43,.65,.4],Approach:[57,-54,0,56,.5,.36],District:[0,0,0,219,-.87,.26],""")
    edit("['Overview','Transit','Junction'","['Overview','District','Wheel','Terminal','Homes','Crossing','Approach','Transit','Junction'")
    edit("'Helios','Decks','Wheel','Docks'","'Helios','Decks','Docks'")
    edit("const isolate={Junction:", """const isolate={
    Terminal:['Habitat','Services','Spokes'], Homes:['Habitat','Homes'],
    Crossing:['Couplers','Spokes','Meridian','Holds','Frame','Decks'],
    Approach:['Meridian','Optics','Holds'],
    District:['Habitat','Homes','Services','Spokes','Panels','Couplers','Frame','Meridian','Observatory','Optics','Docking','Shuttles','Holds'],
    Junction:""")
    edit("Wheel:['Habitat']","Wheel:['Habitat','Homes','Services','Spokes','Couplers']")
    edit("Transit:['Habitat','Meridian','Frame','Optics']","Transit:['Habitat','Spokes','Couplers','Meridian','Frame','Optics','Holds']")
    edit("view=name;cam=", """if(['Terminal','Homes','Crossing'].includes(name)){playing=false;angle=0;$('spin').textContent='Run 2 rpm'}
 view=name;cam=""")
    edit("name==='Arena'?'Cutaway'", "['Arena','District'].includes(name)?'Cutaway'")
    edit("whole||view==='Bearing'","whole||['Bearing','Crossing'].includes(view)")
    edit("['Arena','Transit','Junction'].includes(view)","['Arena','Transit','Junction','District'].includes(view)")
    edit("whole||view==='Docks'","whole||['Docks','District'].includes(view)")
    edit("function reset(){","""for(const key of ['flux','halfBank','car','outage','people'])$(key).oninput=update;
function reset(){
 $('people').selectedIndex=$('flux').selectedIndex=$('outage').selectedIndex=0;$('car').value=100;$('halfBank').checked=false;""")
    edit("&&$('layout').value==='Reference'","")
    edit("9L hidden. Reset to reference dimensions and dock order.","Reset the reference dimensions for 9L.")
    edit('if(visible.Habitat){'+html.split('if(visible.Habitat){')[1].split('if(visible.Docking){')[0], 'wheel9();\n ')
    old=html[html.index('   rotor=true;',html.index("group('Index table'")):html.index('   rotor=false;',html.index("group('Index table'"))+15]
    edit(old,'')
    edit("function build(){", JS+"\nfunction build(){")
    return html


JS = """
function wheel9(){
 const R=ix.radius,arc=ix.arc,station=ix.stops[+$('car').value],closed=$('outage').value;
 const off=closed.split(' + ').map(Number);
 const walk=closed==='None'?ix.outside:closed==='0 + 4'?ix.both:closed==='0 + 2'?ix.blocked:ix.closures[closed];
 const wheel=ix.wheel_loads[$('people').selectedIndex].zones.Wheel;
 const q=ix.thermal[2*$('flux').selectedIndex+Number($('halfBank').checked)];
 $('live9').innerHTML=row('Cabins linked to a terminal',walk.reachable+' / 112',walk.reachable<112?'warn':'ok')+
 row('W4 spare places',wheel.headroom,wheel.headroom<0?'bad':'warn')+
 row('30 d O₂ deficit',wheel.oxygen_gap_kg.toFixed(1)+' kg',wheel.oxygen_gap_kg>0?'bad':'ok')+
 row('Panel area',q.area.toFixed(0)+' m²')+row('Wheel heat margin',q.margin.toFixed(1)+' kW',q.margin<0?'bad':'ok')+
 row('9Q bus headroom',ix.watch.toFixed(1)+' kW')+row('Car radius',station.radius.toFixed(2)+' m')+
 row('Recovery sweep',station.sweep_margin<=0?'Ring hold':'Unqualified','warn')+row('Unverified entry span',ix.entry_span.toFixed(2)+' m','warn');
 if(visible.Couplers){
  for(const s of [-1,1]){
   group('Utility face '+(s<0?'A':'B'),2,'Proposed 8.7–9.8 m annulus. Opposed rotor and stator clearance and removal access unresolved.',null,'#e5ad60');
   tube(s*5.05,s*5.35,9.8,8.7,48);
  }
  group('Bearing sleeve',1,'8.5 m bore. Common mechanical dependency.',null,'#8093ae');tube(-5,5,10,8.5,48);
 }
 if(visible.Holds){
  group('Lower access review',2,'7Z shows a proposed 3 m wide entry slab. Verify support, seal, exterior landing and gravity transition.',view==='Approach'?[63,-52,0]:null);
  strut(ix.rail.landing,ix.shell,'#f7b564',4);strut(ix.shell,[68,-52,0],'#ffca7c',2);
  box(ix.shell[0],-52,0,1,1,1,0,'#ff6368');
 }
 rotor=true;
 function slab(x,w,r,h,a,len,col,opacity=1){
  const n=Math.ceil(len/3);
  for(let j=0;j<n;j++)box(x,r,0,w,h,len/n,a+(j+.5)*len/n/R,col,opacity);
 }
 const closeup=['Terminal','Homes'].includes(view);
 for(let i=0;i<8;i++){
  const a=i*pi/4,base=a-pi/8,terminal=i%4===0,cut=terminal?7.4:0;
  if((view==='Terminal'&&i!==0)||(view==='Homes'&&i!==1))continue;
  const isolated=off.includes(i);
  if(visible.Habitat){
   group('Sector '+i,1,isolated?'Isolated for access test.':'12 m rim, locally 14 m at the terminals. Unverified structure and seals.',view==='Wheel'?turn([0,74,0],a):null);
   for(let s of [-1,1]){
    const start=s<0?base:a+cut/R;
    slab(0,12,R+.14,.28,start,arc/2-cut,isolated?'#dc605c':'#639693');
    slab(0,2,R-.03,.06,start,arc/2-cut,isolated?'#dc605c':'#ecce96');
   }
   if(terminal){
    group('Terminal '+i,1,'14 m local width. The 14.8 m bay has two 2.4 m end crossings. Pressure and turning checks pending.');
    slab(0,14,R+1.19,.28,a-7.4/R,14.8,isolated?'#dc605c':'#aa8564');
    for(let k of [-1,1]){
     group('Landing '+i+' / '+(k<0?'passenger':'rescue'),2,'9S pocket. No qualified guide or lateral recovery.',null,k<0?'#4e9cce':'#e6ae61',.35);
     box(-.6,ix.outer_y,k*ix.pitch/2,4.6,4.4,4.4,a);
    }
    for(const z of [-6.2,6.2])box(0,R, z,13,.1,2.4,a,'#dcb672');
    for(const [x,w] of [[-4.8,3.4],[5.4,2.2]])box(x,R,0,w,.1,10,a,'#dcb672');
   }
  }
  if(visible.Panels){
   group('Cooling strip '+i,2,'5.2 m effective width on the original band. Terminal areas excluded. No new thermal credit.');
   for(let s of [-1,1])slab(0,5.2,R+.36,.14,s<0?base:a+cut/R,arc/2-cut,$('halfBank').checked&&s<0?'#4b5263':'#5281b4');
  }
  if(isolated){
   group('Isolation '+i,2,'Unavailable sector. Gate locations illustrative.');
   for(let v of [base,base+pi/4])box(0,R-1.2,0,11,2.5,.25,v,'#ff4e66');
  }
  for(const b of ix.rows[i]){
   const home=!!b.door;
   if(!(i%2?visible.Homes:visible.Services))continue;
   let x=b.side==='A'?-3.25:3.25, ang=base+b.start/R;
   let name=home?b.name:i+' · '+b.name+' '+b.side+' '+Math.round(b.start);
   let col=home?(x<0?'#82c6bc':'#53a69d'):b.name==='Shelter'?'#e39757':b.name.includes('water')||b.name==='Waste hold'?'#659fec':b.name==='W plant'?'#bc92d4':'#9ab0c1';
   group(name,1,home?'Private single cabin · 3 × 4.5 m gross. Assignment unknown.':b.length.toFixed(2)+' × 4.5 m reservation. '+(b.name==='Shelter'?'No rated endurance.':'Equipment and access unqualified.'));
   if(home&&view==='Homes'&&b.name.endsWith('-07'))marks.push({name,anchor:turn([x,R-2.5,0],ang+1.5/R),rotor:true});
   if(view==='Terminal'&&['W plant','Shelter','Clean water','Private wash / WC'].includes(b.name))marks.push({name,anchor:turn([x,R-2.5,0],ang+b.length/2/R),rotor:true});
   if(view==='Terminal'&&['Clean water','Waste hold','W plant','Private wash / WC'].includes(b.name)){
    let n=b.name==='W plant'?3:b.name==='Private wash / WC'?6:2;
    for(let j=0;j<n;j++){
     const water=n===2,h=water?(b.name==='Clean water'?1.69:.656):2.2;
     const pitch=water?2.8:b.length/n;
     slab(x,water?2:n===3?2.8:4.48,R-h/2,h,ang+(.2+j*pitch)/R,water?2.5:pitch-.24,col);
    }
   }else slab(x,4.48,R-1.22,2.4,ang+.025/R,b.length-.05,isolated?'#964451':col);
   if(home&&closeup)box(Math.sign(x)*1.01,R-1,0,.09,2,.9,base+b.door/R,'#ffd68a');
  }
  if(terminal&&visible.Services){
   for(let s of [-1,1]){
    group('Vestibule '+i+' '+s,2,'Proposed 2.4 m lock. No pressure credit.');
    box(2.9,R-1.25,s*2.6,2.4,2.5,3.2,a,'#bb8bcb');
   }
  }
 }
 if(visible.Spokes){
  for(let s of [-1,1])for(let k of [-1,1]){
   const z=k*ix.pitch/2, at=(f,x=0,dz=0)=>[x-.6*f,s*(ix.inner_y+f*(ix.outer_y-ix.inner_y)),s*(z+dz)];
   group((s>0?'0':'4')+(k<0?' passenger':' recovery')+' guide',2,'9T parallel centreline. Recovery insert and controlled return remain unqualified.');
   for(let x of [-2.3,2.3])for(let u of [-2.2,2.2])strut(at(0,x,u),at(1,x,u),k<0?'#66b6dc':'#d8a06e',2);
   for(let n=0;n<9;n++)for(let x of [-2.3,2.3])strut(at(n/9,x,-2.2),at((n+1)/9,x,2.2),'#91aabe',1);
   let p=at(1-(+$('car').value)/200);
   box(...p,4.6,4.4,4.4,0,k<0?'#4eadce':'#de9d5d',.7);
  }
 }
 rotor=false;
}
"""

if __name__=='__main__':
    data=study()
    OUT.write_text(json.dumps(data,indent=2)+'\n')
    VIEW.write_text(render(data))
