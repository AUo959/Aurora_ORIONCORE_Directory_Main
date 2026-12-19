import json
from pathlib import Path
import runpy
import unittest

N = runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__ATMOSPHERE_BUDGET__v1.0__2026-12-18.py'))
D = N['study']()


class Atmosphere(unittest.TestCase):
    def test_inventory(self):
        dry = N['inventory'](rh=0)
        self.assertAlmostEqual(dry['dry_kg']/1000,N['V']['air']()['tonnes'])
        wet = N['inventory']()
        self.assertLess(wet['dry_kg']+wet['vapour_kg'],dry['dry_kg'])
        self.assertAlmostEqual(N['inventory'](.8)['oxygen_kg'],wet['oxygen_kg']*.8)
        self.assertLess(wet['floor_Pa'],N['V']['air']()['floor_Pa'])
        self.assertAlmostEqual(wet['dew_C'],9.515,places=2)

    def test_baselines(self):
        self.assertLess(D['loads']['78']['margin_48_kg_day'],0)
        self.assertGreater(D['loads']['102']['margin_kg_day'],0)
        self.assertLess(D['loads']['112']['margin_kg_day'],0)
        for row in D['loads'].values():
            self.assertAlmostEqual(row['electrolysis_water_kg_day'],
                                   row['oxygen_kg_day']+row['hydrogen_kg_day'])
            self.assertEqual(2*row['per_train_kg_day'],row['capture_kg_day'])

    def test_loss(self):
        b = N['breach']
        a = b(120,100)
        self.assertLess(a['adiabatic_s'],a['isothermal_s'])
        self.assertAlmostEqual(a['isothermal_s'],b(240,100)['isothermal_s']/2)
        self.assertAlmostEqual(a['adiabatic_s'],b(120,50)['adiabatic_s']/4)
        self.assertLess(a['refill_after_reheat_kg'],a['refill_warm_kg'])

    def test_reserve(self):
        self.assertEqual(N['reserve'](1)['lock_kg'],0)
        a = N['reserve']()
        self.assertAlmostEqual(a['dry_kg'],sum(a[k+'_kg'] for k in ['lock','leak','sector']))
        self.assertGreater(a['dry_kg'],a['nitrogen_kg']+a['oxygen_kg'])

    def test_shelter(self):
        self.assertEqual(D['unresolved'],['Walking floor','Lower collar'])
        self.assertEqual(len(D['sites']),5)
        self.assertAlmostEqual(N['shelter'](12,24)['unfiltered_to_400Pa_min'],
                               2*N['shelter'](24,24)['unfiltered_to_400Pa_min'])

    def test_inputs(self):
        for name,args in [('inventory',(1.1,)),('demand',(0,)),('breach',(1,0)),
                          ('reserve',(2,)),('shelter',(1,0))]:
            with self.assertRaises(ValueError):
                N[name](*args)

    def test_rebuild(self):
        self.assertEqual(json.loads(N['OUT'].read_text()),D)
        self.assertEqual(N['VIEW'].read_text(),N['render'](D))


if __name__ == '__main__':
    unittest.main()
