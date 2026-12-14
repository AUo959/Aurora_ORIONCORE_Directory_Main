"""Offline 7L resource and continuity screen. No station control interfaces."""
import hashlib
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
MODEL=ROOT/'docs/ORION__MODEL__STATION_3D__v1.5__2026-12-14.html'
RESULT=ROOT/'catalog/ORION__RESULTS__OBSERVATORY_AUTONOMY__v1.0__2026-12-14.json'
REF=ROOT/'catalog/ORION__RESULTS__CORE_OBSERVATORY__v1.0__2026-12-13.json'
STEP=331.5
FEED=12*2048**2*24*60/1e9
COST=24/.9
ENERGY=100*.8
HEAT=2000*4*20/3600
CASES={'Normal':[], 'Upper tube lost':['upper'], 'Lower tube lost':['lower'],
       'Core offline':['core'], 'Both fibers lost':['fiber'],
       'Gallery power lost':['power'], 'Gallery cooling lost':['cooling'],
       'Both tubes lost':['upper','lower'], 'No verified cache':['core','cache'],
       'No watch':['watch'], 'Unsafe occupancy':['room']}


def status(faults,minutes,rate=100):
    if minutes<0:
        raise ValueError('negative elapsed time')
    f=set(faults)
    tubes=2-len(f.intersection({'upper','lower'}))
    battery=not tubes or 'power' in f
    sink=not tubes or 'cooling' in f
    draw=COST if battery else 24
    limit=min([ENERGY/COST*60]*battery+[HEAT/draw*60]*sink or [None])
    live=not (battery or sink or f.intersection({'core','fiber'})) and rate>=FEED
    mode='Live eligible' if live else 'Historical only'
    if 'room' in f or 'watch' in f or (not live and 'cache' in f) or (
            limit is not None and minutes>=limit):
        mode='Closed'
    return dict(mode=mode,tubes=tubes,limit_min=None if limit is None else round(limit,2))


def journal(outage,daily=79.25,capacity=6.4,link=64):
    # Single proposed Core-side spool. Whole steps only, prior replicas intact.
    quantum=daily/240
    waiting=[]
    held=[]
    delivered=[]
    for n in range(1,outage+1):
        if (len(waiting)+1)*quantum<=capacity:
            waiting.append(n)
        else:
            held.append(n)
    peak=len(waiting)
    slots=int(link*STEP/8000/quantum)-1
    ticks=0
    while waiting and slots>0:
        delivered.extend(waiting[:slots])
        del waiting[:slots]
        ticks+=1
    return dict(peak=peak,held=held,delivered=delivered,pending=waiting,drain_steps=ticks)


def digest(data):
    return hashlib.sha256(json.dumps(data,sort_keys=True).encode()).hexdigest()


def verified(rows,trusted):
    return digest(rows)==trusted and [x[0] for x in rows]==list(range(240,1441,240))


def coverage(people):
    # Illustrative qualified role sets. One person cannot occupy both posts.
    return any('watch' in first and 'engineering' in second
               for i,first in enumerate(people) for j,second in enumerate(people) if i!=j)


def study():
    rows=[[w['turn'],w['records']] for w in json.loads(REF.read_text())['runs'][0]['windows']]
    trusted='5361a2bca8670846ffb98e6a12482ca07e51f3c78e70cb24355fdc2c94456555'
    if not verified(rows,trusted):
        raise ValueError('unexpected source history')
    return dict(coverage=dict(cross_trained_alone=coverage([{'watch','engineering'}]),
                              split=coverage([{'watch'},{'engineering'}])),
                feed_gbps=FEED,history=rows,checksum=digest(rows),
                cases={k:status(v,0) for k,v in CASES.items()},
                outage={str(n):journal(n) for n in (19,20,60)})


if __name__=='__main__':
    data=study()
    RESULT.write_text(json.dumps(data,indent=2)+'\n')
    html=MODEL.read_text()
    start=html.index('const autonomy=')+len('const autonomy=')
    MODEL.write_text(html[:start]+json.dumps(data)+html[html.index(';',start):])
