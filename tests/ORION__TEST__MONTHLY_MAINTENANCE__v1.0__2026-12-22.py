import json
import runpy
import unittest
from pathlib import Path

M = runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__MONTHLY_MAINTENANCE__v1.0__2026-12-22.py'))


class Month(unittest.TestCase):
    def test_snapshot(self):
        self.assertEqual(M['study'](),json.loads(M['OUT'].read_text()))

    def test_inventory(self):
        for args in M['CASES'].values():
            r = M['month'](**args)
            for k,(_,busy,charging,waiting,ready) in enumerate(r['inventory']):
                units = [i for j in r['jobs'] if 'start' in j and
                         j['start']<=k<j['start']+j['length'] for i in j['units']]
                self.assertEqual(len(units),busy)
                self.assertEqual(len(set(units)),busy)
                self.assertGreaterEqual(ready,0)
                if not args.get('breach'):
                    self.assertGreaterEqual(ready,args.get('reserve',12))

    def test_service(self):
        r = M['month'](split=True)
        self.assertEqual(r['open'],{})
        ids = [j['units'][0] for j in r['jobs'] if j['kind']=='Gamma inspection']
        self.assertEqual(sorted(ids),list(range(18)))
        self.assertEqual(r['demand'],[272,480,468])

    def test_reserve(self):
        self.assertEqual(M['month']()['open'],{'hull cycle':1})
        self.assertEqual(M['month'](n=30,breach=True)['below_reserve_h'],4)
        self.assertEqual(M['month'](reserve=0)['min_ready'],0)

    def test_access(self):
        self.assertEqual(M['month'](access=False)['allocated'][2],0)
        self.assertLess(M['month'](pads=0)['scheduled'],M['month']()['scheduled'])


if __name__=='__main__':
    unittest.main()
