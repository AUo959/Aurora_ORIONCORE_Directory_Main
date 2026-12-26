import json
from pathlib import Path
import runpy
import unittest

M = runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__CREW_CONTINUITY__v1.0__2026-12-17.py'))


class Continuity(unittest.TestCase):
    def test_history_only(self):
        before = list(M['L']['reconstructed_roster']())
        after = list(M['roster']())
        self.assertEqual(len(before), 42)
        additions = M['overlay']()
        self.assertEqual(len(additions), 28)
        for row in after:
            if row['entity_id'] in additions:
                self.assertEqual(row['reconstruction']['history'].pop(), additions[row['entity_id']])
        self.assertEqual(after, before)
        self.assertIn('disputed', additions[M['key'](18)]['status'])

    def test_work(self):
        data = json.loads(M['OUT'].read_text())
        self.assertEqual(data['additions'], M['overlay']())
        normal = M['study']()
        control = M['study'](False)
        self.assertEqual(normal, data['daily_joint_duty_hours'])
        self.assertEqual(control, data['no_leave_control'])
        self.assertEqual(sum(not any(hours) for hours in normal.values()), 10)
        self.assertEqual(sum(not any(hours) for hours in control.values()), 10)
        self.assertEqual(sum(normal['Core development / Tobias Qin + Carmen Rivas']), 40)
        for pair, hours in normal.items():
            self.assertEqual(len(hours), 7)
            self.assertTrue(all(0 <= n <= c <= 8 for n,c in zip(hours,control[pair])))


if __name__ == '__main__':
    unittest.main()
