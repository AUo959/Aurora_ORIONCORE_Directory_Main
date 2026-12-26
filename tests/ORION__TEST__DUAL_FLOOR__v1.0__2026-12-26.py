import json
import runpy
import unittest
from pathlib import Path

P = runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__DUAL_FLOOR__v1.0__2026-12-26.py'))


class Floor(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d = P['study']()

    def test_replay(self):
        self.assertEqual(self.d,json.loads(P['OUT'].read_text()))

    def test_bounds(self):
        r = self.d['runs']
        self.assertEqual([x['wrong'] for x in r[:3]],[0]*3)
        self.assertEqual(r[0]['tests'],6945)
        self.assertGreater(r[3]['false_clear'],0)
        self.assertEqual(self.d['changes'],784)

    def test_clearance(self):
        self.assertEqual(self.d['bridge']['surface'],'floor')
        self.assertGreater(self.d['underside_m']['22'],3.8)
        self.assertEqual(self.d['plates'][1]['kg_m2'],50)

    def test_cost(self):
        for row in self.d['limits'][:3]:
            self.assertAlmostEqual(P['load'](row['max_fraction'],row['control'])['station_MW'],18)
        self.assertFalse(P['load'](0,25)['fits'])
        self.assertEqual(P['load'](0)['floor_W_m2'],16)
        self.assertEqual([r['fits'] for r in self.d['combined'][:4]],[True,True,False,False])

    def test_service(self):
        f = P['service']
        self.assertEqual(f(True,True,True,True,True),'exchange_review')
        for k in range(5):
            flags = [True]*5
            flags[k] = None
            self.assertEqual(f(*flags),'hold' if k<3 else 'close_area')

    def test_channels(self):
        self.assertEqual([z['source_ok'] for z in self.d['zones']],[False,True])
        self.assertTrue(self.d['far']['aperture_ok'])
        self.assertEqual(self.d['interference'][-1]['relative_error'],1)


if __name__=='__main__':
    unittest.main()
