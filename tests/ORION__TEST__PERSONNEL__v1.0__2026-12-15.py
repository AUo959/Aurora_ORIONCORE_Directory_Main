import json
import os
from pathlib import Path
import runpy
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
CANON = Path(os.getenv('CANONREC', ROOT.parent/'canon'))
BANK = Path(os.getenv('CLOUDBANK', ROOT.parent/'aurora-cloudbank-symbolic'))
sys.dont_write_bytecode = True
sys.path.insert(0, str(BANK/'simulation'))
app = runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__PERSONNEL__v1.0__2026-12-15.py'))
reg = app['REG']
people = reg['people']
lookup = app['identity']
snap = app['snapshot']
key = lookup('Amelia Rivers')
facts = [(key, x, y, 300, 420, 'fixture') for x, y in
         [('assignment', 'station'), ('presence', 'aboard'), ('duty', 'on'),
          ('authorization', 'approved/post')]]


class Directory(unittest.TestCase):
    def test_accounting(self):
        self.assertEqual((len(people), len(reg['review']), len(reg['systems'])), (42, 29, 7))
        self.assertEqual({p['name'] for p in people.values() if not p['in_8a']},
                         {'Amelia Rivers', 'Lt. Nakamura', 'Lt. Hassan', 'Chief Thomson',
                          'Mira Chen', 'Samantha Gray', 'Ren Takahashi'})
        for k, p in people.items():
            self.assertEqual(lookup(p['name']), k)
            self.assertIn(k, p['evidence'][0])

    def test_keys(self):
        self.assertEqual(lookup('Dante Valen'), lookup('Dante Kyros'))
        self.assertEqual(lookup('Keira Loomis'), lookup('Keira Halden'))
        for q in [*reg['review'], *reg['systems'], *reg['systems'].values(), 'SIM_001', 'Hassan']:
            self.assertIsNone(lookup(q))
            with self.assertRaises(ValueError):
                snap(1, [(q, 'presence', 'aboard', 0, 2, 'fixture')])

    def test_intervals(self):
        self.assertTrue(all(not any(v.values()) for v in snap(0).values()))
        travel = facts + [(key, 'presence', 'in_transit', 420, 460, 'flight')]
        self.assertEqual(snap(419, travel)[key]['presence'], 'aboard')
        self.assertEqual(snap(420, travel)[key]['presence'], 'in_transit')
        self.assertIsNone(snap(460, travel)[key]['presence'])
        self.assertEqual(snap(350, travel), snap(350, facts))
        with self.assertRaises(ValueError):
            snap(350, facts + [(key, 'presence', 'away', 330, 355, 'flight')])

    def test_private(self):
        with self.assertRaises(ValueError):
            snap(0, [(key, 'conversation', 'synthetic private text', 0, 1, 'x')])
        self.assertNotIn('synthetic', json.dumps(snap(0, [(key, 'residence', 'resident',
                                                          0, 1, 'synthetic')])))

    @unittest.skipUnless((CANON/'canon/L1/characters').exists() and (BANK/'simulation').exists(),
                         'set CANONREC and CLOUDBANK to pinned checkouts')
    def test_sources(self):
        from urllib.parse import unquote
        repos = {'CanonRec': CANON, 'aurora-cloudbank-symbolic': BANK,
                 'Aurora_ORIONCORE_Directory_Main': ROOT}
        self.assertEqual(len(app['roster'](CANON)), 42)
        for p in [*people.values(), *reg['review'].values(), dict(evidence=[reg['system_source']])]:
            for ref in p['evidence']:
                repo, path = ref.split('/', 1)
                self.assertTrue((repos[repo]/unquote(path.split('#')[0])).is_file(), ref)

    @unittest.skipUnless((BANK/'simulation').exists(), 'set CLOUDBANK')
    def test_watch(self):
        from l1_staffing import PersonnelRecord, StaffingRunState, StaffingSeatRecord
        r = PersonnelRecord('test', 'active', 'dept', 'role', 'post', [], 'on_shift', 'normal', 'fixture')
        s = StaffingSeatRecord('post', 'dept', 'role', 'active', 'fixture')
        staff = StaffingRunState(personnel={'test': r}, seats={'post': s})
        def run(inputs, post='post'):
            return app['candidates']([dict(entity_id=key, private='synthetic')], 360,
                                     inputs, staff, {'test': key}, post)
        self.assertEqual(run(facts)[0]['name'], 'Amelia Rivers')
        self.assertNotIn('synthetic', str(run(facts)))
        self.assertFalse(run(facts, 'other'))
        self.assertFalse(run(facts[:-1]+[(key, 'authorization', 'approved/other', 300, 420, 'fixture')]))
        for i in range(4):
            self.assertFalse(run(facts[:i]+facts[i+1:]))
        for field, value in [('residence', 'remote'), ('residence', 'historical')]:
            self.assertFalse(run(facts+[(key, field, value, 300, 420, 'fixture')]))
        r.shift_status = 'assignment_pending'
        self.assertFalse(run(facts))
        r.shift_status = 'on_shift'
        r.employment_status = 'off_station'
        self.assertFalse(run(facts))


if __name__ == '__main__':
    unittest.main()
