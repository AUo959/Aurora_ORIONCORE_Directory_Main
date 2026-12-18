from pathlib import Path
import runpy
import json
import unittest

W = runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__CAUSAL_INQUIRY__v1.0__2026-12-17.py'))
data = W['study']()
late = data['late']['local']


class Inquiry(unittest.TestCase):
    def test_reproduction(self):
        self.assertEqual(json.loads(W['OUT'].read_text()), data)
        self.assertEqual(W['VIEW'].read_text(), W['render'](data)+'\n')

    def test_timing(self):
        self.assertEqual(late['dated']['first_clear'], 2)
        self.assertEqual(late['dated']['revised'], dict(equipment=False, volume=None, frequency=None))
        self.assertEqual(late['dated']['tally'], 'pending')
        self.assertEqual(late['summary']['tally'], 'advance')

    def test_no_disclosure(self):
        for mode in ('summary','delayed'):
            r = W['inquiry'](24, 0, late['summary']['initial'], mode, lambda: self.fail('dates read'))
            self.assertEqual(r['tally'], 'advance')
            self.assertNotIn('first_clear',r)

    def test_identical_totals_different_dates(self):
        r = W['inquiry'](24, 0, late['summary']['initial'], 'dated', lambda:(0,0,24,0,0,0))
        self.assertEqual(r['finding'],'timing compatible only')
        self.assertEqual(r['tally'],'advance')

    def test_no_claim(self):
        for k in ('silent','mixed','prompt'):
            self.assertFalse(data[k]['local']['dated']['request'])

    def test_control_isolation(self):
        rows = json.loads(W['V']['OUT'].read_text())['late']['Trial']['periods'][:6]
        for r in rows:
            r['unchanged'] = 999
        self.assertEqual(W['local_review'](rows,'dated'), late['dated'])
        with self.assertRaises(ValueError):
            W['local_review'](rows[::-1], 'dated')

    def test_separate_objective(self):
        self.assertEqual(late['dated']['throughput'],dict(before=18,during=24,investigate=True))
        paths = data['late']['observer']
        self.assertEqual(paths['expired']['volume'],paths['renewed']['volume'])
        self.assertEqual(paths['renewed']['ashore']-paths['expired']['ashore'],12)

    def test_replay(self):
        prior = json.loads(W['V']['OUT'].read_text())
        for k,r in data.items():
            path = 'renewed' if r['local']['summary']['tally']=='advance' else 'expired'
            for name,value in prior[k]['Trial']['totals'].items():
                self.assertEqual(r['observer'][path][name],value)


if __name__ == '__main__':
    unittest.main()
