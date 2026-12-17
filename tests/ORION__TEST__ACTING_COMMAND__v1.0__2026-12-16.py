"""8I. Same 8F leave week, with Thorne aboard Orion or aboard Constancy."""
from collections import Counter
from itertools import groupby
from pathlib import Path
import runpy
import unittest

H = runpy.run_path(str(Path(__file__).resolve().parents[1] /
                      'tools/ORION__ANALYSIS__COMMAND_CULTURE__v1.0__2026-12-16.py'))
F, CO, XO = H['F'], H['CO'], H['XO']


def week(away):
    hours = []
    reviews = []
    for plan, off in F['roster'](XO, True, False):
        slots = dict(plan['slots'])
        if away:
            slots.pop(CO, None)
        for hour in range(2, 26):
            available = [k for k in (CO, XO) if k in slots and
                         F['B']['LIFE']['_in_window'](hour, H['C']['SHIFTS'][slots[k]]['work'])]
            actor = next(iter(available), None)
            hours.append(actor)
            if hour == 10:
                reviews.append(H['decision'](actor, acting=actor == XO, aurora=True,
                                             ethics=True, dissent=True))
    return hours, reviews


class ActingCommand(unittest.TestCase):
    def test_leave(self):
        home, _ = week(False)
        away, _ = week(True)
        self.assertEqual(Counter(home), {CO:48, XO:8, None:112})
        self.assertEqual(Counter(away), {XO:48, None:120})
        self.assertEqual([i for i in range(168) if home[i] and not away[i]],
                         list(range(28,36)))  # Day two, 06:00–14:00
        for hours, span in ((home,16),(away,40)):
            self.assertEqual(max(len(list(g)) for k,g in groupby(hours) if k is None),span)

    def test_review(self):
        for away in (False, True):
            hours, reviews = week(away)
            for actor, result in zip(hours[8::24], reviews):
                self.assertEqual(result['owner'], CO)
                self.assertEqual(result['roster_owner'], XO)
                self.assertTrue(result['dissent'])
                self.assertEqual(result['ready_for_review'], actor is not None)
                self.assertFalse(H['decision'](actor,acting=actor==XO,
                                               ethics=True)['ready_for_review'])

    def test_receipt_recovery_is_not_relief(self):
        draft = H['G']['handoff']()['after']['draft']
        self.assertEqual(draft['verified_through'],167)
        self.assertIn((76,'human relief unresolved'),draft['exceptions'])


def ordinary(away, seed=8, equal_speed=False):
    """Apply the same daily workload to each command schedule."""
    from orion_station_simulation_v2 import OrionSimulationV2, Task, Agent
    import random
    sim = OrionSimulationV2(seed=seed)
    clock = F['life']()
    norm = F['B']['LIFE']['norm_name']
    agents = {norm(k):v for k,v in sim.agents.items()}
    defs = {x['id']:x for x in F['SCENARIO']['tasks']}
    people = {p['name']:p for p in F['B']['CREW']}
    hours,_ = week(away)
    tasks, done, events = {}, set(), Counter()
    counts = Counter()
    port = F['D']['PORT']
    sessions = {k for k in people
                if not (away and people[k]['entity_id']==CO)}
    pending_days = []
    work = {'Varya Lin':('H3','H12','H21'), 'Jiro Tanaka':('H4',),
            'Helena Vu':('H22',),'Amira Sato':('H6','H14')}
    for name in work:
        if norm(name) not in agents:
            agents[norm(name)] = Agent(name,people[name]['role'],people[name]['entity_id'],1.)
    for day,(plan,_) in enumerate(F['roster'](XO,True,False)):
        slots = dict(plan['slots'])
        for code in ('H3','H7','H12','H21','H4','H22','H6','H14'):
            x = defs[code]
            key = f'{day}/{code}'
            tasks[key] = Task(key,x['name'],x['hours'],x['hours'],
                              [f'{day}/{p}' for p in x.get('depends_on',[])])
        for tick in range(day*24,day*24+24):
            active = {}
            for name in sorted(sessions):
                uid = people[name]['entity_id']
                state = clock['state'][name]['hours'][tick]
                if uid not in slots or state['activity']!='on_shift':
                    continue
                codes = ('H7',) if uid==hours[tick] else work.get(name,())
                options = [k for k,t in tasks.items() if k not in done and
                           k.split('/')[1] in codes and t.can_start(done)]
                if not options:
                    continue
                if len({k.split('/')[1] for k in options}&{'H12','H21'})==2:
                    counts['science_contention'] += 1
                a = agents[norm(name)]
                a.assigned_task = random.Random(f'{seed}/{tick}/{name}').choice(options)
                active[name] = a
            emitted = sim.aurora.maybe_emit_events(tick,active,tasks)
            if active:
                events.update(e.kind for e in emitted)
            for name,a in active.items():
                task = tasks[a.assigned_task]
                rate = 1 if equal_speed else a.effective_speed()
                task.work(rate*sim.aurora.aggregate_multiplier(emitted,a.name))
                if task.completed:
                    done.add(task.id)
        if f'{day}/H7' not in done:
            pending_days.append(day+1)
    if away:
        # The 8F loop retains stable session seeds. Remove all eligibility for the absent seat.
        for row in clock['state']['Alex Thorne']['hours']:
            row['activity'] = 'away'
    return dict(pending_days=pending_days,counts=dict(counts),events=dict(events),completed=len(done),
                pending=sorted(set(tasks)-done),projects=F['social'](clock,port,seed))


class Workload(unittest.TestCase):
    def test_same_week(self):
        home, away = ordinary(False), ordinary(True)
        for result in (home,away):
            self.assertEqual(result['completed'],56)
            self.assertEqual(result['pending_days'],[1,2])
            self.assertEqual(result['counts']['science_contention'],4)
        if F['D']['PORT']:
            self.assertEqual(home['projects'],away['projects'])
            self.assertEqual(sum(home['projects'].values()),7)

    def test_speed_sensitivity(self):
        self.assertEqual(ordinary(False,equal_speed=True)['pending_days'],[1])
        self.assertEqual(ordinary(True,equal_speed=True)['pending_days'],[1,2])


if __name__ == '__main__':
    unittest.main()
