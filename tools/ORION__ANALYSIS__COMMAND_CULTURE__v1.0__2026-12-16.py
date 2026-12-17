"""8H. Read-only command coverage and voluntary collaboration checks."""
from collections import Counter
from itertools import groupby
import json
from pathlib import Path
import random
import runpy

ROOT = Path(__file__).resolve().parents[1]
G = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__COMPANION_CONSTELLATION__v1.0__2026-12-16.py'))
F = G['F']
C = F['C']
CO, = [p['entity_id'] for p in F['B']['CREW'] if p['role']=='Station Commander']
XO = C['XO']
RESULT = ROOT/'catalog/ORION__RESULTS__COMMAND_CULTURE__v1.0__2026-12-16.json'


def audit(leave):
    """Nominal work intervals only. No assumption of watch qualification."""
    coverage = []
    for plan,_ in F['roster'](XO, leave, False):
        slots = dict(plan['slots'])
        for hour in range(2,26):
            coverage.append(sum(k in slots and F['B']['LIFE']['_in_window'](
                hour,C['SHIFTS'][slots[k]]['work']) for k in (CO,XO)))
    counts = Counter(coverage)
    return dict(both=counts[2],one=counts[1],other_watch_required=counts[0],
                longest=max(len(list(g)) for n,g in groupby(coverage) if not n))


def decision(actor, *, acting=False, aurora=None, ethics=None, dissent=False):
    """Hypothetical major proposal. No execution or authority grant."""
    recognized = actor==CO or (actor==XO and acting is True)
    return dict(owner=CO,roster_owner=XO,dissent=dissent is True,
                ready_for_review=recognized and aurora is True and ethics is True)


PROJECTS = ('reading alcove sketch','sky puzzle','story swap')


class Session:
    """Synthetic private session. Only the selected project leaves the session."""
    def __init__(self, seed):
        self.rng = random.Random(seed)
        self.interest = self.rng.choice(PROJECTS)
        self.last = None

    def choose(self):
        return self.rng.choice((None,self.interest,self.last,*PROJECTS))

    def resume(self, project):
        self.last = project


def workshop(sessions, available):
    """A mutually selected project is a possibility, never a record of attendance."""
    seen = set()
    groups = {p:[] for p in PROJECTS}
    for key,actor in sessions.items():
        if key not in available or id(actor) in seen:
            continue
        seen.add(id(actor))
        choice = actor.choose()
        if type(choice) is str and choice in groups:
            groups[choice].append(actor)
    possible = []
    for project,people in groups.items():
        if len(people)>=2:
            possible.append(project)
            for actor in people:
                actor.resume(project)
    return possible


def opportunities(seed, remember=True, watch=None):
    watch = watch or F['life']()
    crew = {p['entity_id']:p['name'] for p in F['B']['CREW']}
    sessions = {k:Session(f'{seed}/{k}') for k in (*G['ROLES'],CO,XO)}
    week = []
    for day in range(7):
        step = day*24+14
        free = {k for k in (CO,XO) if watch['state'][crew[k]]['hours'][step]['activity']
                in ('personal','recreation')}
        # Provisional independent availability, no station surveillance.
        free.update(k for k in G['ROLES'] if random.Random(f'{seed}/{day}/{k}').random()<.6)
        week.append(workshop(sessions,free))
        if not remember:
            for actor in sessions.values():
                actor.last = None
    return week


def study():
    watch = F['life']()
    runs = [opportunities(i,watch=watch) for i in range(100)]
    control = [opportunities(i,False,watch) for i in range(100)]
    def repeats(weeks):
        return sum(any(set(a)&set(b) for a,b in zip(w,w[1:])) for w in weeks)
    original = C['issue'](XO)
    cancelled = C['issue'](XO,original,briefing=False)
    def morning(history):
        return C['morning'](history,8,connected=True,confirmations=(True,)*3,
                            washers=8,lanes=2)
    first,second = morning(original),morning(cancelled)
    return dict(baseline=audit(False),leave=audit(True),
                sample=runs[8],quiet_windows=sum(not x for week in runs for x in week),
                recurring_weeks=repeats(runs),control_weeks=repeats(control),
                briefing=[first['briefing'],second['briefing']],
                minutes_released=first['prep_and_meeting_person_minutes']-second['prep_and_meeting_person_minutes'],
                same_transfers=first['transfers']==second['transfers'],
                unresolved=G['handoff']()['after']['draft']['exceptions'])


if __name__=='__main__':
    RESULT.write_text(json.dumps(study(),indent=2,sort_keys=True)+'\n')
