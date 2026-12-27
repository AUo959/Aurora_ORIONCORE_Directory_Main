"""8P. Instrument a single existing Observatory run. No world writes."""
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
O = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__RESEARCH_WEEK__v1.0__2026-12-17.py'))
CANON = O['N']['B']['CANON']
QUERY = runpy.run_path(str(ROOT/'tools/gumas_l2_query.py'))
OUT = ROOT/'catalog/ORION__RESULTS__EXPEDITION__v1.0__2026-12-17.json'
VIEW = ROOT/'docs/ORION__MODEL__EXPEDITION__v1.0__2026-12-17.html'
PIN = '8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36'
TARGET = 'separatist_confed'
DOMAIN = 'computing'


def context(bundle, factions):
    """Direct record bindings only. No joins through shared words."""
    rows = []
    for section in ('polities','locations','characters'):
        for path in sorted((CANON/'canon/L2/entities'/section).glob('*.json')):
            obj = json.loads(path.read_text())
            if obj.get('certainty')!='CANON':
                continue
            if section=='polities':
                keys = {obj.get('engine_faction_id')} & factions
            else:
                keys = set(obj.get('faction_bindings',[])) & factions
            if not keys:
                continue
            if section=='characters' and TARGET not in keys:
                continue
            hits = QUERY['_query_bundle'](bundle,obj['name'])['entity_matches']
            rows.append(dict(name=obj['name'],kind=section,id=obj['entity_id'],
                             factions=sorted(keys),source=path.relative_to(CANON).as_posix(),
                             placement=obj.get('canonical_position_status'),
                             runtime_match=any(x['entity_id']==obj['entity_id'] for x in hits)))
    return rows


def relevant(event):
    return event.get('category')==DOMAIN and (
        (event['type']=='TECH_DIFFUSION' and event.get('destination_faction')==TARGET) or
        (event['type']=='TECH_BREAKTHROUGH_ADVANCED' and event.get('faction_id')==TARGET))


def capture():
    driver = runpy.run_path(str(ROOT/'tools/observatory_240_cycle.py'))
    from technology import TechnologyEngine, calc_tech_advance_rate
    track, events, runtime = [], [], {}

    class Probe(driver['GUMASAdvancedEngine']):
        def step(self,*args,**kwargs):
            tech = self.get_v3_state().technology[TARGET]
            before = tech.tech_levels[DOMAIN]
            rate = calc_tech_advance_rate(tech.active_rd[DOMAIN],tech.rd_capacity,
                                          before,TechnologyEngine.MAX_TECH_LEVEL)
            tick = super().step(*args,**kwargs)
            state = self.get_state()
            turn = state.turn
            if not track:
                bundle = self.get_v3_state().l2_state.to_dict()
                runtime.update({s:len(bundle[s]) for s in ('locations','characters','mobile_assets')})
                runtime['missing_sources'] = sum(w.startswith('Missing L2 source:') for w in bundle['warnings'])
            for event in tick.v3_result.v3_events:
                if relevant(event):
                    if event['turn']!=turn:
                        raise ValueError('event clock drift')
                    events.append({k:event[k] for k in ('turn','type','event_id','payload_hash',
                                  'source_faction','destination_faction','faction_id','category',
                                  'amount','new_level') if k in event})
            f = state.factions[TARGET]
            track.append(dict(turn=turn,level=round(tech.tech_levels[DOMAIN],7),
                              progress=round(tech.research_progress[DOMAIN],7),
                              rate=round(rate,8),economy=round(f.economic_strength,7),
                              potential=round(f.economic_potential,7)))
            return tick

    driver['run_seed'].__globals__['GUMASAdvancedEngine'] = Probe
    rows = driver['run_seed'](42,240)['rows']
    profile = [[r['turn'],r[O['TECH']]] for r in rows if r[O['TECH']]]
    old = next(r for r in json.loads(O['OUT'].read_text())['fresh'] if r['seed']==42)
    if old['profile']!=profile or [r['turn'] for r in track]!=list(range(1,241)):
        raise ValueError('review changed replay before publishing')
    for row, obs in zip(track,rows):
        row['galaxy'] = obs[O['TECH']]
    return track,events,runtime,driver


