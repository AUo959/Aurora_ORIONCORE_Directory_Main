"""Directional solar proton screening of removable shielding. Dimensions in cm."""
from pathlib import Path
import json
import runpy
import subprocess
import sys

H = runpy.run_path(str(Path(__file__).with_name("ORION__ANALYSIS__HABITATION_TRANSPORT__v1.0__2026-12-13.py")))
DENSITY = {"POLYETHYLENE": .94, "WATER": 1.}
AREA = {"x": 2800, "y": 1680, "z": 960}
# Each patch covers the two opposing faces, except the single seat canopy.
# axis, vertical center, height, polyethylene-equivalent thickness
DESIGNS = {
    "none": [],
    "vest": [("x", -2, 40, 2)],
    "wrap": [("x", -2, 40, 1.25), ("y", -2, 40, 1.25)],
    "extended": [("x", -7, 50, 1), ("y", -7, 50, 1)],
    "hybrid": [("x", -7, 50, 1), ("y", -7, 50, 1)],
    "seat": [("x", -7, 50, .85), ("y", -7, 50, .85), ("z", 40, 0, 1)],
    "segmented": [(axis, z, 9.6, 50/48) for z in (-27, -17, -7, 3, 13)
                  for axis in ("x", "y")],
    "light": [("x", -7, 50, .25), ("y", -7, 50, .25)],
}


def panels(design):
    out = []
    for axis, z, height, depth in DESIGNS[design]:
        if axis == "z":
            out.append(("POLYETHYLENE", (24, 40, depth), (0, 0, z)))
            continue
        layers = [("POLYETHYLENE", depth)]
        if design == "hybrid":
            layers = [("POLYETHYLENE", .25), ("WATER", .47), ("POLYETHYLENE", .25)]
        offset = 12.1 if axis == "x" else 20.1
        for mat, thick in layers:
            for sign in (-1, 1):
                c = sign*(offset+thick/2)
                if axis == "x":
                    out.append((mat, (thick, 40, height), (c, 0, z)))
                else:
                    out.append((mat, (24, thick, height), (0, c, z)))
            offset += thick
    return out


def mass(design):
    return round(sum(x*y*z*DENSITY[m] for m, (x, y, z), _ in panels(design))/1000, 6)


def trial(design, axis, n=30000, seed=105):
    if axis not in AREA:
        raise ValueError("unknown direction")
    r = H["run"]("bare", n, seed, solar_only=True, equipment=panels(design), axis=axis)
    return dict(design=design, axis=axis, kg=mass(design), n=n, seed=seed,
                MeV=r["response"]["6"])


def burden(design, config, count=24, spares=2, lost_flux=25, hours=2, yield_fraction=.9):
    """Illustrative incremental loads. No physiological or production clearance."""
    if min(count, spares, lost_flux, hours) < 0 or not 0 < yield_fraction <= 1:
        raise ValueError("invalid scenario")
    kit = panels(design)
    water = sum(x*y*z/1000 for mat, (x, y, z), _ in kit if mat == "WATER")
    area = sum((80 if axis == "x" else 48)*height/10000
               for axis, _, height, _ in DESIGNS[design] if axis != "z")
    delivered = mass(design)*(count+spares)
    freight = config["grid"]["logistics"]["reference"]["freight_t_per_month"]
    return dict(delivered_kg=delivered, water_kg=water*(count+spares),
                polymer_input_kg=(mass(design)-water)*(count+spares)/yield_fraction,
                freight_fraction=delivered/(1000*freight) if freight > 0 else None,
                covered_m2=area, displaced_heat_kJ=area*lost_flux*hours*3.6)


def projected(rows, design, region):
    """Equal planar fluence on each of three incident axes, MeV per particle/cm²."""
    terms = []
    for axis, area in AREA.items():
        row, = [r for r in rows if r["design"] == design and r["axis"] == axis]
        terms.append(row["MeV"][region][0]*area)
    return sum(terms)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        print("RESULT", json.dumps(trial(*sys.argv[1:3])))
    else:
        results = []
        for design in DESIGNS:
            for axis in AREA:
                output = subprocess.check_output([sys.executable, __file__, design, axis], text=True)
                row, = [json.loads(line[7:]) for line in output.splitlines() if line.startswith("RESULT ")]
                results.append(row)
        print(json.dumps(results, indent=2))
