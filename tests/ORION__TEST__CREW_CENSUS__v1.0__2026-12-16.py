import json
from pathlib import Path
import runpy
import unittest

K = runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__CREW_CENSUS__v1.0__2026-12-16.py'))
DATA = K['census']()
CHAIN = K['command_evidence']()
CO, XO, MD = ('ORION.ENTITY.'+i for i in ('0001','0008','0032'))
resolve = K['emergency_successor']


class Succession(unittest.TestCase):
    def test_emergency_during_unacknowledged_handoff(self):
        relief = K['B']['trial'](hub=True,collar=True,early=325,overlap=True,
                                 accept=None,release=True)
        self.assertEqual(relief['result'],'no bilateral confirmation')
        # Availability fixture only. No precedence among peer chiefs is asserted.
        present = {person:person==MD for tier in CHAIN for person in tier}
        self.assertFalse(present[CO] or present[XO])
        successor = resolve(CHAIN,present)
        action = K['coordinate'](successor,'engineering')
        self.assertEqual(action['coordinator'],MD)
        self.assertEqual(action['specialist'],'engineering')
        self.assertIsNone(relief['transfer'])
        self.assertFalse(relief['outgoing_released'])
        # The action already exists before there is a record.
        record = K['receipt'](successor,'trial-day-2T06:01')
        self.assertEqual(record['participants'],[MD])
        self.assertEqual(record['occurred_at'],'trial-day-2T06:01')

    def test_ties_do_not_follow_file_order(self):
        present = {person:person not in (CO,XO) for tier in CHAIN for person in tier}
        self.assertEqual(resolve(CHAIN,present)['gap'],'precedence unresolved')
        self.assertIsNone(K['receipt'](resolve(CHAIN,present),'trial'))
        self.assertEqual(resolve(CHAIN,{CO:False,XO:True})['officer'],XO)
        self.assertEqual(resolve(CHAIN,{CO:True})['officer'],CO)
        self.assertEqual(resolve(CHAIN,{XO:True})['gap'],'availability unknown')

    def test_no_system_successor(self):
        for key in K['REG']['systems']:
            with self.assertRaises(ValueError):
                resolve(CHAIN+({key},),{key:True})
        self.assertIsNone(resolve(CHAIN,{k:False for tier in CHAIN for k in tier})['officer'])

    def test_routine_authority(self):
        self.assertEqual(K['J']['H']['C']['issue'](XO)[0]['owner'],XO)
        with self.assertRaises(PermissionError):
            K['J']['H']['C']['issue'](MD)
        self.assertFalse(K['B']['eligible']('Delta',300,120,360,approved=False))


class Census(unittest.TestCase):
    def test_categories(self):
        p = DATA['people']
        self.assertEqual(len(p),42)
        self.assertEqual(sum(x['loader'] for x in p.values()),DATA['runtime_records'])
        self.assertEqual(len(DATA['reviewed_references']),29)
        self.assertEqual(sum(bool(x['hr']) for x in p.values()),34)
        self.assertEqual(sum(x['addendum'] for x in p.values()),11)
        self.assertEqual(len(p['ORION.ENTITY.0005']['fleet']),2)
        self.assertIn('ORF-01_CONSTANCY.json',p[CO]['fleet'])
        self.assertTrue(all(DATA[k] is None for k in
                        ('current_occupancy','permanent','rotational','fleet_visiting','institutional_total')))

    def test_capacity(self):
        beds = K['beds']
        self.assertEqual(beds(88,24)['margin'],0)
        self.assertEqual(beds(89,24)['margin'],-1)
        self.assertEqual(beds(78,24,6)['margin'],16)
        with self.assertRaises(ValueError):
            beds(2,3,3)

    def test_snapshot(self):
        self.assertEqual(DATA,json.loads(K['OUT'].read_text()))
        self.assertEqual(K['directory'](DATA),K['DOC'].read_text())


if __name__=='__main__':
    unittest.main()
