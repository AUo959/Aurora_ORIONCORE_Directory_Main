"""7K stationary archive reservations and conditional service tests."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODEL = ROOT/'docs/ORION__MODEL__STATION_3D__v1.4__2026-12-14.html'
RESULT = ROOT/'catalog/ORION__RESULTS__ARCHIVE_INTEGRATION__v1.0__2026-12-14.json'
SITES = {'A': (-23, 1), 'B': (-13.5, -1)}
SERVICES = ('bus', 'loop', 'fiber')
DAY = 22.1*3600


def routes(x, sign):
    # Separate lateral tracks, ending at proposed isolation points.
    return {k: [[12.5 if k=='fiber' else -45, sign*3.5, z],
                [x, sign*3.5, z], [x, sign*9, z]]
            for k,z in zip(SERVICES,(2.3,2.55,2.8))}


def trial(failed=(), active=12, bank=105, link=64, daily=79.25, days=180):
    live=[name for name in SITES if not set(failed).intersection(
        [name,'trunk']+[k+name for k in SERVICES])]
    power=active*125+350+200*len(live)+1000+600+240
    heat=13900+power
    capacity=18002*bank/90*.9
    ingest=daily*8000/DAY
    history=daily*days
    rebuild=history*8000/(link-ingest)/DAY if link>ingest else None
    ok=bool(live and power<=4100 and heat<=capacity and link>=ingest
            and history<=16000 and 'gallery' not in failed and 'core' not in failed)
    return dict(live=live,kw=power,heat_kw=heat,bank_margin_kw=round(capacity-heat,2),
                ingest_gbps=round(ingest,4),rebuild_days=round(rebuild,3) if rebuild else None,
                observation_screen=ok)


def watch(fault):
    """One station day of acknowledged journal ranges. Restore at step 121."""
    copies={k:set() for k in SITES}
    committed=set()
    backlog=[]
    quantum=79.25/240
    capacity=64*DAY/240/8000
    held=0
    for step in range(1,241):
        live=trial([fault] if 61<=step<=120 else [])['live']
        if not live:
            held+=1
            continue
        committed.add(step)
        for k in live:
            copies[k].add(step)
            missing=sorted(committed-copies[k])
            copies[k].update(missing[:int((capacity-quantum)/quantum)])
        backlog.append(sum(len(committed-v) for v in copies.values()))
    return dict(held=held,accepted=len(committed),peak_missing=max(backlog),
                synchronized=all(v==committed for v in copies.values()))


def study():
    sites={k:dict(x=x,sign=s,routes=routes(x,s)) for k,(x,s) in SITES.items()}
    faults=list(SITES)+[q+k for k in SITES for q in SERVICES]+['trunk','gallery','core']
    return dict(shell_m2=388,watch={f:watch(f) for f in ("A","B","trunk")},sites=sites,normal=trial(),failures={f:trial([f]) for f in faults},
                original_dispatch=trial(active=14),slow_link=trial(link=10),
                short_banks=trial(bank=90),additional_t=8.4,additional_m3=216+2*4*5.5)


if __name__=='__main__':
    data=study()
    RESULT.write_text(json.dumps(data,indent=2)+'\n')
    html=MODEL.read_text()
    start=html.index('const vaultData=')+len('const vaultData=')
    MODEL.write_text(html[:start]+json.dumps(data['sites'])+html[html.index(';',start):])
