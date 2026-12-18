import json
import runpy
import unittest
from pathlib import Path

U = runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__INSTITUTIONAL_AGENCY__v1.0__2026-12-17.py'))
data = U['study']()
cases = data['cases']


class Agency(unittest.TestCase):
    def test_reproduction(self):
        self.assertEqual(json.loads(U['OUT'].read_text()), data)
        self.assertEqual(U['VIEW'].read_text(), U['render'](data)+'\n')

    def test_authority(self):
        for kwargs, expected in [({}, 'proposal authority unknown'), (dict(sponsor=True), 'procedure unknown'),
                                 (dict(sponsor=True, required=3), 'authorization unknown'),
                                 (dict(sponsor=False), 'no sponsor')]:
            self.assertEqual(U['decide'](data['prior'], 'adaptive', **kwargs)['state'], expected)

    def test_disagreement(self):
        a, b = [cases[k] for k in ('Consensus', 'Two votes')]
        self.assertEqual(a['decision']['votes'], b['decision']['votes'])
        self.assertEqual([list(x['runs']['mixed'][k] for k in ('volume','frequency','effective'))
                          for x in (a,b)], [[96,4,None],[76,8,3]])

    def test_missing(self):
        self.assertEqual(cases['Delayed volume report']['decision']['state'], 'pending')
        self.assertEqual(cases['Executive hold']['decision']['state'], 'assent withheld')

    def test_resources(self):
        for name, cost in [('Capital only',(0,0)), ('Funded',(4,32))]:
            r = cases[name]['runs']['mixed']
            self.assertEqual((r['capital'],r['external']), cost)

    def test_reversal(self):
        self.assertEqual(cases['Withdrawal requested']['runs'], cases['Two votes']['runs'])
        self.assertIsNone(cases['Withdrawal authorized']['runs']['mixed']['effective'])

    def test_no_petition(self):
        self.assertEqual(U['execute']([12], cases['Funded']['decision'])['state'], 'no review')

    def test_distinct_information(self):
        prior = dict(data['prior'], rules=dict(data['prior']['rules'], frequency=2))
        self.assertTrue(all(U['decide'](prior, 'rules')['votes'].values()))
        self.assertEqual(cases['Two votes']['runs']['silent']['frequency'], 11)


if __name__ == '__main__':
    unittest.main()
