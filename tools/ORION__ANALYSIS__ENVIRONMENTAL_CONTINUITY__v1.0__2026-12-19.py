"""9P. Conditional local service capacity over 30 days. No live dispatch."""
import json
import runpy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
O = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__WATER_AND_FOOD__v1.0__2026-12-19.py'))
Z = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__STATION_SYNTHESIS__v1.0__2026-12-15.py'))
Q = Z['Y']['Q']
OUT = ROOT/'catalog/ORION__RESULTS__ENVIRONMENTAL_CONTINUITY__v1.0__2026-12-19.json'
VIEW = ROOT/'docs/ORION__MODEL__ENVIRONMENTAL_CONTINUITY__v1.0__2026-12-19.html'
DAYS = 30
SITES = {'Wheel': ('W0','W4'), 'Fixed': ('Aft','Forward')}
FAULTS = {'Normal': (), **{s:(s,) for pair in SITES.values() for s in pair},
          'Power A': ('W0','Aft'), 'Cooling B': ('W4','Forward'),
          'Power A + cooling B': ('W0','W4','Aft','Forward'),
          'Wheel utility trunk': ('W0','W4')}
LOADS = [(48,30),(30,48),(60,42),(72,30),(72,40),(90,60)]
RATING = 60


def local(people, units, feed=False, rating=RATING):
    if (type(people) is not int or people < 1 or units not in (0,1,2)
            or type(rating) is not int or rating < 1 or type(feed) is not bool):
        raise ValueError('invalid load')
    served = min(people, units*rating)
    ration = O['V']['ration']
    flow = ration['drink']+ration['hygiene']
    air = O['N']['demand'](people)
    output = O['N']['demand'](served) if served else dict.fromkeys(air,0)
    water = flow*(people-served*O['V']['loop'])
    if feed:
        water += output['electrolysis_water_kg_day']
    return dict(people=people, headroom=units*rating-people, working_L=water*DAYS,
                held_L=flow*(people-served)*DAYS,
                oxygen_gap_kg=(air['oxygen_kg_day']-output['oxygen_kg_day'])*DAYS,
                capture_gap_kg=(air['capture_kg_day']-output['capture_kg_day'])*DAYS,
                food_kg=people*DAYS*O['P']['FOOD'])


def case(load, fault, feed=False, rating=RATING):
    # No cross-bearing material transfer, even in the normal case.
    if len(load) != 2 or fault not in FAULTS:
        raise ValueError('invalid case')
    result = {}
    for (zone,sites), people in zip(SITES.items(),load):
        live = [s for s in sites if s not in FAULTS[fault]]
        result[zone] = dict(live=live, **local(people,len(live),feed,rating))
    need = sum(z['working_L'] for z in result.values())
    return dict(rating=rating, load=list(load), fault=fault, feed=feed, zones=result, total_L=need,
                pooled_gap_L=max(0,need-O['WORK']),
                equal_gap_L=sum(max(0,z['working_L']-O['WORK']/2) for z in result.values()),
                process_fit=all(z['headroom']>=0 for z in result.values()))


def thermal(pairs, extra):
    if pairs not in (1,2,3) or extra < 0:
        raise ValueError('invalid thermal trial')
    base = Z['power'](6000,15,pairs)['bus_MW']
    bus = base+extra
    env = Q['envelope'](n=pairs,load=bus)
    return dict(pairs=pairs,extra_kW=extra*1000,bus_MW=bus,
                allocation_MW=18-bus,cold_MW=env['cold_margin'],hot_MW=env['hot_margin'],
                watch_fit=bus<=18 and env['base_pass'])


def study():
    return dict(days=DAYS, rating=RATING, sites=SITES,
                rows=[case(load,f,feed,rating) for rating in (48,60,72) for load in LOADS for f in FAULTS for feed in (False,True)],
                heat=[thermal(n,x) for n in (1,2,3) for x in (0,.05,.1,.3)])


