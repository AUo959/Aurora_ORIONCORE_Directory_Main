"""8A.4 • paired industrial histories. No calendar conversion or actor writes."""
from datetime import date
import hashlib
import json
import os
from pathlib import Path
import random
import runpy

ROOT = Path(__file__).resolve().parents[1]
BANK = Path(os.getenv('CLOUDBANK', ROOT.parent/'aurora-cloudbank-symbolic'))
P5 = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__TEMPORAL_RECONSTRUCTION__v1.0__2026-12-12.py'))
C = P5['CONFIG']
RESULT = ROOT/'catalog/ORION__RESULTS__INSTITUTIONAL_DEVELOPMENT__v1.0__2026-12-15.json'
HIST = json.loads((ROOT/'catalog/ORION__RESULTS__INSTITUTIONAL_HISTORY__v1.0__2026-12-15.json').read_text())
STATION = json.loads((ROOT/'catalog/ORION__RESULTS__STATION_SYNTHESIS__v1.0__2026-12-15.json').read_text())


def sequence():
    craft = json.loads((BANK/'simulation/fleet/ORS-03_ARCHIMEDES.json').read_text())['symbolic_historical']
    entries = [craft['first_mission'], *[x for values in craft.values() if isinstance(values, list)
                                         for x in values if isinstance(x, str)]]
    milestones = {}
    for marker in ('Module Bay Alpha', 'Solar array expansion', 'Constancy docking port'):
        row, = [x for x in entries if marker in x]
        milestones[marker] = date.fromisoformat(row[:10]).isoformat()
    assert milestones['Module Bay Alpha'] == next(e['date'] for e in HIST['fleet_milestones']
        if e['vessel'] == 'ORS-03_ARCHIMEDES' and e['kind'] == 'first_mission')
    return milestones


def samples(n, seed):
    path = BANK/'tools/simulation_engine/monte_carlo_risk_simulator.py'
    if hashlib.sha256(path.read_bytes()).hexdigest() != '76d40d9d8b3b3620ff00307a8eaea21688c5e1e410759f9d381dc33fa1223939':
        raise ValueError('CloudBank engine changed')
    eng = runpy.run_path(str(path))
    params = [eng['SimulationParameter'](name, eng['DistributionType'].UNIFORM,
              dict(low=lo, high=hi)) for name, (lo, hi) in C['ranges'].items()]
    draws = []

    def capture(p):
        draws.append(dict(p))
        return P5['timeline'](p, 6000, False)[0]

    state = random.getstate()
    try:
        sim = eng['MonteCarloRiskSimulator']()
        sim.register_scenario(eng['RiskScenario']('paired', params, capture))
        sim.run_simulation('paired', n, seed)
    finally:
        random.setstate(state)
    return draws


def path(p, rate, policy, fraction, segment_months=78):
    if segment_months < 0 or not 0 < fraction <= 1 or policy not in ('parallel', 'hold_build', 'late_yard'):
        raise ValueError('invalid development assumption')
    start = C['start']
    yard = (C['reflex'] if policy == 'late_yard' else start) + p['authorization_years'] + p['yard_years']
    build = max(yard, C['reflex']) if policy == 'hold_build' else yard
    # Late yard delays authorization and yard only. Other gates retain 5C clocks.
    duration = max(C['target_t']/p['assembly_t_per_year'], C['target_t']/(rate*p['retention']))
    services = max(start+p['power_and_cooling_years'], start+p['crew_and_return_years'])
    compute = C['reflex']+p['compute_after_reflex_years']
    shell = build+duration
    ready = max(shell, services, compute)+p['commission_years']
    possible = max(services, build+fraction*duration, build+segment_months/12)
    return ready, possible, shell


def stats(values):
    ordered = sorted(values)
    return [round(ordered[int(q*len(values))], 2) for q in (.1, .5, .9)]


def study(n=10000, seed=42):
    events = sequence()
    six = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__INTEGRATED_DEVELOPMENT__v1.0__2026-12-12.py'))
    relief = {tour: dict(zip(('peak_due','peak_queue','end_queue'), six['calendar'](tour)))
              for tour in six['TOURS']}
    for craft, person in [('ORS-03_ARCHIMEDES','Carmen Rivas'), ('ORS-05_LACEWING','Naomi Vell')]:
        record = json.loads((BANK/'simulation/fleet'/(craft+'.json')).read_text())
        assert person in record['symbolic_historical']['motto_origin']
    end = date.fromisoformat('2025-11-18')
    days = (end-date.fromisoformat(events['Module Bay Alpha'])).days
    draws = samples(n, seed)
    cases = []
    for rate in C['gross_t_per_year']:
        base = [P5['timeline'](p, rate, False)[0] for p in draws]
        for policy in ('parallel','hold_build','late_yard'):
            results = [path(p, rate, policy, .5) for p in draws]
            years = [x[0] for x in results]
            if policy != 'late_yard':
                assert all(abs(y-P5['timeline'](p, rate, policy == 'hold_build')[0]) < 1e-8
                           for p, y in zip(draws, years))
            extra = [y-b for y,b in zip(years,base)]
            windows = {}
            for fraction in (.25, .5, .75, 1):
                windows[str(fraction)] = stats([max(0, shell-possible) for _,possible,shell in
                                               (path(p, rate, policy, fraction) for p in draws)])
            disrupted = [max(0,shell-possible) for _,possible,shell in
                         (path(p,rate,policy,.5,86) for p in draws)]
            cases.append(dict(rate=rate, policy=policy, readiness_year=stats(years),
                              delay_years=stats(extra), delayed=sum(x>1e-8 for x in extra),
                              enabling_year_half=stats([x[1] for x in results]),
                              disrupted_window_half=stats(disrupted), build_years_after_enabling=windows))
    # Optimistic mass-only bound. Zero commissioning time, unlimited prepositioned parts.
    cap = C['ranges']['assembly_t_per_year'][1]
    limits = {str(rate): round(C['target_t']-min(rate,cap)*days/365.25, 1)
              for rate in C['gross_t_per_year']}
    return dict(relief=relief, seed=seed, paired_draws=n, cases=cases, source_events=events,
                snapshot=str(end), days=days, minimum_prior_t_without_stock=limits,
                minimum_prior_assembled_t=round(C['target_t']-cap*days/365.25, 1),
                radiator_cases=[dict(pairs=x['pairs'], views=x['views'], surface_W_m2=x['surface_W_m2'], passes=x['passes']) for x in STATION['power']],
                gap_days={k:max(0,v['first_receipt']-v['first_food_gap']) if v['first_food_gap'] else 0
                          for k,v in STATION['receipt'].items()},
                supply_cases_with_deficit=sum(x['gap_t']>0 for x in STATION['supply']),
                unverified_mass_t=round(STATION['mass']['gap_to_early_t'],1),
                permanent_residence_date=None, observatory_opening_date=None)


if __name__ == '__main__':
    RESULT.write_text(json.dumps(study(), indent=2, sort_keys=True)+'\n')
