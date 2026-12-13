"""Single-run, normal incidence slab benchmark. One Geant4 kernel per process."""
import argparse
import json
from math import sqrt


def simulate(material, column, energy, events, seed):
    if column <= 0 or energy <= 0 or events < 2 or seed < 1:
        raise ValueError("positive inputs and multiple events required")
    import geant4_pybind as g
    counts = [[0, 0, 0] for _ in range(events)]

    class Geometry(g.G4VUserDetectorConstruction):
        def Construct(self):
            nist = g.G4NistManager.Instance()
            vacuum = nist.FindOrBuildMaterial("G4_Galactic")
            mat = nist.FindOrBuildMaterial(material)
            self.depth = column*g.g/g.cm2/mat.GetDensity()
            box = g.G4Box("world", 2*g.m, 2*g.m, self.depth+g.m)
            logical = g.G4LogicalVolume(box, vacuum, "world")
            world = g.G4PVPlacement(None, g.G4ThreeVector(), logical, "world", None, False, 0)
            panel = g.G4Box("panel", g.m, g.m, self.depth/2)
            body = g.G4LogicalVolume(panel, mat, "panel")
            g.G4PVPlacement(None, g.G4ThreeVector(0, 0, self.depth/2), body, "panel", logical, False, 0)
            return world

    class Beam(g.G4VUserPrimaryGeneratorAction):
        def __init__(self):
            super().__init__()
            self.gun = g.G4ParticleGun(1)
            self.gun.SetParticleDefinition(g.G4ParticleTable.GetParticleTable().FindParticle("proton"))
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
            if track.GetParentID() == 0 and name == "proton":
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
    for label, values in zip(("primary", "neutron", "secondary_proton"), zip(*counts)):
        mean = sum(values)/events
        se = sqrt(sum((x-mean)**2 for x in values)/events/(events-1))
        result[label] = dict(count=sum(values), mean=mean, se=se)
    print("ORION_RESULT", json.dumps(result), flush=True)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("material", choices=["G4_WATER", "G4_POLYETHYLENE", "G4_Al"])
    p.add_argument("column", type=float)
    p.add_argument("energy", type=float)
    p.add_argument("--events", type=int, default=1000)
    p.add_argument("--seed", type=int, default=42)
    simulate(**vars(p.parse_args()))
