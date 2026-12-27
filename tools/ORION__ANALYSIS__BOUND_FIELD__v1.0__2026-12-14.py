"""7S fictional quasistatic field. No live integration."""
import json
import math
from pathlib import Path
import runpy
import subprocess

ROOT=Path(__file__).resolve().parents[1]
MODEL=ROOT/'docs/ORION__MODEL__STATION_3D__v2.2__2026-12-14.html'
RESULT=ROOT/'catalog/ORION__RESULTS__BOUND_FIELD__v1.0__2026-12-14.json'
R=runpy.run_path(str(ROOT/'tools/ORION__ANALYSIS__PHYSICS_BOUNDARY__v1.0__2026-12-14.py'))
A=R['A']
PIN='2b0a7a2dfac44d4bcb33328d814efdaea6488e08'


def taper(r,b):
    if b<=10:
        raise ValueError('outer radius must exceed gallery envelope')
    u=max(0,min(1,(r-10)/(b-10)))
    return (1-u)**2*(1+2*u),-6*u*(1-u)/(b-10)


def sample(x,z,b=60):
    r=math.hypot(x,z)
    f,d=taper(r,b)
    k=z*d/r if r else 0
    return A*z*f,-A*x*k,-A*(f+z*k)


def trial(b,density,tau):
    if density<=0 or tau<=0 or b<=10:
        raise ValueError('invalid field parameters')
    w=b-10
    # Angular average integrated by parts. Exact polynomial integral.
    integral=sum(math.comb(4,k)*10**(4-k)*w**k*2/((k+3)*(k+4)*(k+5))
                 for k in range(5))
    energy=density*48*math.pi*integral/w
    # derivative of f+r f' = 24u²+(12a/w-18)u-6a/w
    u=(18-12*10/w+math.sqrt((12*10/w-18)**2+576*10/w))/48
    peak=10+w*u
    return dict(radius=b,density=density,tau=tau,energy_J=energy,hold_W=energy/tau,
                peak_m=peak,reverse_g=sample(0,peak,b)[2]/9.80665,
                min_delay_s=2*b/R['C'],inside_margin=energy/tau<=R['Q']['envelope']()['headroom']*1e6)


def audit_fleet():
    repo=ROOT.parent/'aurora-cloudbank-symbolic'
    base='simulation/fleet/'
    files=subprocess.check_output(['git','-C',str(repo),'ls-tree','--name-only',PIN,base],text=True)
    out={}
    for f in files.splitlines():
        if not f.startswith((base+'ORS-',base+'ORF-01_')) or not f.endswith('.json'):
            continue
        spec=json.loads(subprocess.check_output(['git','-C',str(repo),'show',PIN+':'+f]))['specifications']
        prop=spec['propulsion']
        if 'ORF-' in f:
            mass=spec['mass']['dry_metric_tons']*1000
            thrust=prop['thrust_capacity_kn']
            target=prop['max_acceleration_g']
        else:
            mass=spec['mass']['dry_mass_kg']
            thrust=prop['thrust_kN']
            target=spec['performance']['max_acceleration_g']
        out[Path(f).stem]=dict(dry_kg=mass,kN=thrust,listed_g=target,
                              thrust_only_g=1000*thrust/mass/9.80665)
    return out


def loop(b=60,n=3000):
    # Midpoint work integral for a 75 kg parcel, x,z coordinates.
    points=[(0,1),(0,0),(b,0),(b,1),(0,1)]
    work=[]
    for (x,z),(X,Z) in zip(points,points[1:]):
        dx,dz=(X-x)/n,(Z-z)/n
        total=0
        for i in range(n):
            _,fx,fz=sample(x+dx*(i+.5),z+dz*(i+.5),b)
            total+=75*(fx*dx+fz*dz)
        work.append(total)
    return dict(legs_J=work,net_J=sum(work))


def transition(b=60,density=100,tau=600,seconds=60):
    # Synchronized local drivers, linear amplitude ramp after setup delay.
    if seconds<=0:
        raise ValueError('positive ramp duration required')
    q=trial(b,density,tau)
    U=q['energy_J']
    return dict(duration_s=seconds,empty_start_J=U*(1+seconds/(3*tau)),
                peak_W=U*(2/seconds+1/tau),half_g_s=2*tau*math.log(2),
                impulse_Ns=75*A*seconds/2,opposite_Ns=-75*A*seconds/2)


def study():
    return dict(ramp=transition(),reference=trial(60,100,600),loop=loop(),fleet_revision=PIN,
                headroom_W=R['Q']['envelope']()['headroom']*1e6,
                sweep=[trial(b,d,t) for b in (15,20,30,40,50,60) for d in (1,100,10000)
                       for t in (60,600,6000)])


if __name__=='__main__':
    RESULT.write_text(json.dumps(dict(study(),fleet=audit_fleet()),indent=2)+'\n')
