import json
import runpy
import unittest
from pathlib import Path

from orion_design_replay import difference

J = runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__OPTICAL_JUNCTION__v1.0__2026-12-24.py'))


class Junction(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d = J['study']()

    def test_saved(self):
        self.assertEqual(difference(json.loads(json.dumps(self.d)),json.loads(J['OUT'].read_text())),'')
        page = J['VIEW'].read_text()
        shown = json.loads(page.split('/*DATA*/')[1].split('/*END*/')[0])['modes']
        self.assertEqual(difference(json.loads(json.dumps(self.d['modes'])),shown),'')

    def test_corner(self):
        m = self.d['modes']
        self.assertEqual(self.d['samples'],52920)
        self.assertEqual(m['round']['intact']['partial'],10)
        self.assertEqual(m['round']['intact']['centre_miss'],2)
        self.assertEqual(self.d['dense']['partial'],10)
        for name in ('square','cap'):
            self.assertEqual(m[name]['holes'],0)
            self.assertEqual(m[name]['removed']['frames'],180)

    def test_backup(self):
        missed = [v['missed'] for v in self.d['backup_extent'].values()]
        self.assertEqual(missed,sorted(missed,reverse=True))
        self.assertGreater(missed[0],0)
        self.assertEqual(missed[-1],0)
        self.assertEqual(self.d['cones']['55']['missed'],52920)
        self.assertEqual(self.d['cones']['60']['missed'],0)

    def test_floor(self):
        n = [r[1] for r in self.d['floor']]
        self.assertEqual(n,sorted(n,reverse=True))
        self.assertEqual((n[0],n[169],n[-1]),(98,40,0))


if __name__=='__main__':
    unittest.main()
