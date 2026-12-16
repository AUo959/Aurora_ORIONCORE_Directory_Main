"""8C • offline morning resource queues and XO roster proposals."""
from collections import Counter, defaultdict
import heapq
import json
import math
from pathlib import Path
import random
import runpy

ROOT = Path(__file__).resolve().parents[1]
B = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__WATCH_RELIEF__v1.0__2026-12-15.py'))
RESULT = ROOT/'catalog/ORION__RESULTS__MORNING_WATCH__v1.0__2026-12-16.json'
XO, = [p['entity_id'] for p in B['CREW'] if p['role'] == 'Executive Officer (XO)']
SHIFTS = B['CLOCK']['shifts']
FREE = dict(Alpha=1140, Bravo=60, Charlie=600, Delta=840)
DUE = B['DUE']
CROSS = math.ceil(B['X']['transfer'](B['R'], B['G']['rpm'])['ideal_s']/60)+2
APPROACH = 2+B['walk'](B['V']['routes'](8)['bridge'])


def issue(actor, previous=(), *, cover=20, briefing=True, shifts=None, local_start=360):
    """Caller supplies authenticated identity. Only the XO issues revisions."""
    if actor != XO:
        raise PermissionError('XO required')
    if shifts is None:
        shifts = dict(previous[-1]['slots']) if previous else {
            p['entity_id']: B['SHIFTS'][p['name']] for p in B['CREW']}
    if set(shifts) != {p['entity_id'] for p in B['CREW']} or Counter(shifts.values()) != Counter(B['SHIFTS'].values()):
        raise ValueError('check complement and shift coverage')
    if type(cover) is not int or not 0 <= cover <= 60 or type(briefing) is not bool:
        raise ValueError('outside roster trial')
    if local_start not in (360, 420):
        raise ValueError('unknown flexible start')
    for shift, hours in SHIFTS.items():
        occupied = set()
        for kind in ('work','sleep'):
            start, end = hours[kind]
            occupied.update(i%1440 for i in range(start*60,end*60))
        if shift == 'Alpha':
            occupied.update(range(345,360))
            occupied.update(range(840,840+local_start-360))
        if shift == 'Delta':
            occupied.update(range(360,360+cover))
        if occupied.intersection(range(FREE[shift], FREE[shift]+120)):
            raise ValueError('protected personal time')
    return previous + (dict(revision=len(previous)+1, owner=actor, slots=tuple(sorted(shifts.items())),
                            cover=cover, briefing=briefing, local_start=local_start),)


