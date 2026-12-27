import json
from pathlib import Path
import runpy
import unittest

H = runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__COMMAND_CULTURE__v1.0__2026-12-16.py'))
D, C, CO, XO = (H[k] for k in ('decision','C','CO','XO'))


class Command(unittest.TestCase):
    def test_owner_and_watch(self):
        self.assertEqual(CO,'ORION.ENTITY.0001')
        for actor,acting,eligible in [(CO,False,True),(XO,True,True),(XO,False,False),
                                      ('Pilot',True,False),('liora',True,False)]:
            result = D(actor,acting=acting,aurora=True,ethics=True)
            self.assertEqual(result['owner'],CO)
            self.assertEqual(result['ready_for_review'],eligible)
        with self.assertRaises(PermissionError):
            C['issue'](CO)

    def test_objection_survives(self):
        for au,eth in [(None,True),(True,None),(True,False),(1,True),(True,True)]:
            r = D(CO,aurora=au,ethics=eth,dissent=True)
            self.assertTrue(r['dissent'])
            self.assertEqual(r['ready_for_review'],au is True and eth is True)

    def test_hours(self):
        for leave in (True,False):
            a = H['audit'](leave)
            self.assertEqual(a['both']+a['one']+a['other_watch_required'],168)
            self.assertEqual(a['other_watch_required'],112)

    def test_quiet(self):
        class Private:
            def choose(self):
                raise AssertionError('busy session polled')
        self.assertEqual(H['workshop']({'archy':Private()},set()),[])

    def test_rank_and_privacy(self):
        class Actor:
            def __init__(self,choice):
                self.choice = choice
                self.last = None
            def choose(self):
                return self.choice
            def resume(self,project):
                self.last = project
        a = Actor('sky puzzle')
        actors = {CO:a,'alias':a,'oppy':Actor(None),'archy':Actor('private-synthetic')}
        self.assertEqual(H['workshop'](actors,set(actors)),[])
        self.assertIsNone(a.last)
        actors['oppy'] = Actor('sky puzzle')
        self.assertEqual(H['workshop'](actors,set(actors)),['sky puzzle'])
        self.assertIsNone(actors['archy'].last)

    def test_replay(self):
        data = H['study']()
        self.assertTrue(data['same_transfers'])
        self.assertEqual(json.loads(json.dumps(data)),json.loads(H['RESULT'].read_text()))


if __name__=='__main__':
    unittest.main()