def reference_trial(base, rows):
    """Separate compatibility test. No candidate data enters the replay."""
    from tempfile import TemporaryDirectory
    import l2_state
    manifest = Path(l2_state.__file__).with_name('l2_source_manifest.json')
    renamed = {'marshals_sim_capture':'operations/L2_SIM_CAPTURE__MARSHALS_RANGER_SENTINEL__v1.0.md',
               'ship_registry':'fleet/L2_GUMAS_SHIP_REGISTRY__v1.0.md'}
    archived = {'runtime_reference_packet','origin_dossier_logistics'}
    sources = {}
    with TemporaryDirectory() as temp:
        for entry in json.loads(manifest.read_text())['sources']:
            key, rel = entry['source_id'], Path(entry['path'])
            if rel.is_absolute() or '..' in rel.parts or rel.parts[0]!='GUMAS_SIM_2.0':
                raise ValueError('unexpected manifest path')
            if key in archived:
                root = ROOT
                src = root/'archives/recovered_prototypes/gumas_sim_2_0'/Path(*rel.parts[1:])
            else:
                root = CANON
                if key in renamed:
                    src = root/'canon/L2'/renamed[key]
                else:
                    src, = (root/'canon/L2').rglob(rel.name)
            target = Path(temp)/rel
            target.parent.mkdir(parents=True,exist_ok=True)
            target.write_bytes(src.read_bytes())
            sources[key] = dict(repo='ORIONCORE' if key in archived else 'CanonRec',
                                path=src.relative_to(root).as_posix(),
                                sha256=sha256(target.read_bytes()).hexdigest())
        bundle = l2_state.build_l2_state_bundle(workspace_root=Path(temp),
                                                 base_state=base.get_state()).to_dict()
    counts = {k:len(bundle[k]) for k in ('characters','locations','organizations','mobile_assets')}
    matches = {}
    for row in rows:
        found = QUERY['_query_bundle'](bundle,row['name'])['entity_matches']
        matches[row['id']] = [f['entity_id'] for f in found]
    return dict(sources=sources,counts=counts,name_hits=matches,warnings=len(bundle['warnings']),
                ambiguous=sum(w.startswith('Ambiguous alias') for w in bundle['warnings']),
                missing=sum(w.startswith('Missing L2 source:') for w in bundle['warnings']))


def study():
    track,events,runtime,driver = capture()
    first = next(e for e in events if e['type']=='TECH_BREAKTHROUGH_ADVANCED')
    feeds = Counter(e['source_faction'] for e in events if e['turn']<first['turn'] and 'source_faction' in e)
    # Reference lookup against scenario initialization, never historical presence.
    base = driver['GUMASAdvancedEngine'](seed=42)
    base.init_scenario()
    reference = context(base.get_v3_state().l2_state.to_dict(),set(feeds)|{TARGET})
    evidence = dict(seed=42,scenario=base.get_state().scenario_id,category=DOMAIN,
                    faction=TARGET,track=track,events=events)
    digest = sha256(json.dumps(evidence,sort_keys=True).encode()).hexdigest()
    return dict(reference_trial=reference_trial(base,reference),trace_sha256=digest,**evidence,first=first['turn'],prior_diffusion=dict(feeds),
                runtime=runtime,canon_revision=PIN,context=reference,
                event_location=None,event_participants=None,local_geometry=None)


