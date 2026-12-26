"""8A.2 • source-bound reconciliation. No runtime or identity writes."""
from pathlib import Path
import hashlib
import json
import os
import re

ROOT = Path(__file__).resolve().parents[1]
REG = json.loads((ROOT/'catalog/ORION__REGISTRY__PERSONNEL__v1.0__2026-12-15.json').read_text())
RESULT = ROOT/'catalog/ORION__RESULTS__HISTORICAL_COMPLEMENT__v1.0__2026-12-15.json'
DIRS = {'CanonRec': Path(os.getenv('CANONREC', ROOT.parent/'canon')),
        'aurora-cloudbank-symbolic': Path(os.getenv('CLOUDBANK', ROOT.parent/'aurora-cloudbank-symbolic')),
        'Aurora_ORIONCORE_Directory_Main': ROOT}
REF = 'CanonRec/canon/L1/station/reference_sources/'
OLD = 'Aurora_ORIONCORE_Directory_Main/archives/recovered_prototypes/'
BANK = 'aurora-cloudbank-symbolic/'
DAY = '2025-11-18'


def require(condition, label):
    if not condition:
        raise ValueError('Reconcile changed evidence before replay • '+label)


def section(text, start, end):
    return text.split(start, 1)[1].split(end, 1)[0]


def counts(text):
    pairs = re.findall(r'^- \*\*([^:*]+):?\*\*:? +(\d+)', text, re.M)
    values = {k: int(v) for k, v in pairs}
    require(len(values) == len(pairs), 'repeated category')
    return values


