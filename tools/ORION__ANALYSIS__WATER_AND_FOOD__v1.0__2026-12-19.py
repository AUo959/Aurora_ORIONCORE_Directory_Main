"""9O. Conditional stock requirements for an uninterrupted 180-day interval."""
import json
import runpy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
P = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__MATERIAL_ECONOMY_AND_CREW_TRANSIT__v1.0__2026-12-12.py'))
N = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__ATMOSPHERE_BUDGET__v1.0__2026-12-18.py'))
V = {r['id']:r['value'] for r in json.loads(P['REG'].read_text())['records']}
OUT = ROOT/'catalog/ORION__RESULTS__WATER_AND_FOOD__v1.0__2026-12-19.json'
VIEW = ROOT/'docs/ORION__MODEL__WATER_AND_FOOD__v1.0__2026-12-19.html'
RESERVE = V['ration']['reserve']
WORK = V['stores']['water_l'][1]-RESERVE
DAYS = 180


def trial(people, outage=0, recovery=V['loop'], feed=False, crop_out=0, surge=.5, start=31):
    """Day one is the opening day. No external receipts or automatic reserve use."""
    if (type(people) is not int or people < 1 or type(feed) is not bool
            or type(start) is not int or not 1 <= start <= DAYS
            or type(outage) is not int or not 0 <= outage <= DAYS-start+1
            or type(crop_out) is not int or not 0 <= crop_out <= DAYS
            or not 0 <= recovery <= 1 or not 0 <= surge <= 1):
        raise ValueError('invalid scenario')
    draw = people*(V['ration']['drink']+V['ration']['hygiene'])
    extra = N['demand'](people)['electrolysis_water_kg_day'] if feed else 0
    food = P['stock'](V['food']*people*P['FOOD'])
    # Net cumulative draw sizes the tank even when the recorded stock fails.
    held = peak_held = used = peak = 0.
    first = cleared = separate = None
    for day in range(1,DAYS+1):
        P['debit'](food,day,0,people*P['FOOD'])
        if start <= day < start+outage:
            held += draw
            processed = 0
        else:
            catchup = min(held, draw*surge)
            held -= catchup
            processed = draw+catchup
        if outage and day >= start+outage and not held and cleared is None:
            cleared = day
        used += draw+extra-processed*recovery
        if separate is None and used > RESERVE+1e-7:
            separate = day
        peak = max(peak,used)
        peak_held = max(peak_held,held)
        if first is None and used > WORK+1e-7:
            first = day
    return dict(separate_14200_gap_day=separate, first_gap_day=first, peak_work_L=peak, additional_L=max(0,peak-WORK),
                closing_draw_L=used, peak_retained_L=peak_held, remaining_retained_L=held,
                backlog_clear_day=cleared, gross_daily_L=draw, extra_daily_L=extra,
                dry_food=food, produce_kg=(DAYS-crop_out)*V['plants']/7,
                produce_lost_kg=crop_out*V['plants']/7)


def study():
    return dict(working_L=WORK, protected_L=RESERVE,
                rows=[dict(start=start, n=n, down=d, recovery=r, feed=f,
                           **trial(n,d,r,f,crop_out=d,start=start))
                      for n in (48,78,102,112,150) for d in (0,1,3,7,30)
                      for r in (.95,V['loop'],.995) for f in (False,True)
                      for start in ([31,DAYS-d+1] if d else [31])],
                crop_only=trial(78,crop_out=30), no_catchup=trial(78,3,surge=0))


def render(data):
    return """<!doctype html><html lang=en><meta charset=utf-8>
<meta name=viewport content="width=device-width, initial-scale=1">
<title>Orion • Water and food</title><style>
*{box-sizing:border-box}body{margin:auto;padding:4vw;max-width:1000px;font:16px/1.55 system-ui;background:#081d28;color:#e0edf1}
small,h2{color:#87dfca}h1,h2{line-height:1.15}section{background:#122f40;padding:1.2rem;border:1px solid #315667;border-radius:14px;margin:1rem 0}
label{display:inline-block;margin:0 12px 10px 0}select{background:#163b4e;color:white;border:1px solid #6898a5;padding:.4rem;font:inherit;border-radius:7px}
strong{color:#ffcf85}p{color:#bdd1de}meter{width:100%;height:1.6em}output{display:block}
</style><small>ORION / 9O　 ·　 L1 ENGINEERING</small><h1>Between supply runs</h1>
<p>180 days without deliveries · 14,200 L held in reserve · 2,000 L available for losses</p>
<section><label>People <select id=n></select></label><label>Recovery <select id=r></select></label>
<label>Outage days <select id=d></select></label><br>
<label><input type=checkbox id=late> Outage ends on day 180</label><br><label><input type=checkbox id=f> Charge full electrolysis feed to water stocks</label>
<p>Outages start on day 31 unless moved to the end. Treatment and harvest both stop. Stored wastewater is processed at 50% extra capacity after restart. All throughput is hypothetical.</p></section>
<section><h2>Water balance</h2><output id=w></output><meter id=m min=0 max=1 aria-label="Share of peak working requirement covered"></meter><p id=note></p></section>
<section><h2>Food and cultivation</h2><output id=g></output><p>90 days of dry food at the selected occupancy. Weekly harvest is prorated without recovery lag. Fresh mass earns no dry food credit.</p></section>
<p>Demand continues on paper after a deficit to size the missing capacity. No reserve withdrawal, rationing, crew behavior or safe endurance assumed. Cooking and crop water remain unpriced.</p>
<script>
const rows=DATA,el=id=>document.getElementById(id),num=x=>x.toLocaleString('en-US',{maximumFractionDigits:2});
for(const [id,k,start] of [['n','n',78],['r','recovery',.98],['d','down',3]]){
 for(const v of new Set(rows.map(x=>x[k])))el(id).add(new Option(id==='r'?num(v*100)+'%':v,v));
 el(id).value=start}
function show(){
 const a=rows.find(x=>x.start===(el('late').checked&&+el('d').value?181-el('d').value:31)&&x.n===+el('n').value&&x.down===+el('d').value&&x.recovery===+el('r').value&&x.feed===el('f').checked);
 el('w').innerHTML='<strong>'+(a.first_gap_day?'First shortfall on day '+a.first_gap_day:'Working supply covers this trial')+'</strong><br>'+num(a.peak_work_L)+' L peak working requirement · '+num(a.additional_L)+' L additional clean stock required';
 el('m').value=Math.min(1,WORKING/a.peak_work_L);
 el('note').textContent='Working stock covers '+num(el('m').value*100)+'% of peak. Separate untreated holding requirement '+num(a.peak_retained_L)+' L. Net interval draw '+num(a.closing_draw_L)+' L. With an independent 14,200 L working supply, '+(a.separate_14200_gap_day?'shortfall on day '+a.separate_14200_gap_day:'no shortfall')+'.';
 el('g').innerHTML='<strong>'+num(a.dry_food.unmet)+' kg dry food shortfall</strong><br>'+num(a.produce_kg)+' kg fresh produce · '+num(a.produce_lost_kg)+' kg missed harvest';
}
document.onchange=show;show()</script></html>""".replace('WORKING',str(WORK)).replace('DATA',json.dumps(data['rows']))


if __name__ == '__main__':
    data = study()
    OUT.write_text(json.dumps(data,indent=2)+'\n')
    VIEW.write_text(render(data))
