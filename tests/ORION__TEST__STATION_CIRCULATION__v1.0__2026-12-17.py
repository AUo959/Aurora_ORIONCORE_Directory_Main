import itertools
import json
import runpy
import unittest
from pathlib import Path

M=runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__STATION_CIRCULATION__v1.0__2026-12-17.py'))
data=M['study']()
graphs=data['graphs']


class Routes(unittest.TestCase):
    def test_snapshot(self):
        self.assertEqual(json.loads(M['OUT'].read_text()),json.loads(json.dumps(data)))
        self.assertEqual(M['VIEW'].read_text(),M['render'](data)+'\n')

    def test_gate(self):
        for bits in itertools.product((True,False,None),repeat=5):
            path=M['route'](M['network'](signals=bits),'Transfer 0','Hub')
            self.assertEqual(bool(path),all(bits))

    def test_closures(self):
        for k,t in zip(graphs,[None,388,494,None,406,388,868]):
            path=M['route'](graphs[k],'Quarters 1','Observatory deck')
            self.assertEqual(path and path['seconds'],t)
        self.assertIsNone(M['route'](graphs['Cargo window'],'Hub','Engineering'))

    def test_batch(self):
        for lanes,t in [(1,1200),(2,720)]:
            trips=M['dispatch'](16,lanes)
            self.assertEqual(sum(r['seats'] for r in trips),16)
            self.assertEqual(trips[-1]['hub'],t)

    def test_boundaries(self):
        self.assertIsNone(M['route'](graphs['Restricted'],'Hub','Walking floor'))
        self.assertIsNone(M['route'](graphs['Design trial'],'Hub','Hangar vacuum'))
        for node in graphs['Design trial']:
            self.assertIsNotNone(M['route'](graphs['Design trial'],'Hub',node))


if __name__=='__main__':
    unittest.main()
