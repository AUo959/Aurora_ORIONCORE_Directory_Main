"""9R. Unrolled wheel floor reservations. Metres, gross allocations only."""
import json
import math
import runpy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
Q = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__ROTATING_UTILITIES__v1.0__2026-12-19.py'))
B = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__VOLUME_BUDGET__v1.0__2026-12-13.py'))
OUT = ROOT/'catalog/ORION__RESULTS__RESIDENTIAL_WHEEL__v1.0__2026-12-19.json'
VIEW = ROOT/'docs/ORION__MODEL__RESIDENTIAL_WHEEL__v1.0__2026-12-19.html'
# CanonRec #31 at 786b12c5ac0a00ceb06e621bdd43c6840d999290. Frozen input.
PLAN = json.loads('''{"layer":"L1","authority":"ORION.STATION.RESIDENTIAL","private_cabins":112,"occupants_per_cabin":1,"rows":["A","B"],"residential_sectors":[1,3,5,7],"service_sectors":{"0":["transfer","hygiene","laundry","stores"],"2":["observation_lounge","galley","coffee","games"],"4":["transfer","hygiene","laundry","stores"],"6":["cultivation","exercise","meal_pickup"]},"cabins_per_row_per_residential_sector":14,"current_occupancy":null,"engineering_trial":{"radius_m":67.07,"rpm":2,"row_depth_m":4.5,"central_passage_m":2,"floor_pitch_m":3,"radial_height_m":2.5,"prior_partial_m3":16512.37,"replaced_wheel_m3":9887.64,"comparison_m3":18500}}''')
T = PLAN['engineering_trial']
R = Q['R']
ARC = math.tau*R/8
END = (ARC-42)/2
WIDTH = 2*T['row_depth_m']+T['central_passage_m']
HALF = Q['G']['HALF']
SERVICES = {
    0: [[('Stores',4),('Private wash / WC',12),('Linen',END-1)],
        [('Shelter',12),('Clean water',END+3)],
        [('Laundry',6),('Stores',END-1),('Waste hold',10)],
        [('W plant',12),('Removal',END-1),('Buffer',4)]],
    2: [[('Observation Lounge',18),('Coffee',8),('Games',12),('Quiet seating',ARC-38)],
        [('Shelter',12),('Dining',16),('Galley',12),('Pantry',ARC-40)]],
    6: [[('Cultivation',16),('Grow support',8),('Exercise',14),('Stores',ARC-38)],
        [('Shelter',12),('Meal pickup',8),('Quiet meals',14),('Changing',ARC-34)]]
}


def blocks(sector):
    result = []
    def row(side, rooms, start=0):
        for label, length in rooms:
            result.append(dict(side=side, name=label, start=start, length=length))
            start += length
        return start
    if sector in PLAN['residential_sectors']:
        for side in PLAN['rows']:
            rooms = [(f'{side}{sector}-{i:02}',3) for i in range(1,15)]
            row(side,[('Quiet',END)]+rooms+[('Housekeeping',END)])
            for room in result[-15:-1]:
                room['door'] = room['start']+(1 if side=='A' else 2)
    elif sector in (0,4):
        for side,left,right in [('A',0,1),('B',2,3)]:
            row(side,SERVICES[0][left])
            row(side,SERVICES[0][right],ARC/2+6)
    else:
        for side,rooms in zip(PLAN['rows'],SERVICES[sector]):
            row(side,rooms)
    return result


def reach(closed=()):
    live = set(range(8))-set(closed)
    reached = set()
    queue = list(live & {0,4})
    while queue:
        i = queue.pop()
        if i in live and i not in reached:
            reached.add(i)
            queue.extend([(i-1)%8,(i+1)%8])
    cabins = 28*len(reached.intersection(PLAN['residential_sectors']))
    return dict(reachable=cabins, disconnected=sorted(live-reached),
                shelter_bays=len(live.intersection({0,2,4,6})))


def section(width):
    return dict(width=width, program_margin=width-WIDTH,
                outer_margin=width-WIDTH-1, sphere_gap=30-width/2,
                bay_gap=40-width/2-B['BAY']['common_box'][1]/2)


def study():
    if R != T['radius_m']:
        raise ValueError('reconcile wheel radii')
    volume = math.pi*WIDTH*(R**2-(R-T['radial_height_m'])**2)
    return dict(double_cut=reach([0,2]), arc=ARC, pitch_top=3*(R-2.5)/R, interior_m3=volume,
                partial_m3=T['prior_partial_m3']-T['replaced_wheel_m3']+volume,
                rows=[blocks(i) for i in range(8)], sections=[section(w) for w in (8,11,12,14)],
                bypass_each=(WIDTH-2*HALF)/2, axial_at_split=(WIDTH-2*(HALF+2.8))/2,
                prior_radiator=Q['geometry']()['rim_m2']*.65,
                failures=[reach([i]) for i in range(8)],
                layouts=[dict(held=h, arrivals=a, closed=n, balance=112-h-a-n)
                         for h,a in ((78,24),(112,0),(150,0)) for n in (0,14,28)])


