"""Phase 8L evidence and authority regression."""
import json
from pathlib import Path
import runpy
import unittest

L = runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__CREW_HISTORIES__v1.0__2026-12-16.py'))
K = L['K']
DATA = L['profiles']()
PEOPLE = DATA['people']
REVIEW = DATA['review_only']


class Histories(unittest.TestCase):
    def test_snapshot(self):
        self.assertEqual(DATA, json.loads(L['OUT'].read_text()))
        for person in [*PEOPLE.values(), *REVIEW.values()]:
            self.assertTrue(person['history'])
            for item in person['history']:
                self.assertTrue(item['source'] and item['status'] and item['facts'])
        self.assertEqual(sum(any('Background' in x['facts'] for x in p['history'])
                             for p in PEOPLE.values()), 35)
        self.assertEqual(sum(any('Personal Details' in x['facts'] for x in p['history'])
                             for p in PEOPLE.values()), 11)

    def test_superseded_roles(self):
        old = {p['name']:x['facts']['legacy_titles'] for p in PEOPLE.values()
               for x in p['history'] if 'legacy_titles' in x['facts']}
        self.assertEqual(len(old), 5)
        self.assertIn('- Medical Officer', old['Ren Feldman'])
        self.assertEqual(PEOPLE['ORION.ENTITY.0032']['role'], 'Chief Medical Officer')

    def test_join(self):
        rows = list(L['reconstructed_roster']())
        self.assertEqual(len(rows), 42)
        self.assertEqual({r['entity_id'] for r in rows}, set(PEOPLE))
        self.assertFalse(set(REVIEW) & {r['name'] for r in rows})
        self.assertIn('pre-arrival', REVIEW['Elian Marr']['history'][0]['status'])
        self.assertEqual(len(REVIEW), 25)
        self.assertIn('noncanonical', REVIEW['Ravi Shankar']['history'][0]['status'])
        self.assertIn('scheduled', REVIEW['Jonas Rhee']['history'][0]['status'])
        self.assertNotIn('psychological_safety_score', json.dumps(DATA))

    def test_sequences(self):
        for key, expected in [('0005',['ENG_RIVAS_002','LOG_RIVAS_003']),
                              ('0037',['LOG_LEE_005','EXP_LEE_006'])]:
            p = PEOPLE['ORION.ENTITY.'+key]
            self.assertEqual(p['documented_sequence'], expected)
            self.assertIn('previously served', p['assignments_by_vessel'][expected[1]]['typical_background'])
        qin = PEOPLE['ORION.ENTITY.0039']['history']
        ids, = [x['facts']['identifiers'] for x in qin if 'identifiers' in x['facts']]
        self.assertEqual([x['identifier'] for x in ids], ['ENG_010','SIM_002'])
        self.assertTrue(any(x['status']=='Not Yet Canonized' and 'Linguistics' in
                            str(x['facts']) for x in qin))
        self.assertIn('overlapping', PEOPLE['ORION.ENTITY.0026']['review_note'])

    def test_no_authority_from_history(self):
        chain = K['command_evidence']()
        present = {k:i>1 for i,tier in enumerate(chain) for k in tier}
        self.assertEqual(K['emergency_successor'](chain,present)['gap'], 'precedence unresolved')
        with self.assertRaises(ValueError):
            K['emergency_successor']([{'Elian Marr'}], {'Elian Marr':True})
        handoff = K['B']['trial'](hub=True, collar=True, early=325, overlap=True,
                                  accept=None, release=True)
        md = 'ORION.ENTITY.0032'
        officer = K['emergency_successor'](chain,{k:k==md for k in present})
        self.assertEqual(K['coordinate'](officer,'engineering')['coordinator'], md)
        self.assertIsNone(handoff['transfer'])
        self.assertFalse(handoff['outgoing_released'])


if __name__ == '__main__':
    unittest.main()
