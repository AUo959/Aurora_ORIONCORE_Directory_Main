"""Offline 6D-9. Directional beam responses, never annual or effective dose."""
import json
import math
import random
import sys


# Z, A, MeV/u. BNL SimGCRSim components scored separately.
BEAMS = [(1, 1, 1000), (14, 28, 600), (2, 4, 250), (8, 16, 350),
         (26, 56, 600), (1, 1, 250), (1, 1, "solar")]
CASES = ("bare", "keel", "breach", "carrier", "end")
ORGANS = ("brain", "lung", "liver")


def solar(u):
    return 30 - 26.5*math.log1p(-u*(1-math.exp(-170/26.5)))


def run(case, n, seed, wear=False, solar_only=False, overhead=False, *, equipment=None, axis="x"):
    beams = BEAMS[-1:] if solar_only else BEAMS
    if case not in CASES+("depth",) or n < 2 or seed <= 0:
        raise ValueError("invalid experiment")
    if equipment is not None and (case != "bare" or wear or overhead or axis not in ("x", "y", "z")):
        raise ValueError("equipment requires isolated geometry")
    regions = ORGANS if equipment is None else ORGANS + ("pelvis",)
    import geant4_pybind as g
    depth = [0.]*80
    if case == "depth":
        beams = [(1, 1, 152)]
    rng = random.Random(seed)
    scores = [[0.] * len(regions) for _ in range(n*len(beams))]
    masses = {}
    v = g.G4ThreeVector
    cm = g.cm

    class Detector(g.G4VUserDetectorConstruction):
        def Construct(self):
            def place(name, solid, mat, pos, parent):
                medium = g.G4NistManager.Instance().FindOrBuildMaterial("G4_"+mat)
                if not medium:
                    raise ValueError(mat)
                lv = g.G4LogicalVolume(solid, medium, name)
                pv = g.G4PVPlacement(None, v(*(x*cm for x in pos)), lv, name, parent, False, 0)
                if parent and pv.CheckOverlaps(2000, 0., False):
                    raise RuntimeError(name)
                if name in regions:
                    masses[name] = solid.GetCubicVolume()*medium.GetDensity()/g.kg
                return lv, pv

            def box(a, b, c):
                return g.G4Box("box", a*cm, b*cm, c*cm)
            world, root = place("world", box(600, 600, 600), "Galactic", (0, 0, 0), None)
            if case == "depth":
                place("water", box(15, 15, 7), "WATER", (0, 0, 11), world)
                for i in range(80):
                    place(str(i), box(15, 15, .025), "WATER", (0, 0, 3.975-.05*i), world)
                return root
            if case in ("keel", "breach"):
                gap = 15 if case == "breach" else 0
                side = g.G4Tubs("wall", 300*cm, 350*cm, 400*cm, gap*g.deg, (360-2*gap)*g.deg)
                place("wall", side, "WATER", (0, 0, 0), world)
                for z in (-425, 425):
                    cap = g.G4Tubs("cap", 0., 350*cm, 25*cm, 0., 360*g.deg)
                    place("cap", cap, "WATER", (0, 0, z), world)
            if case in ("carrier", "end"):
                for s in (-130, 130):
                    place("wall", box(5, 125, 200), "WATER", (s, 0, 0), world)
                    place("wall", box(125, 5, 200), "WATER", (0, s, 0), world)
            if equipment is not None:
                for material, size, center in equipment:
                    place("insert", box(*(x/2 for x in size)), material, center, world)
            if wear:
                for x in (-13.1, 13.1):
                    place("vest", box(1, 20, 20), "POLYETHYLENE", (x, 0, -2), world)
            if overhead:
                place("overhead", box(12, 20, .5), "POLYETHYLENE", (0, 0, 40), world)
            body, _ = place("body", box(12, 20, 35), "TISSUE_SOFT_ICRP", (0, 0, 0), world)
            for name, r, z, mat in [("brain", 7, 26, "BRAIN_ICRP"),
                                    ("lung", 9, 6, "LUNG_ICRP"),
                                    ("liver", 7, -13, "TISSUE_SOFT_ICRP")]:
                place(name, g.G4Orb(name, r*cm), mat, (0, 0, z), body)
            if equipment is not None:
                place("pelvis", g.G4Orb("pelvis", 5*cm), "TISSUE_SOFT_ICRP", (0, 0, -28), body)
            return root

    class Beam(g.G4VUserPrimaryGeneratorAction):
        def __init__(self):
            super().__init__()
            self.gun = g.G4ParticleGun(1)

        def GeneratePrimaries(self, event):
            z, a, e = beams[event.GetEventID()//n]
            particle = (g.G4ParticleTable.GetParticleTable().FindParticle("proton") if z == 1
                        else g.G4IonTable.GetIonTable().GetIon(z, a, 0.))
            self.gun.SetParticleDefinition(particle)
            self.gun.SetParticleCharge(z*g.eplus)
            energy = solar(rng.random()) if e == "solar" else e
            self.gun.SetParticleEnergy(a*energy*g.MeV)
            y = rng.uniform(-20, 20)
            if case == "depth":
                sigma = 1.33/math.sqrt(8*math.log(2))
                pos, direction = (rng.gauss(0, sigma), rng.gauss(0, sigma), 19), (0, 0, -1)
            elif axis == "y":
                pos, direction = (.6*y, 500, rng.uniform(-35, 35)), (0, -1, 0)
            elif case == "end" or axis == "z":
                pos, direction = (rng.uniform(-12, 12), y, 500), (0, 0, -1)
            else:
                pos, direction = (500, y, rng.uniform(-35, 35)), (-1, 0, 0)
            self.gun.SetParticlePosition(v(*(x*cm for x in pos)))
            self.gun.SetParticleMomentumDirection(v(*direction))
            self.gun.GeneratePrimaryVertex(event)

    class Score(g.G4UserSteppingAction):
        def UserSteppingAction(self, step):
            energy = step.GetTotalEnergyDeposit()
            if energy > 0:
                name = step.GetTrack().GetVolume().GetName()
                if case == "depth" and name.isdigit():
                    depth[int(name)] += energy/g.MeV
                if name in regions:
                    scores[manager.GetCurrentEvent().GetEventID()][regions.index(name)] += energy/g.MeV

    class Actions(g.G4VUserActionInitialization):
        def Build(self):
            self.SetUserAction(Beam())
            self.SetUserAction(Score())

    manager = g.G4RunManagerFactory.CreateRunManager(g.G4RunManagerType.Serial)
    g.HepRandom.setTheSeed(seed)
    manager.SetUserInitialization(Detector())
    physics = g.FTFP_BERT_HP()
    physics.SetVerboseLevel(0)
    manager.SetUserInitialization(physics)
    manager.SetUserInitialization(Actions())
    manager.Initialize()
    manager.BeamOn(len(scores))
    if manager.GetCurrentRun().GetNumberOfEvent() != len(scores):
        raise RuntimeError("incomplete")
    if case == "depth":
        return dict(events=n, seed=seed, peak_mm=140.25+.5*depth.index(max(depth)),
                    MeV_per_primary=[round(x/n, 6) for x in depth])
    out = {}
    for i, (_, _, e) in enumerate(beams):
        row = {}
        for name, values in zip(regions, zip(*scores[i*n:(i+1)*n])):
            mean = sum(values)/n
            se = math.sqrt(sum((x-mean)**2 for x in values)/n/(n-1))
            row[name] = [round(mean, 7), round(se, 7), sum(x > 0 for x in values)]
        out[str(6 if solar_only else i)] = row
    return dict(case=case, wear=wear, overhead=overhead, events_per_beam=n, seed=seed, kg=masses, response=out)


def history(storm_hour=None, delay=0, refuge=False):
    """6D-7 calendar with direct 6D-2 transfers. Synthetic hours only."""
    from collections import Counter
    if delay < 0 or (storm_hour is not None and not 0 <= storm_hour <= 2160*24-24):
        raise ValueError("invalid timeline")
    counts = Counter()
    for hour in range(2160*24):
        offset = (hour-180*24) % (720*24)
        if offset < 108 or 828 <= offset < 936:
            activity, case = "transfer", "carrier"
        elif offset < 828:
            activity, case = "ground", None
        elif offset < 1008:
            activity, case = "handback", "keel"
        else:
            h = hour % 24
            activity = ("sleep" if h < 8 else "work" if h < 16 else
                        "maintenance" if h < 17 else "recreation" if h < 21 else "other")
            case = "keel"
        storm = storm_hour is not None and 0 <= hour-storm_hour < 24
        if storm and case == "keel":
            if refuge and hour-storm_hour >= delay:
                activity = "refuge"
            else:
                case = "breach"
        counts[activity, case, storm] += 1
    return counts


def response(records, timeline, beam, organ, wear=False):
    """MeV per unit hourly fluence (1 particle/cm²/hour), separately by beam."""
    if beam not in range(len(BEAMS)) or organ not in ORGANS:
        raise ValueError("unknown channel")
    total = 0.
    for (_, case, storm), hours in timeline.items():
        if case is None or (beam == 6 and not storm):
            continue
        samples = [r["response"][str(beam)][organ][0] for r in records if r["case"] == case
                   and r.get("wear", False) == wear and not r.get("overhead")]
        if not samples or len(set(r["events_per_beam"] for r in records)) != 1:
            raise ValueError("missing or mixed transport")
        area = 960 if case == "end" else 2800
        total += hours*area*sum(samples)/len(samples)
    return total


def assemble():
    """Replay one Geant4 kernel per process, preserving complete record groups."""
    import subprocess
    from pathlib import Path
    import runpy
    prev = runpy.run_path(str(Path(__file__).with_name(
        "ORION__ANALYSIS__RADIATION_RESILIENCE__v1.0__2026-12-12.py")))

    def collect(*args):
        stdout = subprocess.check_output([sys.executable, __file__, *map(str, args)], text=True)
        result, = [json.loads(line[7:]) for line in stdout.splitlines() if line.startswith("RESULT ")]
        return result

    return dict(grid=[collect(c, 500, seed) for seed in (42, 73) for c in CASES],
                solar=[collect(c, 100000, 251, "--solar", flag)
                       for c in CASES[1:] for flag in ("--control", "--vest")],
                overhead=[collect("end", 100000, 251, "--solar", "--vest", "--overhead")],
                depth=collect("depth", 5000, 91),
                range_check=[prev["slab"]("G4_WATER", i/10, 152, 1000, 91)
                             for i in range(156, 167, 2)])


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("case", choices=CASES+("all", "depth"))
    parser.add_argument("events", type=int, nargs="?", default=500)
    parser.add_argument("seed", type=int, nargs="?", default=42)
    parser.add_argument("--overhead", action="store_true")
    garment = parser.add_mutually_exclusive_group()
    garment.add_argument("--vest", action="store_true")
    garment.add_argument("--control", action="store_true")
    parser.add_argument("--solar", action="store_true")
    args = parser.parse_args()
    if args.case == "all":
        print(json.dumps(assemble(), indent=2))
    else:
        print("RESULT", json.dumps(run(args.case, args.events, args.seed, args.vest, args.solar, args.overhead)))
