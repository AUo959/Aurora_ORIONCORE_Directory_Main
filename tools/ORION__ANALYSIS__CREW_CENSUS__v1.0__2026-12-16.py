"""8K. Evidence links and conditional occupancy, without creating personnel."""
import json
import re
import runpy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
J = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__WORKING_COMPLEMENT__v1.0__2026-12-16.py'))
B = J['B']
from l1_runtime_types import PopulationSnapshot

BANK, CANON = B['BANK'], B['CANON']
REG = json.loads((ROOT/'catalog/ORION__REGISTRY__PERSONNEL__v1.0__2026-12-15.json').read_text())
OUT = ROOT/'catalog/ORION__EVIDENCE__CREW_CENSUS__v1.0__2026-12-16.json'
DOC = ROOT/'docs/ORION__DIRECTORY__CREW_CENSUS__v1.0__2026-12-16.md'
CABINS = B['PLAN']['private_cabins']
CA = 'https://github.com/AUo959/CanonRec/blob/'+REG['sources']['CanonRec']+'/'
CB = 'https://github.com/AUo959/aurora-cloudbank-symbolic/blob/'+REG['sources']['aurora-cloudbank-symbolic']+'/'
HR = {'Senior':'modules/hr/SENIOR_TEAM_QUANTUM_PROFILES.md',
      'Expansion':'modules/hr/L1_ROSTER_QUANTUM_PROFILES_EXPANSION.md',
      'Research':'modules/hr/RD_DIVISION_QUANTUM_EXPANSION.md'}


def beds(held, arrivals, returning=0, closed=0):
    """A returning person must already hold one of the reserved cabins."""
    if any(type(n) is not int or n<0 for n in (held,arrivals,returning,closed)):
        raise ValueError('invalid count')
    if returning>min(held,arrivals) or closed>CABINS:
        raise ValueError('invalid overlap')
    demand = held+arrivals-returning
    return dict(held=held, arrivals=arrivals, returning=returning, closed=closed,
                required=demand, margin=CABINS-closed-demand)


def walk(value):
    if isinstance(value,dict):
        if 'name' in value and 'entity_id' in value:
            yield value
        for v in value.values():
            yield from walk(v)
    elif isinstance(value,list):
        for child in value:
            yield from walk(child)


def command_evidence():
    """Two established seats, then an unordered register of lieutenants.
    The register alone cannot settle seniority or rank a division chief's peers.
    """
    path = CANON/'canon/L1/station/ORION_STATION_CANONICAL_STAFF_REGISTRY.json'
    structure = json.loads(path.read_text())['orion_station_staff_manifest']['command_structure']
    names = {p['name']:k for k,p in REG['people'].items()}
    tiers = {'Commander':set(), 'Lt. Commander':set(), 'Lieutenant':set()}
    for group in structure.values():
        if isinstance(group,dict):
            for item in group.values():
                if isinstance(item,dict) and item.get('rank') in tiers:
                    tiers[item['rank']].add(names[item['name'].removeprefix('Dr. ')])
    if tiers['Commander']!={J['H']['CO']} or tiers['Lt. Commander']!={J['H']['XO']}:
        raise ValueError('review changed command structure')
    # The primary command structure places division chiefs before watch officers.
    # Current profiles designate Feldman as CMO despite the older operational row.
    chiefs = {names[r['name'].removeprefix('Dr. ')] for r in structure['department_heads'].values()
              if r.get('rank')=='Lieutenant'}
    medical = names[structure['operational_staff']['medical_officer']['name'].removeprefix('Dr. ')]
    if REG['people'][medical]['role']!='Chief Medical Officer':
        raise ValueError('review medical office')
    chiefs.add(medical)
    # No assumption that every other lieutenant holds a designated watch.
    return (frozenset(tiers['Commander']), frozenset(tiers['Lt. Commander']),
            frozenset(chiefs))


def emergency_successor(chain, availability):
    """Called upon emergency loss of command. Explicit officer availability only.
    Caller supplies established precedence tiers, never roster or clearance order.
    """
    seen = set()
    for tier in chain:
        if not tier or seen.intersection(tier) or not set(tier)<=REG['people'].keys():
            raise ValueError('invalid human command chain')
        seen.update(tier)
    for tier in chain:
        if any(type(availability.get(k)) is not bool for k in tier):
            return dict(officer=None,gap='availability unknown')
        present = {k for k in tier if availability[k]}
        if len(present)>1:
            return dict(officer=None,gap='precedence unresolved')
        if present:
            return dict(officer=present.pop(),gap=None)
    return dict(officer=None,gap='recorded chain exhausted')


def coordinate(successor, specialist):
    """Offline coordination action. The specialist retains technical judgment."""
    if successor['officer'] is None:
        raise ValueError('no identified successor')
    return dict(coordinator=successor['officer'],request='technical assessment',
                specialist=specialist)


def receipt(successor, when):
    """Optional downstream record, created only after command has passed."""
    officer = successor['officer']
    if officer is None:
        return None
    return J['H']['G']['atom'](when,'STAGING','simulation','emergency_succession',
                               'Emergency command assumed.',[officer],'8K')


