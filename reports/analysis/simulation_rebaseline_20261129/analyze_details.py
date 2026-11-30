"""Extract censored survivability and boarding/fire coordination observations."""
import collections
import gzip
import json
import os
from pathlib import Path
import statistics

OUT = Path(os.environ['GUMAS_CAMPAIGN_OUT'])
reports = []
for path in sorted(OUT.glob('*/summary.json')):
    folder = path.parent
    inputs = json.loads((folder/'inputs.json').read_text())
    vessels = {v['ship_id']: v for v in inputs['initial_state']['vessels']}
    first_hit, first_out = {}, {}
    fired = hits = thermal = resource = regen = 0
    friendly_fire_during_insertion = []
    peak_focus = 0
    with gzip.open(folder/'trace.ndjson.gz', 'rt') as stream:
        for line in stream:
            row = json.loads(line)
            focus = collections.Counter()
            boarding_targets = {(vessels[op['source_ship_id']]['side_id'], op['target_ship_id'])
                for op in row['boarding'].get('in_flight', [])
                if row['elapsed_ms'] > op['launch_elapsed_ms']}
            for event in row['weapon_events']:
                thermal += event['rejection_reason'] == 'thermal_limit'
                resource += event['rejection_reason'] == 'insufficient_resources'
                if not event['fired']:
                    continue
                fired += 1
                target = event['target_ship_id']
                focus[target] += 1
                delivered = int(event['delivered_effect_milliunits'] or 0)
                if event['hit'] and delivered > 0:
                    hits += 1
                    first_hit.setdefault(target, row['elapsed_ms'])
                pair = (vessels[event['shooter_ship_id']]['side_id'], target)
                if pair in boarding_targets:
                    friendly_fire_during_insertion.append(dict(event, elapsed_ms=row['elapsed_ms']))
            peak_focus = max([peak_focus] + list(focus.values()))
            regen += sum(x['regenerated_milliunits'] for x in row['shield_regeneration'])
            for vessel in row['vessel_layers']:
                if vessel['disposition'] in ('destroyed', 'disabled'):
                    first_out.setdefault(vessel['ship_id'], row['elapsed_ms'])
    subject_rows = []
    for ship_id, vessel in sorted(vessels.items()):
        hit = first_hit.get(ship_id)
        lost = first_out.get(ship_id)
        subject_rows.append({'ship_id': ship_id, 'class_id': vessel['canonrec_class_id'],
            'role': vessel['role'], 'first_delivered_hit_ms': hit, 'first_out_of_action_ms': lost,
            'seconds_hit_to_out': (lost-hit)/1000 if hit is not None and lost is not None else None,
            'right_censored_at_termination': hit is not None and lost is None})
    observed = [x['seconds_hit_to_out'] for x in subject_rows if x['seconds_hit_to_out'] is not None]
    reports.append({'case': folder.name, 'ships': subject_rows,
        'median_seconds_hit_to_out_among_out_of_action': statistics.median(observed) if observed else None,
        'observed_out_of_action_count': len(observed),
        'hit_but_surviving_count': sum(x['right_censored_at_termination'] for x in subject_rows),
        'fired_salvos': fired, 'delivered_hits': hits, 'thermal_rejections': thermal,
        'resource_rejections': resource, 'peak_simultaneous_firing_shooters_per_target': peak_focus,
        'regenerated_shield_milliunits': regen,
        'friendly_fired_salvos_at_boarding_objective_after_launch': len(friendly_fire_during_insertion),
        'friendly_fire_during_insertion': friendly_fire_during_insertion})
result = {'classification': 'exploratory_non_canon',
    'definition_first_hit': 'first fired attempt with hit=true and delivered_effect_milliunits>0',
    'definition_out': 'first destroyed or disabled disposition',
    'median_limitation': 'conditional on going out of action; surviving hit ships are explicitly right-censored',
    'boarding_fire_definition': 'same-side fired salvos at an in-flight friendly boarding target on a strictly later elapsed step than launch',
    'cases': reports}
(OUT/'survivability_details.json').write_text(json.dumps(result, indent=2, sort_keys=True)+'\n')
for case in reports:
    print(case['case'], 'median_s', case['median_seconds_hit_to_out_among_out_of_action'],
        'observed', case['observed_out_of_action_count'],
        'boarding_objective_salvos', case['friendly_fired_salvos_at_boarding_objective_after_launch'])
