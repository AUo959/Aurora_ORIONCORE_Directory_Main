import json
import runpy
import unittest
from pathlib import Path

M=runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__MERIDIAN_HUB__v1.0__2026-12-17.py'))
data=M['study']()


class Hub(unittest.TestCase):
    def test_archive(self):
        self.assertEqual(json.loads(M['OUT'].read_text()),data)
        self.assertEqual(M['VIEW'].read_text(),M['render'](data)+'\n')

    def test_original(self):
        self.assertEqual(data['Original']['angular_hits'],360)
        self.assertLess(data['Original']['margins']['bearing'],0)

    def test_split(self):
        r=data['Split planes']
        self.assertEqual(r['angular_hits'],0)
        self.assertEqual(r['margins']['wheel'],-1.1)
        self.assertEqual(r['margins']['axial'],1)

    def test_no_fit(self):
        for i in range(61):
            m=M['check'](13,i/10)['margins']
            self.assertFalse(m['wheel']>=0 and m['axial']>=0)

    def test_rotation(self):
        self.assertEqual(data['Outside bearing']['angular_hits'],39)
        self.assertEqual(data['Narrow split']['angular_hits'],39)
        self.assertEqual(data['Split planes']['travel'],56.07)


if __name__=='__main__':
    unittest.main()