def render(data):
    return """<!doctype html><html lang=en><meta charset=utf-8>
<meta name=viewport content="width=device-width,initial-scale=1"><title>Orion | Residential wheel</title>
<style>
*{box-sizing:border-box}body{background:#091c28;color:#ebf4f5;font:16px/1.5 system-ui;margin:auto;max-width:1140px;padding:3vw}
small,h2{color:#91dfca}h1,h2{line-height:1.2}main{display:grid;grid-template-columns: minmax(240px,34%) 1fr;gap:24px;align-items:center}
section{background:#122d40;border:1px solid #335567;padding:1em;border-radius:16px;margin:12px 0}
button,select{font:inherit;color:white;background:#164259;padding:.42em .7em;margin:3px;border:1px solid #538092;border-radius:8px}
button[aria-pressed=true]{background:#236751;border-color:#8ff2cd}svg{width:100%;display:block}text{fill:white;text-anchor:middle;font-family:system-ui}
#ring g,button{cursor:pointer}strong{color:#ffce87}p{color:#c4dae3}.scroll{overflow:auto}#deck{min-width:840px}
@media(max-width:660px){main{display:block}#ring{max-width:290px;margin:auto}}
</style><small>ORION　 /　 9R　 •　 HABITAT DESIGN</small>
<h1>Inside the residential wheel</h1>
<main><svg id=ring viewBox="-160 -160 320 320" aria-label="Eight sectors clockwise from transfer zero"></svg>
<div><h2 id=heading></h2><div id=buttons></div><p id=detail></p>
<label>Outer width <select id=width></select> m</label><p id=fit></p></div></main>
<section><small>UNROLLED FLOOR　 /　 11 m INTERIOR　 •　 scroll sideways on small screens</small>
<div class=scroll><svg id=deck viewBox="0 0 1100 260" aria-label="Selected sector floor allocations"></svg></div><p id=legend></p></section>
<section><h2>Overnight capacity</h2><label>Held cabins <input id=held type=number min=0 max=150 value=78></label>
<label>New arrivals <input id=arr type=number min=0 max=150 value=24></label>
<label>Unavailable <select id=closed><option>0</option><option>14</option><option>28</option></select></label>
<p id=balance aria-live=polite></p>Held cabins include people on leave. No crew assignments. Accommodation alone does not establish air, water, power or evacuation capacity.</section>
<script>
const d=DATA,el=id=>document.getElementById(id),names=['Transfer 0','Quarters 1','Observation Lounge','Quarters 3','Transfer 4','Quarters 5','Cultivation and exercise','Quarters 7'];
const label=(x,y,s,size=14)=>'<text x="'+x+'" y="'+y+'" font-size="'+size+'">'+s+'</text>';
const rect=(x,y,w,h,c)=>'<rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" fill="'+c+'" stroke="#0b202e"/>';
for(let i=0;i<8;i++){let b=document.createElement('button');b.textContent=i;b.setAttribute('aria-label',names[i]);b.onclick=()=>select(i);el('buttons').append(b)}
function select(i){
 el('heading').textContent=names[i];[...el('buttons').children].forEach((b,j)=>b.setAttribute('aria-pressed',j===i));
 let ring='<circle r="43" fill="#183c52"/>'+label(0,-2,'112',24)+label(0,17,'cabins');
 for(let j=0;j<8;j++){let a=j*Math.PI/4,x=Math.sin(a),y=-Math.cos(a);
 ring+='<g onclick="select('+j+')"><path transform="rotate('+j*45+')" d="M-45 -108 A117 117 0 0 1 45 -108" fill="none" stroke="'+(j===i?'#ae6438':j%2?'#256859':'#23506e')+'" stroke-width="60" stroke-dasharray="89 5"/>'+label(117*x,117*y+6,j,19)+'</g>'}
 el('ring').innerHTML=ring;
 let s=20,out=rect(20,20,d.arc*s,220,'#214259'),transfer=i%4===0;
 for(const r of d.rows[i]){
 const x=20+r.start*s,y=r.side==='A'?20:150,w=r.length*s;
 out+=rect(x,y,w,90,r.door?'#236455':r.name==='Shelter'?'#784d34':'#27516f');
 const words=r.name.split(' ');words.forEach((v,k)=>out+=label(x+w/2,y+49+(k-(words.length-1)/2)*17,v,r.door?12:14));
 if(r.door)out+=rect(20+r.door*s-9,y===20?106:150,18,4,'#fbd385');
 }
 if(transfer){let c=20+d.arc*10;
 out+=rect(c-44,84,88,92,'#955735')+label(c,128,'Meridian')+label(c,146,'4.4 × 4.6',12);
 for(const y of [52,208])out+=label(c,y+5,'Bypass · 3.2 m');
 out+=label(210,135,'2 m passage')+label(880,135,'2 m passage')}
 else out+=label(545,135,'2 m continuous passage · both ends open');
 el('deck').innerHTML=out;
 el('detail').textContent=i%2?'28 private cabins. Quiet seating and housekeeping occupy opposite ends.':transfer?'A central arrival bay diverts the passage around the carriage. W plant denotes environmental equipment.':'The through passage stays separate from every activity. Shelter space is reserved.';
 el('legend').textContent=i%2?'A row above, B below. Gold marks indicate staggered door locations. Each bay measures 3 × 4.5 m before partitions.':transfer?'The two bypass widths precede partitions. Turning, door travel and rescue handling remain open.':'Gross room blocks only. Seating, equipment and shelter capacity remain open.';
}
for(const r of d.sections)el('width').add(new Option(r.width,r.width));el('width').value=12;
function update(){
 const r=d.sections.find(x=>x.width===+el('width').value);
 el('fit').textContent='Margin after trial shell allowance '+r.outer_margin+' m. The drawing retains the required 11 m interior.';
 const h=+el('held').value,a=+el('arr').value,b=112-h-a-el('closed').value;
 el('balance').textContent=['held','arr'].every(k=>el(k).value!==''&&el(k).validity.valid)?(b<0?-b+' stays without a cabin':b+' spare cabins'):'Enter whole counts from 0 to 150.';
}
document.oninput=update;select(1);update()</script></html>""".replace('DATA',json.dumps(data))


if __name__ == '__main__':
    data = study()
    OUT.write_text(json.dumps(data,indent=2)+'\n')
    VIEW.write_text(render(data))
