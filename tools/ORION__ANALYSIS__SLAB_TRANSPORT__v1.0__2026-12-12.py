"""Single-run, normal incidence slab benchmark. One Geant4 kernel per process."""
import argparse
import json
from math import sqrt


def simulate(material, column, energy, events, seed, *, particle="proton", layers=None, bound=False):
    if column <= 0 or energy <= 0 or events < 2 or seed < 1:
        raise ValueError("positive inputs and multiple events required")
    if particle not in ("proton", "neutron"):
        raise ValueError("unsupported source")
    extended = layers is not None
    if not extended and particle != "proton":
        raise ValueError("neutron runs require extended tallies")
    layers = layers if extended else [(material, column)]
    if not layers or any(x <= 0 for _, x in layers) or abs(sum(x for _, x in layers)-column) > 1e-9:
        raise ValueError("inconsistent areal mass")
    import geant4_pybind as g
    counts = [[0.]*7 if extended else [0, 0, 0] for _ in range(events)]

    class Geometry(g.G4VUserDetectorConstruction):
        def Construct(self):
            nist = g.G4NistManager.Instance()
            vacuum = nist.FindOrBuildMaterial("G4_Galactic")
            pe = nist.FindOrBuildMaterial("G4_POLYETHYLENE")
            if bound:
                if any(name not in ("G4_POLYETHYLENE", "BPE5") for name, _ in layers):
                    raise ValueError("bound hydrogen sensitivity limited to PE")
                pe = g.G4Material("BoundPE", .94*g.g/g.cm3, 2)
                hydrogen = g.G4Element("TS_H_of_Polyethylene", "H", 1., 1.008*g.g/g.mole)
                self.hydrogen = hydrogen
                self.polymer = pe
                pe.AddElementByNumberOfAtoms(hydrogen, 2)
                pe.AddElementByNumberOfAtoms(nist.FindOrBuildElement("C"), 1)
            stack = []
            for name, amount in layers:
                if name == "BPE5":
                    mat = g.G4Material(name, 1.0*g.g/g.cm3, 2)
                    mat.AddMaterial(pe, .95)
                    mat.AddElementByMassFraction(nist.FindOrBuildElement("B"), .05)
                elif name == "G4_POLYETHYLENE":
                    mat = pe
                else:
                    mat = nist.FindOrBuildMaterial(name)
                if not mat:
                    raise ValueError(name)
                stack.append((mat, amount*g.g/g.cm2/mat.GetDensity()))
            self.depth = sum(x for _, x in stack)
            box = g.G4Box("world", 2*g.m, 2*g.m, self.depth+g.m)
            logical = g.G4LogicalVolume(box, vacuum, "world")
            world = g.G4PVPlacement(None, g.G4ThreeVector(), logical, "world", None, False, 0)
            z = 0.
            for index, (mat, width) in enumerate(stack):
                panel = g.G4Box("panel", g.m, g.m, width/2)
                body = g.G4LogicalVolume(panel, mat, "panel")
                g.G4PVPlacement(None, g.G4ThreeVector(0, 0, z+width/2), body, "panel", logical, False, index)
                z += width
            return world

    class Beam(g.G4VUserPrimaryGeneratorAction):
        def __init__(self):
            super().__init__()
            self.gun = g.G4ParticleGun(1)
            self.gun.SetParticleDefinition(g.G4ParticleTable.GetParticleTable().FindParticle(particle))
            self.gun.SetParticleEnergy(energy*g.MeV)
            self.gun.SetParticleMomentumDirection(g.G4ThreeVector(0, 0, 1))
            self.gun.SetParticlePosition(g.G4ThreeVector(0, 0, -g.cm))

        def GeneratePrimaries(self, event):
            self.gun.GeneratePrimaryVertex(event)

    class Score(g.G4UserSteppingAction):
        def UserSteppingAction(self, step):
            end = step.GetPostStepPoint()
            if end.GetStepStatus() != g.G4StepStatus.fGeomBoundary:
                return
            if abs(end.GetPosition().z-geom.depth) > 1e-5*g.mm:
                return
            track = step.GetTrack()
            row = counts[manager.GetCurrentEvent().GetEventID()]
            name = track.GetDefinition().GetParticleName()
            if extended:
                if track.GetParentID() == 0:
                    row[0] += 1
                if name in ("neutron", "gamma", "proton"):
                    idx = ("neutron", "gamma", "proton").index(name)
                    row[1+idx] += 1
                    row[4+idx] += end.GetKineticEnergy()/g.MeV
            elif track.GetParentID() == 0 and name == "proton":
                row[0] += 1
            elif name == "neutron":
                row[1] += 1
            elif name == "proton":
                row[2] += 1

    class Actions(g.G4VUserActionInitialization):
        def Build(self):
            self.SetUserAction(Beam())
            self.SetUserAction(Score())

    manager = g.G4RunManagerFactory.CreateRunManager(g.G4RunManagerType.Serial)
    g.HepRandom.setTheSeed(seed)
    geom = Geometry()
    manager.SetUserInitialization(geom)
    if bound:
        physics = g.G4VModularPhysicsList()
        modules = [module() for module in (g.G4EmStandardPhysics, g.G4EmExtraPhysics, g.G4DecayPhysics,
                       g.G4RadioactiveDecayPhysics, g.G4HadronElasticPhysicsHPT,
                       g.G4HadronPhysicsFTFP_BERT_HP, g.G4StoppingPhysics, g.G4IonPhysics)]
        for component in modules:
            physics.RegisterPhysics(component)
    else:
        physics = g.FTFP_BERT_HP()
    physics.SetVerboseLevel(0)
    manager.SetUserInitialization(physics)
    manager.SetUserInitialization(Actions())
    manager.Initialize()
    manager.BeamOn(events)
    if manager.GetCurrentRun().GetNumberOfEvent() != events:
        raise RuntimeError("partial run")
    result = dict(material=material, column=column, energy=energy, events=events, seed=seed,
                  depth_cm=geom.depth/g.cm, version=g.G4Version)
    labels = ("primary", "neutron", "secondary_proton")
    if extended:
        result.update(particle=particle, layers=layers, bound=bound)
        labels = ("primary", "n", "gamma", "p", "n_MeV", "gamma_MeV", "p_MeV")
    for label, values in zip(labels, zip(*counts)):
        mean = sum(values)/events
        se = sqrt(sum((x-mean)**2 for x in values)/events/(events-1))
        result[label] = dict(count=sum(values), mean=mean, se=se)
    if extended:
        return result
    print("ORION_RESULT", json.dumps(result), flush=True)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("material", choices=["G4_WATER", "G4_POLYETHYLENE", "G4_Al"])
    p.add_argument("column", type=float)
    p.add_argument("energy", type=float)
    p.add_argument("--events", type=int, default=1000)
    p.add_argument("--seed", type=int, default=42)
    simulate(**vars(p.parse_args()))
