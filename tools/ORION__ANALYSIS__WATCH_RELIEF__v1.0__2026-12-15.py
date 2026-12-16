"""8B • offline Delta to Alpha watch trial. Integer elapsed crew minutes."""
import json
import math
import os
from pathlib import Path
import runpy
import sys

ROOT = Path(__file__).resolve().parents[1]
RESULT = ROOT/'catalog/ORION__RESULTS__WATCH_RELIEF__v1.0__2026-12-15.json'
BANK = Path(os.getenv('CLOUDBANK', ROOT.parent/'aurora-cloudbank-symbolic')).resolve()
CANON = Path(os.getenv('CANONREC', ROOT.parent/'canon')).resolve()
sys.dont_write_bytecode = True
sys.path.insert(0, str(BANK/'simulation'))
from l1_staffing import StaffingRunState, StaffingSeatRecord, PersonnelRecord


def tool(name, date):
    return runpy.run_path(str(ROOT/f'tools/ORION__ANALYSIS__{name}__v1.0__2026-12-{date}.py'))


LIFE = runpy.run_path(str(ROOT/'tools/crew_life.py'))
CLOCK = LIFE['load_model']()
P = tool('PERSONNEL', 15)
AT = tool('INSTITUTIONAL_HISTORY', 15)['at']
X = tool('GROUP_TRAVEL_AND_TRANSFER', 15)
V = tool('CHAMBER_HABITABILITY', 15)
M = tool('INHABITED_OBSERVATORY', 14)
PLAN = json.loads((CANON/'canon/L1/station/ORION__PLAN__RESIDENTIAL_FACILITIES__v1.0__2026-12-15.json').read_text())
G = PLAN['engineering_trial']
R = G['radius_m']
DUE = CLOCK['shifts']['Alpha']['work'][0]*60
WAKE = CLOCK['shifts']['Alpha']['sleep'][1]%24*60
OPEN, CLOSE = [60*h for h in CLOCK['meal_services']['breakfast']]
BRIEF = next(n for n in range(61) if M['watch'](480-n)['handoff'])
ALPHA_END = CLOCK['shifts']['Alpha']['work'][1]*60
POST = 'trial_observer'
CREW = P['roster'](CANON)
SHIFTS = LIFE['assign_shifts'](CREW, CLOCK)
KEYS = {shift: next(p['entity_id'] for p in CREW if SHIFTS[p['name']] == shift)
        for shift in ('Delta', 'Alpha')}


def eligible(shift, minute, start, end, approved=True):
    # Synthetic single-seat query. Never writes to the run's personnel ledger.
    key = KEYS[shift]
    if not start <= minute < end:
        return False
    record = PersonnelRecord('trial', 'active', 'observatory', 'observer', POST,
                             [], 'on_shift', 'normal', 'fixture')
    seat = StaffingSeatRecord(POST, 'observatory', 'observer', 'active', 'fixture')
    staff = StaffingRunState(personnel={'trial': record}, seats={POST: seat})
    facts = [(key, field, value, start, end, 'fixture') for field, value in (
        ('presence', 'aboard'), ('assignment', 'station'), ('duty', 'on'),
        ('authorization', 'approved/'+POST if approved else 'approved/other'))]
    return bool(P['candidates'](CREW, minute, facts, staff, {'trial': key}, POST))


def walk(metres):
    return math.ceil(metres/60)  # trial 1 m/s, round each leg up


def arc(a, b):
    return min((a-b)%8, (b-a)%8)*math.tau*R/8


