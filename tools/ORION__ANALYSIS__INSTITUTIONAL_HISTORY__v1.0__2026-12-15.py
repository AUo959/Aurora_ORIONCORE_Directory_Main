"""8A.3 • read-only personnel history, independent of live station state."""
from datetime import datetime
from itertools import combinations
import json
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
prior = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__HISTORICAL_COMPLEMENT__v1.0__2026-12-15.py'))
directory = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__PERSONNEL__v1.0__2026-12-15.py'))
resolve = directory['identity']
RESULT = ROOT/'catalog/ORION__RESULTS__INSTITUTIONAL_HISTORY__v1.0__2026-12-15.json'
C = prior['DIRS']['CanonRec']/'canon/L1'
B = prior['DIRS']['aurora-cloudbank-symbolic']
FLEET = B/'simulation/fleet'


def at(records, subject, field, instant, known_by):
    """One elapsed-minute clock per run. Records must already be authorized.
    Rows: subject, field, value, effective start, exclusive end, learned, source.
    No implicit expiry, chronology repair or last-write-wins.
    """
    if field not in {'presence', 'assignment', 'qualified', 'holder', 'acting'}:
        raise ValueError('unsupported field')
    if any(type(n) is not int or n < 0 for n in (instant, known_by)):
        raise ValueError('invalid clock')
    visible = []
    for who, kind, value, start, end, learned, source in records:
        if (who, kind) != (subject, field):
            continue
        if (any(type(n) is not int or n < 0 for n in (start, end, learned))
                or start >= end or not source or not value):
            raise ValueError('unbounded or invalid evidence')
        if learned <= known_by and start <= min(instant, known_by):
            visible.append((start, end, value, source))
    current = {v for start, end, v, _ in visible if instant < end and instant <= known_by}
    latest = max((min(end-1, instant, known_by) for _, end, _, _ in visible), default=None)
    last = {v for start, end, v, _ in visible if start <= latest < end}
    return dict(value=next(iter(current)) if len(current) == 1 else None,
                conflict=len(current) > 1, last_supported_minute=latest,
                last_supported_values=sorted(last))


def succession(first, second):
    """Compare confirmed tenure tuples (stable post, person, start, end).
    Adjacent tenure intervals warrant review, never automatic promotion.
    """
    a, b = sorted((first, second), key=lambda r: r[2])
    if a[0] != b[0] or not a[0] or a[1] == b[1]:
        return 'no_change_established'
    for _, key, start, end in (a, b):
        if key not in prior['REG']['people'] or not 0 <= start < end:
            raise ValueError('unresolved tenure')
    if a[3] > b[2]:
        return 'overlap_review'
    return 'adjacent_candidate' if a[3] == b[2] else 'gap_review'


def compile_history():
    census = prior['audit']()
    prior['require'](census == json.loads(prior['RESULT'].read_text()), '8A.2 replay')
    missions, events, links = [], [], {}
    for path in sorted(FLEET.glob('*.json')):
        data = json.loads(path.read_text())
        registry = data['vessel_registry']
        if not isinstance(registry, dict):
            registry = data
        history = data.get('symbolic_historical', {})
        for block in (registry, history):
            for field in ('commissioning_date', 'commissioned_date', 'first_flight', 'first_mission', 'keel_laid'):
                if field in block:
                    events.append(dict(date=block[field][:10], kind=field, vessel=path.stem))
        m = data.get('current_mission', {})
        if not m:
            continue
        row = {k: m[k] for k in ('mission_id', 'status', 'launch_time', 'estimated_return',
                                 'launch_window', 'launch_date', 'next_scheduled_launch',
                                 'last_mission_completed') if k in m}
        row.update(vessel=path.stem, assignments=[])
        for person in m.get('crew_assigned', []):
            name = person['name'].removeprefix('Dr. ')
            key = resolve(name)
            if key:
                links.setdefault(key, []).append(row)
            elif name.startswith('Lt. ') or name.startswith('Cadet '):
                name = name.split(' ', 1)[1]
            if not key and name not in census['review'] and person['entity_id'] != 'AGENT_LIORA':
                raise ValueError('unreviewed fleet identity')
            row['assignments'].append(dict(reference=person['entity_id'], role=person['role'],
                                            entity=key, name=name, presence=None))
        missions.append(row)
    overlaps = []
    for key, rows in links.items():
        for a, b in combinations(rows, 2):
            if not all('launch_time' in r and 'estimated_return' in r for r in (a, b)):
                continue
            start = max(datetime.fromisoformat(r['launch_time']) for r in (a, b))
            end = min(datetime.fromisoformat(r['estimated_return']) for r in (a, b))
            if start < end:
                overlaps.append(dict(entity=key, missions=[a['mission_id'], b['mission_id']],
                                     estimated_overlap_minutes=int((end-start).total_seconds()/60),
                                     actual_overlap=None))
    ids = json.loads((B/'config/l1_character_identity_registry.json').read_text())
    qin = next(e for e in ids['entities'] if e['entity_key'] == resolve('Tobias Qin'))
    addendum = (C/'station/reference_sources/orion_station_technical_addendum_equipment_and_personnel.md')
    lines = addendum.read_text().splitlines()
    prior['require']('2023-Present: Orion Station fleet engineer' in lines[967], 'service')
    prior['require']('2024-03-17' in lines[813] and 'Pioneer' in lines[813], 'Pioneer reference')
    prior['require']('Project Reflex (2038)' in (B/'simulation/ORION_STATION_TECHNICAL_REGISTER_v2.6.json').read_text(), 'Reflex')
    rivers = (C/'characters/ORION.ENTITY.0055__amelia-rivers.md').read_text()
    prior['require']('2025-04-05' in rivers and '2026-12-09' in rivers, 'Rivers')
    return dict(sources=census['sources'], fleet_milestones=sorted(events, key=lambda r: r['date']),
                mission_records=missions, estimate_intersections=overlaps,
                rivas=dict(entity=resolve('Carmen Rivas'), source_service_start_year=2023,
                           distinct_assignments=['ORS-MAINT-441', 'ORS-LOG-1847'],
                           interpretation='Pilot clarification • separate assignments, stale statuses',
                           turnover_time=None, current_location=None),
                qin_identifiers=[{k: r[k] for k in ('sequence','effective_date','identifier')}
                                 for r in sorted(qin['identifiers'], key=lambda r: r['sequence'])],
                rivers=dict(entity=resolve('Amelia Rivers'), tracker='2025-04-05',
                            founding_ruling='2026-12-09', appointment_date=None),
                disputed_posts={n: r['other_roster_label_at_post'] for n, r in census['review'].items()
                                if r.get('other_roster_label_at_post')},
                proven_successions=[], active_human_complement=None)


if __name__ == '__main__':
    RESULT.write_text(json.dumps(compile_history(), ensure_ascii=False, indent=2, sort_keys=True)+'\n')
