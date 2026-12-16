"""8A. Offline ordinary day, separate runtime and conditional projections."""
import json
import math
import os
from pathlib import Path
import random
import runpy
import subprocess
import sys
from collections import Counter

ROOT = Path(__file__).resolve().parents[1]
BANK = Path(os.getenv('CLOUDBANK', ROOT.parent/'aurora-cloudbank-symbolic')).resolve()
PIN = '2b0a7a2dfac44d4bcb33328d814efdaea6488e08'
RESULT = ROOT/'catalog/ORION__RESULTS__ORDINARY_DAY__v1.0__2026-12-15.json'
VIEW = ROOT/'docs/ORION__MODEL__ORDINARY_DAY__v1.0__2026-12-15.html'
sys.dont_write_bytecode = True
sys.path[:0] = [str(BANK/'simulation'), str(BANK), str(ROOT/'GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS')]
from l1_runtime import OrionL1Runtime
from orion_station_simulation_v2 import OrionSimulationV2, Task, Agent
from engine_advanced import GUMASAdvancedEngine

life = runpy.run_path(str(ROOT/'tools/crew_life.py'))


def trace(minutes):
    runtime = OrionL1Runtime()
    state = runtime.init_run(cloudbank_revision=PIN, seed=808, persist=False)
    events = [runtime.advance(minutes)['kind'] for _ in range(1440//minutes)]
    return events, dict(counts=dict(Counter(events)), cycle_end=state.manifest.station_cycle_minute,
                        actions=len(state.character_actions), fleet_transitions=len(state.fleet.transitions),
                        complement=state.world_state['population']['current_human_crew_complement'],
                        canon=state.manifest.canonrec_revision)


def lounge(free, streams, previous, boards=('chess', 'go')):
    # Each synthetic session can stop, return or choose a different game.
    choices = {}
    for i in free:
        rng = streams[i]
        prior = next((g for g, pair in previous.items() if i in pair), None)
        choices[i] = prior if prior and rng.random() < .5 else rng.choice((None, None, 'chess', 'go'))
    playing = {}
    for game in boards:
        ready = [i for i in free if choices[i] == game]
        if len(ready) >= 2:
            prior = previous.get(game)
            playing[game] = prior if prior and set(prior) <= set(ready) else tuple(ready[:2])
    return playing


def study(boards=('chess', 'go')):
    if subprocess.check_output(['git', '-C', BANK, 'rev-parse', 'HEAD'], text=True).strip() != PIN:
        raise RuntimeError('CloudBank revision mismatch')
    events, hourly = trace(60)
    _, quarter = trace(15)
    sim = OrionSimulationV2(seed=808, enable_emergent=False)
    chars = list(sim.char_loader.get_all_characters())
    crew = [dict(entity_id=c.character_id+'|'+c.name, name=c.name, role=c.role,
                 division=c.division) for c in chars]
    model = life['load_model']()
    shifts = life['assign_shifts'](crew, model)
    assert len(shifts) == len(chars) == 35
    day = life['simulate'](shifts, crew, model, 0, 24)
    agents = {c.name: Agent(c.name, c.role, c.character_id, c.base_speed,
                            specialization_multiplier=c.specialization_multiplier,
                            collaboration_bonus=c.collaboration_bonus,
                            focus_keywords=sim.char_loader.get_focus_keywords(c),
                            collaborators={x.split('(')[0].strip() for x in c.key_collaborators})
              for c in chars}
    scenario = json.loads((ROOT/'catalog/powered_watch_scenario.json').read_text())
    ops = scenario['engine_ops']
    release = dict(H2=6, H4=9, H9=9, H10=9)
    tasks = {t['id']: t for t in scenario['tasks'] if t['id'] in release}
    sim.tasks, sim.completed = {}, set()
    engine = GUMASAdvancedEngine(seed=808)
    engine.init_scenario()
    streams = [random.Random(f'808/{i}') for i in range(len(chars))]
    rows, previous, portions = [], {}, 0
    last = life['on_shift_awake'](day, 23)
    for h in range(24):
        eligible = life['on_shift_awake'](day, h)
        sim.agents = {k: v for k, v in agents.items() if k in eligible}
        for agent in agents.values():
            agent.assigned_task = None
        for task in sim.tasks.values():
            task.assignees.clear()
        for k, t in tasks.items():
            if release[k] == h:
                sim.tasks[k] = Task(k, t['name'], t['hours'], t['hours'],
                                    depends_on=t.get('depends_on', []), semantic_tags=set(t['tags']))
        before = set(sim.completed)
        sim.tick()
        done = sorted(sim.completed-before)
        turns = min(ops['max_turns_per_hour'], ops['base_turns_per_hour'] +
                    sum(bool(set(tasks[k]['tags']).intersection(ops['service_tags'])) for k in done))
        results = engine.run(turns)
        assert len(results) == turns
        free = [i for i, c in enumerate(chars)
                if day['state'][c.name]['hours'][h]['activity'] == 'recreation']
        games = lounge(free, streams, previous, boards)
        total = life['simulate'](shifts, crew, model, 0, h+1)['consumables']['galley_portions']
        rows.append(dict(hour=h, runtime=events[h], activities=dict(day['occupancy'][h]),
                         portions=total-portions, boundary=eligible != last, overlap=len(last & eligible),
                         completed=done, turns=turns, games={k: 'continued' if previous.get(k) == v
                                                            else 'started' for k, v in games.items()}))
        last, previous, portions = eligible, games, total
    power = json.loads((ROOT/'catalog/ORION__RESULTS__STATION_SYNTHESIS__v1.0__2026-12-15.json').read_text())['power'][1]
    # Ideal ring corridor only. No credit for unverified pressure interfaces.
    walk = math.pi * 67.07
    routes = dict(max_short_arc_m=round(walk, 2), seconds_at_one_mps=math.ceil(walk),
                  minutes_with_ten_minute_relief=math.ceil(walk/60 + 10),
                  verified_bridge_arrivals=None)
    return dict(seed=808, routes=routes, cloudbank=PIN, hourly=hourly, quarter_hour=quarter, projection=rows,
                reserved_MWh=round(24*power['bus_MW'], 3), profiles=len(chars),
                jobs={k: t['name'] for k, t in tasks.items()}, pending=sorted(set(tasks)-sim.completed))


if __name__ == '__main__':
    if os.getenv('PYTHONHASHSEED') != '0':
        sys.exit('Use PYTHONHASHSEED=0')
    data = study()
    RESULT.write_text(json.dumps(data, indent=2, sort_keys=True)+'\n')
    VIEW.write_text("""<!doctype html><html lang=en><meta charset=utf-8>
<meta name=viewport content="width=device-width,initial-scale=1"><title>Orion · An ordinary day</title>
<style>
body{background:#0b1c27;color:#edeee5;font:17px/1.55 system-ui;margin:6vh auto;padding:0 5%;max-width:970px}
h1{font:clamp(36px,6vw,68px) Georgia;margin:.3em 0}small,h2{color:#84dbc7}
nav{display:grid;grid-template-columns:repeat(24,1fr);gap:3px;margin:2em 0 1em}
button{background:#193644;color:white;padding:4px 0;font:14px monospace;border:1px solid transparent;cursor:pointer}
button[aria-pressed=true]{border-color:#ffcb78;color:#ffcb78}
i{display:block;margin:0 auto 4px;width:60%}b{color:#ffcb78}
section{border-top:1px solid #52707c;margin-top:22px} @media(max-width:760px){nav{grid-template-columns:repeat(12,1fr)}}
</style><small>ORION STATION &nbsp; / &nbsp; 08 A &nbsp; / &nbsp; OFFLINE STUDY</small>
<h1>An ordinary day</h1>Choose a crew hour. Bar height shows projected watch staffing across 35 profiles.
<nav></nav><main aria-live=polite></main>
<section><p>Station cycle 22 h 06 min · Crew day 24 h · Actual complement unknown</p>
Generic runtime handoffs do not establish bridge relief. The residential wheel has no verified route to the fixed Observatory. Games use synthetic choices. L2 runs offline.</section>
<script>
const d=""" + json.dumps(data, sort_keys=True) + """;
const nav=document.querySelector('nav');
function show(h){
 const x=d.projection[h], m=(h*60)%1326, pad=n=>String(n).padStart(2,'0');
 [...nav.children].forEach((b,i)=>b.setAttribute('aria-pressed',i===h));
 const list=o=>Object.entries(o).map(([k,v])=>k.replaceAll('_',' ')+' '+v).join(' · ');
 document.querySelector('main').innerHTML=`
 <h2>${pad(h)}:00 crew &nbsp; / &nbsp; ${pad(Math.floor(m/60))}:${pad(m%60)} station</h2>
 <b>L1 runtime</b> &nbsp; ${x.runtime.replaceAll('_',' ')}
 <section><h3>Conditional crew schedule</h3>${list(x.activities)}
 <p>${x.boundary?'Watch change · '+x.overlap+' overlapping · ':''}${x.portions} portions issued</p>
 <p>Jobs completed · ${x.completed.map(k=>d.jobs[k]).join(' / ')||'none'}</p>
 <p>Lounge fixture · ${list(x.games)||'no paired game'}</p>
 <p>Offline GUMAS turns · ${x.turns}</p></section>`;
}
d.projection.forEach((x,i)=>{
 const b=document.createElement('button');
 b.innerHTML='<i style="background:#84dbc7;height:'+x.activities.on_shift*4+'px"></i>'+String(i).padStart(2,'0');
 b.onclick=()=>show(i);nav.append(b);
});show(6);
</script></html>
""")
