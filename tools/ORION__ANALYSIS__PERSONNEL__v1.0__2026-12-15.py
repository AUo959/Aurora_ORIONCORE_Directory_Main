"""Orion 8A.1 • offline identity and watch projection. No runtime writes."""
import argparse
from collections import Counter
import json
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
REG = json.loads((ROOT/'catalog/ORION__REGISTRY__PERSONNEL__v1.0__2026-12-15.json').read_text())
PEOPLE = REG['people']
FIELDS = {
    'residence': {'resident', 'rotating', 'visitor', 'remote', 'historical'},
    'assignment': {'station', 'fleet', 'training', 'remote', 'historical'},
    'presence': {'aboard', 'away', 'in_transit'},
    'duty': {'on', 'off'},
    'authorization': set(),
}


def identity(query):
    """Display lookup only. Operational joins require exact entity keys."""
    if query in PEOPLE:
        return query
    hits = [key for key, row in PEOPLE.items()
            if query.strip().casefold() in
            [n.casefold() for n in [row['name'], *row['aliases']]]]
    return hits[0] if len(hits) == 1 else None


def roster(canon=None):
    """Use an isolated copy of crew_life's loader and reject silent source drift."""
    load = runpy.run_path(str(ROOT/'tools/crew_life.py'))['load_crew']
    if canon:
        load.__globals__['CANON_CHARACTERS'] = Path(canon)/'canon/L1/characters'
    crew = load()
    expected = [dict(entity_id=k, **{f: row[f] for f in ('name', 'role', 'division')})
                for k, row in PEOPLE.items()]
    if sorted(crew, key=lambda r: r['entity_id']) != sorted(expected, key=lambda r: r['entity_id']):
        raise ValueError('Reconcile CanonRec character set or role changes before use')
    return crew


def snapshot(minute, facts=()):
    """Run-relative minutes. Each fact is (key, field, value, start, end, source).
    A source is a controlled reference, never a conversation. No raw facts returned.
    """
    if type(minute) is not int or minute < 0:
        raise ValueError('invalid minute')
    state = {k: dict.fromkeys(FIELDS) for k in PEOPLE}
    for key, field, value, start, end, source in facts:
        valid = (isinstance(value, str) and value.startswith('approved/') and bool(value[9:].strip())
                 if field == 'authorization' else value in FIELDS.get(field, ()))
        if (key not in PEOPLE or not valid
                or type(start) is not int or type(end) is not int or not 0 <= start < end
                or not isinstance(source, str) or not source.strip()):
            raise ValueError('invalid personnel evidence')
        if start <= minute < end:
            if state[key][field] not in (None, value):
                raise ValueError('conflicting personnel evidence')
            state[key][field] = value
    return state


def candidates(crew, minute, facts, staffing, bindings, post):
    """Join a CloudBank StaffingRunState by explicit run ID to CanonRec key.
    Return crew_life rows only. This does not confer a seat or prove relief.
    """
    state = snapshot(minute, facts)
    if len(set(bindings.values())) != len(bindings):
        raise ValueError('duplicate identity binding')
    ready = set()
    for pid, key in bindings.items():
        if key not in PEOPLE or pid not in staffing.personnel:
            raise ValueError('unresolved operational binding')
        record = staffing.personnel[pid]
        record.validate()
        seat = staffing.seats.get(record.staffing_seat)
        row = state[key]
        if (record.personnel_id == pid and record.employment_status in ('active', 'acting')
                and record.shift_status == 'on_shift' and record.staffing_seat == post
                and seat and seat.status == 'active' and seat.staffing_seat == record.staffing_seat
                and row['presence'] == 'aboard' and row['assignment'] == 'station'
                and row['residence'] not in ('remote', 'historical')
                and row['duty'] == 'on' and row['authorization'] == 'approved/'+post):
            ready.add(key)
    return [dict(entity_id=k, **{f: PEOPLE[k][f] for f in ('name', 'role', 'division')})
            for k in sorted(ready.intersection(r['entity_id'] for r in crew))]


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--canon', type=Path)
    parser.add_argument('--find')
    args = parser.parse_args()
    crew = roster(args.canon)
    if args.find:
        key = identity(args.find)
        print(json.dumps(next((r for r in crew if r['entity_id'] == key), None)))
    else:
        print(json.dumps(dict(identified=len(crew), prior=sum(p['in_8a'] for p in PEOPLE.values()),
                              review=Counter(x['group'] for x in REG['review'].values()),
                              systems=len(REG['systems']), aboard=None, on_duty=None), indent=2))
