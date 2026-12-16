"""Regression tests for the offline Observatory relief study."""
import json
from pathlib import Path
import runpy
import unittest

ROOT = Path(__file__).resolve().parents[1]
app = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__WATCH_RELIEF__v1.0__2026-12-15.py'))
data = json.loads(app['RESULT'].read_text())
trial = app['trial']
ready = dict(hub=True, collar=True, early=325, overlap=True, accept=True, release=True)


class Relief(unittest.TestCase):
    def test_replay(self):
        self.assertEqual(app['study'](), data)
        self.assertEqual(data['profiles'], 42)
        self.assertEqual(app['CLOCK']['shifts']['Delta']['work'][1]*60, app['DUE'])
        self.assertIsNone(data['verified_bridge_relief'])

    def test_interface_limits(self):
        for opts, reason in [({'hub': False}, 'hub unverified'),
                             ({'collar': False}, 'collar unverified'),
                             ({'closed': ('port', 'starboard')}, 'both approaches closed')]:
            row = trial(**dict(ready, **opts))
            self.assertEqual(row['result'], reason)
            self.assertNotIn('arrive', row['events'])
            self.assertIsNone(row['transfer'])
        self.assertEqual(trial(**ready, closed=('starboard',)), trial(**ready))

    def test_transfer(self):
        x = trial(**ready)
        self.assertEqual(x['events']['arrive'], 344)
        self.assertEqual(x['transfer'], 360)
        self.assertEqual(x['responsibility_at_due'], 'Alpha')
        self.assertEqual(x['events']['back_on_ring'], 367)
        self.assertEqual(data['brief_minutes'], 15)

    def test_delay(self):
        for change in [dict(queue=8), dict(encounter=5), dict(meal=20), dict(extra=5)]:
            x = trial(**ready, **change)
            self.assertFalse(x['outgoing_released'])
            self.assertEqual(x['uncovered_from'], 360)
        late = trial(**ready, queue=8, extension=7)
        self.assertEqual(late['responsibility_at_due'], 'Delta')
        self.assertEqual(late['transfer'], 367)
        self.assertIsNone(trial(**ready, queue=8, extension=6)['transfer'])

    def test_consent(self):
        for change in [dict(approved=False), dict(accept=None), dict(accept=False),
                       dict(release=None), dict(release=False), dict(overlap=False)]:
            result = trial(**dict(ready, **change))
            self.assertIsNone(result['transfer'])
            self.assertNotIn('depart_post', result['events'])

    def test_session(self):
        private = []
        def choose(t, sector):
            private.append(('synthetic', app['private_options'](t, sector)['breakfast']))
        self.assertEqual(trial(**ready, session=choose), trial(**ready))
        trial(**dict(ready, accept=None), session=choose)
        self.assertEqual(private, [('synthetic', 369)])
        self.assertNotIn('breakfast', app['private_options'](480, 4))
        self.assertNotIn('synthetic', str(data))

    def test_meals(self):
        self.assertEqual(trial()['events']['meal_start'], 360)
        self.assertEqual(data['extension_min_max']['360/0'], [34,34])
        self.assertEqual(data['on_time_by_open_and_delay']['325/0'], 112)
        self.assertEqual(data['on_time_by_open_and_delay']['330/0'], 0)

    def test_combined_delays(self):
        self.assertEqual(data["combined_counts"], {"15": 72, "16": 112, "20": 112})

    def test_bounds(self):
        for opts in [dict(sector=0), dict(bay=15), dict(queue=-1), dict(early=270)]:
            with self.assertRaises(ValueError):
                trial(**opts)


if __name__ == '__main__':
    unittest.main()