def census():
    baseline = PopulationSnapshot.from_baseline(json.loads((BANK/'config/l1_runtime_baseline.json').read_text()))
    baseline.validate()
    humans = {}
    for row in B['P']['roster'](CANON):
        key = row['entity_id']
        old = REG['people'][key]
        path = old['evidence'][0].split('/',1)[1]
        text = (CANON/path).read_text()
        if key not in text or key in humans:
            raise ValueError('profile mismatch')
        humans[key] = dict(name=row['name'],role=row['role'],division=row['division'],
                           aliases=old['aliases'],profile=path,loader=old['in_8a'],
                           addendum='## Personal Details (owner-approved' in text,hr=[],fleet={})
    if set(humans)!=set(REG['people']):
        raise ValueError('reconcile registry first')
    for label,path in HR.items():
        for line,h in enumerate((BANK/path).read_text().splitlines(),1):
            if not h.startswith(('## ','### ')):
                continue
            for person in humans.values():
                if re.search(r'\b'+re.escape(person['name'])+r'\b',h):
                    person['hr'].append([label,line])
    def norm(name):
        return B['LIFE']['norm_name'](name.removeprefix('Cmdr. '))
    lookup = {norm(p['name']):p for p in humans.values()}
    if len(lookup)!=len(humans):
        raise ValueError('ambiguous normalized key')
    for f in sorted((BANK/'simulation/fleet').glob('*.json')):
        for x in walk(json.loads(f.read_text())):
            person = lookup.get(norm(x['name']))
            if person is not None:
                person['fleet'].setdefault(f.name,{})[x['entity_id']] = x.get('position',x.get('role'))
    historic = json.loads((BANK/'.aurora/canonical/departments.json').read_text())['departments']
    units = {}
    for department,v in historic.items():
        sections = {k:[s['chief'],s['personnel']] for k,s in v['sections'].items()}
        if sum(n for _,n in sections.values())!=v['staff_count']:
            raise ValueError('section drift')
        units[department]=dict(head=v['head'],staff=v['staff_count'],sections=sections)
    files = CANON/'canon/L1/station/reference_sources'
    refs = [('Cadet Walker','Cadet','orion_station_life_infrastructure.md'),
            ('Dr. Chen','Hydroponics project','orion_station_life_infrastructure.md'),
            ('Rodriguez','Archimedes rotation','orion_station_technical_addendum_equipment_and_personnel.md'),
            ('galley baker','Unnamed function','orion_station_life_infrastructure.md')]
    leads = []
    for label,role,path in refs:
        lines=(files/path).read_text().splitlines()
        line=next(i for i,s in enumerate(lines,1) if label in s)
        leads.append([label,role,str((files/path).relative_to(CANON)),line])
    chain = command_evidence()
    after_xo = {k:i>=2 for i,tier in enumerate(chain) for k in tier}
    return dict(emergency_after_xo=emergency_successor(chain,after_xo),
                reviewed_tiers=[sorted(tier) for tier in chain],people=humans,legacy_units=units,leads=leads,
                reviewed_references=list(REG['review']),sources=REG['sources'],
                runtime_records=baseline.identified_human_records,
                institutional_total=baseline.current_human_crew_complement,
                current_occupancy=B['PLAN']['current_occupancy'],
                permanent=None,rotational=None,fleet_visiting=None,
                trials=[beds(held,arrivals) for held,arrivals in
                        [(48,0),(78,0),(78,20),(78,24),(88,24),(89,24)]]+[beds(78,24,6)])


def directory(data):
    rows = ['# Orion 8K · L1 human profile directory','',
            'The four-digit suffix identifies ORION.ENTITY. Each name opens the confirmed profile. A plus sign marks the December owner-approved personal addendum. HR links are supplementary references. Fleet IDs record assignments across time. Empty cells indicate no match in this pass. No attendance or cabin status is inferred.','',
            '| ID | Profile | Recorded role | HR references | Fleet records |',
            '|---|---|---|---|---|']
    for key,p in sorted(data['people'].items()):
        hr = ', '.join(f'[{k}]({CB}{HR[k]}#L{n})' for k,n in p['hr'])
        fleet = ', '.join(f'[{f[:6]} {sid}]({CB}simulation/fleet/{f})'
                          for f,v in p['fleet'].items() for sid in v)
        name = f'[{p["name"]}]({CA}{p["profile"]})'+(' +' if p['addendum'] else '')
        if p['aliases']:
            name += ' (formerly '+', '.join(p['aliases'])+')'
        rows.append(f'| {key[-4:]} | {name} | {p["role"]} | {hr} | {fleet} |')
    rows.extend(['','## Additional reference leads','','| Reference | Context |','|---|---|'])
    for name,role,path,line in data['leads']:
        rows.append(f'| [{name}]({CA}{path}#L{line}) | {role} |')
    rows.extend(['','## Earlier review queue','','[Original evidence and notes](../catalog/ORION__REGISTRY__PERSONNEL__v1.0__2026-12-15.json). These rows are unresolved or historical. Keep them outside confirmed totals.','','| Reference | Source group | Recorded role |','|---|---|---|'])
    for name,v in REG['review'].items():
        rows.append(f'| {name} | {v["group"]} | {v["role"]} |')
    rows.extend(['','## Superseded departmental snapshot','',
                 'Historical role labels only. No promotion or surname matching. See the December state review before interpreting these assignments.','',
                 '| Department | Head | Section leads and section counts |','|---|---|---|'])
    for k,v in data['legacy_units'].items():
        details = ', '.join(f'{s.replace("_"," ")} — {a} ({n})' for s,(a,n) in v['sections'].items())
        rows.append(f'| {k} | {v["head"]} | {details} |')
    return '\n'.join(rows)+'\n'


if __name__=='__main__':
    data = census()
    OUT.write_text(json.dumps(data,indent=2,sort_keys=True)+'\n')
    DOC.write_text(directory(data))
