"""8L offline profile reconstruction. No station writes or model ingestion."""
import json
from pathlib import Path
import re
import runpy

ROOT = Path(__file__).resolve().parents[1]
K = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__CREW_CENSUS__v1.0__2026-12-16.py'))
OUT = ROOT/'catalog/ORION__PROFILES__CREW_HISTORIES__v1.0__2026-12-16.json'
LIB = 'canon/L1/station/operational_library_v2_2/'
BIO = LIB+'L1_PERSONNEL__OrionStation_HumanRosterWithBios__v1.2__2026-02-07.md'
SEED = LIB+'L1_L2_L3_PROFILES__AuroraConstellation__v0.2__2026-02-07.md'
OLD = 'staging/recovered_local_only__2026-11-28/intake/GUMAS_Staff_Core_Module_Rebuild.json'
HR = 'archives/recovered_records/hr_staff_registry/HR_Team_Modular_Profiles.json'
HIRE = ('archives/recovered_prototypes/gumas_sim_2_0/02_DEVELOPMENT/Project_Main/'
        'Project_Files_GUMAS2_0/aurora_hr_state_after_new_hire.json')


def add(person, source, status, **facts):
    if not status or not facts:
        raise ValueError(source)
    person['history'].append(dict(source=source, status=status, facts=facts))


def section(lines, start, end):
    block = []
    for line in lines[start:]:
        if line.startswith(end):
            break
        if line.strip():
            block.append(line.rstrip())
    return block


def hr(person, label, start):
    path = K['HR'][label]
    lines = (K['BANK']/path).read_text().splitlines()
    assert person['name'] in lines[start-1]
    block = section(lines, start, ('## ', '### ') if label != 'Senior' else '## ')
    facts = {}
    group = ''
    for line in block:
        if line.startswith(('**', '#')):
            group = line.split(':')[0].strip('*')
        if line.startswith(('Personal:', 'Personal life:', '**Recreation:** ', '**Social:** ',
                           '**Living Space:** ', '**Dining:** ')):
            facts[line.split(':')[0].strip('*')] = line.split(':', 1)[1].strip('* ')
        if group.startswith('Recreation') and line.startswith(('- Primary:', '- Secondary:', '- Creative:', '- **Primary Interest', '  - ')):
            facts.setdefault('interests', []).append(line.lstrip('- ').replace('**', ''))
        if line.startswith(('- Humor:', '- Humor Style:')):
            facts['humor'] = line.split(': ', 1)[1]
        if not line.startswith('**') and group in ('Working Style & Philosophy', 'Notable Achievements', 'Specializations'):
            facts.setdefault(group, []).append(line.lstrip('>- '))
    add(person, f'CloudBank/{path}#L{start}', 'HR expansion / provisional', **facts)


