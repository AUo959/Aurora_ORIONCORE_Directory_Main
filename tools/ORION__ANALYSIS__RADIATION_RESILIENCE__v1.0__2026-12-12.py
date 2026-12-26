"""Offline 6D-8: separate benchmark, synthetic residence and evidence gates."""
import itertools
import json
import os
from pathlib import Path
import runpy
import subprocess
import sys

import numpy as np

HERE = Path(__file__).resolve().parent
H = runpy.run_path(str(HERE / "ORION__ANALYSIS__HABITATION_SHIELDING__v1.0__2026-12-12.py"))
SLAB = HERE / "ORION__ANALYSIS__SLAB_TRANSPORT__v1.0__2026-12-12.py"
# NIST XCOM total mass attenuation, cm²/g at 0.5 MeV. Uncollided component only.
MU = {"water": .09687, "polyethylene": .09947, "aluminum": .08445}


def uncollided(point, gap, n=65536):
    x = H["columns"](H["POINTS"][point], H["rays"](n), 3, 8, .5, gap)
    return float(np.mean(np.exp(-MU["water"]*x)))


def slab(material, column, energy, events=1000, seed=42):
    process = subprocess.run([sys.executable, str(SLAB), material, str(column), str(energy),
                              "--events", str(events), "--seed", str(seed)],
                             check=True, stdout=subprocess.PIPE, text=True)
    record, = [json.loads(line.removeprefix("ORION_RESULT ")) for line in process.stdout.splitlines()
               if line.startswith("ORION_RESULT ")]
    return record


def project(*, liner, field, access, refuge, return_ready, medical, validated):
    """Only facility evidence bits are accepted. Never ingest crew data."""
    items = {"liner": liner, "path": access, "surviving_refuge": refuge,
             "return": return_ready, "medical_readiness": medical, "transport": validated}
    if any(type(x) is not bool for x in (*items.values(), field)):
        raise ValueError("facility booleans required")
    return {"mode": "review_active" if field and liner else "passive" if liner else "relocate_review",
            "missing": sorted(key for key, ok in items.items() if not ok), "authorized": False}


def program(c, design, arch, stress, spare, field_down, recovery, medical):
    state = H["package"](c, design, arch, stress=stress)
    # Bound repairs by the largest full sector in the four-design grid.
    repair = H["maintenance"](c, half=False, spare=spare, halt=range(6) if stress == "yard_stop" else ())
    if state["sector_t"] > repair.get("piece_t", 0) + 1e-8:
        raise ValueError("outside full sector repair envelope")
    field = state["field"] and not field_down
    # Only invoke the prior exposure fixture on its original intact geometry.
    peak, total = H["rolling"](c, design, arch, "active_trial_fails" if not field else "normal")
    ready = state["month"] is not None and state["month"] <= c["requirements"]["opening_month"]
    checks = project(liner=ready, field=field, access=True, refuge=True,
                     return_ready=recovery, medical=medical, validated=False)
    return dict(arch=arch, ready=ready, field=field, months=repair["review_month"],
                mass=state["mass"]+(state["sector_t"] if spare else 0),
                prior_peak=peak, prior_total=total, checks=checks)


if __name__ == "__main__":
    if "--slabs" in sys.argv:
        for material, energy, column in itertools.product(
                ("G4_WATER", "G4_POLYETHYLENE", "G4_Al"), (200, 500), (20, 50)):
            print(json.dumps(slab(material, column, energy)), flush=True)
    else:
        c, design = H["I"]["control"](os.environ["ORION_SHIELD_ARCHIVE"])
        for point in H["POINTS"]:
            print(point, [round(uncollided(point, gap), 5)
                          for gap in ("closed", "hatch", "sector", "half")])
        for arch in c["designs"]:
            rows = [program(c, design, arch, *args) for args in itertools.product(
                ("normal", "yard_stop"), (True, False), (True, False), (True, False), (True, False))]
            print(arch, len(rows), sum(x["ready"] for x in rows),
                  sum(x["checks"]["missing"] == ["transport"] for x in rows),
                  max(x["prior_peak"] for x in rows))
