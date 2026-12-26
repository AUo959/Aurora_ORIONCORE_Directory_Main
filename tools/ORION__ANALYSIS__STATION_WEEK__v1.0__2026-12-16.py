"""8F. Offline seven-day audit, station days begin at 02:00."""
from collections import Counter, defaultdict
from copy import deepcopy
import json
from pathlib import Path
import runpy
import sys

ROOT = Path(__file__).resolve().parents[1]
D = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__OFF_WATCH__v1.0__2026-12-16.py'))
C, B = D['C'], D['B']
RESULT = ROOT/'catalog/ORION__RESULTS__STATION_WEEK__v1.0__2026-12-16.json'
sys.path.insert(0, str(B['BANK']))
from src.mesh.manifests import load_manifests
from src.mesh.runtime import MeshRuntime

ROLES = ('archy','oppy','starling_au','riverthread_808')
MANIFESTS = load_manifests(B['BANK']/'config/mesh/agents')
SCENARIO = json.loads((ROOT/'catalog/live_watch_scenario.json').read_text())
LINES = {p['agent']:p['role_line'] for p in SCENARIO['companions'] if p['agent'] in ROLES}


def mesh(role, tick, ok):
    """Use only the stateless template with a closed vocabulary and empty memory."""
    manifest = MANIFESTS[role]
    if manifest.execution_mode != 'deterministic' or manifest.memory_files:
        raise ValueError('require isolated template')
    prompt = f'Hour {tick} check {bool(ok)}. {LINES[role]}'
    return MeshRuntime._deterministic_reply(None,manifest,prompt,'')


def check(tick, plot, reference, acknowledged, archive, previous):
    aligned = (plot is not None and reference is not None and
               abs((plot-reference+180)%360-180)<=0.1)
    receipt = (tick,aligned,acknowledged is True) if archive else None
    contiguous = receipt is not None and previous==tick-1
    return receipt, dict(oppy=aligned,starling_au=acknowledged is True,
                         archy=receipt is not None,riverthread_808=contiguous)


def roster(owner, leave, absence):
    plan = D['proposal'](owner,D['FREE'])
    groups = defaultdict(list)
    for key,s in plan['slots']:
        groups[s].append(key)
    for day in range(7):
        off = {k for group in groups.values() for i,k in enumerate(group)
               if leave and i%7==day}
        absent = {groups['Delta'][-1]} if absence and day==2 else set()
        yield dict(plan,slots=tuple((k,s) for k,s in plan['slots']
                                    if k not in off|absent)),off


def life(extra=False):
    model = deepcopy(B['CLOCK'])
    if extra:
        for s in model['shifts'].values():
            s['sleep'][0] -= 1
    return B['LIFE']['simulate'](B['SHIFTS'],B['CREW'],model,2,168)


def social(watch, port, seed=8):
    """Optional 8D sessions. Only actual shared blocks are counted."""
    if not port:
        return None
    crew = {n:D['Session'](f'{seed}/{i}') for i,n in enumerate(B['SHIFTS'])}
    screen = port['Display']('fixture',D['ROOM'],{'screen'},None,set(D['GAMES']),
                             installed=True,powered=True,available=True)
    events = Counter()
    for day in range(7):
        step = day*24+14  # 16:00, inside the Alpha/Delta window
        request = port['liora_offer'](watch,step,screen,
                    lambda clock,opts: D['random'].Random(f'{seed}/{day}').choice((None,)+opts))
        if request:
            screen.acknowledge(request,True)
        offer = screen.view(room=D['ROOM'])
        for name,actor in crew.items():
            actor.resting = False  # intervening sleep
            free = watch['state'][name]['hours'][step]['activity'] in ('personal','recreation')
            choice = actor.choose(step,offer,free,False)
            if choice in D['GAMES']:
                actor.action = (step,D['ROOM'],choice)
        screen.end()
        for game in D['random'].Random(f'room/{seed}/{day}').sample(D['GAMES'],3):
            if port['shared_activity'](watch,step,f'elapsed-{step}',D['ROOM'],game,crew):
                events[game] += 1
                for actor in crew.values():
                    if actor.present_for(step,D['ROOM'],game):
                        actor.again = game
                break
    return dict(events)


def morale(protected_minutes):
    """Station-wide opportunity only. No individual or session inputs."""
    if type(protected_minutes) is not int or not 0 <= protected_minutes <= 120:
        raise ValueError('invalid window')
    return dict(scope='station', morale='unknown',
                conditions='shared time constrained' if protected_minutes<120
                else 'shared time protected on roster')


def week(leave=True, absence=False, faults=False, arrivals=4, seed=8, reserve=0):
    archive, flags, replies = {}, Counter(), Counter()
    carry = 0
    last_contiguous = -1
    spare_shifts = reserve*6
    days = []
    for day,(plan,off) in enumerate(roster(C['XO'],leave,absence)):
        seats = Counter(s for _,s in plan['slots'])
        needed = max(0,5-seats['Delta'])
        added = min(needed,reserve,spare_shifts)
        spare_shifts -= added
        night = seats['Delta']+added
        # Two discretionary work units per remaining Delta slot after three posts.
        carry = max(0,carry+arrivals-2*max(0,night-3))
        confirmed = (True,None,True) if faults and day==3 else (True,)*3
        morning = C['morning']((plan,),seed+day,connected=True,confirmations=confirmed,
                               washers=8,lanes=2)
        for tick in range(day*24,day*24+24):
            receipt,status = check(tick,15 if faults and tick==52 else 12,12,
                                   not (faults and tick==76),not (faults and tick==100),
                                   last_contiguous)
            if status["riverthread_808"]:
                last_contiguous = tick
            if receipt:
                archive[tick] = (receipt, night, tuple(morning['transfers']) if tick%24>=5 else ())
            for role,ok in status.items():
                replies[role] += bool(mesh(role,tick,ok))
                if not ok:
                    flags[role] += 1
        days.append(dict(day=day+1,planned_off=len(off),delta=night,
                         short_of_five=max(0,5-night),backlog=carry,
                         transfers=morning['transfers'],uncovered=morning['uncovered']))
    return dict(days=days,flags=dict(flags),archived=len(archive),through=last_contiguous,replies=dict(replies))


def study():
    watch = life()
    def debt(w):
        return [round(sum(s['hours'][t]['sleep_debt'] for s in w['state'].values())
                      /len(w['state']),2) for t in range(23,168,24)]
    earlier = life(True)
    def common(w):
        minutes = []
        for start in D['FREE'].values():
            group = {s for s,t in D['FREE'].items() if t==start}
            minutes.append(sum(all(w['state'][n]['hours'][((t//60)-2)%24]['activity']
                                   not in ('on_shift','asleep')
                                   for n,s in B['SHIFTS'].items() if s in group)
                               for t in range(start,start+120)))
        return min(minutes)
    return dict(debt=debt(watch),earlier_sleep=debt(earlier),
                morale=[morale(common(w)) for w in (watch,earlier)],
                overlap=[common(w) for w in (watch,earlier)],
                one_spare=week(absence=True,reserve=1),two_spares=week(absence=True,reserve=2),
                baseline=week(False),leave=week(),absence=week(absence=True),
                disruption=week(absence=True,faults=True),social=social(watch,D['PORT']))


if __name__=='__main__':
    if not D['PORT']:
        raise SystemExit('reviewed LIORA_PORT required to regenerate')
    RESULT.write_text(json.dumps(study(),indent=2,sort_keys=True)+'\n')
