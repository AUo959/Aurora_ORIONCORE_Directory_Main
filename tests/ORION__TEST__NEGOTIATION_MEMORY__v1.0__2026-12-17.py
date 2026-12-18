import json
import runpy
import unittest
from pathlib import Path

V = runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__NEGOTIATION_MEMORY__v1.0__2026-12-17.py'))
data = V['study']()
mixed = data['mixed']


class Negotiation(unittest.TestCase):
    def test_archive(self):
        self.assertEqual(json.loads(V['OUT'].read_text()), data)
        self.assertEqual(V['VIEW'].read_text(), V['render'](data)+'\n')

    def test_no_authority(self):
        self.assertEqual(len(mixed['No authority']['events']), 1)
        self.assertEqual(mixed['No authority']['periods'], mixed['No amendment']['periods'])

    def test_no_credit_for_offer(self):
        for case in ['Unconfirmed', 'Partial']:
            self.assertEqual(mixed[case]['periods'], mixed['Delayed trial']['periods'])
            self.assertEqual(mixed[case]['events'][3]['decision']['state'], 'unfunded')

    def test_construction(self):
        r = mixed['Secured']['periods']
        self.assertEqual(r[:4], mixed['No amendment']['periods'][:4])
        self.assertEqual([p['capital'] for p in r], [0]*4+[2]*2+[0]*6)
        self.assertEqual([p['external'] for p in r], [0]*6+[4]*6)

    def test_memory(self):
        self.assertEqual([e['decision']['state'] for e in mixed['Trial']['events']],
                         ['unfunded','adopted','blocked'])
        self.assertEqual(data['late']['Trial']['events'][-1]['decision']['state'], 'adopted')
        self.assertEqual(mixed['Unanimity']['periods'], mixed['No amendment']['periods'])

    def test_metric(self):
        a,b = [mixed[k]['events'][-1]['decision']['votes'] for k in ['Trial','Backlog growth']]
        self.assertEqual(dict(a,equipment=True), b)
        self.assertFalse(a['equipment'])

    def test_future(self):
        r = V['negotiate'](V['T']['TIMING']['mixed'][:6]+[None]*6)
        self.assertEqual(r['events'], mixed['Trial']['events'])
        self.assertEqual(r['periods'][:6], mixed['Trial']['periods'][:6])

    def test_expiry(self):
        trial = mixed['Trial']['periods']
        self.assertEqual(trial[:3], mixed['No amendment']['periods'][:3])
        self.assertNotEqual(trial[5], mixed['No amendment']['periods'][5])
        self.assertEqual(trial[-1]['ashore'], 84)
        self.assertEqual(V['negotiate']([12])['events'], [])


if __name__ == '__main__':
    unittest.main()
