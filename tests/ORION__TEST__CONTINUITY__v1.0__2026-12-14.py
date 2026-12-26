import hashlib
import re
from pathlib import Path
import runpy
import tempfile
import unittest

api=runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__CONTINUITY__v1.0__2026-12-14.py'))


class Continuity(unittest.TestCase):
    def engine(self):
        e=api['GUMASAdvancedEngine'](seed=808)
        e.init_scenario()
        return e

    def test_pending(self):
        e=self.engine()
        e.step()
        e.inject_event(api['SimulationEvent']('test',api['EventType'].TRADE_AGREEMENT,2,
                       source_faction='zyphari_compact',target_faction='galactic_union'))
        copy=api['resume'](api['snapshot'](e))
        self.assertEqual(api['snapshot'](e),api['snapshot'](copy))
        # FORGE intelligence.py:318 generates process-local suffixes from id(rng).
        def comparable(engine):
            return re.sub(rb'(\["report_id","[^"]*_)\d+(")',rb'\g<1>LOCAL\g<2>',api['snapshot'](engine))
        for _ in range(4):
            e.step()
            copy.step()
            self.assertEqual(comparable(e),comparable(copy))

    def test_corruption(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            node=api['advance'](root,self.engine(),None,hashlib.sha256(),0,'main')
            (root/node['history']).write_bytes(b'incomplete')
            with self.assertRaisesRegex(ValueError,'corrupt'):
                api['restore'](root,node['head'])
            with self.assertRaises(ValueError):
                api['read'](root,'../')

    def test_resolution(self):
        rows=api['projection']()['rows']
        self.assertEqual(sum(x['arrivals'] for x in rows),64)
        self.assertEqual(rows[-1]['pending'],0)
        self.assertTrue(0<rows[2]['arrivals']<64)

    def test_restart(self):
        result=api['run']()
        self.assertGreater(result['partial_bytes'],0)
        self.assertEqual(result['after']['rows'][-1]['turn'],1440)
        self.assertTrue(result['comparison']['end_state_match'])
        self.assertFalse(result['comparison']['trade_history_match'])
        self.assertFalse(result['comparison']['trade_state_match'])
        self.assertGreaterEqual(result['sizes']['shared'],result['sizes']['prefix'])


if __name__=='__main__':
    unittest.main()