def trial(*, sector=1, bay=7, early=None, meal=10, encounter=0, queue=0, extra=0,
          hub=False, collar=False, closed=(), overlap=False, extension=0,
          approved=True, accept=None, release=None, session=None):
    if sector not in PLAN['residential_sectors'] or not 1 <= bay <= plan_bays():
        raise ValueError('unknown cabin')
    if any(type(v) is not int or v < 0 for v in (meal, encounter, queue, extra, extension)):
        raise ValueError('invalid duration')
    if early is not None and not WAKE <= early <= OPEN:
        raise ValueError('invalid pickup window')
    if DUE+extension >= ALPHA_END:
        raise ValueError('extension exceeds study window')
    log = {'wake': WAKE}
    def finish(reason, transfer=None):
        expiry = DUE+extension
        if not eligible('Delta', DUE-1, CLOCK['shifts']['Delta']['work'][0]*60, expiry):
            raise ValueError('outgoing fixture missing')
        stop = expiry if transfer is None else transfer
        ledger = [(POST, 'acting', 'Delta', WAKE, stop, WAKE, 'fixture')]
        if transfer is not None:
            ledger.append((POST, 'acting', 'Alpha', transfer, CLOCK['shifts']['Alpha']['work'][1]*60,
                           transfer, 'fixture'))
        def owner(t):
            return AT(ledger, POST, 'acting', t, t)['value']
        return dict(events=log, result=reason, responsibility_at_due=owner(DUE),
                    transfer=transfer, uncovered_from=expiry if transfer is None else None,
                    outgoing_released=transfer is not None)

    # Cabin centres evenly pitched about the sector centre. Service points at centres.
    cabin = sector+(bay-(plan_bays()+1)/2)*G['floor_pitch_m']/(math.tau*R/8)
    wash = min((0, 4), key=lambda i: arc(cabin, i))
    log['wash_arrival'] = WAKE+5+walk(arc(cabin, wash))
    log['dressed'] = log['wash_arrival']+15
    food = 2 if early is None else 6
    log['meal_start'] = max(OPEN if early is None else early, log['dressed']+walk(arc(wash, food)))
    if log['meal_start'] >= CLOSE:
        return finish('meal unavailable')
    log['meal_end'] = log['meal_start']+meal
    log['spoke'] = log['meal_end']+encounter+walk(arc(food, wash))
    if X['route'](common=hub) != 'matched' or not X['release'](hub,hub,hub,hub,hub):
        return finish('hub unverified')
    match = X['transfer'](R,G['rpm'])
    cross = math.ceil(match['ideal_s']/60)+2  # additional door/check budget
    log['fixed_side'] = log['spoke']+queue+cross
    log['lobby'] = log['fixed_side']+walk(30)
    if not collar:
        return finish('collar unverified')
    bridge = V['routes'](8, closed)['bridge']
    if bridge is None:
        return finish('both approaches closed')
    log['arrive'] = log['lobby']+1+walk(bridge)
    start = max(DUE-BRIEF if overlap else DUE, log['arrive'])
    end = start+BRIEF+extra
    if not eligible('Alpha', start, start, ALPHA_END, approved):
        return finish('no post authorization')
    if start >= DUE+extension:
        return finish('no overlap')
    log['brief_start'] = start
    if end > DUE+extension:
        return finish('insufficient overlap')
    log['brief_complete'] = end
    if accept is not True or release is not True:
        return finish('no bilateral confirmation')
    transfer = max(DUE, end)
    log['depart_post'] = transfer
    log['back_on_ring'] = transfer+walk(bridge)+1+walk(30)+cross
    # Independent session input. No free-time choice is published.
    if session is not None:
        session(log['back_on_ring'], wash)
    return finish('relieved', transfer)


def private_options(returned, sector):
    """Earliest arrival by option. The outgoing actor may choose neither."""
    options = {'rest_sector': returned+walk(arc(sector, (sector+1)%8))}
    breakfast = max(OPEN, returned+walk(arc(sector, 2)))
    if breakfast < CLOSE:
        options['breakfast'] = breakfast
    return options


def plan_bays():
    return PLAN['cabins_per_row_per_residential_sector']


def study():
    route = dict(hub=True, collar=True, accept=True, release=True)
    prep = dict(route, early=325, overlap=True)
    cases = dict(record_only=trial(), hub_only=trial(hub=True),
                 normal_breakfast=trial(**route), early_without_overlap=trial(**route, early=325),
                 proposed=trial(**prep), conversation=trial(**prep, encounter=5),
                 long_meal=trial(**prep, meal=20), busy_hub=trial(**prep, queue=8),
                 unfinished=trial(**prep, extra=5), late_authorized=trial(**prep, queue=8, extension=10),
                 one_access=trial(**prep, closed=('port',)),
                 no_access=trial(**prep, closed=('port','starboard')),
                 other_post=trial(**prep, approved=False),
                 no_reply=trial(**dict(prep, accept=None)))
    sweep = {}
    reserve = {}
    combined = dict(prep, early=320, queue=8, encounter=5, extra=5)
    cases['combined'] = trial(**combined, extension=15)
    cases['protected'] = trial(**combined, extension=20)
    cases['galley_later_relief'] = trial(**route, extension=35)
    for opening in (320,325,330,OPEN):
        for delay in (0,5,10):
            hits = 0
            needed = []
            for sector in PLAN['residential_sectors']:
                for bay in range(1,plan_bays()+1):
                    opts = dict(prep, early=opening if opening < OPEN else None, queue=delay)
                    row = trial(**opts, sector=sector, bay=bay)
                    needed.append(max(0, row['events']['arrive']+BRIEF-DUE))
                    hits += len(PLAN['rows'])*(row['transfer'] == DUE)
            sweep[f'{opening}/{delay}'] = hits
            reserve[f'{opening}/{delay}'] = [min(needed), max(needed)]
    combined_counts = {}
    for limit in (15, 16, 20):
        combined_counts[str(limit)] = sum(len(PLAN["rows"]) for sec in PLAN["residential_sectors"]
            for bay in range(1, plan_bays()+1)
            if trial(**combined, extension=limit, sector=sec, bay=bay)["outgoing_released"])
    return dict(cases=cases, combined_counts=combined_counts, extension_min_max=reserve, on_time_by_open_and_delay=sweep, brief_minutes=BRIEF,
                profiles=len(CREW), verified_bridge_relief=None, cabin_count=PLAN['private_cabins'])


if __name__ == '__main__':
    RESULT.write_text(json.dumps(study(), indent=2, sort_keys=True)+'\n')