def review(data):
    """Portable retrospective, separate from station displays."""
    encoded = json.dumps({k:v for k,v in data.items() if k!='reference_trial'},ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c')
    return r"""<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Orion · The delayed breakthrough</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#08131f;color:#f1f6fb;font:16px/1.55 system-ui}
main{width:min(1100px,94%);margin:32px auto 60px}header,nav,.row{display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap}
header,footer{color:#98b3ca;font:13px/1.6 monospace;letter-spacing:1px}header{border-bottom:1px solid #304559;padding-bottom:16px}
h1{font:normal clamp(32px,5vw,58px)/1.12 Georgia;margin:28px 0 10px}h2{font-size:19px;margin:0 0 8px}
p{margin:6px 0 14px;color:#b6cada}small,label{color:#a5bed4}section{padding:20px;background:#102234;border:1px solid #263f54;border-radius:14px;margin:14px 0}
b,.mint{color:#68e4ca}.gold{color:#ffc575}button{background:#192f45;border:1px solid #405971;color:white;padding:9px 13px;border-radius:8px;cursor:pointer;font:inherit}
button:hover,button[aria-pressed=true]{background:#86ead7;color:#091a25}
input{width:100%;accent-color:#6ce4ce;margin:12px 0}output{font:26px monospace}
.grid{display:grid;grid-template-columns:1.4fr 1fr;gap:14px}.grid section{margin:0}
.stats{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin-top:14px}
.stats strong{display:block;font:26px monospace;color:#fff}svg{width:100%;height:195px;display:block;margin-top:15px}
code,footer{overflow-wrap:anywhere}code{color:#a7c7db;font-size:12px}details{margin:10px 0}summary{cursor:pointer}a{color:#86ead7}
@media(max-width:740px){.grid{grid-template-columns:1fr}.stats{grid-template-columns:1fr 1fr}section{padding:14px}button{font-size:14px}main{margin-top:15px}}
</style><main>
<header><span class="mint">ORION &nbsp; / &nbsp; OBSERVATORY &nbsp; · &nbsp; 8P</span><span>OFFLINE REVIEW &nbsp; / &nbsp; SEED 42</span></header>
<h1>The delayed breakthrough</h1>
<p>Separatist Confederation · Computing · 240 turns<br>Compare the technology already available with research toward the next advance.</p>
<section>
<nav><output id="turn" aria-live="polite"></output><div class="row" id="marks"></div></nav>
<div class="row"><span class="mint">━ Computing level · 0–5</span><span class="gold">━ Research points · 0–5</span><small>Full replay · after each step</small></div>
<svg id="plot" viewBox="0 0 960 200" preserveAspectRatio="none" role="img" aria-label="Computing rises gradually. Research points approach five and reset on turn 173."></svg>
<label for="seek">Explore a turn · use the arrow keys for single steps</label>
<input id="seek" type="range" min="1" max="240" value="173">
<div class="stats" id="stats"></div></section>
<div class="grid"><section><h2>Recorded at this turn</h2><div id="events"></div>
<details><summary>Economic context</summary><p id="econ"></p><small>Faction metrics only. Industrial output and individual workplaces are unresolved.</small></details></section>
<section><h2>Incoming computing transfers</h2><div id="feeds"></div><small>Cumulative through the selected turn. These are model events. A physical route or meeting cannot be inferred.</small></section></div>
<section><h2>Where can the expedition go?</h2>
<p>CanonRec supplies reference material. No event here identifies a site, witness or local scene. The replay loaded no named locations. A separate source test loaded 40, with no name match for the three places below.</p>
<nav id="modes"></nav><div id="context"></div>
<p class="gold">Local descent unavailable · No turn-specific placement or geometry</p></section>
<footer id="source"></footer></main>
<script>
const d=DATA_HERE, el=id=>document.getElementById(id), slider=el('seek');
const x=t=>4+(t-1)*952/239, y=v=>192-v*37;
function button(root,txt,on){let b=document.createElement('button');b.textContent=txt;b.onclick=on;el(root).append(b);return b}
const names=Object.fromEntries(d.context.filter(r=>r.kind==='polities').map(r=>[r.factions[0],r.name]));
const marks=[[1,'Start'],[3,'First transfers'],[140,'Galaxy peak'],[d.first-1,'Before'],[d.first,'Breakthrough']];
for(let [i,title] of marks)button('marks',title,()=>{slider.value=i;show()});
function draw(k,c){return '<polyline fill="none" stroke="'+c+'" stroke-width="2.7" points="'+d.track.map(r=>x(r.turn)+','+y(r[k])).join(' ')+'"/>'}
el('plot').innerHTML=[0,1,2,3,4,5].map(i=>'<path stroke="#294055" d="M4 '+y(i)+'H956"/>').join('')+draw('progress','#ffc575')+draw('level','#68e4ca')+'<path id="cursor" stroke="#eef6ff" stroke-dasharray="4 3"/>';
function show(){
 const t=Number(slider.value),r=d.track[t-1]; el('turn').textContent='Turn '+t;
 el('cursor').setAttribute('d','M'+x(t)+' 3V198');
 [...el('marks').children].forEach((b,i)=>b.setAttribute('aria-pressed',marks[i][0]===t));
 el('stats').innerHTML=[['Level',r.level.toFixed(4)],['Points',r.progress.toFixed(4)],['Rate at start',r.rate.toFixed(5)],['Galaxy advances',r.galaxy]].map(([a,v])=>'<div><small>'+a+'</small><strong>'+v+'</strong></div>').join('');
 const now=d.events.filter(e=>e.turn===t);
 el('events').replaceChildren();
 if(!now.length)el('events').textContent='No computing transfer or breakthrough recorded here for this faction.';
 for(let e of now){let p=document.createElement('p');p.textContent=e.source_faction?names[e.source_faction]+' · +'+e.amount:'Threshold crossed · level '+e.new_level;
 let id=document.createElement('code');id.textContent=e.event_id;el('events').append(p,id)}
 el('feeds').replaceChildren();
 for(let k of Object.keys(d.prior_diffusion)){let p=document.createElement('p');p.textContent=names[k]+' · '+d.events.filter(e=>e.turn<=t&&e.source_faction===k).length;el('feeds').append(p)}
 el('econ').textContent='Economic strength '+r.economy.toFixed(4)+' · potential '+r.potential.toFixed(4);
}
function browse(kind){
 el('context').replaceChildren();
 for(let r of d.context.filter(v=>v.kind===kind)){let p=document.createElement('p'),a=document.createElement('a');a.href='https://github.com/AUo959/CanonRec/blob/'+d.canon_revision+'/'+r.source;a.textContent=r.name;
 p.append(a,' · '+(r.placement||r.factions.map(f=>names[f]).join(', ')));el('context').append(p)}
 for(let b of el('modes').children)b.setAttribute('aria-pressed',b.dataset.kind===kind)
}
for(let [k,title] of [['polities','Polities'],['locations','Places'],['characters','People · affiliation only']])button('modes',title,()=>browse(k)).dataset.kind=k;
el('source').textContent='Replay excerpt SHA-256 · '+d.trace_sha256;
slider.oninput=show;show();browse('locations')
</script></html>
""".replace('DATA_HERE',encoded)


if __name__=='__main__':
    data = study()
    OUT.write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n')
    VIEW.write_text(review(data))
