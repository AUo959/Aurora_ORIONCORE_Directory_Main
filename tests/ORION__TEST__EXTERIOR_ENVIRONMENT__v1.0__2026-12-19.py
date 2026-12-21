"""Exercise 9Y and detect stale output."""
import json
import runpy
from pathlib import Path

import numpy as np

root = Path(__file__).resolve().parents[1]
y = runpy.run_path(str(root/'tools/ORION__ANALYSIS__EXTERIOR_ENVIRONMENT__v1.0__2026-12-19.py'))


def test_environment():
    d = y['study']()
    saved = (root/'catalog/ORION__RESULTS__EXTERIOR_ENVIRONMENT__v1.0__2026-12-19.json').read_text().strip()
    assert json.loads(saved) == d
    assert (root/'docs/ORION__MODEL__EXTERIOR_ENVIRONMENT__v1.0__2026-12-19.html').read_text() == y['PAGE'].replace('PAYLOAD',saved)
    assert abs((d['emit']-80)*d['area']/1000-d['load']-y['B']['thermal'][0]['margin'])<1e-8
    assert np.allclose(y['weights'].sum(1),1)
    assert np.allclose(y['weights'][:180],y['weights'][180:])
    assert d['convergence']<.5 and 0<min(d['sky'])<=max(d['sky'])<=1
    assert 0<sum(d['aft'])<360
    assert d['rows'][0]['array']<1 and d['rows'][6]['array']==0
    assert sum(d['rows'][1]['side'])>0 and not any(d['rows'][0]['side'])
    assert max(d['rows'][0]['solar'])==0
    assert max(d['rows'][6]['solar'])==1361
    assert max(d['rows'][10]['solar'])<1361*np.sin(np.pi/6)
    low,mean,high,_ = d['rows'][4]['margins']['0.4']
    assert low<0<mean<high
    assert d['rows'][6]['margins']['0.4'][2]<0
    assert all(r['margins']['0.25'][0]>0 for r in d['rows'])
    assert min(d['access']['2'].values())>0>d['access']['6']['Lacewing']
    assert 209<d['lift_limit']<210


if __name__ == '__main__':
    test_environment()