def render(data):
    return """<!doctype html><html lang=en><meta charset=utf-8>
<meta name=viewport content="width=device-width, initial-scale=1"><title>Orion | 30 days offline</title>
<style>
*{box-sizing:border-box}body{background:#091b28;color:#edf4f8;font:16px/1.55 system-ui;margin:auto;max-width:1040px;padding:3vw}
small,h2{color:#8fe2d1}h1,h2{line-height:1.2}section,article{padding:1em;border:1px solid #355365;border-radius:14px;background:#102a3b;margin:10px 0}
main{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,320px),1fr));gap:1em}
select{font:inherit;background:#163c50;color:white;padding:.45em;border:1px solid #64899d;border-radius:6px;max-width:100%}
label{display:inline-block;margin:6px 8px 6px 0;max-width:100%}strong{color:#ffcd86}p{color:#c1d4df}output{display:block;margin:10px 0}
</style><small>ORION STATION　 /　 9P　 •　 DESIGN REVIEW</small>
<h1>Thirty days without a facility</h1>
<p>Two proposed facilities per side · selectable net output · no gas or water transfer through the bearing</p>
<label>Wheel / fixed <select id=load></select></label><label>Capacity per facility <select id=rating></select></label><label>Unavailable <select id=fault></select></label>
<label><input type=checkbox id=feed> Charge gross electrolysis feed</label>
<main id=zones></main><section><h2>Working water</h2><output id=water></output>
<p>Test stock of 1,000 L on each side. Emergency reserves untouched. A pooled comparison assumes ideal placement. Food and water figures describe required stock, not a verified manifest.</p></section>
<section><h2>Can the Observatory keep its watch?</h2>
<label>Radiator pairs <select id=pairs></select></label><label>Added kW <select id=extra></select></label>
<output id=heat></output><p>Independent 7Z thermal trial. Existing 3.2 MW life support is already included. Facility failures change local processing only. A watch budget pass cannot establish service continuity.</p></section>
<p>Deficits are unmet requirements summed over 30 days. No survival time, reserve release or crew relocation is assumed.</p>
<script>
const data=DATA,el=id=>document.getElementById(id),val=id=>el(id).value,num=x=>x.toLocaleString('en-US',{maximumFractionDigits:2});
function menu(id,values,start){for(const v of new Set(values))el(id).add(new Option(v,v));el(id).value=start}
menu('load',data.rows.map(a=>a.load.join(' / ')),'60 / 42');menu('fault',data.rows.map(a=>a.fault),'W0');
menu('rating',[48,60,72],60);menu('pairs',[1,2,3],2);menu('extra',data.heat.map(a=>a.extra_kW),0);
function update(){
 const a=data.rows.find(a=>a.load.join(' / ')===val('load')&&a.rating===+val('rating')&&a.fault===val('fault')&&a.feed===el('feed').checked);
 el('zones').innerHTML=Object.entries(a.zones).map(([name,z])=>'<article><h2>'+name+' · '+z.people+'</h2>Online '+(z.live.join(' + ')||'none')+'<br><strong>'+z.headroom+' person-equivalents of margin</strong><p>'+num(z.working_L)+' L clean demand<br>'+num(z.held_L)+' L untreated backlog<br>'+num(z.food_kg)+' kg dry food</p>'+num(z.oxygen_gap_kg)+' kg missing oxygen<br>'+num(z.capture_gap_kg)+' kg missing CO₂ removal</article>').join('');
 el('water').innerHTML='<strong>'+num(a.equal_gap_L)+' L shortfall with equal stores</strong><br>'+num(a.total_L)+' L needed · '+num(a.pooled_gap_L)+' L pooled shortfall';
 const h=data.heat.find(x=>x.pairs===+val('pairs')&&x.extra_kW===+val('extra'));
 const fits=a.process_fit&&a.equal_gap_L<1e-7&&h.watch_fit;
 el('heat').innerHTML='<p>Combined processing, water and watch check · '+(fits?'conditional pass':'shortfall')+'</p>'+'<strong>'+(h.watch_fit?'Within modeled limits':'Outside modeled limits')+'</strong> · '+num(h.bus_MW)+' MW bus<br>Margins in kW · allocation '+num(h.allocation_MW*1000)+' · cold '+num(h.cold_MW*1000)+' · hot '+num(h.hot_MW*1000);
}
document.onchange=update;update()</script></html>""".replace('DATA',json.dumps(data))


if __name__ == '__main__':
    data = study()
    OUT.write_text(json.dumps(data,indent=2)+'\n')
    VIEW.write_text(render(data))
