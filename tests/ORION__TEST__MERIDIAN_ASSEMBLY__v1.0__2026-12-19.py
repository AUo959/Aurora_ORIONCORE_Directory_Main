import json
import runpy
import unittest
from pathlib import Path

M = runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__MERIDIAN_ASSEMBLY__v1.0__2026-12-19.py'))
D = M['study']()
frames = D['scenes']['Complete']


class Assembly(unittest.TestCase):
    def test_geometry(self):
        dim = D['dim']
        self.assertLess(dim['envelope_margin'],0)
        self.assertGreater(dim['slot_margin'],0)
        for key in ('shell_to_rail','side_post','axial_spare','hatch_to_shoe'):
            self.assertGreater(dim[key],0)
        self.assertLess(M['path'](.1)['closed_gap'],0)
        self.assertAlmostEqual(M['path'](0)['closed_gap'],.01)

    def test_full_stroke(self):
        self.assertEqual(frames[-1]['holder'],'Rescue')
        self.assertEqual(frames[-1]['extension'],0)
        for f in frames:
            self.assertTrue(M['check'](f))
            self.assertAlmostEqual(f['left']+f['right'],1)
        mid = D['scenes']['Midspan jam'][-1]
        for change in (dict(extension=.99),dict(source=1),dict(receiver=1)):
            self.assertFalse(M['check']({**mid,**change}))

    def test_interruption(self):
        f = D['scenes']['Midspan jam'][-1]
        self.assertEqual(f['holder'],D['prior']['trace'][-1][0])
        self.assertEqual(f['position'],0)
        self.assertEqual(f['left'],.5)
        self.assertEqual(f['extension'],1)
        self.assertTrue(f['blocked'])

    def test_faults(self):
        for k,scene in D['scenes'].items():
            if k!='Complete':
                self.assertTrue(scene[-1]['blocked'])
            if k=='Common support lost':
                self.assertFalse(M['check'](scene[-1]))
            else:
                self.assertTrue(all(map(M['check'],scene)))
        for k in ('Closed frame','One rail unlocked','No load proof','Latch stuck'):
            self.assertTrue(D['scenes'][k][-1]['source'])
        self.assertEqual(D['scenes']['Receiver uncertain'][-1]['holder'],'Bridge')
        self.assertEqual(D['scenes']['Retraction blocked'][-1]['extension'],1)

    def test_ring(self):
        self.assertLess(D['stations'][-1]['ring'],0)
        self.assertGreater(D['stations'][0]['ring'],0)
        self.assertEqual(len(D['stations']),201)
        self.assertTrue(all(s['ring'] < M['U']['geometry'](i)['sweep_margin']
                            for i,s in enumerate(D['stations'])))

    def test_snapshot(self):
        self.assertEqual(json.loads(M['OUT'].read_text()),D)
        self.assertEqual(M['VIEW'].read_text(),M['render'](D))
        with self.assertRaises(ValueError):
            M['sequence']('unknown')


if __name__ == '__main__':
    unittest.main()
