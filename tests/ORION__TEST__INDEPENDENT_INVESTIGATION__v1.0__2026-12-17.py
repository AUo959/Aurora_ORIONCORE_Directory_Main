import json
import runpy
import unittest
from pathlib import Path
from unittest.mock import patch

X = runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__INDEPENDENT_INVESTIGATION__v1.0__2026-12-17.py'))
data = X['study']()
late = data['late']['cases']
rows = json.loads(X['W']['V']['OUT'].read_text())['late']['Trial']['periods'][:6]


class Investigations(unittest.TestCase):
    def test_archive(self):
        self.assertEqual(json.loads(X['OUT'].read_text()), data)
        self.assertEqual(X['VIEW'].read_text(), X['render'](data)+'\n')

    def test_unchanged_first_motion(self):
        previous = json.loads(X['W']['OUT'].read_text())
        for k,r in data.items():
            expected = previous[k]['local']['dated'].copy()
            expected.pop('throughput')
            for case in r['cases'].values():
                self.assertEqual(case['original'],expected)
            self.assertEqual(r['cases']['No second motion']['path'],r['baseline'])

    def test_no_observer_or_passenger_hint(self):
        with patch.dict(X['W'],observer=None,local_review=None,throughput=None):
            self.assertEqual(X['local'](rows),late['Open hearing'])
        with self.assertRaises(ValueError):
            X['local'](rows+[dict(day=7)])

    def test_no_increase(self):
        synthetic = [dict(r,ashore=6*r['day']) for r in rows]
        self.assertEqual(X['local'](synthetic)['motion']['state'],'no motion')

    def test_access(self):
        stripped = [{k:v for k,v in row.items() if k!='ashore'} for row in rows]
        self.assertEqual(X['local'](stripped,denied=('transport',)),late['Restricted register'])

    def test_deadline(self):
        for name,status in [('Slow relay','late'),('Duty surge','unsent'),
                            ('No analyst','no expertise'),('Restricted register','access denied')]:
            self.assertEqual(late[name]['desks']['transport']['status'],status)
            self.assertEqual(late[name]['path'],'expired')
        self.assertEqual(late['Slow relay']['desks']['transport']['arrival'],5)

    def test_capacity(self):
        for case in late.values():
            for desk in case['desks'].values():
                self.assertLessEqual(desk['work']+desk['duty'],4)
            self.assertEqual(case['desks']['scrutiny']['status'],'no construction charge found')

    def test_dissent(self):
        case = late['Open hearing']
        self.assertEqual(case['motion']['votes'],dict(trade=False, volume=True, frequency=True))
        self.assertEqual(case['path'],'renewed')
        self.assertEqual(case['original']['tally'],'pending')

    def test_protection(self):
        self.assertEqual(late['Missing safeguard']['motion']['state'],'safeguard missing')
        for k in ('mixed','silent'):
            self.assertEqual(data[k]['cases']['Open hearing']['motion']['state'],'safeguard failed')

    def test_physical_result(self):
        paths = data['late']['observer']
        self.assertEqual(paths['renewed']['ashore']-paths['expired']['ashore'],12)
        self.assertEqual(paths['renewed']['volume'],paths['expired']['volume'])


if __name__ == '__main__':
    unittest.main()
