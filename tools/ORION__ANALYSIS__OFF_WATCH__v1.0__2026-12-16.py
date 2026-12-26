"""8D. Offline opportunities and shared events only. No session or roster writes."""
import json
from pathlib import Path
import random
import runpy
from types import FunctionType

ROOT = Path(__file__).resolve().parents[1]
C = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__MORNING_WATCH__v1.0__2026-12-16.py'))
PORT = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__STATION_INTERVAL__v1.0__2026-12-13.py'))['optional_port']()
RESULT = ROOT/'catalog/ORION__RESULTS__OFF_WATCH__v1.0__2026-12-16.json'
B = C['B']
FREE = dict(Alpha=930, Delta=930, Bravo=150, Charlie=150)
ROOM = 'Crew Lounge'
GAMES = ('movie night','coffee','story swap')
PRIVATE = ('project','exercise','rest','alone','Earth request',None)


def proposal(actor, starts):
    if set(starts) != set(C['SHIFTS']) or any(type(x)!=int or not 0<=x<=1320 for x in starts.values()):
        raise ValueError('invalid window')
    # Re-run the 8C issuer with an isolated policy, preserving its other checks.
    f = C['issue']
    issue = FunctionType(f.__code__, dict(f.__globals__, FREE=dict(starts)))
    issue.__kwdefaults__ = f.__kwdefaults__
    prior = f(actor, local_start=420)
    revision = issue(actor, prior, local_start=420)[-1]
    return dict(revision, protected=dict(starts))


def overlap(starts):
    keys = sorted(starts)
    return {a+'/'+b:max(0,120-abs(starts[a]-starts[b]))
            for i,a in enumerate(keys) for b in keys[i+1:]}


class Session:
    """Synthetic actor. No access to anyone else's response or identity."""
    def __init__(self, seed):
        self.rng = random.Random(seed)
        self.meal_rng = random.Random(f"meal/{seed}")
        self.resting = False
        self.action = None
        self.again = None

    def choose(self, step, offer, free, quiet):
        self.action = None
        prior, self.again = self.again, None
        if not free or self.resting:
            return None
        options = PRIVATE if quiet else PRIVATE+GAMES
        choice = self.rng.choice(options)
        if prior and not quiet and self.rng.random()<.5:
            choice = prior
        elif offer and self.rng.random()<.25:
            choice = offer.activity
        if choice == 'rest':
            self.resting = True
        return choice

    def dine_together(self):
        return not self.resting and self.meal_rng.random()<.3

    def finish(self, outcome):
        """Private feedback hook. Nothing retained."""

    def present_for(self, step, room, activity):
        return self.action == (step,room,activity)


def evening(seed, port=None, screen=False, acknowledge=True, cancel=(), gym=4, factory=Session):
    plan = proposal(C['XO'], FREE)
    crew = B['CREW']
    shifts = {r['name']:dict(plan['slots'])[r['entity_id']] for r in crew}
    watch = B['LIFE']['simulate'](shifts,crew,B['CLOCK'],14,12)
    local = {n:factory(f'{seed}/{i}') for i,n in enumerate(shifts)}
    if port and screen:
        display = port['Display']('test-lounge', ROOM, frozenset({'screen'}),None,
                                  frozenset(GAMES),installed=True,powered=True,available=True)
    events = []
    sent = False
    for step in range(12):
        hour = 14+step
        offer = None
        if port and screen and not sent and hour < 23 and hour not in cancel:
            def decide(clock, options):
                rng = random.Random(f'liora/{seed}/{clock}')
                return rng.choice(options) if rng.random()<.18 else None
            request = port['liora_offer'](watch,step,display,decide)
            if request:
                sent = True
                display.acknowledge(request,acknowledge)
                offer = display.view(room=ROOM)
        groups = {g:[] for g in GAMES}
        diners = 0
        available = gym
        for name, actor in local.items():
            state = watch['state'][name]['hours'][step]['activity']
            free = state in ('personal','recreation')
            # Cover the later 8C local end, sleep preparation and watch approaches.
            if (hour == 14 and shifts[name]=='Alpha') or (hour==21 and shifts[name]=='Charlie') or hour==25:
                free = False
            if state in ('on_shift','asleep'):
                actor.resting = False
            if state == "meal" and actor.dine_together():
                diners += 1
            choice = actor.choose(step,offer,free,hour>=23)
            if choice == 'exercise':
                actor.finish('exercise' if available > 0 else 'wait')
                if available > 0:
                    available -= 1
                continue
            if choice in PRIVATE:
                actor.finish('unconnected' if choice == 'Earth request' else choice)
            if choice in groups and free and hour not in cancel and hour < 23:
                groups[choice].append(actor)
        if port and screen:
            display.end()
        if diners >= 2:
            events.append(dict(hour=hour,room='Mess Hall',activity='shared meal'))
        # One usable common room slot. A lone request creates no event.
        possible = [g for g,actors in groups.items() if len(actors)>=2]
        if not possible:
            continue
        game = random.Random(f'room/{seed}/{step}').choice(possible)
        for actor in groups[game]:
            actor.action = (step,ROOM,game)
        if port:
            atom = port['shared_activity'](watch,step,f'elapsed-{hour:02d}',ROOM,game,local)
            if not atom:
                continue
        events.append(dict(hour=hour,room=ROOM,activity=game))
        for actor in groups[game]:
            actor.again = game
    return events


def study():
    cases = {}
    for label, opts in [('unassisted',{}),('cancel_20',dict(cancel=(20,))),
                        ('screen_fixture',dict(screen=True)),('no_ack',dict(screen=True,acknowledge=False))]:
        if opts.get('screen') and not PORT:
            continue
        runs = [evening(seed, PORT, **opts) for seed in range(100)]
        cases[label] = dict(sample=runs[8], empty=sum(not r for r in runs),
                            shared_blocks=sum(map(len,runs)))
    return dict(previous=overlap(C['FREE']), proposed=overlap(FREE), cases=cases)


if __name__ == '__main__':
    if not PORT:
        raise SystemExit('Full comparison needs the reviewed LIORA_PORT fixture')
    RESULT.write_text(json.dumps(study(),indent=2,sort_keys=True)+'\n')
