"""6D-5. Fission transport sensitivity, no reactor or fleet changes."""
import math
import runpy
from pathlib import Path

E = runpy.run_path(str(Path(__file__).with_name("ORION__ANALYSIS__WAYFARER_ENERGY__v1.0__2026-12-12.py")))


def thermal(escort, isp=900, extra=30, tank=.16):
    if extra < 0:
        raise ValueError("negative added mass")
    # P6D-4 mass closure is homogeneous in fixed mass at constant tank coefficient.
    base = sum(E["habitat"](escort).values())
    factor = (base+extra)/base
    ship = {key: value*factor for key, value in
            E["ship"](escort, isp=isp, tank=tank, arrival=3.4).items()}
    ship["volume_m3"] = (max(ship["inbound"], ship["outbound"])-ship["dry"])*1000/70.8
    ship["jet_mw"] = ship["bank_kn"]*3*isp*E["G"]/2000
    return ship


def electric(mw=20, efficiency=.65, isp=3000, mass=200):
    """Illustrative bus, effective exhaust velocity and wet tonnes."""
    if min(mw, isp, mass) <= 0 or not 0 < efficiency <= 1:
        raise ValueError("invalid electric case")
    exhaust = E["G"]*isp
    thrust = 2*mw*1e6*efficiency/exhaust
    return dict(newtons=thrust, acceleration=thrust/(mass*1000),
                mw_at_four=4*mass*1000*exhaust/(2*efficiency*1e6))


def cases():
    for isp in (800, 900):
        for mass in (0, 30, 60):
            for tank in (.08, .16, .24):
                pair = [thermal(flag, isp, mass, tank) for flag in (False, True)]
                yield isp, mass, tank, *E["annual"](*pair), pair[0]["volume_m3"]


if __name__ == "__main__":
    E["audit"]()
    print("chemical", E["annual"](*(E["ship"](f, arrival=3.4) for f in (False, True))))
    print("gross envelope", math.pi*5**2*36)
    for f in (False, True):
        print(thermal(f))
    print(electric())
    for row in cases():
        print(*(round(x, 2) for x in row))