def morning(history, seed=8, *, connected=False, washers=4, lanes=1, early=320, social=True, confirmations=(None, None, None)):
    roster = history[-1]
    if len(confirmations)!=3:
        raise ValueError('one bilateral response per post')
    if roster['owner'] != XO or min(washers,lanes)<1:
        raise ValueError('invalid trial')
    groups = defaultdict(list)
    for k, shift in roster['slots']:
        groups[shift].append(k)
    alpha = groups['Alpha']
    expiry = DUE+roster['cover']
    resources = {k:[0]*n for k,n in [('wash0',washers),('wash4',washers),('hub',lanes),
                                       ('meal',2),('pickup',2),('corridor',4)]}
    waits, events, lounge = Counter(), [], defaultdict(list)
    ready, transfers, jobs = {}, {}, []
    def push(t, k, step):
        heapq.heappush(events,(t,int(step=='pause'),k,step))

    def serve(t, key, duration):
        start = max(t,heapq.heappop(resources[key]))
        heapq.heappush(resources[key],start+duration)
        waits[key] = max(waits[key],start-t)
        return start+duration

    def draw(k, label, options):
        return random.Random(f'{seed}/{k}/{label}').choice(options)

    for i,k in enumerate(alpha):
        push(B['WAKE']+5+draw(k,'delay',[0,0,0,2,5]),k,'wash')
    for k in groups['Charlie']:
        push(330 if social and draw(k,'coffee',[True,False]) else 360,k,'coffee')
    for k in groups['Delta'][3:]:
        push(360,k,'galley')
    paired = set()
    served = 0
    while events:
        t,_,k,step = heapq.heappop(events)
        if t >= 540:
            break
        if step == 'wash':
            i = alpha.index(k)
            sector = (1,3,5,7)[i%4]
            point = sector+(i//4*4-6)*3/(math.tau*B['R']/8)
            wash = 0 if sector in (1,7) else 4
            push(serve(t,'corridor',B['walk'](B['arc'](point,wash))),k,'wash'+str(wash))
        elif step.startswith('wash'):
            push(serve(t,step,15),k,'food')
        elif step == 'food':
            pickup = early is not None and alpha.index(k)<5
            dest = 'pickup' if pickup else 'galley'
            push(max(early if pickup else B['OPEN'],serve(t,'corridor',2)),k,dest)
        elif step == 'coffee':
            if t==330:
                lounge[t].append(k)
            push(360,k,'galley')
        elif step in ('galley','pickup'):
            end = serve(t,'meal' if step=='galley' else step,2)
            if end-2 >= B['CLOSE']:
                continue
            served += 1
            push(end+draw(k,'eat',[8,8,10,13]),k,'leave')
        elif step == 'leave' and k in alpha:
            # Two independent opt-ins in the same place and minute.
            place = 'pickup' if early is not None and alpha.index(k)<5 else 'galley'
            if social and draw(k,'pause',[True,False]):
                lounge[(place,t)].append(k)
            push(t,k,'pause')
        elif step == 'depart':
            push(serve(t,'corridor',2),k,'post_route')
        elif step == 'post_route':
            i = alpha.index(k)
            if i<3:
                if connected:
                    push(serve(t,'hub',CROSS)+APPROACH,k,'bridge')
            elif i<5:
                jobs.append(max(DUE,t))
            else:
                ready[k]=t
        elif step == 'bridge':
            start = max(t,345)
            end = start+B['BRIEF']+draw(k,'carry',[0,0,5])
            if end<=expiry and confirmations[alpha.index(k)] is True:
                transfers[k]=max(DUE,end)
                push(transfers[k]+APPROACH,k,'return')
        elif step == 'return':
            push(serve(t,'hub',CROSS),groups['Delta'][alpha.index(k)],'back')
        elif step == 'back':
            push(serve(t,'corridor',2),k,'galley')
        elif step == 'pause':
            place = 'pickup' if early is not None and alpha.index(k)<5 else 'galley'
            peers = lounge[(place,t)]
            if k in peers and peers.index(k)<len(peers)//2*2:
                paired.add(k)
            push(t+(5 if k in paired else 0),k,'depart')
    meeting = [ready.get(k,541) for k in alpha[5:8]]
    status = 'cancelled' if not roster['briefing'] else ('held' if max(meeting)<=465 else 'deferred')
    return dict(transfers=sorted(transfers.values()), uncovered=3-len(transfers),
                expiry=expiry, breakfast_portions=served, peak_wait=dict(waits),
                local_jobs_ready=sorted(jobs), briefing=status, prep_and_meeting_person_minutes=135 if status=='held' else 0,
                shared_pauses=len(paired)//2, coffee_possible=len(lounge[330])>=2,
                late_local=sum(t>roster['local_start'] for t in ready.values())+sum(t>DUE for t in jobs))


def study():
    confirmed = (True, True, True)  # explicit positive fixture only
    first = issue(XO)
    cancelled = issue(XO, first, briefing=False)
    out = {}
    for name, options in dict(closed=dict(connected=False), regular=dict(early=None),
                              proposed={}, no_pause=dict(social=False), more_wash=dict(washers=8),
                              more_hub=dict(lanes=2), both=dict(washers=8,lanes=2)).items():
        args = dict({'connected':True},**options)
        runs = [morning(first,i,confirmations=confirmed,**args) for i in range(100)]
        out[name]=dict(all_covered=sum(r['uncovered']==0 for r in runs),
                       all_on_time=sum(r['transfers']==[360]*3 for r in runs),
                       max_wait={k:max(r['peak_wait'].get(k,0) for r in runs) for k in
                                 ('hub','wash0','wash4','corridor','meal','pickup')},
                       shared_pause_runs=sum(r['shared_pauses']>0 for r in runs), sample=runs[8])
    flexible = issue(XO, first, local_start=420)
    flex = [morning(flexible,i,connected=True,washers=8,confirmations=confirmed) for i in range(100)]
    return dict(flexible_late_runs=sum(r['late_local']>0 for r in flex),
                flexible=flex[8], cases=out, cancelled=morning(cancelled,connected=True,confirmations=confirmed),
                protected_start=FREE, protected_minutes=120, profiles=len(B['CREW']))


if __name__ == '__main__':
    RESULT.write_text(json.dumps(study(),indent=2,sort_keys=True)+'\n')
