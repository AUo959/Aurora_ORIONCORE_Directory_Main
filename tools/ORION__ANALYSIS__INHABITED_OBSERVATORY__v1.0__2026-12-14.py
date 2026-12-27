"""7M gallery geometry, shared-view and handover trials. Units m, min, kW."""
import json
from math import hypot, sqrt
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
MODEL=ROOT/'docs/ORION__MODEL__STATION_3D__v1.6__2026-12-14.html'
RESULT=ROOT/'catalog/ORION__RESULTS__INHABITED_OBSERVATORY__v1.0__2026-12-14.json'
POSTS={'A':[87.8,1.3,-3.2],'B':[90,1.3,-3.2],'C':[92.2,1.3,-3.2],
       'Relief':[93.6,-1,-3.2]}
FIXED=[([90,-.4,0],[4,.6,3]),([90,1.3,0],[3,2,.12])]
FIXED+=[([90,s*4,3],[3,2,2]) for s in (-1,1)]
BODY=[.9,1.8,.9]


def path(post,side,split=True):
    x,y,z=POSTS[post]
    if split and side==-1:
        return [[x,y,z],[x,y,-5],[93.8,y,-5],[93.8,-3,-5],
                [86.2,-3,-5],[86.2,-3,0],[85,-3,0]]
    return [[x,y,z],[x,y,-5],[x,1.3,-5],[86.2,1.3,-5],
            [86.2,side*3,-5],[86.2,side*3,0],[85,side*3,0]]


def gap(a,b,center,dims):
    # Exact segment to box distance for axis-parallel segments.
    if sum(x!=y for x,y in zip(a,b))>1:
        raise ValueError('diagonal')
    return sqrt(sum(max(0,min(x,y)-c-d/2,c-d/2-max(x,y))**2
                    for x,y,c,d in zip(a,b,center,dims)))


def clearance(post,side,blocked=False,split=True):
    route=path(post,side,split)
    obstacles=FIXED+[(v,BODY) for k,v in POSTS.items() if k!=post]
    if blocked=='both':
        obstacles.extend([([86.2,s*3,0],[1.2,2,2]) for s in (1,-1)])
    elif blocked=='common':
        obstacles.append(([86.2,1.3,-5],[1,1,1]))
    elif blocked:
        obstacles.append(([86.2,3,0],[1.2,2,2]))
    # Last segment enters a 1.5 m radius tube at the end cap.
    limits=[1.5]+[7.325-hypot(y,z) for _,y,z in route]
    limits.extend(min(x-85,95-x) for x,_,_ in route[:-1])
    limits.extend(gap(a,b,c,d) for a,b in zip(route,route[1:]) for c,d in obstacles)
    return round(min(limits),4)


def watch(relief=465,pause=0):
    # Outgoing qualification ends at 480. A complete 15 min overlap is required.
    minutes=480
    overlap=0
    people=0
    for minute in range(minutes):
        present={'watch','research1','research2'}
        if 215<=minute<215+pause:
            present.remove('research1')
        if minute>=relief:
            present.add('incoming')
        if {'watch','incoming'}<=present:
            overlap+=1
        people+=len(present)
    accepted=overlap>=15
    return dict(overlap=overlap,handoff=accepted,
                held_after_end=not accepted,steps=(minutes*60)//331.5,
                peak_people=4 if overlap else 3,
                person_minutes=people)


def study():
    return dict(original={k:[clearance(k,s,"common",False) for s in (1,-1)] for k in POSTS},posts=POSTS,routes={k:[path(k,s) for s in (1,-1)] for k in POSTS},
                clearance={k:[clearance(k,s,work) for work in (False,True,'common','both')
                              for s in (1,-1)] for k in POSTS},
                on_time=watch(),late=watch(475),operator_break=watch(pause=30),
                heat_kw=[round(3*.15+n*.12,2) for n in (3,4)])


if __name__=='__main__':
    data=study()
    RESULT.write_text(json.dumps(data,indent=2)+'\n')
    html=MODEL.read_text()
    start=html.index('const galleryData=')+len('const galleryData=')
    MODEL.write_text(html[:start]+json.dumps(data)+html[html.index(';',start):])
