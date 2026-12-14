"""7O. Compare source claims without merging their operating envelopes."""
from pathlib import Path
import hashlib
import math
import json
import subprocess

ROOT=Path(__file__).resolve().parents[1]
RESULT=ROOT/'catalog/ORION__RESULTS__TECHNOLOGY_FRONTIER__v1.0__2026-12-14.json'
MODEL=ROOT/'docs/ORION__MODEL__STATION_3D__v1.8__2026-12-14.html'
PINS={
    'canon':'8e850e0f7a1ce10f1837a3fce97dbcdb14cfce36',
    'aurora-cloudbank-symbolic':'2b0a7a2dfac44d4bcb33328d814efdaea6488e08',
    'AuroraOS':'78e2be8a1be28c13b270ebb06b479422c70e070b',
    'cloudbank-quantum-en':'39d971b135d907ba3811386466c911c1c938f224'}
C='canon/L1/station/'
B='aurora-cloudbank-symbolic'
SOURCES=[
    ('canon',C+'reference_sources/README.md',[4,5,13,15]),
    ('canon',C+'reference_sources/orion_station_full_technical_readout.md',[18,43,52,255,261]),
    ('canon',C+'reference_sources/orion_station_technical_addendum_equipment_and_personnel.md',[158,162,461]),
    ('canon',C+'staging_2026-04/ORION__CANON__ORION_STATION_ENVIRONMENT__v2.0__2026-04-08.md',[5,6,87,88]),
    (B,'simulation/ORION_STATION_TECHNICAL_REGISTER_v2.6.json',[298,299,326,334,339,344,349,354,355,596,597]),
    (B,'simulation/fleet/ORF-01_CONSTANCY.json',[43,45,48]),
    (B,'simulation/fleet/ORS-01_HELIOS.json',[281]),
    (B,'simulation/fleet/ORS-02_LIORA.json',[56]),
    (B,'simulation/NARRATIVE_CYCLE_01_REFLECTION_EVENT.md',[81,463]),
    (B,'modules/quantum_forge/quantum_integration.py',[343,561]),
    (B,'src/core/native_quantum.py',[3]),
    ('AuroraOS','README.md',[3]),('cloudbank-quantum-en','README.md',[3,5])]


def evidence():
    out=[]
    for repo,path,lines in SOURCES:
        raw=subprocess.check_output(['git','-C',str(ROOT.parent/repo),'show',PINS[repo]+':'+path])
        out.append(dict(repo=repo,revision=PINS[repo],path=path,sha256=hashlib.sha256(raw).hexdigest(),
                        lines={str(n):raw.decode().splitlines()[n-1].strip() for n in lines}))
    return out


def flux(temp):
    return .9*5.670374419e-8*temp**4-80


def budget(electric,eta,temp=600,bank=105):
    if electric<=0 or not 0<eta<=1 or flux(temp)<=0 or bank<=0:
        raise ValueError('invalid thermal case')
    cold=600*bank*.9*flux(300)/1e6
    waste=electric*(1/eta-1)
    return dict(electric_MW=electric,efficiency=eta,plant_MW=electric/eta,
                waste_MW=waste,capacity_MW=cold,load_margin_MW=cold-electric,
                combined_margin_MW=cold-electric-waste,
                minimum_efficiency=electric/cold,
                hot_installed_m2=waste*1e6/(flux(temp)*.9*2/3),
                cold_installed_m2=electric*1e6/(flux(300)*.9*2/3))


def study():
    omega=math.pi/15
    r=.3*9.80665/omega**2
    return dict(ring=dict(reference_m=r,radius_09_m=3*r,rpm_09=2*math.sqrt(3),
                          day_spin_g=r*(math.tau/(22.1*3600))**2/9.80665),
                power=[budget(e,eta) for e in (17.994,18,24,85,1200)
                       for eta in (.4,.6,.9,1)],
                thermal_rating=[budget(1200*eta,eta) for eta in (.4,.6,.9)],
                source_cell_Wh_kg=2400/1.2,ideal_cell_kg=100000/(2400/1.2),
                payload=dict(full_frame_Gbps=12*2048**2*24*60/1e9,
                             reference_link_Gbps=.015,
                             light_seconds_384400_km=384400/299792.458))


if __name__=='__main__':
    RESULT.write_text(json.dumps(dict(study(),sources=evidence()),indent=2)+'\n')
