import json
from pathlib import Path
import runpy
import unittest

O = runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__RESEARCH_WEEK__v1.0__2026-12-17.py'))


class Research(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(O['OUT'].read_text())
        cls.runs = cls.data['fresh']
        cls.source = O['archive']()

    def test_archive_and_replay(self):
        self.assertEqual(json.loads(json.dumps(O['study']())),self.data)
        for run in self.runs:
            g = run['groups']['140']
            self.assertEqual((g['domains'],g['on_time'],g['late_after_diffusion']), (72,48,24))
            self.assertEqual(g['late_without_diffusion'],0)
            if run['seed'] in O['SEEDS']:
                self.assertFalse(run['archived_counts_identical'])

    def test_ordinary_week(self):
        w = self.data['weeks']['protected']
        self.assertEqual(w['evidence']['replications'],[[126,16],[140,48]])
        self.assertEqual(len(w['agenda']),7)
        self.assertEqual(w['deferred'],[])
        self.assertTrue(w['agenda'][-1]['review']['dissent'])
        self.assertEqual(w['agenda'][3]['program'],'legitimacy')
        self.assertEqual(w['agenda'][5]['program'],'migration')

    def test_no_fabricated_followup(self):
        for args in [dict(sponsor=True),dict(authorized=True),dict(sponsor=None,authorized=True)]:
            w = O['week'](self.source,self.runs,**args)
            self.assertEqual(sum(i['status']=='unallocated' for i in w['agenda']),3)
            self.assertIsNone(w['disposition'])
        quiet = {**self.source,42:[dict(x,v3_tech_breakthroughs='0') for x in self.source[42]]}
        w = O['week'](quiet,self.runs,sponsor=True,authorized=True,endorse=True)
        self.assertEqual(w['evidence'],{'screen':[]})

    def test_negative_result(self):
        altered = {**self.source,7:[dict(x,v3_tech_breakthroughs='0') for x in self.source[7]]}
        w = O['week'](altered,self.runs,sponsor=True,authorized=True,endorse=True)
        self.assertEqual(w['disposition'],'no shared peak')
        self.assertNotIn('replications',w['evidence'])

    def test_missing_replay(self):
        w = O['week'](self.source,self.runs[:3],sponsor=True,authorized=True,endorse=True)
        self.assertIsNone(w['disposition'])
        self.assertIn('mechanism check',w['pending'])

    def test_displacement(self):
        weeks = self.data['weeks']
        for key in ('gap','interrupted','unsigned'):
            self.assertEqual(weeks[key]['pending'],['review'])
            self.assertIsNone(weeks[key]['disposition'])
            self.assertEqual(weeks[key]['deferred'],[])
        self.assertEqual(weeks['rescheduled']['deferred'],['legitimacy'])
        self.assertEqual(weeks['rescheduled']['pending'],[])


if __name__=='__main__':
    unittest.main()
