import json
import runpy
import unittest
from pathlib import Path

D = runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__OFF_WATCH__v1.0__2026-12-16.py'))
run, S, port = D['evening'], D['Session'], D['PORT']


class Checks(unittest.TestCase):
    def test_roster(self):
        issue, windows = D['proposal'], D['FREE']
        with self.assertRaises(PermissionError):
            issue('Liora', windows)
        with self.assertRaises(ValueError):
            issue(D['C']['XO'], dict(windows, Delta=180))
        self.assertEqual(sum(D['overlap'](windows).values()), 240)
        self.assertFalse(any(D['overlap'](D['C']['FREE']).values()))

    def test_common_hour(self):
        b = D["B"]
        w = b["LIFE"]["simulate"](b["SHIFTS"],b["CREW"],b["CLOCK"],14,12)
        for n, shift in b["SHIFTS"].items():
            if shift in ("Alpha","Delta"):
                self.assertEqual(w["state"][n]["hours"][2]["activity"],"personal")
        # With 15 minutes each way, a full clock hour still fits.
        self.assertTrue(930+15 <= 960 and 1020+15 <= 1050)

    def test_capacity(self):
        outcomes = []
        class Exercise(S):
            def choose(self, step, offer, free, quiet):
                if free and step == 2:
                    return 'exercise'
            def finish(self, result):
                outcomes.append(result)
            def dine_together(self):
                return False
        self.assertEqual(run(8, factory=Exercise, gym=1), [])
        self.assertEqual(outcomes.count('exercise'), 1)
        self.assertIn('wait', outcomes)

    def test_cancel(self):
        before, after = run(8), run(8,cancel=(20,))
        self.assertEqual([e for e in before if e['hour']<20],
                         [e for e in after if e['hour']<20])
        self.assertFalse(any(e['hour']==20 for e in after))

    def test_repeat(self):
        class Witness(S):
            returns = {}
            def present_for(self, step, room, activity):
                yes = super().present_for(step,room,activity)
                if yes:
                    self.returns.setdefault((step,activity),set()).add(self)
                return yes
        if not port:
            self.skipTest('reviewed fixture absent')
        for seed in range(100):
            groups = Witness.returns
            groups.clear()
            run(seed,port,factory=Witness)
            for (step,g),people in groups.items():
                if len(people & groups.get((step-1,g),set()))>=2:
                    print('repeat',seed,14+step,g)
                    return
        self.fail('no continuation')

    @unittest.skipUnless(port,'reviewed fixture absent')
    def test_silent(self):
        class Silent(S):
            def choose(self,*args):
                return None
            def dine_together(self):
                return False
        self.assertEqual(run(8,port,True,factory=Silent),[])
        self.assertEqual(run(8,port,True,False),run(8,port))

    @unittest.skipUnless(port,'reviewed fixture absent')
    def test_private(self):
        session = object()
        for answer in ('synthetic-private-8d','decline',None):
            d = port['Display']('fixture',None,{'screen'},session,{'talk'},
                                installed=True,powered=True,available=True)
            req = port['liora_offer'](dict(hours=1,start_hour=14),0,d,
                                      lambda _,opts:opts[0],session=session)
            self.assertIsNotNone(req)
            d.acknowledge(req,True)
            self.assertIsNone(d.view(room=D['ROOM']))
            self.assertIsNotNone(d.view(session=session))
            self.assertIsNone(d.private_check_in(session,lambda _:answer))
            self.assertFalse(d.occupied)
            self.assertNotIn('synthetic-private-8d',repr(vars(d)))

    @unittest.skipUnless(port,'reviewed fixture absent')
    def test_results(self):
        self.assertEqual(D['study'](),json.loads(D['RESULT'].read_text()))


if __name__ == '__main__':
    unittest.main()
