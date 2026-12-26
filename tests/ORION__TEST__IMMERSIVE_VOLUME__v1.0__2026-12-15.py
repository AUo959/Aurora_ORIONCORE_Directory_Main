import json
import math
from pathlib import Path
import runpy
import unittest

m = runpy.run_path(str(Path(__file__).resolve().parents[1] / 'tools/ORION__ANALYSIS__IMMERSIVE_VOLUME__v1.0__2026-12-15.py'))
data = json.loads(m['RESULT'].read_text())


class Volume(unittest.TestCase):
    def test_reproduce(self):
        self.assertEqual(json.loads(json.dumps(m['study']())), data)

    def test_boundary(self):
        for axis in range(3):
            for sign in (-1, 1):
                p = [0]*3
                p[axis] = sign*60
                self.assertIsNotNone(m['locate'](p, (0, 0, 0), 1))
                self.assertIsNone(m['locate'](p, (0, 0, 0), 1.001))

    def test_translation(self):
        p = [1, 2, 3]
        self.assertEqual(m['locate'](p, (1, 2, 2), 4), (90, 0, 4))
        self.assertEqual(p, [1, 2, 3])
        for bad in (0, -1, math.inf, math.nan):
            with self.assertRaises(ValueError):
                m['locate'](p, p, bad)

    def test_parallax(self):
        posts = m['gallery']['POSTS']
        p = m['locate']((0, 1.3, 5), (0, 0, 0), 1)
        angles = [math.degrees(math.atan2(p[0]-posts[k][0], p[2]-posts[k][2])) for k in 'ABC']
        self.assertAlmostEqual(angles[0], 15.02, delta=.01)
        self.assertEqual(angles[1], 0)
        self.assertEqual(angles[2], -angles[0])

    def test_sightline(self):
        eye = m['gallery']['POSTS']['B']
        panel = m['gallery']['FIXED'][1]
        self.assertTrue(m['hit'](eye, (0, 0, 1), panel))
        self.assertFalse(m['hit'](eye, (0, 0, -1), panel))
        self.assertFalse(m['hit'](eye, (1, 0, 0), panel))

    def test_sampling(self):
        for k, pair in m['survey'](40000).items():
            self.assertGreater(pair[0], pair[1])
            for a, b in zip(pair, data['blocked_percent_fixed_then_stowed'][k]):
                self.assertAlmostEqual(a, b, delta=.12)

    def test_transfer(self):
        q = m['load'](60, .5)
        ref = data['upper_tube'][1]
        self.assertAlmostEqual(q['peak_vector_rate_m_s3']*2, ref['peak_vector_rate_m_s3'])
        self.assertAlmostEqual(q['transport_work_J'], 75*3*.9*9.80665)
        self.assertEqual(q['peak_axial_N'], ref['peak_axial_N'])


if __name__ == '__main__':
    unittest.main()
