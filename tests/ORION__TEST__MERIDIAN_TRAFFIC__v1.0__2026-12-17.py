import json
from pathlib import Path
import runpy
import unittest

M=runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__MERIDIAN_TRAFFIC__v1.0__2026-12-17.py'))
data=M['study']()


class Traffic(unittest.TestCase):
    def test_archive(self):
        self.assertEqual(data,json.loads(M['OUT'].read_text()))
        self.assertEqual(M['VIEW'].read_text(),M['render'](data)+'\n')

    def test_conservation(self):
        for k,v in data.items():
            total=sum(x[2] for x in M['CASES'][k][0])
            for r in v.values():
                self.assertEqual(total,r['delivered']+r['held']+r['waiting'])
                prior={}
                for t in r['trips']:
                    self.assertLessEqual(t['load'],1 if t['medical'] else 6)
                    key=t['lane'],t['car']
                    if key in prior:
                        self.assertGreaterEqual(t['start'],prior[key]['end'])
                        self.assertNotEqual(t['side'],prior[key]['side'])
                    prior[key]=t

    def test_prior(self):
        for n in (1,6,7,12,16,32):
            a=M['simulate']([(0,0,n,'watch')],False)
            self.assertEqual(a['last'],M['C']['dispatch'](n)[-1]['hub'])

    def test_holds(self):
        for k,n in [('Dedicated',6),('Passing loop',12)]:
            self.assertEqual(data['No recovery'][k]['held'],n)
            self.assertEqual(data['Power loss'][k]['last'],180+data['Watch exchange'][k]['last'])

    def test_medical(self):
        self.assertEqual(data['Medical priority']['Passing loop']['medical'],470)
        self.assertEqual(data['Medical priority']['Dedicated']['medical'],650)

    def test_sensitivity(self):
        self.assertEqual(M['simulate'](M['RUSH'],True,extra=120)['last'],720)


if __name__=='__main__':
    unittest.main()
