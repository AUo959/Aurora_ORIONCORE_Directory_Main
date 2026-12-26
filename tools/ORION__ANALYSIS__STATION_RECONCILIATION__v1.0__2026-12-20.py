"""10A. Read-only L1 week reconciliation on the 9Z stack."""
import json
import math
import runpy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'catalog/ORION__RESULTS__STATION_RECONCILIATION__v1.0__2026-12-20.json'


def source(kind, name, date):
    folder, tag, ext = ('tools','ANALYSIS','py') if kind=='code' else ('catalog','RESULTS','json')
    path = ROOT/f'{folder}/ORION__{tag}__{name}__v1.0__2026-12-{date}.{ext}'
    return runpy.run_path(str(path)) if kind=='code' else json.loads(path.read_text())


N = source('code','OBSERVATORY_CYCLE',17)
F = N['F']
Z = source('code','WHEEL_ENDURANCE',20)


def probe(traffic, checked=True, ack=True):
    # Charge only the increment over one dedicated trip. Keep 8B door allowance.
    held = bool(traffic['held'] or traffic['waiting'])
    delay = 0 if held else math.ceil(max(0,traffic['worst']-240)/60)
    r = N['example'](delay=delay, method='fallback', checked=checked,
                     accept=ack, collar=not held, floor=False)
    return dict(extra_min=None if held else delay,transfer=r['transfer'],
                observed=r['minutes'].get('observed',0),complete=r['review_complete'],
                extension=r['outgoing_extra'])


def study():
    traffic = source('data','MERIDIAN_TRAFFIC',17)
    agenda = source('data','RESEARCH_WEEK',17)['weeks']['protected']['agenda']
    names = {p['name']:p['entity_id'] for p in N['M']['roster']()}
    week = F['week']()
    plans = list(F['roster'](N['H']['XO'],True,False))
    for day,item,(plan,off) in zip(week['days'],agenda,plans,strict=True):
        assert day['day']==item['day']
        person = names[item['proposer']]
        shift = dict(plan['slots']).get(person)
        hours = N['C']['SHIFTS'][shift]['work'] if shift else []
        day.update(program=item['program'],proposer=item['proposer'],hour=item['hour'],
                   shift=shift,on_leave=person in off,
                   duty_slack_min=60*(hours[1]-item['hour']-2) if hours else None,
                   fits=bool(hours and hours[0]<=item['hour']<=hours[1]-2))
    scenarios = {}
    for label,row in traffic.items():
        scenarios[label] = [probe(row['Dedicated'],checked) for checked in (True,False)]
    thermal = {}
    for label,kw in [('steady',{}),('interruptions',dict(fault='repeat',duration=30))]:
        r = Z['run'](hours=168,**kw)
        trace = r.pop('turn_K')
        r['daily_peak_sample_K'] = [max(trace[i:i+2880]) for i in range(0,len(trace),2880)]
        r['last_K'] = trace[-1]
        thermal[label] = r
    env = source('data','ENVIRONMENTAL_CONTINUITY',19)
    wheel = {str(r['load'][0]):r['zones']['Wheel']['headroom'] for r in env['rows']
             if r['rating']==60 and sum(r['load'])==102 and not r['feed'] and r['fault']=='W0'}
    geo = source('data','INTEGRATED_ORION',19)
    return dict(week=week,disrupted=F['week'](absence=True,faults=True),
                traffic=scenarios,no_ack=probe(traffic['Watch exchange']['Dedicated'],ack=None),
                thermal=thermal,wheel_spare=wheel,
                linked=[g['reachable'] for g in (geo['closures']['0'],geo['blocked'],geo['both'])])


if __name__=='__main__':
    OUT.write_text(json.dumps(study(),indent=2)+'\n')
