import json
import runpy
import unittest
from pathlib import Path

M=runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__INHABITED_STATION__v1.0__2026-12-17.py'))
data=M['study']()


class Day(unittest.TestCase):
    def test_snapshot(self):
        self.assertEqual(json.loads(M['OUT'].read_text()),data)
        self.assertEqual(M['VIEW'].read_text(),M['render'](data)+'\n')

    def test_passive(self):
        before=json.dumps(data)
        for case in data['cases'].values():
            book=dict(data,**case)
            for t in reversed(range(120,1560)):
                self.assertEqual(sum(a<=t<b for a,b,_ in case['spans']),1)
                M['observe'](book,t)
        self.assertEqual(before,json.dumps(data))

    def test_edge(self):
        for lag in range(31):
            self.assertEqual(M['relief'](840,'Bravo',delay=lag)['transfer'] is not None,lag<=20)

    def test_gap(self):
        for name,case in data['cases'].items():
            if name in ('Advance departure','Queue 17 min'):
                self.assertEqual(case['unknown'],0)
            else:
                self.assertEqual(case['unknown'],700)
                self.assertIsNone(case['handoffs'][2]['transfer'])

    def test_travel(self):
        book=dict(data,**data['cases']['Advance departure'])
        self.assertEqual(M['observe'](book,819)['movement'],['Bravo approaching'])
        self.assertEqual(M['observe'](book,840)['movement'],['outgoing returning'])
        self.assertEqual(M['observe'](book,857)['post'],'Bravo')
        self.assertNotIn('Thorne',json.dumps(book))

    def test_capacity(self):
        self.assertTrue(data['exercise'])
        self.assertLessEqual(max(data['exercise'].values()),4)


if __name__=='__main__':
    unittest.main()
