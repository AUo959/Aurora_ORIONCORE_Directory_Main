import json
import runpy
import unittest
from pathlib import Path

M = runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__ROTATING_UTILITIES__v1.0__2026-12-19.py'))
case = M['case']


class Wheel(unittest.TestCase):
    def test_clearance(self):
        g = M['geometry']()
        self.assertAlmostEqual(g['period_s'],30)
        self.assertAlmostEqual(g['radial_gap_m'],.8)
        self.assertAlmostEqual(g['table_gap_m'],.6)

    def test_single_path(self):
        for side in ('A offline','B offline'):
            x = case(500,side)
            self.assertTrue(x['integrated_fit'])
            self.assertEqual(x['links'],1)
            self.assertAlmostEqual((500+x['loss_kW'])*.96,500)
            self.assertEqual(case(1000,side)['missing_kW'],400)

    def test_data(self):
        x = case(500,'Both data links lost')
        self.assertEqual(x['missing_kW'],0)
        self.assertEqual(x['freight'],'ineligible')
        self.assertFalse(x['integrated_fit'])

    def test_common(self):
        for f in ('Both feeds lost','Bearing fault'):
            x = case(500,f)
            self.assertAlmostEqual(x['storage_2h_kWh']*.8*.9,1000)
            self.assertFalse(x['transfer_eligible'])
        self.assertFalse(case(250,'Cooling header lost')['integrated_fit'])

    def test_radiator(self):
        x = case(500,'Normal')
        y = case(500,'Half radiator lost')
        self.assertAlmostEqual(x['area_m2'],2*y['area_m2'])
        self.assertLess(y['margin_kW'],0)
        self.assertTrue(case(250,'A and half radiator')['integrated_fit'])
        self.assertLess(case(500,'Normal',absorbed=180)['margin_kW'],0)
        self.assertIsNone(case(500,'Normal',absorbed=500)['required_m2'])

    def test_budget(self):
        self.assertFalse(case(1000,'Normal',320,.90)['integrated_fit'])
        self.assertEqual(case(500,'W0 room lost')['wheel_spare'],0)
        with self.assertRaises(ValueError):
            case(500,'Normal',efficiency=0)

    def test_snapshot(self):
        data = M['study']()
        self.assertEqual(len(data['cases']),540)
        self.assertEqual(json.loads(M['OUT'].read_text()),data)
        self.assertEqual(M['VIEW'].read_text(),M['render'](data))


if __name__ == '__main__':
    unittest.main()
