"""8O. Read-only research week over Orion's archived Observatory exercise."""
from math import ceil
import csv
from hashlib import sha256
import json
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
N = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__OBSERVATORY_CYCLE__v1.0__2026-12-17.py'))
H, F = N['H'], N['F']
SOURCE = ROOT/'reports/simulation/observatory_240_cycle__2026-06-15/per_turn.csv'
OUT = ROOT/'catalog/ORION__RESULTS__RESEARCH_WEEK__v1.0__2026-12-17.json'
TECH = 'v3_tech_breakthroughs'
SEEDS = (42, 7, 99)


def archive():
    trials = {s:[] for s in SEEDS}
    with SOURCE.open(newline='') as stream:
        for row in csv.DictReader(stream):
            series = trials[int(row['seed'])]
            if int(row['turn']) != len(series)+1:
                raise ValueError('gap or duplicate in turn record')
            series.append(row)
    if any(len(v)!=240 for v in trials.values()):
        raise ValueError('incomplete source')
    return trials


def peaks(rows):
    """Exploratory screen, not a significance test."""
    return [(int(x['turn']), int(x[TECH])) for x in rows if int(x[TECH]) >= 16]


def replay(seed):
    # This runpy namespace is private to this call. Observe the shipped step,
    # without changing its return value, RNG, harvest or writeback.
    driver = runpy.run_path(str(ROOT/'tools/observatory_240_cycle.py'))
    from technology import TechnologyEngine, calc_tech_advance_rate
    initial, exposed, advances = {}, set(), {}

    class Readout(driver['GUMASAdvancedEngine']):
        def step(self, *args, **kwargs):
            if not initial:
                for fid, state in self.get_v3_state().technology.items():
                    for cat, fraction in state.active_rd.items():
                        rate = calc_tech_advance_rate(fraction, state.rd_capacity,
                                                     state.tech_levels[cat], TechnologyEngine.MAX_TECH_LEVEL)
                        if rate>0:
                            initial[fid,cat] = ceil((TechnologyEngine.RESEARCH_PER_LEVEL -
                                                    state.research_progress[cat])/rate)
            result = super().step(*args, **kwargs)
            turn = result.to_dict()['turn']
            for event in result.v3_result.v3_events:
                if event['type']=='TECH_DIFFUSION':
                    exposed.add((event['destination_faction'],event['category']))
                elif event['type']=='TECH_BREAKTHROUGH_ADVANCED':
                    key = (event['faction_id'],event['category'])
                    advances.setdefault(key,(turn,key in exposed))
            return result

    driver['run_seed'].__globals__['GUMASAdvancedEngine'] = Readout
    rows = driver['run_seed'](seed,240)['rows']
    groups = {}
    for predicted in sorted(set(initial.values())):
        members = [k for k,v in initial.items() if v==predicted]
        actual = [advances[k] for k in members if k in advances]
        groups[str(predicted)] = dict(domains=len(members),observed=len(actual),
            on_time=sum(t==predicted for t,_ in actual),
            late_after_diffusion=sum(t>predicted and seen for t,seen in actual),
            late_without_diffusion=sum(t>predicted and not seen for t,seen in actual))
    return dict(seed=seed, groups=groups, profile=[[r['turn'],r[TECH]] for r in rows if r[TECH]])


# Candidate programs, not standing orders. One constrained review block per
# elapsed roster day. A code identifies the sponsor, not a qualified observer.
BOOKINGS = {
    1: ('conflict trajectory', 8, 8, 'active_civil_wars'),
    2: ('instrument audit', 19, 8, TECH),
    4: ('legitimacy', 3, 16, 'comp_avg_leader_legitimacy'),
    6: ('migration', 40, 8, 'v3_migrations'),
}
FOLLOW = [('independent comparison',2,16),('mechanism check',19,8),('review',1,8)]


