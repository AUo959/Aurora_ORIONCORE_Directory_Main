"""Energy, recovery, forcing and convergence checks for the 9Z trial."""
import runpy
from pathlib import Path

z = runpy.run_path(str(Path(__file__).resolve().parents[1]/'tools/ORION__ANALYSIS__WHEEL_ENDURANCE__v1.0__2026-12-20.py'))


def test_endurance():
    r = z['study']()
    assert r == z['json'].loads(z['OUT'].read_text())
    assert all(abs(row['residual_kJ']) < .001 for row in r.values())
    area,flux = z['forcing'](.25)
    d = z['D']
    assert abs(sum(area)-d['area']) < 1e-7
    assert abs(d['emit']*sum(area)/1000-z['LOAD']-max(map(sum,flux))-72.4)<.01
    assert r['normal']['bus_kW']>0>r['cold40']['bus_kW']
    assert r['lower_cop']['bus_kW']<0
    assert r['isolated']['peak_K']<r['half_pump']['peak_K']<305<r['trip']['peak_K']
    assert r['small_buffer']['first_over_305_s']<2052<r['large_buffer']['first_over_305_s']
    assert r['trip']['first_over_305_s']==r['fine']['first_over_305_s']==2052
    assert max(abs(a-b) for a,b in zip(r['fine']['turn_K'],r['trip']['turn_K']))<.02
    assert r['aged']['peak_K']>305
    assert len(r['repeated']['turn_K'])==2880
    assert r['day']['peak_K']<r['repeated']['peak_K']<305
    assert r['standby']['return_s'] is not None


if __name__=='__main__':
    test_endurance()