def profiles():
    people = K['census']()['people']
    review = {}
    names = {p['name']: p for p in people.values()}
    for p in people.values():
        p['history'] = []
        path = p.pop('profile')
        lines = (K['CANON']/path).read_text().splitlines()
        status = next(l.split('"')[1] for l in lines if l.startswith('status:'))
        p['status'] = status
        for n, line in enumerate(lines, 1):
            if line.startswith('## Legacy Role Aliases'):
                add(p, f'CanonRec/{path}#L{n}', 'registry-era / superseded by ledger',
                    legacy_titles=section(lines, n, '## '))
            if line.startswith(('## Summary', '## Responsibilities', '## Personal Details (owner-approved')):
                block = section(lines, n, '## ')
                personal = line.startswith('## Personal')
                if personal:
                    block = [l.split(' *Source:')[0] for l in block if l.startswith('- ')]
                add(p, f'CanonRec/{path}#L{n}', line[3:] if personal else status,
                    **{line[3:].split(' (')[0]: block})
        for label, start in p.pop('hr'):
            hr(p, label, start)
        missions = p.pop('fleet')
        p['assignments_by_vessel'] = {}
        for vessel, roles in missions.items():
            path = 'simulation/fleet/'+vessel
            ship = json.loads((K['BANK']/path).read_text())
            entries = list(K['walk'](ship))
            m = ship.get('current_mission', {})
            for code, position in roles.items():
                entry = max((x for x in entries if x['entity_id'] == code), key=len)
                p['assignments_by_vessel'][code] = dict(
                    vessel=vessel, position=position, source='CloudBank/'+path,
                    status='fleet reference / snapshot only', **{k:entry[k] for k in
                    ('role', 'typical_background', 'certifications', 'notes') if k in entry})
                if any(x.get('entity_id') == code for x in m.get('crew_assigned', [])):
                    p['assignments_by_vessel'][code]['snapshot'] = {
                        k:m[k] for k in ('mission_id','status','launch_time','estimated_return',
                                         'last_mission_completed','next_scheduled_launch') if k in m}
    for path in (SEED, BIO):
        lines = (K['CANON']/path).read_text().splitlines()
        for n, heading in enumerate(lines, 1):
            if heading.startswith('## L1/L0'):
                break
            if not heading.startswith('### '):
                continue
            p, = [v for name, v in names.items() if heading.strip().endswith(name)]
            block = section(lines, n, ('## ', '### '))
            if path == BIO:
                if not p['status'].startswith('STAGING'):
                    continue
                facts = dict(biography=[l for l in block[4:8]])
            else:
                facts = {l.split(': ', 1)[0]:l.split(': ', 1)[1] for l in block
                         if l.startswith(('Background: ', 'Traits: ', 'Relationships: ',
                                          'Personality & Beliefs: ', 'Allies & Rivalries: ', 'Allies: ', 'Core Beliefs/Philosophy: ',
                                          'Summary: ', 'Responsibilities: ', 'Responsibilities & Projects: ',
                                          'Related Documents: ', 'Capsules/Links: ', 'Capsules/Docs: ', 'Related Manifests/Capsules: '))}
            add(p, f'CanonRec/{path}#L{n}', 'staging / unconfirmed', **facts)
    names['Marcus Chen']['review_note'] = (
        'ENG_CHEN_001 occurs on Liora and Archimedes with overlapping windows. '
        'Keep both snapshots. No simultaneous presence inferred.')
    names['Carmen Rivas']['review_note'] = (
        'Archimedes and Pioneer windows overlap. Earlier service is explicit. '
        '2023 fleet start and the 2038 predecessor chronology remain unresolved.')
    names['Samantha Lee']['review_note'] = (
        'Pioneer precedes Lacewing in the transfer note. No exact transfer date.')
    for name, seq in [('Carmen Rivas', ['ENG_RIVAS_002','LOG_RIVAS_003']),
                      ('Samantha Lee', ['LOG_LEE_005','EXP_LEE_006'])]:
        p = names[name]
        assert all(code in p['assignments_by_vessel'] for code in seq)
        p['documented_sequence'] = seq
    for name, old, line, job in [
            ('Amelia Rivers','Amelia Rivers',12,'AI Systems Specialist (Original Panel)'),
            ('Dante Kyros','Dante Valen',48,'Group Comms Facilitator (Live Chat Host)'),
            ('Keira Halden','Keira Loomis',52,'Visual Concepts Lead')]:
        assert old in (K['CANON']/OLD).read_text().splitlines()[line-1]
        add(names[name], f'CanonRec/{OLD}#L{line}', 'archived founding record',
            recorded_as=old, original_role=job)
    qin = names['Tobias Qin']
    path = 'config/l1_character_identity_registry.json'
    records = json.loads((K['BANK']/path).read_text())
    for row in records['entities']:
        add(people[row['entity_key']], 'CloudBank/'+path, records['registry_status'],
            identifiers=[{k:x[k] for k in ('identifier','status','sequence','effective_date',
                                         'role','division') if k in x}
                         for x in sorted(row['identifiers'], key=lambda x:x['sequence'])])
    path2 = 'simulation/TOBIAS_QIN_CHARACTER_PROFILE.md'
    add(qin, 'CloudBank/'+path2+'#L389', 'Not Yet Canonized',
        backstory=(K['BANK']/path2).read_text().splitlines()[390:394])

    add(qin, 'CloudBank/'+path2+'#L205-L230', 'character profile / reference',
        workspace='Linguistic diagrams, parsing tests and semiotics references.',
        habits='Morning lexicon checks and ethics discussions over lunch with Amira Sato.',
        communication='Asks for precise terms in meetings and writes for technical and general readers.')
    path = 'canon/L1/station/reference_sources/orion_station_technical_addendum_equipment_and_personnel.md'
    lines = (K['CANON']/path).read_text().splitlines()
    add(names['Carmen Rivas'], 'CanonRec/'+path+'#L956-L1006', 'technical reference / provisional',
        hometown='Monterrey, Mexico', education=lines[960:963], career=lines[965:968],
        family='Parents Rosa and Javier in Monterrey, sister Isabel.',
        motivation='At twelve, watching bridge welders with her father taught her that workmanship can protect people long after the builder leaves.',
        craft='Proposed “Precision is patience in motion” for Archimedes. Marcus Chen trusts her EVA judgment.',
        interests=['Scale models', 'Technical histories'])
    add(names['Carmen Rivas'], 'CanonRec/'+path+'#L26-L814', 'technical reference / provisional',
        skills='Recognizes Gamma units by frequency. Certified on KF-920 and SV-440T.',
        incident='Pioneer hull breach, 2024-03-17. This reference alone does not date a command assignment.')
    add(names['Amelia Rivers'], 'CanonRec/'+K['REG']['people']['ORION.ENTITY.0055']['evidence'][0].split('/',1)[1]+'#L36-L39',
        'source records / distinct scopes', tracker='Contributor, 2025-04-05',
        hr_module='AI & Cognitive Systems lead. LLM Bridge, Cognitive Models and Narrative Engine.')

    def candidate(name, role):
        assert name not in names and name not in review
        review[name] = dict(name=name, role=role, history=[])
        return review[name]

    for x in json.loads((ROOT/HR).read_text()):
        p = names.get(x['name']) or candidate(x['name'], x['role'])
        add(p, 'ORIONCORE/'+HR, 'archived HR proposal', specialty=x['specialty'],
            functions=x['core_functions'])
    lines = (K['BANK']/K['HR']['Research']).read_text().splitlines()
    for n, line in enumerate(lines, 1):
        if re.match(r'^### [123][.] Dr[.] ', line):
            name, role = line[11:].split(' - ')
            hr(candidate(name, role), 'Research', n)
    p = candidate('Elian Marr', 'Enforcement Systems Archivist (Marshal Domain Curator)')
    archive = (ROOT/HIRE).read_text().splitlines()
    if not all(value in archive[number-1] for number, value in (
            (685, p['name']), (686, p['role']), (693, 'PRE_ARRIVAL'),
            (838, 'Marla Osei'), (839, 'Alex Thorne'))):
        raise ValueError('onboarding source drift')
    add(p, 'ORIONCORE/'+HIRE+'#L685-L839', 'archived prototype / pre-arrival',
        recorded_title='Lt. Commander', division='Research & Simulation',
        hire_date='2026-02-01', manager='Alex Thorne', buddy='Marla Osei',
        work=['Marshals & Sentinels Ledger','Scenario Canon Validator','ROE Charter Tracker'])
    add(p, 'Project chat 2026-02-01 04:48–04:50 UTC (summary only)',
        'assistant-authored seed / provisional', background='Former enforcement policy specialist working on doctrine and audits.',
        style='Calm, dry humor, direct feedback and attention to constraints.')
    path = 'archives/recovered_records/gumas_staff_rosters_perplexity/GUMAS-Staff-Rosters.md'
    lines = (ROOT/path).read_text().splitlines()
    for n, line in enumerate(lines, 1):
        if not line.startswith('### ') or line == '### AURORA':
            continue
        name, = [k for k in [*names, *K['REG']['review']] if line.endswith(k.upper())]
        fields = {l.split(':')[0].strip('*'):l.split(':** ')[1].strip()
                  for l in lines[n:n+5] if l.startswith(('**Role:', '**Specialization:', '**Department:'))}
        person = names.get(name) or candidate(name, fields['Role'])
        add(person, f'ORIONCORE/{path}#L{n}', 'explicitly noncanonical / statistical roster', **fields)
    for name, ref in K['REG']['review'].items():
        if ref['group'] not in ('Dossier variant', 'Fleet record'):
            continue
        path, n = ref['evidence'][0].split('/',1)[1].split('#L')
        raw = (K['BANK']/path).read_text()
        entry = raw.splitlines()[int(n)-1].strip()
        assert name in entry
        person = candidate(name, ref['role'])
        if ref['group'] == 'Fleet record':
            m = json.loads(raw)['current_mission']
            add(person, 'CloudBank/'+path+'#L297-L335', 'scheduled / attendance unknown',
                mission=m['mission_id'], window=m['launch_window'], context=m['notes'], entry=entry)
        else:
            add(person, 'CloudBank/'+path+'#L'+n, 'v2.6 variant / unresolved',
                entry=entry, caution=ref['note'], cross_reference=ref['evidence'])
    for name in review.keys() & K['REG']['review'].keys():
        review[name]['role_source'] = K['REG']['review'][name]['evidence']
    return dict(scope='Offline reconstruction only. No presence, appointments or precedence.',
                revisions={'CanonRec':K['REG']['sources']['CanonRec'],
                           'CloudBank':K['REG']['sources']['aurora-cloudbank-symbolic'],
                           'ORIONCORE':'3f00c971954e8044abdefdeb22e4eabc9d8cb9ed'},
                people=people, review_only=review)


def reconstructed_roster():
    """Join by exact stable ID. Review-only names cannot enter this projection."""
    data = json.loads(OUT.read_text())['people']
    for row in K['B']['P']['roster'](K['CANON']):
        profile = data[row['entity_id']]
        if profile['name'] != row['name']:
            raise ValueError('identity drift')
        yield dict(row, reconstruction=profile)


if __name__ == '__main__':
    OUT.write_text(json.dumps(profiles(), ensure_ascii=False, indent=2)+'\n')
