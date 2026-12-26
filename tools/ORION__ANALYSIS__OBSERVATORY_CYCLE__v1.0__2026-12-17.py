"""8N. Offline observatory review with 8B relief, 8C roster and 7X floor fixtures."""
from collections import Counter
import json
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
M = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__CREW_CONTINUITY__v1.0__2026-12-17.py'))
H = M['H']
G, F, C = H['G'], H['F'], H['C']
B = F['B']
X = B['X']
OUT = ROOT/'catalog/ORION__RESULTS__OBSERVATORY_CYCLE__v1.0__2026-12-17.json'
OPTIONS = ('terrain approach', 'bearing survey')


def cycle(*, choice=None, authorized=False, aurora=None, ethics=None, dissent=False,
          method='note', note=False, checked=False, delay=0, cover=20, accept=None,
          release=None, qualified=True, collar=True, mismatch=(), missing=(),
          relay=True, path='apart', floor=False, revision=X['REV'], mode='read-only'):
    """Minutes from midnight. Authorization and staff decisions are fixture inputs."""
    if method not in ('note', 'live', 'fallback') or choice not in (*OPTIONS, None):
        raise ValueError('unknown protocol or proposal')
    plan = C['issue'](H['XO'], cover=cover)[-1]
    if type(cover) is not int or type(relay) is not bool or type(collar) is not bool:
        raise ValueError('invalid fixture')
    if any(type(i) is not int or i not in (0,1) for i in (*missing,*mismatch)):
        raise ValueError('invalid sample')
    review = H['decision'](H['CO'], aurora=aurora, ethics=ethics, dissent=dissent)
    admitted = authorized is True and review['ready_for_review'] and choice is not None
    result = dict(review=review, pending=[p for p in OPTIONS if not admitted or p!=choice],
                  selected=choice if admitted else None, owner=plan['owner'])
    if not admitted:
        return result

    # Acknowledged note saves only the additional research explanation.
    target = X['REV']
    # Synthetic payload. Delivery, reading and source agreement are separate.
    packet = (choice, revision, mode) if note is True and relay else None
    usable = checked is True and packet == (choice,target,'read-only')
    live = method=='live' or (method=='fallback' and not usable)
    relief = B['trial'](hub=True, collar=collar, early=325, overlap=plan['briefing'],
                        queue=delay, extra=10 if live else 0, extension=plan['cover'],
                        approved=qualified is True, accept=accept, release=release)
    transfer = relief['transfer']
    limit = B['DUE']+cover
    # One receipt per hourly sampling point, starting at 05:00. The minute
    # ledger separately captures any breaks between the samples.
    book = {}
    def staffed(t):
        return t < limit or (transfer is not None and t >= transfer)

    def context(t):
        return transfer is None or t < transfer or live or usable

    counted = Counter()
    for t in range(300,420):
        hour = (t-300)//60
        if t%60==0:
            _, flags = F['check'](hour,15 if hour in mismatch else 12,12,
                                  relay, hour not in missing,G['through'](book))
            if flags['archy']:
                receipt = G['Receipt'](hour,flags['oppy'],flags['starling_au'],staffed(t))
                expected = G['Receipt'](hour,hour not in mismatch,relay is True,staffed(t))
                book = G['archive'](book,receipt,expected)
        if not staffed(t):
            counted['uncovered'] += 1
        elif not context(t):
            counted['technical hold'] += 1
        elif not flags['oppy']:
            counted['bearing hold'] += 1
        else:
            counted['observed'] += 1

    # Final review is about usable evidence. Never infer a missing sample.
    through = G['through'](book)
    complete = counted['observed']==120 and through==1 and transfer is not None
    result.update(technical_method='live' if live else 'verified note' if usable else 'unresolved',
                  minutes=dict(counted), relief=relief['result'], transfer=transfer,
                  arrival=relief['events'].get('arrive'), through=through,
                  relay_confirmed=relay is True, review_complete=complete,
                  outgoing_extra=max(0,(transfer if transfer is not None else limit)-360),
                  floor='not requested')
    if relief['outgoing_released']:
        result['options'] = B['private_options'](relief['events']['back_on_ring'],1)
    if choice==OPTIONS[0] and floor is True:
        # Separate access fixture after the bridge interval. No named attendees.
        result['floor'] = 'deferred'
        if complete and collar and B['V']['routes'](8,())['floor'] is not None:
            for i,frame in enumerate(X['path'](path, 2 if path=='cross' else 16)):
                if frame['stop'] or frame['missing']:
                    result['floor'] = 'stop' if frame['stop'] else 'detail unavailable'
                    result['first_block'] = i
                    break
            else:
                result['floor'] = 'sample complete'
            result['revision'] = list(X['REV'])
    return result


def example(**changes):
    fixtures = dict(choice=OPTIONS[0], authorized=True, aurora=True, ethics=True,
                    note=True, checked=True, accept=True, release=True, floor=True)
    return cycle(**dict(fixtures, **changes))


def study():
    cases = dict(normal={}, survey=dict(choice=OPTIONS[1],dissent=True),
                 late=dict(delay=25), no_ack=dict(accept=None), gap=dict(missing=(0,)),
                 mismatch=dict(mismatch=(1,)), stale=dict(revision=('terrain-A',16)),
                 fallback=dict(revision=('terrain-A',16),method='fallback'), closed=dict(collar=False),
                 edge=dict(path='split'), crossing=dict(path='cross'))
    sweep = {}
    for method in ('note','live','fallback'):
        for checked in (True,False):
            runs = [example(method=method,checked=checked,delay=d,floor=False) for d in range(31)]
            good = [d for d,r in enumerate(runs) if r['review_complete']]
            sweep[f'{method} checked={checked}'] = dict(
                successful=len(good),last_delay=max(good,default=None),
                transfers=sum(r['transfer'] is not None for r in runs))
    # Off-duty control uses only the existing weekly fixture, never research logs.
    evening = F['D']['evening'](8, port=F['D']['PORT'], screen=True)
    return dict(separate_evening_events=evening, cases={k:example(**params) for k,params in cases.items()},
                queue_minutes_0_to_30=sweep,protected_minutes_per_shift=120,
                separate_weekly_shared_events=F['social'](F['life'](),F['D']['PORT']))


if __name__=='__main__':
    OUT.write_text(json.dumps(study(),indent=2,ensure_ascii=False)+'\n')