def audit():
    hashes = {}

    def read(ref):
        path = ref.split('#')[0]
        repo, suffix = path.split('/', 1)
        raw = (DIRS[repo]/suffix).read_bytes()
        hashes[path] = hashlib.sha256(raw).hexdigest()
        return raw.decode()

    full = read(REF+'orion_station_full_technical_readout.md')
    manifest = read(REF+'ORION_STATION_CREW_MANIFEST.md')
    old = read(OLD+'gumas_sim_2_0/02_DEVELOPMENT/Project_Main/Project_Files_GUMAS2_0/ORION_STATION_CREW_MANIFEST.md')
    for src in (full, manifest, old):
        require(DAY in src[:350], 'document date')
    summary = section(manifest, '### **Current Operational Status**', '### **Fleet Distribution**')
    require(summary.strip() == section(old, '### **Current Operational Status**',
                                       '### **Fleet Distribution**').strip(), 'archived status')
    status = counts(summary)
    header = re.search(r'Total Personnel:\*\* (\d+) \((\d+) Human \| (\d+) AI/Autonomous', manifest)
    total, humans, systems = map(int, header.groups())
    active = counts(section(full, '### CURRENT DEPLOYMENT', '#### BY LOCATION'))['Total Personnel']
    loc = counts(section(full, '#### BY LOCATION', '#### BY DEPARTMENT'))
    departments = counts(section(full, '#### BY DEPARTMENT', '#### BY CLEARANCE'))
    levels = counts(section(full, '#### BY CLEARANCE', '## VI.'))
    require(loc['On Station'] == status['On Station'], 'station counts')
    mission = {k: int(v) for k, v in re.findall(r'^  - (.*?): (\d+)', summary, re.M)}
    trainees = int(re.search(r'\+ (\d+) trainees', summary)[1])
    require(len(mission) == 5 and len(loc) == 10 and len(departments) == 11, 'category coverage')
    mentions = {}
    for k, p in REG['people'].items():
        lines = [i for i, line in enumerate(manifest.splitlines(), 1)
                 if re.search(r'(?<!\w)'+re.escape(p['name'])+r'(?!\w)', line)]
        if lines:
            mentions[k] = dict(name=p['name'], lines=lines)
    fleet = section(manifest, '### **Fleet Distribution**', '---')
    for label in ('Chen', 'Rivas'):
        require(len(re.findall(r'\b'+label+r'\b', fleet)) >= 2, label)
    require('Athena, OPPY' in fleet, 'mixed roles')
    roster = read(BANK+'.aurora/ORION_STATION_CREW_MANIFEST.md')
    post_names = dict(re.findall(r'^\| ([A-Z]+_\d+) \| ([^|]+?) \|', roster, re.M))
    roles = re.findall(r'^- \*\*Name:\*\* (.+?) +\n- \*\*Entity ID:\*\* (.+?) +$', manifest, re.M)
    multiple_ids = {name: sorted({ref for n, ref in roles if n == name}) for name, _ in roles}
    multiple_ids = {n: refs for n, refs in multiple_ids.items() if len(refs) > 1}
    review = {}
    for name, row in REG['review'].items():
        refs = row['evidence']
        first = read(refs[0])
        require(name.casefold() in first.casefold(), name)
        group = row['group']
        ref = refs[0]
        if group == 'Fleet record':
            mission_data = json.loads(first)['current_mission']
            require(mission_data['status'] == 'SCHEDULED' and
                    any(name in a['name'] for a in mission_data['crew_assigned']), name)
            date, kind = mission_data['launch_window'][:10], 'scheduled training only'
        elif group == 'HR profile':
            ref = OLD+'aurora_new_11_9/05_INTEGRATION/Advanced_HR/aurora_hr_module_config.json'
            date, kind = '2025-11-11', 'HR team with Helena Vu • institutional affiliation unresolved'
        elif group == 'Research profile':
            date, kind = '2025-11-11', 'research lineup with Tobias Qin • location unknown'
            require('Tobias Qin' in first, name)
        elif group == 'Dossier variant':
            ref = refs[1]
            date, kind = '2025-11-09', 'technical register • reconcile versioned post'
        elif name == 'Rheia Solari':
            date, kind = '2025-04-13', 'engineering index • Aetherlace • human status unresolved'
        elif group == 'Archive only':
            date, kind = None, 'undated narrative team export • noncanonical'
        elif name == 'Henrik Sorensen':
            ref = BANK+'docs/archive/fleet/ORS-04_PIONEER_TECHNICAL.md'
            date, kind = '2025-11-09', 'Pioneer attribution only'
        elif name == 'Evelyn Sorensen':
            date, kind = '2025-11-09', 'Lacewing attribution only'
        elif name == 'Karl Sorensen':
            date, kind = None, 'quarantined collaborator reference'
        elif name == 'Agent Naomi':
            date, kind = DAY, 'Lacewing mission reference • no human identity join'
        else:
            raise ValueError(name)
        src = read(ref)
        require(name.casefold() in src.casefold() and (date is None or date in src), name)
        review[name] = dict(role=row['role'], context=kind, source=ref, source_or_schedule_date=date,
                            original=refs, disposition=row['note'], station_presence=None, residence=None)
        if group == 'Dossier variant':
            post = row['role'].split()[0]
            require(any(post in line and name in line for line in src.splitlines()), name)
            review[name]['other_roster_label_at_post'] = post_names.get(post)
    return dict(multiple_ids=multiple_ids, document_date=DAY, active=active, manifest=dict(total=total, humans=humans, systems=systems),
                status=status, status_sum=sum(status.values()), mission_detail=mission, trainees=trainees,
                mission_detail_sum=sum(mission.values())+trainees, location=loc, location_sum=sum(loc.values()),
                department_sum=sum(departments.values()), clearance_level_sum=sum(v for k,v in levels.items()
                                                                               if k.startswith('L')),
                manifest_mentions=mentions, review=review, historical_humans_aboard=None,
                current_occupancy=None, missing_identity_count=None, sources=REG['sources'], sha256=hashes)


if __name__ == '__main__':
    RESULT.write_text(json.dumps(audit(), ensure_ascii=False, indent=2, sort_keys=True)+'\n')
