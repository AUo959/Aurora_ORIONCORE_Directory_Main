"""7P Helios-9 station heat and logistics comparisons, SI except as labelled."""
import json
from math import atan, hypot, pi, sqrt
from pathlib import Path
from functools import lru_cache

ROOT=Path(__file__).resolve().parents[1]
RESULT=ROOT/'catalog/ORION__RESULTS__HELIOS_9__v1.0__2026-12-14.json'
MODEL=ROOT/'docs/ORION__MODEL__STATION_3D__v1.9__2026-12-14.html'
LOAD=17.994
SIGMA=5.670374419e-8


@lru_cache(None)
def view(length,width,other_length,other_width,offset,n=32):
    """One planar face to adjacent face at 120 degrees, both start at radius 20.
    offset = second axial start minus first. Integrate the axial pair analytically.
    """
    total=0
    for i in range(n):
        r=20+(i+.5)*width/n
        for j in range(n):
            s=20+(j+.5)*other_width/n
            d=sqrt(r*r+s*s+r*s)
            def primitive(u):
                return u*atan(u/d)/(2*d**3)
            pair=(primitive(offset+other_length)-primitive(offset)
                  -primitive(offset+other_length-length)+primitive(offset-length))
            total+=.75*r*s*pair/pi
    return total*other_width/(n*n*length)


def cooling(width=135,temp=600,online=2):
    # Use full rectangles for incoming radiation, net panel area for rejection.
    cc=view(150,width,150,width,0)
    hh=view(50,28,50,28,0)
    ch=view(150,width,50,28,-90)
    hc=view(50,28,150,width,90)
    c,h=[.9*SIGMA*t**4 for t in (300,temp)]
    cold=2*online*146*(width-2.7)*.9*(c-80-cc*c-ch*h)/1e6
    hot=2*online*50*28*.9*(h-80-hh*h-hc*c)/1e6
    return dict(cold_MW=cold,hot_MW=hot,cc=cc,hh=hh,ch=ch,hc=hc)


def case(e=LOAD,eta=.4,low=.10,width=135,temp=600,online=2):
    if e<=0 or not 0<eta<=1 or not 0<=low<=1 or online not in (1,2,3):
        raise ValueError('invalid operating point')
    c=cooling(width,temp,online)
    losses=e*(1/eta-1)
    cold=e+low*losses
    hot=losses*(1-low)
    return dict(load_MW=e,eta=eta,low=low,width=width,temp=temp,online=online,
                fusion_MW=e/eta,cold_MW=cold,hot_MW=hot,
                cold_margin=c['cold_MW']-cold,hot_margin=c['hot_MW']-hot,
                passes=c['cold_MW']>=cold and c['hot_MW']>=hot)


def burn(mw,days,mev=18.3):
    # Ideal fully reacted nuclei, one atom of each isotope per primary reaction.
    moles=mw*1e6*days*86400/(mev*1e6*1.602176634e-19*6.02214076e23)
    return dict(days=days,fusion_MW=mw,D_kg=moles*.002014,He3_kg=moles*.003016)


def outline(distance=275,bands=1,shield=17):
    need=10+(67.0694435-10)*31/(distance-4*bands)
    return dict(need_m=need,gap_m=shield-need,area_m2=pi*shield**2,
                mass_proxy_t=[pi*shield**2*d/1000 for d in (100,500,1500)])


def interruption(ramp_seconds=600,delay=30,delivery=340):
    # Both cores share the load until one trips. Integrate at interval midpoints.
    deficit=0
    for sec in range(delay+ramp_seconds):
        recovery=max(0,(sec+.5-delay)/ramp_seconds)
        deficit+=LOAD/2*(1-recovery)
    daily=burn(LOAD/.4,1)
    # Earth-day inventory is in full-load burn equivalents. No late supply credit.
    stock=180
    for day in range(delivery):
        stock-=1
    return dict(ramp_s=ramp_seconds,delay_s=delay,peak_MW=LOAD/2,bridge_MWh=deficit/3600,
                delivery_day=delivery,uncovered_days=max(0,-stock),
                extra_He3_kg=max(0,-stock)*daily['He3_kg'],extra_D_kg=max(0,-stock)*daily['D_kg'])


def study():
    return dict(geometry=outline(),radiators=cooling(),
                interruptions=[interruption(delivery=d) for d in (180,223,340)],
                hybrid_example=dict(net=.7*.75+.3*.35-.03,
                                    direct=.7,collection=.75,thermal=.35,internal=.03),
                cases={k:case(**v) for k,v in {
                    'reference':{},'old_width':dict(width=105),'peak':dict(e=24),
                    'large_cold_loss':dict(low=.2),'one_bank':dict(online=1),
                    'hotter':dict(temp=800),'hybrid':dict(eta=.6),
                    'rated_thermal':dict(e=480),'rated_electric':dict(e=1200)
                }.items()},
                fuel=[burn(LOAD/eta,days) for eta in (.4,.6)
                      for days in (180,223,340,365)],
                grid=[case(e,eta,low,w,t,n) for e in (LOAD,24,480,1200)
                      for eta in (.4,.6,.9) for low in (.1,.2)
                      for w in (105,135) for t in (400,600,800) for n in (1,2,3)])


if __name__=='__main__':
    data=study()
    grid=data.pop('grid')
    data['sweep']=dict(total=len(grid),passing=sum(c['passes'] for c in grid))
    RESULT.write_text(json.dumps(data,indent=2)+'\n')