def week(trials, runs, *, sponsor=False, authorized=False, release=(), cancel=(),
         gaps=(), dissent=False, endorse=False):
    """Read three records in stages. No response never commits the next stage."""
    agenda, queue, deferred = [], [], []
    evidence, decision = {}, None
    names = {p['entity_id']:p['name'] for p in N['M']['roster']()}
    for day,(plan,_) in enumerate(F['roster'](H['XO'],True,False),1):
        slots = dict(plan['slots'])
        item = dict(day=day)
        agenda.append(item)
        booking = BOOKINGS.get(day)
        if booking and day in release and queue:
            deferred.append(booking[0])
            item['explicitly_deferred'] = booking[0]
            booking = None
        if booking:
            name, code, hour, metric = booking
        elif queue:
            name, code, hour = queue[0]
        else:
            item['status'] = 'unallocated'
            continue
        person = N['M']['key'](code)
        item.update(program=name,proposer=names[person],hour=hour)
        shift = slots.get(person)
        if day in cancel or not shift or not all(
                F['B']['LIFE']['_in_window'](t,H['C']['SHIFTS'][shift]['work'])
                for t in (hour,hour+1)):
            item['status'] = 'cancelled' if day in cancel else 'proposer off duty'
        elif day in gaps:
            item['status'] = 'evidence unavailable'
        else:
            item['status'] = 'examined'
        if item['status']!='examined':
            if booking:
                deferred.append(name)
            continue
        if booking:
            rows = trials[42]
            vals = [float(r[metric]) for r in rows]
            item.update(seed=42,metric=metric,minimum=min(vals),maximum=max(vals))
            if metric==TECH:
                evidence['screen'] = peaks(rows)
                if evidence['screen'] and sponsor is True and authorized is True:
                    queue.extend(FOLLOW)
        elif name==FOLLOW[0][0]:
            evidence['comparison'] = {str(s):peaks(trials[s]) for s in (7,99)}
            common = set(evidence['screen'])
            for pairs in evidence['comparison'].values():
                common.intersection_update(pairs)
            evidence['shared'] = sorted(common)
            queue.pop(0)
            if not common:
                queue.clear()
                decision = 'no shared peak'
        elif name==FOLLOW[1][0]:
            if sorted(r['seed'] for r in runs)!=sorted((*SEEDS,808)):
                item['status'] = 'replication evidence incomplete'
                continue
            # Fresh runs can support a timing mechanism without reproducing every row.
            evidence['replications'] = [
                [t,count] for t,count in evidence['shared']
                if runs and all([t,count] in r['profile'] for r in runs)]
            queue.pop(0)
            if not evidence['replications']:
                decision = 'not corroborated'
                queue.clear()
        else:
            item['review'] = H['decision'](person,aurora=True,ethics=True,dissent=dissent)
            if item['review']['ready_for_review'] and endorse is True:
                decision = 'reviewed timing pattern only'
                queue.pop(0)
            else:
                item['status'] = 'awaiting disposition'
    return dict(agenda=agenda, evidence=evidence, disposition=decision,
                pending=[q[0] for q in queue],deferred=deferred)


def study():
    trials = archive()
    runs = [replay(s) for s in (*SEEDS,808)]
    for r in runs:
        if r['seed'] in trials:
            series = [[int(x['turn']),int(x[TECH])] for x in trials[r['seed']] if int(x[TECH])]
            r['archived_counts_identical'] = series==r['profile']
    options = dict(sponsor=True,authorized=True,endorse=True,dissent=True)
    cases = dict(protected={},unclaimed=dict(sponsor=False),interrupted=dict(cancel=(3,)),
                 rescheduled=dict(cancel=(3,),release=(4,)),gap=dict(gaps=(5,)),
                 unsigned=dict(endorse=False))
    return dict(source=str(SOURCE.relative_to(ROOT)),sha256=sha256(SOURCE.read_bytes()).hexdigest(),
                fresh=runs,weeks={k:week(trials,runs,**dict(options,**v)) for k,v in cases.items()})


if __name__=='__main__':
    OUT.write_text(json.dumps(study(),indent=2,ensure_ascii=False)+'\n')
